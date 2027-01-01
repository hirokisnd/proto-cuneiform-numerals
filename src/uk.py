"""Proto-cuneiform (Uruk IV-III): parsing, notational labels, split. Source: Nino-cunei/uruk 1.0 (from CDLI)."""
import os, re, hashlib
from fractions import Fraction as F
from collections import Counter, defaultdict
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=os.path.join(ROOT,'work','')
# sign: (value in N01, largest count allowed before the next sign is needed)
SE_FR={'N39':(F(1,5),4),'N24':(F(1,10),1),'N26':(F(1,15),2),'N28':(F(1,20),3),'N29':(F(1,25),4),'N30':(F(1,30),5)}
SYS={'S':{'N08':(F(1,2),1),'N01':(F(1),9),'N14':(F(10),5),'N34':(F(60),9),'N48':(F(600),5),'N45':(F(3600),9),'N50':(F(36000),99)},
     'B':{'N08':(F(1,2),1),'N01':(F(1),9),'N14':(F(10),5),'N34':(F(60),1),'N51':(F(120),9),'N54':(F(1200),5),'N56':(F(7200),99)},
     'SE':{**SE_FR,'N01':(F(1),5),'N14':(F(6),9),'N45':(F(60),2),'N34':(F(180),9),'N48':(F(1800),99)},
     }
SIX={'SE'}   # N14 = 6; in S and B it is 10
# Area texts (GAN2, N22, N50; there N14 = 18) are out of scope: whole tablets are excluded.
num=re.compile(r'(\d+)\((N\d+)([A-Z]?)(~\w+)?(@\w+)?\)')
def norm(s): return s
def readings(ns):
    out={}
    for k,sp in SYS.items():
        v=F(0)
        for c,s in ns:
            if s not in sp or c>sp[s][1]: break
            v+=c*sp[s][0]
        else:
            if ns: out[k]=v
    return out
def side(r): return {'C' if k in SIX else 'X' for k in r}
def cl(s): return re.sub(r'[#?!\[\]<>*]','',s)
def base(s): return re.sub(r'~\w+','',s)
def load():
    T=[]; seen=set()
    for per in('iii','iv'):
        cur=None
        for line in open(D+f'uruk-{per}.txt',encoding='utf-8'):
            line=line.strip()
            if line.startswith('&P'):
                pid=line[1:8]; cur=None
                if pid in seen: continue
                seen.add(pid); cur=dict(id=pid,per=per,entries=[],gaps=0,test=int(hashlib.sha256(pid.encode()).hexdigest()[-1],16)%2==1); T.append(cur); surf='obverse'; col=''; continue
            if cur is None: continue
            if line.startswith('@'):
                w=line[1:].split()
                if w[0] in('obverse','reverse','left','right','top','bottom','surface','seal','object'): surf=w[0]; col=''
                if w[0]=='column': col=w[1] if len(w)>1 else ''
                continue
            if line.startswith('$') and re.search('broken|not imaged|defaced',line): cur['gaps']+=1; continue
            m=re.match(r"^([\w.']+)\.\s+(.*)$",line) or re.match(r"^(\d[\w.']*)\.?\s+(.*)$",line)
            if not m: continue
            nu,sep,sg=m[2].partition(',')
            if not sep: nu,sg=('',m[2]) if not num.search(m[2]) else (m[2],'')
            bad=bool(re.search(r'[#\[\]?]|\.\.\.|\bX\b|\bN\b|n\(',nu))
            toks=nu.split(); ns=[(int(a),b) for a,b,p,v,mod in num.findall(nu)]
            if any(mod for *_,mod in num.findall(nu)) or len(ns)!=len(toks): bad=True
            ss=[x for x in sg.split() if x not in('X','[...]')]
            e=dict(i=len(cur['entries']),tab=pid,surface=surf,col=col,line=m[1],nums=ns,bad=bad,raw=m[2],s=[cl(x) for x in ss if cl(x)],sbad=bool(re.search(r'\bX\b|\.\.\.',sg)))
            cur['entries'].append(e)
            if any(base(x).startswith('GAN2') for x in e['s']) or any(b in('N22','N50') for _,b in ns): cur['area']=True
            r=readings(ns) if ns and not bad else {}; sd=side(r); nm={s for _,s in ns}
            e['r']=r
            e['gold']=('C' if sd=={'C'} and (nm&set(SE_FR) or any(s=='N14' and c>=6 for c,s in ns)) else 'X' if sd=={'X'} and any(s=='N01' and c>=7 for c,s in ns) else None) if r else None
            e['amb']=sd=={'C','X'} and 'N14' in nm
    for t in T:
        t.setdefault('area',False)
        if t['area']:
            for e in t['entries']: e['gold']=None; e['amb']=False
    return T
