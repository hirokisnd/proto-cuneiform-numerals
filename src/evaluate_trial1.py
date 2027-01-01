"""Trial 1: sealed half of the tablets."""
import json, os, random
from concurrent.futures import ProcessPoolExecutor
from model import *; import arith as ar
HI,LO=.85,.05       # etd model, abstain when a sign of the entry is lost; chosen on the development half only
def run(tr,te,seeds=(0,1,2)):
    p=np.mean([fitpred(tr,te,s)['etd'] for s in seeds],0); p[np.array([e['sbad'] for _,e in te])]=.5; return p
def lab(v): return 'C' if v>=HI else 'X' if v<=LO else None
def gold(part): return [(t,e) for t in T if t['test']==part for e in t['entries'] if e['gold']]
def yy(R): return np.array([e['gold']=='C' for _,e in R]).astype(int)
def truth():
    """totals of at least 40 N01, as preregistered"""
    A=defaultdict(set); nb=0
    for t in T:
        if t['area']: continue
        for r in t['entries']:
            if r['surface']!='reverse' or not r['nums'] or r['bad'] or not r['r']: continue
            for M in ar.sets(t,r):
                if any(e['bad'] or not e['nums'] for e in M): continue
                bal={k for k in r['r'] if all(k in e['r'] for e in M) and sum(e['r'][k] for e in M)==r['r'][k]}
                if len(side(bal))==1 and max(r['r'][k] for k in bal)>=40:
                    nb+=1
                    for e in M+[r]:
                        if e['amb']: A[e['tab'],e['i']]|=side(bal)
    return {k:next(iter(v)) for k,v in A.items() if len(v)==1},nb
def perm(seed):
    rng=random.Random(seed)
    for part in(False,True):
        TT=[t for t in T if t['test']==part and any(e['gold0'] for e in t['entries'])]
        B=[[e['gold0'] for e in t['entries'] if e['gold0']] for t in TT]; rng.shuffle(B); it=iter([q for b in B for q in b])
        for t in TT:
            for e in t['entries']:
                if e['gold0']: e['gold']=next(it)
    te=gold(True); s=score(run(gold(False),te,(seed,)),yy(te),HI,LO); return s[0],s[1],min(s[4])
for t in T:
    for e in t['entries']: e['gold0']=e['gold']
if __name__=='__main__':
    tr,te=gold(False),gold(True); p=run(tr,te); s=score(p,yy(te),HI,LO); show=lambda v,e:[round(float(v),3),e['tab'],e['surface'],e['line'],e['raw']]
    res={'G1':dict(n=len(te),emitC=s[0],emitX=s[1],wrongC=s[2],wrongX=s[3],rates=s[4],errors=[[e['gold']]+show(v,e) for v,(t,e) in zip(p,te) if lab(v) and lab(v)!=e['gold']])}
    tg=[(t,e) for t in T for e in t['entries'] if e['amb']]; q=run(tr,tg); A,nb=truth()
    h=[(v,e,A[e['tab'],e['i']]) for v,(t,e) in zip(q,tg) if (e['tab'],e['i']) in A]; em=[x for x in h if lab(x[0])]
    res['targets']=dict(n=len(tg),emitted=Counter(str(lab(v)) for v in q))
    res['G2']=dict(balanced=nb,truth=len(h),truth_by=Counter(x[2] for x in h),emitted=len(em),emitted_by=Counter(lab(x[0]) for x in em),agree=sum(lab(x[0])==x[2] for x in em),disagree=[[x[2]]+show(x[0],x[1]) for x in em if lab(x[0])!=x[2]])
    print(json.dumps(res,ensure_ascii=False,indent=1),flush=True)
    with ProcessPoolExecutor(4) as ex: N=list(ex.map(perm,range(100)))
    res['G3']=dict(runs=len(N),passes_rates_only=sum(n[2]>=.99 for n in N),best_min_rate=max(n[2] for n in N)); print(res['G3'])
    json.dump(res,open(os.path.join(ROOT,'work','trial1_result.json'),'w'),ensure_ascii=False,indent=1)
