# 5.7: what covers each yard of the veteran quarters, by the colour of that yard in the photograph: paving, grass or earth
_Cg=np.load('src2/col57.npz');_CM={k:_Cg[k] for k in _Cg.files};_yz=unary_union([Polygon(np.array(h[3]).reshape(-1,2)).buffer(0) for h in C['hoods'] if h[0] in ('אביב','צה"ל','שבזי','רמב"ם')]);prepare(_yz)
_n=collections.Counter();_far=[]
for (i,j),t in T.items():
    if not _yz.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    N={}
    for e in t['g']:
        k,v,ix=e[:3]
        if k not in('garden','soil'): continue
        V=np.array(v,float).reshape(-1,2)/10+[i*S,j*S];I=np.array(ix).reshape(-1,3);par=list(range(len(V)))
        # corners at one spot are one corner
        def f(a):
            while par[a]!=a: par[a]=par[par[a]];a=par[a]
            return a
        at={}
        for a,p in enumerate(map(tuple,np.round(V*10))): par[f(a)]=f(at.setdefault(p,a))
        for a,b,c in I.tolist(): par[f(a)]=f(b);par[f(b)]=f(c)
        D=collections.defaultdict(list)
        for q,(a,b,c) in enumerate(I.tolist()): D[f(a)].append(q)
        keep=[]
        for L in D.values():
            u=V[I[L]];ar=np.abs((u[:,1,0]-u[:,0,0])*(u[:,2,1]-u[:,0,1])-(u[:,1,1]-u[:,0,1])*(u[:,2,0]-u[:,0,0]))/2;m=(u*ar[:,None,None]).sum((0,1))/(3*max(ar.sum(),1e-6))
            if not contains_xy(_yz,*m): keep+=L;continue
            col=[];g=[]
            for w,A in zip(u,ar):
                n=int(min(40,max(1,A/2)));r1=np.sqrt(np.linspace(.03,.97,n));r2=(np.arange(n)*.618)%1;P=(1-r1)[:,None]*w[0]+(r1*(1-r2))[:,None]*w[1]+(r1*r2)[:,None]*w[2]
                for x,y in P:
                    X,Y=round(x/200)*200,round(y/200)*200;K=f'{X}_{Y}'
                    if K in _CM:
                        c=_CM[K][min(199,max(0,int(Y+100-y))),min(199,max(0,int(x-X+100)))]
                        if c.max()>12: col.append(c);g.append(_cell(x,y)==1)
            if len(col)<4: keep+=L;continue
            col=np.array(col,float);md=np.median(col,0);b=md.mean();gr=np.mean(g);nk=k
            hs=any(_hp[q].distance(Point(*w))<1.5 for w in u.reshape(-1,2)[::max(1,len(L)//12)] for q in _ht.query(Point(*w).buffer(2)))
            if gr>.36: nk='garden'
            elif not hs and ar.sum()>350 and md[0]-md[2]>17: nk='soil'     # an open lot: earth
            elif b>146: nk='court' if int(abs(m[0]*7+m[1]*3))%5<3 else 'yard'
            elif b>118: nk='soil' if md[0]-md[2]>34 else 'court'
            else: nk='soil' if gr<.2 else 'garden'
            _n[k+'>'+nk]+=round(ar.sum())
            if nk==k: keep+=L
            else: N.setdefault(nk,[]).append(V[I[L]])
        e[2]=I[keep].reshape(-1).tolist() if keep else []
    t['g']=[e for e in t['g'] if e[2]]
    for nk,L in N.items():
        W=np.round((np.concatenate(L).reshape(-1,2)-[i*S,j*S])*10).astype(int);U,inv=np.unique(W,axis=0,return_inverse=True);inv=np.asarray(inv).reshape(-1);z=next((e for e in t['g'] if e[0]==nk),None)
        if z: o=len(z[1])//2;z[1]=list(z[1])+U.reshape(-1).tolist();z[2]=list(z[2])+(inv+o).tolist()
        else: t['g'].insert(0,[nk,U.reshape(-1).tolist(),inv.tolist()])
print('yards',dict(_n))
