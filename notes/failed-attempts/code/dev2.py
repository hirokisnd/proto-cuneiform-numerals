from erase import *
D={t['id']:t for t in load()}; op=[t for t in D.values() if not half(t['id'])]
X,y,g,meta=dataset(op); p=np.zeros(len(y))
for a,b in GroupKFold(8).split(X,y,g): p[b]=model().fit(X[a],y[a],sample_weight=weights(g[a],[meta[i] for i in a])).predict_proba(X[b])[:,1]
def score(meta,p,cut,seed=''):
    B=decide(meta,p,cut); n=ok=base_=0; ans=[]
    elig={m[0] for m in meta}
    for i in sorted(elig):
        E=prep(D[i]); ks=sorted({m[1] for m in meta if m[0]==i}); k=ks[pick(i+seed,len(ks))]
        if (i,k) not in B: continue
        q,m=B[i,k]; n+=1; o=val(E[k]['nums'],m[3])==m[2]; ok+=o
        oth=Counter(tuple(E[j]['nums']) for j in range(len(E)) if j!=k).most_common(1)[0][0]; base_+=oth==tuple(E[k]['nums']); ans.append((i,k,round(q,2),str(m[2]),m[3],m[5],E[k]['raw'],o))
    return len(elig),n,ok,base_,ans
if __name__=='__main__':
    for cut in(.7,.75,.8,.85,.9):
        R=[score(meta,p,cut,str(s))[:4] for s in range(10)]; print(cut,np.mean(R,0).round(1),'acc',round(sum(r[2] for r in R)/sum(r[1] for r in R),3))
