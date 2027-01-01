from eq import *
D=Counter();L=defaultdict(list);n=0
for t in load():
    E=prep(t)
    if len(E)<4 or any(e['lost'] for e in E): continue
    rows=[]
    for T in range(len(E)):
        for name,g in scopes(E,T).items():
            if name!='obverse, main lines': continue
            for s in('count','grain'):
                a=val(E[T]['nums'],s); b=[val(E[k]['nums'],s) for k in g]
                if a is None or None in b or a<10: continue
                rows.append((a-sum(b),s,T,a))
    if not rows: continue
    n+=1; d=min(rows,key=lambda r:abs(r[0])); D[float(d[0])]+=1; L[float(d[0])].append((t['id'],d[1],str(d[3])))
print('tablets',n); print('difference total - sum:',sorted(((k,c) for k,c in D.items() if abs(k)<=12 or abs(k) in(50,60)),key=lambda x:x[0]))
for k in(-10,-1,1,10,6,-6,-60,60): print(k,L[k])
