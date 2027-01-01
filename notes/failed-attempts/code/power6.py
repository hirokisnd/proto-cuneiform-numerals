import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import synth
from synth import *
rnd=random.Random(9)
F8='P006075 P006108 P006109 P006140 P006157 P006271 P006272 P006350'.split()
OK=[r for r in RATES if r<=1 and r.denominator<=20]
def imp(P,frac,noise):
    r=rnd.choice(OK); m=rnd.choice(('exact','floor','near')); o=[]
    for a,b in P:
        if rnd.random()<frac:
            x=app(a,r,'floor' if m=='exact' else m)
            if rnd.random()<noise: x=max(F(1),x+rnd.choice((-1,1)))
            o.append((a,x))
        else: o.append((a,b))
    return o
tot=Counter();K=40;M=0
for i,P in R.items():
    if i in F8 or len(set(P))<4: continue
    M+=1;res=[]
    for lab,fr,no in(('all',1,0),('noise15',1,.15),('half',.45,0)):
        h=sum(discover(imp(P,fr,no),bg,N)[0]>6 for _ in range(K))/K; res.append(h); tot[lab]+=h
    print(i,len(P),len(set(P)),res)
print('mean power',{k:round(v/M,2) for k,v in tot.items()})
f=n=0;w=Counter()
for i,P in R.items():
    if len(set(P))<4 : continue
    for _ in range(12):
        b=[y for _,y in P]; rnd.shuffle(b); n+=1
        if discover(list(zip([x for x,_ in P],b)),bg,N)[0]>6: f+=1; w[i]+=1
print('permuted real tablets false',f,'/',n,dict(w))
