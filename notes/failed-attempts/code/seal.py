from dev2 import *
from scipy.stats import binom
import json
S=[t for t in D.values() if half(t['id'])]; Xs,ys,gs,ms=dataset(S)
ps=model().fit(X,y,sample_weight=weights(g,meta)).predict_proba(Xs)[:,1]
N,n,ok,bs,ans=score(ms,ps,.8); print('sealed tablets with candidates',N,'answered',n,'right',ok,round(ok/n,3),'baseline',bs,round(bs/n,3),'p',binom.sf(ok-1,n,max(bs/n,.01)))
used=set()
import glob
for f in glob.glob('/mnt/project-files/proto-cuneiform*/**/*.json',recursive=True): used|=set(re.findall(r'P\d{6}',open(f).read()))
q=[a for a in ans if a[0] not in used]; print('tablets not named in earlier result files',len(q),sum(a[-1] for a in q)); print('scope',Counter((a[5].split(' sign ')[0],a[-1]) for a in ans))
for a in ans: 
    if not a[-1]: print('wrong',a)
json.dump(dict(eligible=N,answered=n,right=ok,baseline=bs,answers=ans),open('result5.json','w'),ensure_ascii=False,indent=1)
