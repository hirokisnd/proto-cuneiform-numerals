"""Second, fresh label set for proto-cuneiform: numerals marked '#' (damaged but read), never used as labels before."""
import re, random
import uk
from uk import *
def load2():
    T=uk.load()
    for t in T:
        for e in t['entries']:
            nu=e['raw'].split(',')[0] if ',' in e['raw'] else (e['raw'] if e['nums'] else '')
            e['hash']=False
            # damaged but fully read: only '#' marks, no breaks, no doubtful readings, no lost signs
            if e['bad'] and e['nums'] and '#' in nu and not re.search(r'[\[\]?]|\.\.\.|\bX\b|\bN\b|n\(',nu) and len(nu.split())==len(e['nums']) and not re.search(r'@',nu):
                e['hash']=True; e['r2']=readings(e['nums'])
            else: e['r2']=e['r']
            r=e['r2']; sd=side(r) if r else set(); nm={s for _,s in e['nums']}; ns=e['nums']
            e['gold2']=None
            if e['hash'] and r and not t['area']:
                if sd=={'C'} and (nm&set(SE_FR) or any(s=='N14' and c>=6 for c,s in ns)): e['gold2']='C'
                elif sd=={'X'} and any(s=='N01' and c>=7 for c,s in ns): e['gold2']='X'
            e['amb2']=e['hash'] and not t['area'] and sd=={'C','X'} and 'N14' in nm
        t['used']=any(e['gold'] for e in t['entries'])
    return T
def balances(T,rng=None,minv=40):
    """totals >= 40 N01 that equal a sum of obverse entries under one reading only; '#' numerals allowed"""
    from arith import sets
    tot=[(t,r) for t in T if not t['area'] for r in t['entries'] if r['surface']=='reverse' and r['r2']]
    R=[r['r2'] for _,r in tot]
    if rng: rng.shuffle(R)
    out=[]
    for (t,r),q in zip(tot,R):
        for M in sets(t,r):
            if any(not e['r2'] for e in M): continue
            b={k for k in q if all(k in e['r2'] for e in M) and sum(e['r2'][k] for e in M)==q[k]}
            if len(side(b))==1 and max(q[k] for k in b)>=minv: out.append((t['id'],r,M,next(iter(side(b))),any(e['hash'] for e in M+[r])))
    return out
