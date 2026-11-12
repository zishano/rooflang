"""Apply only the registered edge degree change, after all frozen-source work exits."""
import pathlib,json,hashlib,difflib
A=pathlib.Path('/workspace/artifacts');R=pathlib.Path('/workspace/rooflang');p=R/'programs/models/kimi_k3/hybrid.py';old=p.read_text();arch=A/'candidates/P27/programs/models/kimi_k3/hybrid.py';assert old==arch.read_text()
new=old.replace('    # Edge column distribution is enabled for the single-stage layout.\n    # PP boundaries retain the original full edge operators and placement.\n    if T > 1 and (config.pp == 1 or config.projection_tp):\n        emb_prev, embedding_copies, emb_next = g.split_kernel(embedding_column_split, emb, T)', '    # Explicit projection layout uses every rank in each edge stage.\n    # Restore the full hidden/logit outputs before existing consumers.\n    edge_degree = config.ep if config.projection_tp else T\n    if edge_degree > 1 and (config.pp == 1 or config.projection_tp):\n        emb_prev, embedding_copies, emb_next = g.split_kernel(embedding_column_split, emb, edge_degree)')
new=new.replace('g.split_kernel(column_split, logits, T)','g.split_kernel(column_split, logits, edge_degree)');assert new!=old
with p.open('w') as f:f.write(new)
(A/'P29-vs-P27.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='P27/hybrid.py',tofile='P29/hybrid.py')))
print('Applied P29 in-place')
