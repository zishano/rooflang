from decimal import Decimal
from rooflang.programs.experiments.find_pareto_frontier import Case
from rooflang.programs.experiments.refine_batches import refinement_cases

def record(b,status):
 from dataclasses import asdict
 c=Case('decode-8k','gb300',8,b,1,8,8,(93,));return dict(asdict(c),case_id=c.case_id,status=status)

def test_refinement_adds_cases_without_replacing_original_domain():
 original=[record(b,'oom' if b==1024 else 'ok') for b in (8,16,32,64,128,256,512,1024)]
 extra=list(refinement_cases(original));batches=[c.batch_size for c in extra]
 assert 24 in batches and all(b%8==0 and b<1024 for b in batches)
 assert not {c.case_id for c in extra}&{r['case_id'] for r in original}
 union=sorted(set(batches)|{r['batch_size'] for r in original})
 for lo,hi in zip(union,union[1:]):
  assert hi-lo==8 or Decimal(hi)/lo<=Decimal('1.04')

def test_errors_are_not_oom_bounds():
 import pytest
 with pytest.raises(ValueError,match='no baseline OOM'):
  list(refinement_cases([record(8,'ok'),record(16,'error')]))
