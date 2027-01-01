import sys; sys.path[:0]=['/root/pe/l6']
from rule import *
import numpy as np
from scipy.stats import binom
DER={'N03':'N01','N18':'N14','N40':'N39','N04':'N01','N19':'N14','N41':'N39','N46':'N45'}
CAPONLY={'N39','N24','N26','N28','N29','N30'}|set(DER)
F8='P006075 P006108 P006109 P006140 P006157 P006271 P006272 P006350'.split()
RS=[r for r in RATES if r!=1]; RI={r:i for i,r in enumerate(RS)}
def H(s): return int(hashlib.sha256(s.encode()).hexdigest(),16)
def pairs(sealed):
    out=defaultdict(dict)
    for t in load():
        if t['id'] in F8 or half(t['id'],'loop7')!=sealed: continue
        s='grain' if any(x in CAPONLY for e in t['entries'] for _,x in e['nums']) else 'count'
        E=prep(t); C=defaultdict(list)
        for p,q in zip(E,E[1:]):
            if p['face']!=q['face'] or p['col']!=q['col'] or p['lost'] or q['lost']: continue
            a,b=(val([(n,DER.get(x,x)) for n,x in z['nums']],s) for z in(p,q))
            if a and b:
                for g in q['signs']:
                    if g!='TAR' and not re.fullmatch(r'X|N\d*',g): C[g].append((a,b))
        for g,v in C.items(): out[g][t['id']]=v[H('pick'+t['id']+g)%len(v)]
    return out
D=pairs(0); EL=sorted(g for g in D if len(D[g])>=8)
L=[(g,*p) for g in EL for p in D[g].values()]; lab=np.array([EL.index(x[0]) for x in L]); ra=[b/a for _,a,b in L]
code=np.array([RI.get(x,-1) for x in ra]); n=np.bincount(lab,minlength=len(EL)); M=len(EL)*len(RS)
def hits(lab,code):
    h=np.zeros((len(EL),len(RS)),int); ok=code>=0; np.add.at(h,(lab[ok],code[ok]),1); return h
def find(h):
    tot=h.sum(0); p=(tot-h+1)/(len(L)-n[:,None]+2)
    return (binom.sf(h-1,n[:,None],p)*M<.01)&(h>=.8*n[:,None])
if __name__=='__main__':
    rng=np.random.default_rng(7)
    print('signs',len(EL),'pairs',len(L),'tests',M,'sizes',np.percentile(n,[0,25,50,75,100]))
    fp=sum(find(hits(rng.permutation(lab),code)).any() for _ in range(300)); base=hits(lab,code); pw=[]
    for s in range(len(EL)):
        for _ in range(40):
            r=rng.integers(len(RS)); h=base.copy(); h[s]=0; k=rng.binomial(n[s],.9); h[s,r]=k; pw.append(find(h)[s,r])
    print('false runs',fp,'/300; power',np.mean(pw)); gate=fp<=3 and np.mean(pw)>=.8
    print('GATE',gate)
    if gate:
        f=find(base); R=[(EL[s],RS[r],base[s,r],n[s]) for s,r in zip(*np.where(f))]; print('found',R)
        top=sorted(((base[s,r]/n[s],EL[s],str(RS[r]),int(base[s,r]),int(n[s])) for s in range(len(EL)) for r in range(len(RS))),reverse=True)[:8]; print('closest (open half)',top)
        if R:
            S=pairs(1); best=RS[base.sum(0).argmax()]; mv=Counter(b for _,_,b in L).most_common(1)[0][0]
            Q=[(g,r,a,b) for g,r,_,_ in R for a,b in S[g].values()]; N=len(Q)
            print('sealed',N,'right',sum(a*r==b for g,r,a,b in Q),'base',sum(a*best==b for *_,a,b in Q),sum(mv==b for *_,b in Q))
