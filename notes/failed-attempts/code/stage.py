import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import synth
from synth import *
from scipy.stats import binom
CUT=6; synth.rnd.seed(606); rnd=synth.rnd
fp=[sum(discover(f(rnd.randint(4,15)),bg,N)[0]>CUT for _ in range(400)) for f in(null,null2)]
found=right=0
for _ in range(400):
    P,r,m=truth(rnd.randint(6,15),rnd.choice((0,.15))); g,r2,m2,h=discover(P,bg,N)
    if g>CUT: found+=1; right+=sum(app(a,r,m)==app(a,r2,m2) for a in rnd.choices(A,k=60))/60>=.8
print('stage 1: false',fp,'of 400 each; found',found,'of 400, right',right,round(right/found,3))
F8='P006075 P006108 P006109 P006140 P006157 P006271 P006272 P006350'.split()
for i in F8:
    if i in R: g,r,m,h=discover(R[i],bg,N); print('stage 2',i,len(R[i]),'gain',round(g,1),r,m,h,'found' if g>CUT else '')
if max(fp)<=4 and right/found>=.8:
    n=ok=base_=0;tb=Counter()
    for i,P in R.items():
        if i in F8 or len(set(P))<4: continue
        g,r,m,h=discover(P,bg,N); print('stage 3',i,'pairs',len(P),'distinct',len(set(P)),'gain',round(g,1),r,m,h)
        for j,(a,b) in enumerate(P):
            O=[q for q in P if q!=(a,b)]; g,r,m,h=discover(O,bg,N)
            if g>CUT: n+=1; o=app(a,r,m)==b; ok+=o; tb[i]+=1; base_+=Counter(y for _,y in P[:j]+P[j+1:]).most_common(1)[0][0]==b
    print('answered',n,'right',ok,'baseline',base_,'tablets',dict(tb))
