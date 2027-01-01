"""Tablet arithmetic as a checksum. Equations: one written number = the sum of a natural group of other entries."""
import sys,re,hashlib,math; sys.path[:0]=['/root/pe/src2']
from uk import *
CNT={'N08':F(1,2),'N01':F(1),'N14':F(10),'N34':F(60),'N48':F(600),'N45':F(3600)}
BIS={'N08':F(1,2),'N01':F(1),'N14':F(10),'N34':F(60),'N51':F(120),'N54':F(1200)}
CAP={'N39':F(1,5),'N24':F(1,10),'N26':F(1,15),'N28':F(1,20),'N29':F(1,25),'N30':F(1,30),'N01':F(1),'N14':F(6),'N45':F(60),'N34':F(180),'N48':F(1800)}
AREA={'N08':F(1,2),'N01':F(1),'N22':F(6),'N14':F(18),'N50':F(180),'N45':F(1080)}
SYSTEMS={'count':CNT,'bisex':BIS,'grain':CAP,'area':AREA}
def val(ns,s): 
    t=SYSTEMS[s]; return sum(n*t[x] for n,x in ns) if ns and all(x in t for _,x in ns) else None
def lost(raw):
    q=raw.split(',')[0]; return bool(re.search(r'\[|\]|\.\.\.|\bN\b|\bX\b|\?',q))
def half(i,tag='loop5'): return int(hashlib.sha256((tag+i).encode()).hexdigest()[-1],16)%2   # 1 = sealed
def prep(t):
    """entries with a number (or a lost one): dict(pos,face,item,sub,nums,lost,signs)"""
    out=[]
    for j,e in enumerate(t['entries']):
        q=e['raw'].split(',')[0].strip()
        m=re.match(r"^(\d+)'?\.?([a-z]?\d*)",e['line'])
        if not e['nums'] and not lost(e['raw']): continue
        out.append(dict(j=j,face=e['surface'][:3],col=e['col'],item=(e['surface'],e['col'],m[1] if m else e['line']),sub=(m[2] if m else ''),nums=e['nums'],lost=lost(e['raw']),signs={base(s) for s in e['s'] if not re.match(r'\d',s)},raw=e['raw']))
    return out
def scopes(E,T):
    """named groups of entries that the number at index T may total"""
    me=E[T]; o=[k for k in range(len(E)) if k!=T]; G={}
    ob=[k for k in o if E[k]['face']=='obv']; main=[k for k in ob if E[k]['sub'] in('','a')]; subs=[k for k in ob if E[k]['sub'] not in('','a')]
    if me['face']!='obv':
        G['obverse, main lines']=main
        if subs: G['obverse, sub-lines']=subs; G['obverse, all']=ob
        for s in me['signs']:
            g=[k for k in ob if s in E[k]['signs']]
            if 1<len(g)<len(ob): G['obverse lines with its sign '+s]=g
        before=[k for k in o if k<T and E[k]['face']!='obv']
        if len(before)>1: G['earlier reverse lines']=before
    elif me['sub'] in('','a'):
        g=[k for k in o if E[k]['item']==me['item']]
        if len(g)>1: G['its own sub-lines']=g
        prev=[k for k in o if k<T and E[k]['col']==me['col']]
        if len(prev)>2 : G['lines above in the column']=prev
    return {k:tuple(v) for k,v in G.items() if len(v)>1}
def kind(n): return n.split(' sign ')[0]
if __name__=='__main__':
    T_=[t for t in load() if not half(t['id'])]; hit=Counter();tried=Counter();docs=set();n=0
    for t in T_:
        E=prep(t)
        if len(E)<3 or any(e['lost'] for e in E): continue
        n+=1
        for T in range(len(E)):
            for name,g in scopes(E,T).items():
                for s in SYSTEMS:
                    a=val(E[T]['nums'],s); b=[val(E[k]['nums'],s) for k in g]
                    if a is None or None in b or a<5: continue
                    tried[kind(name),s]+=1
                    if a==sum(b): hit[kind(name),s]+=1; docs.add(t['id'])
    print('open half, intact tablets',n,'with an exact equation',len(docs))
    for k in tried: print(k,hit[k],'/',tried[k])
    one=sum(1 for t in load() if sum(e['lost'] for e in prep(t))==1 and len(prep(t))>=3 ); print('tablets with exactly one lost number',one)
