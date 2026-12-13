"""Illustrative ECL engine; annual discrete hazards, not regulatory calibration."""
import json, math, random, csv, sqlite3
from pathlib import Path
SCENARIOS={'upside':(.2,.75,.9),'baseline':(.5,1.,1.),'downside':(.3,1.6,1.2)}
def stage(a):
    if a['default'] or a['dpd']>=90:return 3
    if a['dpd']>=30 or a['pd']>=2*a['orig_pd']:return 2
    return 1

def ecl(a,pd_factor=1.,lgd_factor=1.):
    s=stage(a); lgd=min(1,a['lgd']*lgd_factor)
    if s==3:return a['ead']*lgd # simplified immediate recovery shortfall
    survival=1.; loss=0.; years=1 if s==1 else a['years']
    hazard=min(1,a['pd']*pd_factor)
    for t in range(1,years+1):
        exposure=a['ead']*(a['years']-t+1)/a['years']
        loss+=survival*hazard*lgd*exposure/(1+a['eir'])**t
        survival*=1-hazard
    return loss

def portfolio(n=5000,seed=42):
    r=random.Random(seed); rows=[]
    for i in range(n):
        orig=r.uniform(.005,.06); pd=min(.8,orig*r.uniform(.6,2.8)); dpd=r.choices([0,15,45,100],[.8,.1,.08,.02])[0]
        rows.append(dict(id=i+1,orig_pd=orig,pd=pd,dpd=dpd,default=int(dpd>=90),ead=round(r.uniform(1000,250000),2),lgd=r.uniform(.15,.65),years=r.randint(1,15),eir=r.uniform(.02,.08)))
    return rows

def run(output='reports',n=5000):
    out=Path(output);out.mkdir(parents=True,exist_ok=True); rows=portfolio(n)
    assert math.isclose(sum(v[0] for v in SCENARIOS.values()),1)
    results=[]
    for a in rows:
        losses={k:ecl(a,p,l) for k,(w,p,l) in SCENARIOS.items()}
        results.append(dict(**a,stage=stage(a),**losses,weighted=sum(SCENARIOS[k][0]*v for k,v in losses.items())))
    with (out/'account_ecl.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
    db=sqlite3.connect(':memory:'); cols=list(results[0]);db.execute('CREATE TABLE accounts ('+','.join(chr(34)+c+chr(34)+' REAL' for c in cols)+')');db.executemany('INSERT INTO accounts VALUES ('+','.join('?' for c in cols)+')',[tuple(a.values()) for a in results]);
    checks=db.execute(Path(__file__).with_name('sql').joinpath('validation.sql').read_text()).fetchone();assert checks==(0,0,0,0),checks
    summary={'accounts':n,'seed':42,'ead':sum(a['ead'] for a in rows),'scenario_ecl':{k:sum(a[k] for a in results) for k in SCENARIOS},'weighted_ecl':sum(a['weighted'] for a in results),'stages':{str(s):{'accounts':sum(a['stage']==s for a in results),'ecl':sum(a['weighted'] for a in results if a['stage']==s)} for s in (1,2,3)},'sensitivity':{str(p):sum(ecl(a,p,1) for a in rows) for p in (.8,1,1.2,1.5)},'sql_failures':list(checks)}
    (out/'metrics.json').write_text(json.dumps(summary,indent=2));return summary
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--output',default='reports');p.add_argument('--accounts',type=int,default=5000);a=p.parse_args();print(json.dumps(run(a.output,a.accounts),indent=2))
