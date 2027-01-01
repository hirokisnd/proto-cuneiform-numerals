from rule import *
R=real_pairs(); A=[a for v in R.values() for a,_ in v]; Bv=[b for v in R.values() for _,b in v]; bg=Counter(Bv); N=len(Bv)
print('real tablets with pairs',len(R),'pairs',N,'sizes',Counter(min(len(v),10) for v in R.values()),'3+ distinct',sum(len(set(v))>=3 for v in R.values()))
rnd=random.Random(5)
def null(n): # like real books without a rule: larger a tends to go with larger b
    return [(a,F(max(1,round(float(a)*math.exp(rnd.gauss(-1.5,.8)))))) for a in rnd.sample(A,n)]
def null2(n): return [(rnd.choice(A),rnd.choice(Bv)) for _ in range(n)]
def truth(n,noise):
    r=rnd.choice([x for x in RATES if x<=3 and x.denominator<=20]); m=rnd.choice(MODE[1:]); P=[]
    for a in rnd.choices([a for a in A if a*r>=1] or A,k=n):
        b=app(a,r,m); P.append((a,F(max(1,int(b)+rnd.choice((-1,1,2)))) if rnd.random()<noise else b))
    return P,r,m
import time; t0=time.time()
for n in(4,6,9,15):
    z=sorted(max(discover(null(n),bg,N)[0],0) for _ in range(120)); z2=sorted(discover(null2(n),bg,N)[0] for _ in range(120))
    print('n',n,'false gain 50/95/99%',[round(z[int(len(z)*q)],1) for q in(.5,.95,.99)],[round(z2[int(len(z2)*q)],1) for q in(.5,.95,.99)],round(time.time()-t0))
    for noise in(0,.15):
        ok=det=0; K=60; cut=max(z[int(len(z)*.99)],z2[int(len(z2)*.99)])
        for _ in range(K):
            P,r,m=truth(n,noise); g,r2,m2,h=discover(P,bg,N); d=g>cut; det+=d
            # right if it predicts new cases the same way
            T=rnd.choices(A,k=60); ok+=bool(d and r2 and sum(app(a,r,m)==app(a,r2,m2) for a in T)/60>=.8)
        print('   noise',noise,'found',det/K,'and right on new numbers',ok/K)
