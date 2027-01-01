import os; os.environ['OMP_NUM_THREADS']='1'
import numpy as np, warnings; warnings.filterwarnings('ignore')
from uk import *
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import ExtraTreesClassifier, HistGradientBoostingClassifier
T=load(); FR=set(SE_FR)
ok=lambda e:bool(e['nums']) and not e['bad']
def shape(ns):
    d=Counter()
    for c,s in ns: d[s]+=c
    return [min(d['N01'],9)/9,d['N01']==5,d['N14']>0,d['N34']>0,d['N45']>0,d['N51']>0 or d['N54']>0,bool(FR&set(d)),d['N08']>0,d['N01']>=6,
            bool({'N02','N15'}&set(d)),bool({'N04','N19','N41','N46'}&set(d)),bool({'N03','N18','N40'}&set(d)),bool({'N05','N20','N42','N25'}&set(d)),d['N57']>0]
NS=14; G=defaultdict(list)
for t in T:
    for e in t['entries']:
        if ok(e):
            h=shape(e['nums'])
            for k in {'s='+s for s in e['s']}|{'b='+base(s) for s in e['s']}: G[k].append((e['tab'],h))
def pool(L,k0=3.):
    return list((np.sum(L,0) if L else np.zeros(NS))/(len(L)+k0))+[np.log1p(len(L))]
def comps(s): return {q for q in re.split(r'[+|x.()&%@]+',base(s)) if re.match(r'[A-Z]',q)}
def feats(t,e):
    f={'per='+t['per']:1,'surf='+e['surface']:1}
    for s in e['s']:
        f['s='+s]=1; f['b='+base(s)]=1
        if '|' in s:
            f['comp']=1
            for q in comps(s): f['c='+q]=1
    if not e['s']: f['nosign']=1
    n=Counter(); same=Counter(); near={}; mine=set(map(base,e['s']))
    for o in t['entries']:
        if o is e: continue
        for s in o['s']: f['t='+base(s)]=1
        if abs(o['i']-e['i'])==1:
            for s in o['s']: f['n='+base(s)]=1
        g=o['gold']
        if g:
            n[g]+=1
            if mine&set(map(base,o['s'])): same[g]+=1
            near[g]=min(near.get(g,99),abs(o['i']-e['i']))
    for k in 'CX':
        f['n'+k]=min(n[k],5)/5; f['any'+k]=float(n[k]>0); f['same'+k]=min(same[k],3)/3; f['near'+k]=1/near[k] if k in near else 0.
    return f
KEYS=[a+k for a in('n','any','same','near') for k in 'CX']+['comp','nosign']
def keys(t,e):
    o={base(s) for q in t['entries'] if q is not e for s in q['s']}
    return {'s=':{'s='+s for s in e['s']},'b=':{'b='+base(s) for s in e['s']},'t=':{'t='+s for s in o}}
static={}
def stat(t,e):
    k=(e['tab'],e['i'])
    if k not in static:
        oth=[o for o in t['entries'] if o is not e and ok(o)]; mine=set(map(base,e['s']))
        v=pool([shape(o['nums']) for o in oth])+pool([shape(o['nums']) for o in oth if mine&set(map(base,o['s']))])+pool([shape(o['nums']) for o in oth if abs(o['i']-e['i'])<=2])
        for pre,ss in(('s=',e['s']),('b=',mine)): v+=pool([h for s in ss for tb,h in G[pre+s] if tb!=e['tab']])
        # the most capacity-like and most count-like sign of the entry
        q=[pool([h for tb,h in G['s='+s] if tb!=e['tab']]) for s in e['s']]
        v+=[max((x[6] for x in q),default=0),max((x[8] for x in q),default=0),len(t['entries']),t['per']=='iv',e['surface']!='obverse']
        static[k]=v
    return static[k]
def dense(S,t,e,f,pr):
    v=[]
    for pre,K in keys(t,e).items():
        L=[]
        for k in K:
            a=S.get(k)
            if a:
                c=len(a['C']-{e['tab']}); x=len(a['X']-{e['tab']}); L.append(np.log((c+2*pr)/(x+2*(1-pr)))-np.log(pr/(1-pr)))
        v+=[max(L,default=0),min(L,default=0),sum(L),len(L)]
    return v+[f.get(k,0) for k in KEYS]+stat(t,e)
lg=lambda p:np.log(np.clip(p,1e-4,1-1e-4)/(1-np.clip(p,1e-4,1-1e-4)))
def fitpred(tr,te,seed=0):
    y=np.array([e['gold']=='C' for _,e in tr]).astype(int); pr=y.mean(); S={}
    for t,e in tr:
        for K in keys(t,e).values():
            for k in K: S.setdefault(k,{'C':set(),'X':set()})[e['gold']].add(e['tab'])
    F1=[feats(t,e) for t,e in tr]; F2=[feats(t,e) for t,e in te]
    D1=np.array([dense(S,t,e,f,pr) for (t,e),f in zip(tr,F1)],float); D2=np.array([dense(S,t,e,f,pr) for (t,e),f in zip(te,F2)],float)
    dv=DictVectorizer(); A=dv.fit_transform(F1); B=dv.transform(F2); o={}
    o['lr']=LogisticRegression(C=.3,max_iter=3000,class_weight='balanced').fit(A,y).predict_proba(B)[:,1]
    o['etd']=ExtraTreesClassifier(400,min_samples_leaf=2,class_weight='balanced',random_state=seed).fit(D1,y).predict_proba(D2)[:,1]
    o['hgb']=HistGradientBoostingClassifier(max_iter=120,learning_rate=.05,max_leaf_nodes=8,l2_regularization=2,class_weight='balanced',random_state=seed).fit(D1,y).predict_proba(D2)[:,1]
    P=np.array([o['lr'],o['etd'],o['hgb']]); o['avg']=1/(1+np.exp(-lg(P).mean(0)))
    o['cons']=np.where((P>.5).all(0),P.min(0),np.where((P<.5).all(0),P.max(0),.5)); return o
def score(p,y,hi,lo):
    c=p>=hi; x=p<=lo; a,b,d,w=(c&(y==1)).sum(),(c&(y==0)).sum(),(x&(y==0)).sum(),(x&(y==1)).sum()
    r=lambda u,v:float(u/(u+v)) if u+v else 0.
    return int(a+b),int(d+w),int(b),int(w),(r(a,b),r(d,w),r(a,w),r(d,b))
