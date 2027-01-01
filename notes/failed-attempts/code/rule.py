"""Shortest-rule search: b = round(a*p/q) for pairs of numbers on one tablet, by description length."""
import sys,math,random; sys.path[:0]=['/root/pe/l5']
from eq import *
from functools import lru_cache
RATES=sorted({F(p,q) for p in range(1,13) for q in (1,2,3,4,5,6,8,9,10,12,15,16,18,20,24,25,30,36,40,50,60,120)}|{F(1,1)/F(q) for q in range(1,61)})
MODE=('exact','floor','ceil','near')
def app(a,r,m):
    x=a*r
    if m=='exact': return x
    if m=='floor': return max(F(1),F(math.floor(x)))
    if m=='ceil': return F(math.ceil(x))
    return max(F(1),F(math.floor(x+F(1,2))))
def cost(r,m): return math.log2(1+r.numerator)*2+math.log2(1+r.denominator)*2+(0 if m=='exact' else 2)
def discover(P,bg,N):
    """P: [(a,b)]; bg: Counter of b values in the corpus. Returns (bits saved, rate, mode, pairs explained). Copies of one pair count once."""
    P=sorted(set(P)); best=(0,None,None,0)
    if len(P)<3: return best
    info=[math.log2((N+len(bg))/(bg[b]+1)) for _,b in P]
    for r in RATES:
        for m in MODE:
            k=[app(a,r,m)==b for a,b in P]; h=sum(k)
            if h<3: continue
            n=len(P); mis=math.log2(n+1)+math.log2(math.comb(n,h))
            g=sum(i for i,x in zip(info,k) if x)-cost(r,m)-mis
            if g>best[0]: best=(g,r,m,h)
    return best
def real_pairs():
    """first number and second number of every numbered case with exactly two lines, both undamaged; area or count reading by sign"""
    out=defaultdict(list)
    for t in load():
        G=defaultdict(list); ar=any(x in('N22','N50') for e in t['entries'] for _,x in e['nums'])
        for e in prep(t):
            if e['sub']: G[e['item']].append(e)
        for g in G.values():
            if len(g)!=2 or any(e['lost'] or not e['nums'] for e in g): continue
            a=b=None
            for s in(['area'] if ar else ['count','grain']):
                a=val(g[0]['nums'],s)
                if a: sa=s; break
            for s in('count','grain'):
                b=val(g[1]['nums'],s)
                if b: break
            if a and b: out[t['id']].append((a,b))
    return out
