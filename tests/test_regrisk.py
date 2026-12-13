import math
from regrisk import stage,ecl,portfolio,run
A=dict(default=0,dpd=0,pd=.02,orig_pd=.02,lgd=.4,ead=1000,years=3,eir=.05)
def test_stage1(): assert stage(A)==1
def test_stage2(): assert stage(dict(A,dpd=30))==2 and stage(dict(A,pd=.04))==2
def test_stage3(): assert stage(dict(A,dpd=90))==3 and stage(dict(A,default=1))==3
def test_discount(): assert math.isclose(ecl(A),1000*.02*.4/1.05)
def test_lifetime():
    a=dict(A,dpd=30); assert math.isclose(ecl(a),sum(.98**(t-1)*.02*.4*1000*(4-t)/3/1.05**t for t in range(1,4)))
def test_default(): assert ecl(dict(A,default=1))==400
def test_monotonic(): assert ecl(A,.8,.9)<ecl(A)<ecl(A,1.6,1.2)
def test_bounds(): assert 0<=ecl(A,100,100)<=A['ead']
def test_seed(): assert portfolio(10)==portfolio(10)
def test_pipeline(tmp_path):
    r=run(tmp_path,200);assert sum(x['accounts'] for x in r['stages'].values())==200;assert r['sql_failures']==[0]*4;assert r['scenario_ecl']['downside']>r['scenario_ecl']['baseline']
