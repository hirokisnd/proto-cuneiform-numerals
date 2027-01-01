"""Trial 2: score the frozen method once on numerals that were never used as labels before."""
import json, os, random
from uk2 import *
import model
from model import *
HI,LO=.85,.05
T=load2(); model.T[:]=T
def lab(v): return 'C' if v>=HI else 'X' if v<=LO else None
def run(tr,te,seeds=(0,1,2)):
    p=np.mean([fitpred(tr,te,s)['etd'] for s in seeds],0); p[np.array([e['sbad'] for _,e in te])]=.5; return p
def rates(p,y):
    a=score(p,y,HI,LO); return dict(emitC=a[0],emitX=a[1],wrongC=a[2],wrongX=a[3],rates=[round(v,4) for v in a[4]])
if __name__=='__main__':
    tr=[(t,e) for t in T for e in t['entries'] if e['gold']]; te=[(t,e) for t in T for e in t['entries'] if e['gold2']]
    y=np.array([e['gold2']=='C' for _,e in te]).astype(int); p=run(tr,te); fr=np.array([not t['used'] for t,_ in te])
    res=dict(train=len(tr),n=len(te),notation=rates(p,y),fresh_tablets_only=rates(p[fr],y[fr]))
    res['errors']=[[e['gold2'],round(float(v),3),e['tab'],e['surface'],e['line'],e['raw']] for v,(t,e) in zip(p,te) if lab(v) and lab(v)!=e['gold2']]
    b=balances(T); old={x[0] for x in b if not x[4]}; L={}
    for tid,r,M,s,h in b:
        if h and tid not in old:
            for e in M+[r]:
                if e['amb'] or e['amb2']: L.setdefault((tid,e['i']),set()).add(s)
    L={k:next(iter(v)) for k,v in L.items() if len(v)==1}
    ta=[(t,e) for t in T for e in t['entries'] if (t['id'],e['i']) in L]; q=run(tr,ta)
    em=[(v,e,L[e['tab'],e['i']]) for v,(t,e) in zip(q,ta) if lab(v)]
    res['totals']=dict(n=len(ta),emitted=len(em),by=Counter(lab(v) for v,_,_ in em),agree=sum(lab(v)==s for v,_,s in em),disagree=[[s,round(float(v),3),e['tab'],e['surface'],e['line'],e['raw']] for v,e,s in em if lab(v)!=s])
    print(json.dumps(res,ensure_ascii=False,indent=1)); json.dump(res,open(os.path.join(ROOT,'work','trial2_result.json'),'w'),ensure_ascii=False,indent=1)
