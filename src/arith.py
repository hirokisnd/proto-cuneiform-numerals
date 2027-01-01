"""Ground truth from totals: a reverse numeral equal to a sum of obverse entries under one reading only."""
import random
from uk import *
def sets(t,r):
    ob=[e for e in t['entries'] if e['surface']=='obverse' and (e['nums'] or e['bad'])]
    out=[ob]
    if r['s']:
        k=set(map(base,r['s'])); out.append([e for e in ob if k&set(map(base,e['s']))])
    for c in {e['col'] for e in ob}: out.append([e for e in ob if e['col']==c])
    u=[]; seen=set()
    for M in out:
        key=tuple(e['i'] for e in M)
        if len(M)>=2 and key not in seen: seen.add(key); u.append(M)
    return u
def arith(T,rng=None):
    truth=defaultdict(set); n=b=0
    tot=[(t,e) for t in T if not t['area'] for e in t['entries'] if e['surface']=='reverse' and e['nums'] and not e['bad'] and e['r']]
    rr=[e['r'] for _,e in tot]
    if rng: rng.shuffle(rr)
    for (t,r),R in zip(tot,rr):
        for M in sets(t,r):
            if any(e['bad'] or not e['nums'] for e in M): continue
            n+=1; bal={k for k in R if all(k in e['r'] for e in M) and sum(e['r'][k] for e in M)==R[k]}
            sd=side(bal)
            if len(sd)==1 and len(bal)>=1:
                b+=1
                for e in M+[r]:
                    if e['amb']: truth[e['tab'],e['i']]|=sd
    return {k:next(iter(v)) for k,v in truth.items() if len(v)==1},n,b
