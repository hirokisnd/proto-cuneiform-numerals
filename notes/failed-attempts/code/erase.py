import os; os.environ['OMP_NUM_THREADS']='1'
import warnings,numpy as np; warnings.filterwarnings('ignore')
from eq import *
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.model_selection import GroupKFold
KN=['obverse, main lines','obverse lines with its','obverse, sub-lines','obverse, all','earlier reverse lines','lines above in the column','its own sub-lines']; SN=list(SYSTEMS)
def candidates(E,k):
    """every value the lost number k would have if some written number were a total; k's own number is never read"""
    out=[]; rev=[i for i in range(len(E)) if E[i]['face']!='obv']
    for T in range(len(E)):
        if T==k or E[T]['lost'] or not E[T]['nums']: continue
        for name,g in scopes(E,T).items():
            if k not in g or any(E[i]['lost'] and i!=k for i in g): continue
            for s in SN:
                a=val(E[T]['nums'],s); b=[val(E[i]['nums'],s) for i in g if i!=k]
                if a is None or None in b or a<3: continue
                x=a-sum(b)
                if x<=0: continue
                names={n for i in list(g)+[T] if i!=k for _,n in E[i]['nums']}
                unit={F(1)} if all(v.denominator==1 for v in b+[a]) else set()
                mx,md=max(b),float(np.median([float(v) for v in b])); big=sum(v>=x for v in b)/len(b)
                f=[KN.index(next(q for q in KN if name.startswith(q[:20]))),SN.index(s),len(g),float(a),float(x),float(x/a),float(x/mx),float(x)/max(md,.03),big,len(rev),rev.index(T) if T in rev else -1,T==len(E)-1,
                   len(E[T]['signs']),len(E[T]['signs']&set().union(*[E[i]['signs'] for i in g])),float(x).is_integer(),bool(unit),len({v for v in b})/len(b),
                   'N14' in names,bool(names&{'N39','N24','N26','N28','N29','N30'}),bool(names&{'N22','N50'}),x in b,E[k]['sub'] in('','a'),len(E)]
                out.append((x,s,T,name,f))
    return out
def dataset(T_):
    X=[];y=[];g=[];meta=[]
    for t in T_:
        E=prep(t)
        if len(E)<3 or any(e['lost'] for e in E): continue
        for k in range(len(E)):
            for x,s,T,name,f in candidates(E,k):
                X.append(f); y.append(val(E[k]['nums'],s)==x); g.append(t['id']); meta.append((t['id'],k,x,s,T,name))
    return np.array(X,float),np.array(y),np.array(g),meta
def model(): return ExtraTreesClassifier(400,min_samples_leaf=3,max_features=.5,random_state=0,n_jobs=4)
def weights(g,meta):
    c=Counter(m[0] for m in meta); return np.array([1/c[m[0]] for m in meta])*len(meta)/len(c)
def decide(meta,p,cut):
    best={}
    for m,q in zip(meta,p):
        if q>=cut and q>best.get(m[:2],(0,))[0]: best[m[:2]]=(q,m)
    return best
def pick(i,n): return int(hashlib.sha256(('erase'+i).encode()).hexdigest(),16)%n
if __name__=='__main__':
    D={t['id']:t for t in load()}; op=[t for t in D.values() if not half(t['id'])]
    X,y,g,meta=dataset(op); print('open candidates',len(y),'right',y.mean().round(3),'tablets',len(set(g)))
    p=np.zeros(len(y))
    for a,b in GroupKFold(8).split(X,y,g): p[b]=model().fit(X[a],y[a],sample_weight=weights(g[a],[meta[i] for i in a])).predict_proba(X[b])[:,1]
    for cut in(.3,.4,.5,.6,.7,.8):
        B=decide(meta,p,cut); r=[];one=[]
        for (i,k),(q,m) in B.items():
            E=prep(D[i]); ok=val(E[k]['nums'],m[3])==m[2]; r.append(ok)
        byt=defaultdict(list)
        for (i,k),(q,m) in B.items(): byt[i].append(val(prep(D[i])[k]['nums'],m[3])==m[2])
        print(cut,'answers',len(r),'right',round(np.mean(r),3),'| tablets',len(byt),'mean per tablet',round(np.mean([np.mean(v) for v in byt.values()]),3) if byt else None)
