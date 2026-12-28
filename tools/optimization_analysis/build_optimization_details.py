"""Evidence-based per-pass explanations for the fixed H73 B1/B8/B16 report."""
import argparse,collections,csv,hashlib,html,json,math,shutil
from pathlib import Path

# pass, source file, function, audit field, explanation, costs/limits
ITEMS = [
('projection_columns','projection_sharding.py','shard_projections','',
 '把原leader上的Embedding、Logits、Dense/shared FFN、router、routed adapters等投影按输出列拆到stage设备；每个矩阵保留完整权重覆盖与FLOPs。FP8按128列量化块限制实际切分卡数，不能概括成所有矩阵都严格8等分。',
 '输入Broadcast与输出Gather仍计费。当前PP1没有paired_ffn，Dense/shared down仍为列分片，不可套用旧报告的“up列/down行配对且中间不落HBM”。下面单列Embedding/Logits公式和本地投影成本。'),
('uneven_mla_columns','uneven_projection.py','shard_uneven','',
 'MLA预投影使用完整FP8量化块的不等宽列分片，避免普通等分因块对齐而只能使用少数卡。wq_a输出1536列：前4卡各256列、后4卡各128列；wkv输出576列使用4×128+1×64的有效列覆盖。',
 '各rank权重与输出量不完全相等；仍需广播/Gather，不能只按理论8倍估算。以sharding_manifest的实际rank范围为准。'),
('expert_bundle','expert_bundle.py','bundle_experts','implementation_audit',
 '将同专家gate/up与down组合，保留FP4工作、权重ID、活动权重读取比例与输出精度，消去内部中间张量的显式HBM往返。',
 '这只是成本图融合。后续owner组合可继续包裹这些节点；审计记录的是变换当时的消除量，不可与所有后续融合量简单相加当最终端到端收益。'),
('share_broadcasts','comm_share.py','share_broadcasts','communication_reuse_audit',
 '识别同一规范输入版本、shape/dtype、源内存与有序目标组的重复Broadcast，保留一份实际通信供多个消费者使用。',
 '没有改变消费者依赖或把不同输入消息合并。记录删除的消息数及payload；payload不是含拓扑多跳复制的总链路字节。'),
('mla_output_bundle','mla_bundle.py','bundle_mla_outputs','mla_bundle_audit',
 '组合MLA merge后的cast、value恢复、gate与输出投影局部链；原各精度计算、舍入边界和权重全部保留。',
 '去除内部materialization而非少算输出投影；B16后续history_merge_output又包裹此结果，不能把两条pass的独立端到端增益相加。'),
('kda_projection_bundle','kda_projection_bundle.py','bundle_kda_projections','kda_projection_bundle_audit',
 'KDA q/k/v/beta/gate五个投影共享同一rank-local hidden版本，只读一次共同输入；五套权重、五份输出及全部数学工作保留。',
 'saved_input_HBM_bytes是省掉的重复输入量，不是省掉五套权重。低batch下权重流量占主导，不能把它描述成主要的数倍加速来源。'),
('moe_local_combine','moe_local_combine.py','local_combine','moe_local_combine_audit',
 '把原集中式expert输出combine改为各owner先按原路由索引计算全batch partial hidden，再归约成完整hidden；top-k、expert ID和dispatch索引不变。',
 '增加partial输出、归约工作及通信；并非零成本去中心化。B16先执行分组专家改写，该pass可能已无原拓扑可匹配，必须看实际audit而非只看pass列表。'),
('mla_query_bundle','remaining_chains.py','bundle_queries','mla_query_bundle_audit',
 '组合MLA query相关GEMM与局部吸收/布局链，去掉专用中间输出读写。',
 '不删除query投影权重和FLOPs，不删除DCP的AllGather/AllToAll。'),
('kda_output_bundle','remaining_chains.py','bundle_kda_outputs','kda_output_bundle_audit',
 '将分布式norm的本地应用、门控和输出投影组合，保持全局统计量依赖和原输出权重。',
 '属于局部融合；不能归因于改变KDA head数量或减少state更新。'),
('mla_subset_broadcast','mla_input_bundle.py','share_subsets','mla_subset_broadcast_audit',
 '当两个MLA投影使用同一输入、一个目标集合是另一个有序集合的前缀时，复用大集合已有广播，移除子集广播。',
 '与share_broadcasts的完全同目标组复用条件不同。必须按实际removed_world/retained_world核对，不能将一次广播同时认领两次。'),
('mla_input_bundle','mla_input_bundle.py','bundle_inputs','mla_input_bundle_audit',
 '共享MLA预投影对同一Broadcast输出版本的本地输入读取，完整保留每个投影的权重、FLOPs和舍入。',
 '节省输入流量，不等于消除广播，也不是把所有投影权重融合成更小矩阵。'),
('expert_owner_bundle','owner_bundle.py','bundle_owners','expert_owner_bundle_audit',
 '将一个owner上112个已组合expert及local combine整合为OwnerBundle，维持原expert归属和dense partial输出索引，避免逐expert输出独立落HBM。',
 'scratch上界为B×3584×4+3072×2+2×128×128×2+128×4。B1=86528、B8=186880 bytes，B16=301568>256KiB，故B16不启用；不是任意batch都能把专家整体放片上。'),
('distributed_KDA_norm','kda_norm.py','distributed_norm','',
 '原KDA收集完整向量到leader做全局RMSNorm再scatter；改为各rank计算局部统计，跨卡归约/广播统计量，再本地归一化。',
 '全局归一化维度不变，不能换成各rank独立norm。统计计算和通信仍计费，后续kda_output_bundle融合本地应用。'),
('peer_kda_state','state_placement.py','place_peer_state','peer_kda_state_audit',
 '将layer%4==1的KDA旧/新state与conv状态别名组件移到下一rank的HBM，计算逻辑owner不变；保存store/hold/state_ready依赖。',
 '减少本地服务但增加peer读写。audit含旧/新及不同端口，不应把bytes简单累计当唯一缓存大小。当前KDA阶段在三个batch上都变慢，不能仅凭启用该pass宣称attention延迟下降。'),
('peer_expert_8_112','peer_weights.py','place_peer_experts','peer_expert_weights_audit',
 'B1每owner的112个expert中选8个的权重放到下一rank HBM，计算owner与expert索引不变，平衡环保持总驻留权重不减少。',
 '原读数和精度保留，访问走真实peer HBM/NVLink成本。改善重叠投影不保证Original下降。仅B1触发。'),
('peer_expert_16_112','peer_weights.py','place_peer_experts','peer_expert_weights_audit',
 'B8采用16/112的peer专家权重比例，B16分组专家分支不再保留peer_expert passes。',
 '增加远端权重流量；它与DRAM放置是不同的物理策略，不能合并称为“减少权重读取”。'),
('layer_rotation_block8','layer_rotation.py','rotate_layers','',
 'B1按8层块轮换逻辑rank到物理GPU的映射：(rank+floor(layer/8))%8。保留逻辑分片和图依赖，只改变层在物理设备上的职责。',
 '不增加stream，仍为原default stream0。跨层共享别名保留真实存储与远端消费者成本；其他batch未触发。局部I52b实验单列，不能把整套收益归给轮换。'),
('history_dcp_bundle','history_dcp.py','bundle_dcp','history_dcp_bundle_audit',
 '把local_attention+pack组合；将recv后的merge_stats与merge_sum组成精确softmax merge链。仍保留所有context分片贡献、LSE及通信边界。',
 '没有减少DCP度数、KV位置覆盖或删掉All-to-All。H58 B8同配置局部实验吞吐增量为0，但Original有小幅改善，详见实验表。'),
('history_kda_stagewide','../hybrid.py','optimize_model_hybrid_decode','',
 '该pass允许KDA独立采用全stage TP布局，不要求沿用MLA的ADP/ATP。在ADP8/ATP1等配置可改变KDA布局。',
 '本报告外部本来就是ADP1/ATP8，KDA已使用8卡，因此不能认领“从单卡变8卡”的布局收益；分布式norm也已由单独pass启用。不要引用其他ADP配置的68%收益。'),
('history_moe_adds','history_moe.py','bundle_adds','history_moe_adds_audit',
 '将MoE分支输出加法与残差加法组合，保留两次加法工作和舍入，减少中间hidden显式读写。',
 'H60 B8局部父子对照有约0.0667%吞吐增量，不能把它说成90.87%的累计提升来源。'),
('expert_dram_1_28','expert_offload.py','offload_experts','expert_offload_audit',
 'B8把1/28专家权重份额放Grace侧DRAM，计算仍在原GPU，释放部分HBM驻留。',
 '每次实际读取都计入DRAM/Grace/C2C路径；不是免费offload，也不是移出measurement的预加载收益。HBM下降与Original变化分别观察。'),
('expert_dram_1_56','expert_offload.py','offload_experts','expert_offload_audit',
 'B16的bulk分支使用1/56权重DRAM驻留比例，和B8的1/28不同。',
 '不改变权重总量和active read fraction。审计记录以权重切片为单位，需分别统计resident_bytes与actual_read_bytes。'),
('history_expert_tp_1','history_expert_tp.py','expert_tp','history_expert_tp_audit',
 'B16实际EEP8/ETP1：各rank处理自己的112个expert，全3072中间维，无专家内TP切分；重建全局路由广播、rank-local dispatch/combine和partial-output Reduce。',
 '每层expert FLOPs与读取量前后不变，同时显式增加dispatch/combine及归约成本。不是每个token激活全部896个expert，也不能套用旧run专家TP8收益。'),
('history_merge_output','history_dcp.py','bundle_merge_output','history_merge_output_audit',
 'B16把history_exact_merge与MLAOutputBundle进一步组合，减少merge输出与后处理之间的materialization。',
 '完整LSE merge、输出投影权重和通信保留。只B16触发；与原MLA输出融合是嵌套关系。')]

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--run-dir',type=Path,required=True);ap.add_argument('--output-dir',type=Path,required=True);args=ap.parse_args()
 R=args.run_dir;O=args.output_dir;A=R/'artifacts';dest=O/'optimization_details';dest.mkdir(exist_ok=True);(dest/'evidence').mkdir(exist_ok=True)
 raw={b:json.loads((O/f'evidence/candidate_B{b}.json').read_text()) for b in [1,8,16]}
 summary={(v,b):json.loads((O/f'timeline_replay/data/{v}_B{b}/summary.json').read_text()) for v in ['initial','final'] for b in [1,8,16]}
 E=html.escape;parts=[];md=[];checks=[]
 def prose(t):parts.append('<p>'+E(t)+'</p>');md.extend([t,''])
 def heading(t):parts.append('<h3>'+E(t)+'</h3>');md.extend(['### '+t,''])
 def table(headers,rows,filename=None):
  parts.append('<div class="scroll"><table><thead><tr>'+''.join('<th>'+E(str(x))+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td style="white-space:normal;min-width:75px">'+E(str(x))+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table></div>')
  md.extend(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(str(x).replace('|','/') for x in row)+' |' for row in rows]+[''])
  if filename:
   with (dest/filename).open('w') as f:w=csv.writer(f);w.writerow(headers);w.writerows(rows)
 def f(x):return f'{x:.6f}'
 parts.append('<section id="structure"><h2>02 / 生效的优化、定量解释与不能归因的收益</h2>')
 prose('固定decode-8k、ADP1/ATP8/DCP8/EP8/PP1。先看五类机制如何共同改变性能；需要核对公式、事件或源码时，再展开下方证据。24个pass是这些机制的实现步骤，不是24份可以相加的独立收益。')
 table(['优化机制','具体改变','本次主要结果','阅读重点'],[
  ['投影分片','将leader集中的权重读取和计算分到多卡','Embedding、Logits与FFN本地成本下降，但要付广播和Gather','本地节省要扣除新增通信'],
  ['融合与输入/通信复用','少写读中间张量、少读重复输入、少发重复广播','有可核验的局部节省，但不足以独立解释数倍吞吐','省字节≠同幅端到端加速'],
  ['专家执行与权重放置','按batch选择owner/grouped组织及peer/DRAM驻留','B1专家略快，B8/B16专家实际执行变慢','远端传输和链路竞争抵消收益'],
  ['KDA归一化与状态放置','改传统计量，同时把部分state放到peer HBM','norm局部变快，远端state令代表层整体变慢','优化局部与优化整段是两回事'],
  ['跨层物理轮换','改变逻辑rank到物理GPU的映射','仅B1触发；早期局部对照收益小且有延迟代价','不增加stream，不外推到其他batch'],
 ],'mechanism_overview.csv')
 prose('整体结果：B1同时明显改善吞吐和Original；B8多项节省与代价相互抵消；B16的Original反而增加约2.673ms，但理想重叠吞吐仍提升43.70%。以下机制解释的是这组权衡，不把每个启用的pass都称为独立成功。')
 parts.append('<details><summary>展开核算依据：全模型阶段总账、字节公式、MoE/KDA事件闭合及吞吐投影</summary>')
 heading('2.1 先闭合总账：哪里省了，哪里变慢了')
 stage_rows=[]
 names={'embedding':'Embedding','logits':'Logits','dense_FFN':'Dense FFN','MoE':'92层MoE','KDA':'69层KDA','MLA':'24层MLA','final_norm':'输出归一化','input_read':'输入','sampling':'采样','state_tail':'状态尾部'}
 for key,name in names.items():
  vals=[]
  for b in [1,8,16]:
   a=summary['initial',b]['endpoint_segments_ms'][key];c=summary['final',b]['endpoint_segments_ms'][key];vals.extend([f(a),f(c),f(a-c)])
  stage_rows.append([name]+vals)
 total=[]
 for b in [1,8,16]:
  a=summary['initial',b];c=summary['final',b];s=sum(a['endpoint_segments_ms'][k]-c['endpoint_segments_ms'][k] for k in names);expected=a['metrics']['latency_ms']-c['metrics']['latency_ms'];assert abs(s-expected)<1e-8
  total.extend([f(a['metrics']['latency_ms']),f(c['metrics']['latency_ms']),f(s)])
  checks.append({'kind':'stage_sum','batch':b,'error_ms':abs(s-expected)})
 stage_rows.append(['Original总计']+total)
 table(['阶段']+[f'B{b} {x}/ms' for b in [1,8,16] for x in ['初始','H73','节省']],stage_rows,'stage_attribution.csv')
 prose('节省为负表示变慢。B1主要节省来自MoE阶段约1.692ms和Embedding/Logits合计约0.509ms；B8的MoE仅净省约0.123ms，KDA反增约0.121ms；B16的MoE反增约3.029ms、KDA反增约0.243ms，使Original最终增加约2.673ms。阶段包含通信与依赖等待，不能把其中的差值全部归给某个GEMM或某个pass。')
 heading('2.2 能直接用字节与带宽解释的投影收益')
 prose('复用旧报告Embedding/Logits的公式，并用本次六用例重放验证。该冻结成本模型HBM=8,000,000 bytes/µs，NVLink=900,000 bytes/µs；collective启动项1µs。D=7168，V=163840，P=8，BF16整表W=2VD=2,348,810,240 bytes。以下为成本模型而非实测有效带宽。')
 formula='T_broadcast(S)=1+S/900000；T_gather(S)=1+(7/8)S/900000\nEmbedding初始=(W+4B+2BD)/8000000\nEmbedding分片=Broadcast(4B)+(W/8+4B+2BD/8)/8000000+Gather(2BD)\nLogits初始=max(2BDV/2.5e9,(W+2BD+2BV)/8000000)\nLogits分片=Broadcast(2BD)+max(2BDV/8/2.5e9,(W/8+2BD+2BV/8)/8000000)+Gather(2BV)'
 parts.append('<pre>'+E(formula)+'</pre>');md.extend(['```text',formula,'```',''])
 rows=[];D=7168;V=163840;W=2*D*V;H=8e6;N=9e5;bc=lambda x:1+x/N;ga=lambda x:1+7/8*x/N
 for b in [1,8,16]:
  for key,a,local,pre,post in [('embedding',(W+4*b+2*b*D)/H,(W/8+4*b+2*b*D/8)/H,bc(4*b),ga(2*b*D)),('logits',max(2*b*D*V/2.5e9,(W+2*b*D+2*b*V)/H),max(2*b*D*V/8/2.5e9,(W/8+2*b*D+2*b*V/8)/H),bc(2*b*D),ga(2*b*V))]:
   c=local+pre+post
   for v,pred in [('initial',a),('final',c)]:
    obs=summary[v,b]['endpoint_segments_ms'][key]*1000;assert abs(pred-obs)<1e-6;checks.append(dict(kind=key,batch=b,version=v,predicted_us=pred,observed_us=obs,error_us=abs(pred-obs)))
   rows.append([b,key,f(a),f(local),f(pre+post),f(c),f(a-c)])
 table(['B','算子','初始/µs','每卡本地/µs','广播+Gather/µs','优化路径/µs','净节省/µs'],rows,'projection_formulas.csv')
 prose('例如B1 Embedding从293.603µs降至38.714µs，净省254.889µs；并非无成本8倍切分，广播和Gather约2.014µs仍保留。Embedding当前每步计入整表读取，真实indexed lookup通常只读取选中行，因此该部分模拟收益不可直接外推真机。Logits仍保留全词表输出与Gather，没有靠少算词表加速。')
 from h73_cost_closure import render as render_cost_closure
 closure_html,closure_md=render_cost_closure(O)
 parts.append(closure_html);md.extend([closure_md,''])
 shutil.copy2(Path(__file__).with_name('h73_cost_closure.py'),dest/'h73_cost_closure.py')
 parts.append('</details>')
 heading('2.3 优化机制与实际效果：把实现步骤串成五个完整故事')
 parts.append('<h4>① 投影分片：先解决leader上的集中读取，再支付数据汇合代价</h4>')
 prose('原来：Embedding、Logits及部分FFN/adapters投影集中在leader，其他卡等待结果。现在：按输出列分片，输入广播到参与设备，各卡读取自己的权重分片并计算，最后Gather完整输出。总权重和总数学工作没有减少，主要改变的是每张卡承担的份额。')
 prose('看一个完整例子：B1 Embedding初始为293.603µs，分片后每卡本地约36.700µs，再加广播和Gather约2.014µs，总路径38.714µs，净省254.889µs。B1 Shared FFN本地服务也由16.522736降到2.068254µs，但还有up Gather、down Broadcast/Gather与共享输入广播，不能把本地约8倍改善直接称作整个FFN的8倍加速。')
 prose('适用与限制：三个batch都生效；FP8须保持量化块完整，因此MLA预投影存在不等宽分片。当前PP1没有开启paired_ffn/ffn_pair_bundle，Shared/Dense down不是旧方案中的配对行分片。Embedding收益还依赖当前模拟器每步读取整表的假设，不能直接等同真机查表收益。对应实现：projection_columns、uneven_mla_columns。')
 parts.append('<h4>② 局部融合与复用：减少搬运，但保留计算与权重</h4>')
 prose('原来：相邻算子之间的中间结果作为独立张量写回/读出；多个投影重复读取同一hidden；相同输入可能重复广播。现在：在合法依赖和布局下合并局部链、共享同一输入版本或广播结果。它没有把两次矩阵计算变成一次，也没有删除专家或softmax计算。')
 prose('以KDA五投影为例：q/k/v/beta/gate共用输入，B8每rank每层少读4×2×8×7168=458,752 bytes，HBM服务从5.610880降到5.553536µs，仅省0.057344µs。这个节省是真实计费变化，但五套权重仍要读，因此不能用它独立解释约90%的整模型吞吐提升。')
 prose('MLA query、输出与DCP merge链的融合，以及MoE末端加法组合，道理相同：减少内部materialization，仍保留全部数学工作、必要舍入和通信边界。它们先后嵌套，不能把所有审计“节省字节”乘带宽后相加，声称得到独立端到端收益。对应实现按共享输入、局部链融合、广播复用归组，具体名单见实现附录。')
 parts.append('<h4>③ 专家执行与权重放置：解释B1、B8、B16为何走向不同</h4>')
 prose('原来：每卡按完整expert归属执行up/down，再进行组合。现在：B1/B8在满足scratch条件时把同一owner的专家和局部combine合成OwnerBundle；B16改用EEP8/ETP1分组组织。与此同时，按batch把部分权重放到peer HBM或DRAM。注意ETP1没有专家中间维TP8，也没有改变top-k。')
 table(['代表层L1 / GPU0','B1','B8','B16'],[
  ['专家权重读取，前后相同/MB','35.094528','280.756224','561.512448'],
  ['专家执行 INITIAL→H73/µs','4.393472→4.076160','35.147776→52.103301','70.295552→121.216000'],
  ['整个MoE窗口 INITIAL→H73/µs','35.625293→17.187103','68.191060→66.851018','105.409079→138.334611'],
 ],'expert_batch_story.csv')
 prose('为什么：B1的peer访问仍被本地服务覆盖；B8的远端读取已超过本地HBM服务，抵消大部分投影节省；B16中GPU0/1同时访问共享DRAM，每段约5.014MB读取由基础13.056µs延长至26.112µs，两段合计约52.224µs网络服务。权重没变少，只是访问路径和并发竞争变了。完整事件与带宽计算见上方“核算依据”。')
 prose('这组机制的结果是：B1整体受益明显，B8节省和新增代价接近抵消，B16 MoE实际延迟增加。不能只因HBM驻留降低或吞吐投影提高，就说专家执行变快。对应实现：expert_owner_bundle、moe_local_combine、history_expert_tp_1、peer_expert_*、expert_dram_*；按batch生效，不能同时认领所有分支。')
 parts.append('<h4>④ KDA归一化与state放置：局部省下的时间被更大的远端访问抵消</h4>')
 prose('原来：收集完整KDA向量做全局norm，再分发；state主要本地访问。现在：各rank计算统计量，跨卡归约/广播统计量后本地归一化；另将部分层的旧/新state放到下一rank HBM。前者减少大向量通信，后者增加远端状态访问，两种动作必须分开看。')
 prose('B8 L1的结果最直观：五投影省0.057344µs；全局norm、门控及输出投影合计省0.437126µs；但状态递推与写回由0.882102增至7.645867µs，增加6.763765µs。其余事件不变，最终该层KDA窗口由13.893530增至20.162824µs，净变慢6.269294µs。')
 prose('本组原本就是ADP1/ATP8，不能归因于KDA“从单卡扩到8卡”；也不是所有KDA层都移动state，不能将L1差值乘69替代全模型。对应实现：distributed_KDA_norm、kda_output_bundle、peer_kda_state；history_kda_stagewide在当前外部配置下没有新增布局扩展收益。')
 parts.append('<h4>⑤ 跨层物理轮换：改变哪张卡做工作，不改变逻辑工作本身</h4>')
 prose('B1按8层块轮换logical rank到physical GPU的映射：L0–7的rank0在GPU0，L8–15移到GPU1，以此循环。权重、逻辑分片和依赖仍保留，跨层真实远端访问继续计费，stream仍是原default stream0。B8/B16没有启用这个动作。')
 prose('当前run的I52b局部对照中，block8轮换相对当时父版本让B1吞吐增加0.3121%，Original却增加0.3244%。这说明它是小幅的指标权衡；既不是当前H73相对初始版本的主要收益，也不是最终H73上单独关闭该pass的消融结果。对应实现：layer_rotation_block8。')
 prose('读完五类机制后，再看代码清单才有意义：分片主要解决集中读取，融合/复用减少额外搬运，专家和state放置重新分配本地与网络负担，物理轮换改变层间设备职责。最终性能是这些变化在同一图与调度下的共同结果。')
 parts.append('<details><summary>实现附录：展开24个pass的生效batch、实际命中、源码入口与审计量</summary>')
 prose('附录用于追溯实现，不把24个pass当作24项独立收益。审计统计是变换执行当时的记录；融合可能嵌套，启用也可能未命中。局部HBM服务等价值仅表示带宽需求，不是端到端贡献。')
 source_root=A/'candidates/FINAL-H73-regime-delivery/programs/models/kimi_k3/hybrid_optimizations';all_passes=set().union(*(set(r['actual_passes']) for r in raw.values()));assert all_passes=={x[0] for x in ITEMS},all_passes-{x[0] for x in ITEMS}
 matrix=[];audit_rows=[]
 for num,(name,file,func,key,explain,limit) in enumerate(ITEMS,1):
  status=['启用' if name in raw[b]['actual_passes'] else '未启用' for b in [1,8,16]];matrix.append([name]+status)
  heading(f'{num:02d}. {name}')
  prose(explain);prose('代价与归因边界：'+limit)
  src=(source_root/file).resolve();target=dest/'evidence'/src.name
  if not target.exists():shutil.copy2(src,target)
  lines=src.read_text().splitlines();line=next((i for i,s in enumerate(lines,1) if s.startswith('def '+func+'(')),1)
  parts.append(f'<p class="sub">代码依据：<a href="optimization_details/evidence/{E(src.name)}">{E(src.name)}:{line} · {E(func)}</a></p>');md.append(f'代码依据：{src.name}:{line} / {func}\n')
  rr=[]
  for b,st in zip([1,8,16],status):
   value=raw[b].get(key,[]) if key else [];records=value if isinstance(value,list) else [value] if value else []
   if st=='未启用':rr.append([b,st,'—','—']);continue
   if key:
    numeric=collections.defaultdict(float)
    for rec in records:
     for field in ['removed_internal_HBM_bytes','removed_intermediate_HBM_bytes','saved_input_HBM_bytes','resident_bytes','actual_read_bytes','removed_count','additional_work','extra_dispatch_combine_FLOPs','extra_reduction_FLOPs']:
      if isinstance(rec.get(field),(int,float)):numeric[field]+=rec[field]
    saved=sum(numeric[k] for k in ['removed_internal_HBM_bytes','removed_intermediate_HBM_bytes','saved_input_HBM_bytes'])
    desc=[]
    for k,v in numeric.items():
     if not v:continue
     desc.append(f'{k}={v/1e6:.6f} MB' if 'bytes' in k else f'{k}={v:,.0f}')
    if key=='mla_subset_broadcast_audit':desc.append(f'删除子集广播{len(records)}条；逻辑payload合计{sum(x.get("payload",0) for x in records)/1e6:.6f} MB')
    if key=='peer_kda_state_audit':
     pre=[x for x in records if x.get('kind')=='state_preload'];desc.append(f'旧状态端口{len(pre)}个，共{sum(x["bytes"] for x in pre)/1e6:.6f} MB；另有新状态，不当作全部唯一缓存容量')
    if key=='communication_reuse_audit':desc.append(f'删除消息逻辑payload合计{sum(x.get("removed_count",0)*x.get("payload_per_broadcast",0) for x in records)/1e6:.6f} MB')
    if key=='history_expert_tp_audit' and records:
     x=records[0];desc.append(f'L1 EEP{x["EEP"]}/ETP{x["ETP"]}，expert FLOPs {x["expert_FLOPs_before"]:,.0f}→{x["expert_FLOPs_after"]:,.0f}；读取{x["read_bytes_before"]/1e6:.6f}→{x["read_bytes_after"]/1e6:.6f} MB')
    if key=='implementation_audit':desc.append(f'实际expert组合命中{value.get("count",0)}次；0表示该pass未独立改写专家节点')
    amount='；'.join(desc) or ('没有独立字节统计，查看audit原记录' if records else 'audit为空：未发现该变换的独立命中记录，不单独认领收益')
    rr.append([b,f'{st}；{len(records)}条audit',amount,f'{saved/H:.6f} µs，全设备服务量合计；非端到端' if saved else '未给出独立端到端增益'])
    audit_rows.append(dict(pass_name=name,batch=b,audit_key=key,records=len(records),saved_bytes=saved,service_equivalent_us=saved/H,details=amount))
   else:
    desc='见公式/阶段对照或源码条件；没有独立audit量'
    if name=='distributed_KDA_norm':desc=f'全局向量96×128 BF16：{b*96*128*2:,} bytes/batch；统计量每rank为{b*4:,} bytes，Reduce+Broadcast保留；局部维度1536，全局维度12288'
    if name=='history_kda_stagewide':desc='当前KDA布局ADP1/TP8→ADP1/TP8；分布式norm已由distributed_KDA_norm启用，不认领额外布局改变'
    if name=='projection_columns':desc='Embedding/Logits各2,348,810,240 bytes权重→每rank293,601,280 bytes；总权重未减少。实际完整路径公式见2.2'
    if name=='uneven_mla_columns':desc='wq_a rank列数256/256/256/256/128/128/128/128；wkv为128/128/128/128/64，保持scale完整块与尾块'
    if name=='layer_rotation_block8':desc='93层按8层块循环映射；logical rank0在L0–7→GPU0、L8–15→GPU1、L16–23→GPU2；stream未增加'
    rr.append([b,st,desc,'不虚构单项加速百分比'])
  table(['B','实际状态','原始审计定量证据','如何解释'],rr)
 parts.append('</details>')
 parts.append('<details><summary>实验附录：当前run早期局部对照（非最终H73逐项消融）</summary>')
 heading('2.4 当前 run 的早期局部试验参考：不是最终 H73 的单项消融')
 prose('本小节仅用于说明该run如何筛选方案，不用于填写当前H73各pass的独立贡献。所有原始路径均属于run-20261110T061244Z-y0JEIi；没有引用旧H38 run的结果。若要声称最终H73某项优化贡献X%，必须在最终H73组合上重新做合法对照，而不是复用下表百分比。')
 screens=list(csv.DictReader((R/'performance_report_20261111_full/tables/06_mechanism_screens.csv').open()))
 screens=[x for x in screens if x['case'] in {raw[b]['case_id'] for b in [1,8,16]}]
 # Add the exact B1 physical rotation test, then derive numbers from raw.
 screens.append(dict(candidate='I52b-block8',case=raw[1]['case_id'],parent_raw='evaluations/I52b-parent/raw_results.jsonl',candidate_raw='evaluations/I52b-block8/raw_results.jsonl'))
 wanted=collections.defaultdict(set)
 def path(ref):return A/ref.removeprefix('/workspace/artifacts/')
 for x in screens:
  for k in ['parent_raw','candidate_raw']:wanted[path(x[k])].add(x['case'])
 records={}
 for p,ids in wanted.items():
  if not p.exists():continue
  with p.open() as stream:
   for n,line in enumerate(stream,1):
    d=json.loads(line)
    if d.get('case_id') in ids:records[p,d['case_id']]=(d,n)
 local_rows=[];local_evidence=[]
 for x in screens:
  pair=[records.get((path(x[k]),x['case'])) for k in ['parent_raw','candidate_raw']]
  if not all(pair):local_rows.append([x['candidate'],x['case'],'缺少raw','—','—','不归因']);continue
  (a,ln0),(c,ln1)=pair
  if a['status']!='ok' or c['status']!='ok':continue
  assert all(a.get(k)==c.get(k) for k in ['batch_size','seq_prefill','cp','dp','ep','pp_partition','attn_tp','dcp','hardware'])
  gain=(c['tokens_per_s_gpu_overlapped']/a['tokens_per_s_gpu_overlapped']-1)*100;red=(1-c['latency_ms']/a['latency_ms'])*100
  if 'gpu_gain_pct' in x:assert abs(gain-float(x['gpu_gain_pct']))<1e-6
  added=sorted(set(c.get('actual_passes',[]))-set(a.get('actual_passes',[])));removed=sorted(set(a.get('actual_passes',[]))-set(c.get('actual_passes',[])))
  local_rows.append([x['candidate'],'B'+str(a['batch_size']),f(gain)+'%',f(red)+'%',','.join(added) or '同pass需查实现版本',','.join(removed) or '无'])
  local_evidence.append(dict(experiment=x['candidate'],case=x['case'],parent_path=str(path(x['parent_raw'])),parent_line=ln0,candidate_path=str(path(x['candidate_raw'])),candidate_line=ln1,gain_pct=gain,original_reduction_pct=red,added=added,removed=removed,parent_fingerprint=a.get('source_fingerprint'),candidate_fingerprint=c.get('source_fingerprint')))
  for side,d in [('parent',a),('candidate',c)]:
   (dest/'evidence'/f'{x["candidate"]}_B{d["batch_size"]}_{side}.json').write_text(json.dumps(d,indent=2))
 table(['局部实验','同配置batch','吞吐增量','Original降低','新增passes','移除passes'],local_rows,'local_experiments.csv')
 prose('上述数字由原始JSONL重新计算，并核对外部配置一致。不同实验的父版本不同，不能串成同一优化链，也不能相加。H58 B8 DCP融合没有吞吐增量；H60 B8 MoE加法组合只有约0.0667%；H61 B8同时新增expertTP并移除peer_expert，因此-41.24%属于该组合试验的回退，不是孤立专家TP的净因果效应；最终B8没有采用该路线。H62-common是组合对照，不能再与H58/H60单项重复计入。I52b-block8吞吐+0.3121%但Original变慢约0.3244%，仅说明B1轮换的局部权衡。')
 parts.append('</details><details><summary>数据附录：全部本地投影成本与各GPU吞吐投影账本</summary>')
 heading('2.5 本地投影成本：权重分摊不等于完整路径收益')
 local=[]
 for b in [1,8,16]:
  ag={v:list(csv.DictReader((O/f'timeline_replay/data/{v}_B{b}/operator_aggregates.csv').open())) for v in ['initial','final']}
  for lid,label in [(0,'dense_up'),(0,'dense_down'),(1,'sw_up'),(1,'sw_down'),(1,'routed_down'),(1,'routed_up'),(1,'gate')]:
   stats=[]
   for v,l in [('initial',label),('final','sharded_'+label)]:
    rr=[r for r in ag[v] if r['layer']==str(lid) and r['device'].endswith('-0') and r['label']==l]
    stats.append([sum(float(r[k])*1000 for r in rr) for k in ['compute_service_ms','memory_service_ms','elapsed_ms']])
   local.append([b,f'L{lid} {label}']+[f(z) for st in stats for z in st])
 table(['B','GPU0本地算子','初始Compute µs','初始HBM µs','初始elapsed µs','H73 Compute µs','H73 HBM µs','H73 elapsed µs'],local,'local_projection_costs.csv')
 prose('这里使用全模型operator_aggregates的标签与GPU0精确匹配。不能把初始与优化的所有算子逐名称一一对应：有的已被融合或移到别卡。表内是单个本地投影成本，新增Broadcast/Gather、其他rank负载及等待必须回到2.1阶段总账，不能把这些本地节省再加一次。')
 heading('2.6 为什么有的动作增加通信，投影吞吐仍改善')
 gpu=[]
 for b in [1,8,16]:
  for v in ['initial','final']:
   for dev,x in summary[v,b]['devices'].items():
    gpu.append([b,v,dev,f(x['local_ms']),f(x['exposed_network_ms']),f(x['bubble_ms']),f(x['last_ms']),f(x['projected_end_ms'])])
 table(['B','版本','GPU','local/ms','暴露网络/ms','窗口内gap/ms','结束/ms','投影结束/ms'],gpu,'gpu_projection.csv')
 prose('评价器按设备从完成位置中扣除min(local, exposed_network)，再取限制设备/stage的投影周期。把一部分权重/state读取从本地转到peer或DRAM，会改变local与network平衡；在该投影假设下可能改善吞吐，同时让Original更慢。这里只解释计费与调度现象，不声称已经实现真实硬件上的理想重叠。')
 parts.append('</details>')
 heading('2.7 没有发生、不能认领和仍缺失的优化')
 prose('本组三个用例均PP1：无跨stage分配收益；均ADP1/ATP8：不能认领KDA从单卡扩到8卡的收益；未启用paired_ffn/ffn_pair_bundle：不能声称Dense/shared成对列行融合；B1/B8无history_expert_tp_1与history_merge_output；B16无expert_owner_bundle、peer_expert与轮换，且expert_bundle命中0、moe_local_combine审计为空，不能再作为独立优化认领；高batch≥768的local-state/DRAM1容量规则均不适用。stream保持原default stream0，不能解释成增加GPU stream带来的提升。')
 prose('对所有启用动作已列出实际条件、源码入口与可获得的定量证据，但没有足够数据给每项动作一个独立的最终端到端收益百分比。本轮不补跑消融，不将失败试验包装成优化成功。要得到最终组合中某pass的净边际贡献，需要在固定最终源码与策略下执行合法的leave-one-out，并处理变换依赖；这与当前阶段差值不是同一统计。')
 parts.append('<p><a href="optimization_details/DETAILS.md">完整分析 Markdown</a> · <a href="optimization_details/validation.json">公式与局部实验核验</a> · <a href="optimization_details/pass_matrix.csv">全部passes矩阵</a> · <a href="optimization_details/stage_attribution.csv">阶段归因CSV</a></p></section>')
 with (dest/'pass_matrix.csv').open('w') as f0:w=csv.writer(f0);w.writerow(['pass','B1','B8','B16']);w.writerows(matrix)
 (dest/'audit_quantities.json').write_text(json.dumps(audit_rows,ensure_ascii=False,indent=2))
 (dest/'validation.json').write_text(json.dumps({'formula_and_stage_checks':checks,'local_raw_checks':local_evidence,'status':'PASS','scope':'existing replay + existing local screens; no new simulation; audit volumes are not additive causal gains'},ensure_ascii=False,indent=2))
 (dest/'DETAILS.md').write_text('\n'.join(md));(dest/'section.html').write_text('\n'.join(parts));shutil.copy2(__file__,dest/'build_optimization_details.py')
 (dest/'evidence_manifest.json').write_text(json.dumps({str(p.relative_to(dest)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (dest/'evidence').iterdir()},indent=2))
 print('Wrote',dest,'passes',len(ITEMS),'checks',len(checks),'local experiments',len(local_evidence))

if __name__=='__main__':main()
