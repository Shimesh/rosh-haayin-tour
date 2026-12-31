import json,glob,math
from shapely.geometry import Polygon,LineString,Point
T={}
for f in glob.glob('/home/claude/gt/pages/app/m[0-9]*.json'):
    for k,D in json.load(open(f)): T[k]=D
B=[]
for k,D in T.items():
    i,j=map(int,k.split('_'))
    for b in D['b']:
        p=[(i*320+b[2][q]/10,j*320+b[2][q+1]/10) for q in range(0,len(b[2]),2)]
        B.append((k,b,p,(sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p))))
SH={}
for x in json.load(open('/tmp/shops_o.json')): SH.setdefault(x[2],[]).append(x)
SF=json.load(open('/home/claude/gt/src2/shops100.json'))
for x in SH.get('קינג סטור',[]): x[6]=140
SH['חן החנות שלנו']=[[*x[:2],'חן החנות שלנו',*x[3:]] for x in SH['בילו בייקס Bilu Bikes']]

BLD=json.load(open('/tmp/blds.json'))
for b_ in BLD:
    if 'בילו בייקס Bilu Bikes' in b_['shops']: b_['shops'].append('חן החנות שלנו')
exec(open('/tmp/com_cfg.py').read())
out=[];rm=[];add=[];bl=[]
for C in CFG:
    k,b,p,c=min(B,key=lambda q:math.dist(q[3],C['c']));assert math.dist(c,C['c'])<4,(C['c'],c)
    P=Polygon(p);  P=P if P.exterior.is_ccw else Polygon(p[::-1]);pts=list(P.exterior.coords)[:-1]
    for ch in C.get('chamfer',[]):   # cut a corner: point, length
        i=min(range(len(pts)),key=lambda q:math.dist(pts[q],ch[0]));a=pts[i];q=[]
        for n,cl in((pts[i-1],ch[1]),(pts[(i+1)%len(pts)],ch[2] if len(ch)>2 else ch[1])):
            L=math.dist(a,n);q.append((a[0]+(n[0]-a[0])*cl/L,a[1]+(n[1]-a[1])*cl/L))
        if len(ch)>3: q.insert(1,(q[0][0]*.25+a[0]*.5+q[1][0]*.25,q[0][1]*.25+a[1]*.5+q[1][1]*.25))
        pts[i:i+1]=q
    n=len(pts);E=[]
    for i in range(n):
        a,q=pts[i],pts[(i+1)%n];L=math.dist(a,q);nm=math.degrees(math.atan2(-(q[0]-a[0]),q[1]-a[1]))  # ccw: outward normal = (dy,-dx)
        E.append((a,q,L,((q[1]-a[1])/L,-(q[0]-a[0])/L)))
    if C.get('chamfer'): print([(round(e[2],1),round(math.degrees(math.atan2(e[3][1],e[3][0])))) for e in E])
    inner=Polygon(pts);faces=[]
    if C.get('auto'):
        BL=next(q for q in BLD if math.dist(q['c'],c)<1);G={}
        for s in BL['shops']:
            x=min(SH[s],key=lambda x:math.dist((x[3],x[4]),c));h=round(math.degrees(x[5]/100))
            k_=next((g for g in G if abs((g-h+180)%360-180)<25),h);G.setdefault(k_,[]).append((x,s))
        C['faces']=[]
        for h,l in G.items():
            dot=lambda x:x[3][0]*math.cos(math.radians(h))+x[3][1]*math.sin(math.radians(h));need=sum(x[6]/10+.3 for x,_ in l)+.3
            e=max([x for x in E if x[2]>4],key=dot)
            if e[2]<need: e=next((x for x in sorted(E,key=lambda x:-dot(x)) if x[2]>=need),e)
            h=round(math.degrees(math.atan2(e[3][1],e[3][0])),1);a,q,L,nm=e;t_=((q[0]-a[0])/L,(q[1]-a[1])/L)
            U=sorted([[(x[3]-a[0])*t_[0]+(x[4]-a[1])*t_[1],x[6]/10,s] for x,s in l])
            for _ in range(60):
                for z in U: z[0]=max(z[1]/2+.3,min(L-z[1]/2-.3,z[0]))
                for p_,q_ in zip(U,U[1:]):
                    v=(p_[1]+q_[1])/2+.3-(q_[0]-p_[0])
                    if v>0: p_[0]-=v/2;q_[0]+=v/2
            C['faces'].append(dict(h=h,min=4,**C['auto'],shops=[(s,round(u,2),w) for u,w,s in U]))
    for F in C['faces']:
        e=[x for x in E if x[2]>F.get('min',2)];e=max(e,key=lambda x:x[3][0]*math.cos(math.radians(F['h']))+x[3][1]*math.sin(math.radians(F['h'])))
        a,q,L,nm=e;d=F.get('d',0);t=((q[0]-a[0])/L,(q[1]-a[1])/L)
        if d: inner=inner.difference(Polygon([(a[0]-t[0]*9,a[1]-t[1]*9),(q[0]+t[0]*9,q[1]+t[1]*9),(q[0]+t[0]*9-nm[0]*d,q[1]+t[1]*9-nm[1]*d),(a[0]-t[0]*9-nm[0]*d,a[1]-t[1]*9-nm[1]*d)]))
        if F.get('o'): a=(a[0]+nm[0]*F['o'],a[1]+nm[1]*F['o']);q=(q[0]+nm[0]*F['o'],q[1]+nm[1]*F['o'])
        faces.append((a,q,L,nm,t,F))
    if inner.geom_type!='Polygon': inner=max(inner.geoms,key=lambda g:g.area)
    ip=[(round(x,2),round(y,2)) for x,y in list(inner.exterior.coords)[:-1]]
    bl.append([[round(c[0],1),round(c[1],1)],C.get('fl'),C.get('wc'),[v for q in ip for v in q] if len(ip)<40 else None])
    for a,q,L,nm,t,F in faces:
        d=F.get('d',0);S=[];ang=round(math.atan2(nm[1],nm[0])*100)
        for s in F.get('shops',[]):
            name,u=s[0],s[1];w=s[2] if len(s)>2 else 5.6
            if u is None:
                x=min(SH[name],key=lambda x:math.dist((x[3],x[4]),c));u=(x[3]-a[0])*t[0]+(x[4]-a[1])*t[1];w=x[6]/10 if len(s)<3 else w
            u=max(w/2+.3,min(L-w/2-.3,u));S.append([name,round(u,2),w])
            if name in SH: rm.append(name)
            X,Y=a[0]+t[0]*u-nm[0]*d,a[1]+t[1]*u-nm[1]*d
            add.append([round(X,2),round(Y,2),ang,round(w*10),name,1,1,[F['k'],d,F['y1'],F['y2']]])
        S.sort(key=lambda s:s[1])
        for s,z in zip(S,S[1:]): 
            if s[1]+s[2]/2>z[1]-z[2]/2+.05: print('OVERLAP',s,z,round(L,1))
        o={k_:v for k_,v in F.items() if k_ not in('h','shops','min')}
        if F.get('gab'):
            i=ip.index(min(ip,key=lambda v:math.dist(v,(a[0]-nm[0]*d,a[1]-nm[1]*d))));j=ip.index(min(ip,key=lambda v:math.dist(v,(q[0]-nm[0]*d,q[1]-nm[1]*d))))
            def far(i,o):
                m=ip[(i-1)%len(ip)] if (i-1)%len(ip)!=o else ip[(i+1)%len(ip)];l=math.dist(ip[i],m);r=min(1,11/l);return [*ip[i],round(ip[i][0]+(m[0]-ip[i][0])*r,2),round(ip[i][1]+(m[1]-ip[i][1])*r,2)]
            U_=[(ip[z][0]-a[0])*t[0]+(ip[z][1]-a[1])*t[1] for z in(i,j)];o['iu']=[round(min(U_),2),round(max(U_),2)]
            if i!=j:
                if F.get('sl')!='b': o['g1']=far(i,j)
                if F.get('sl')!='a': o['g2']=far(j,i)
        out.append(dict(a=[round(a[0],2),round(a[1],2)],b=[round(q[0],2),round(q[1],2)],s=[[round(s[1]-s[2]/2,2),round(s[1]+s[2]/2,2)] for s in S],**o))
    print(C['n'],len(ip),[round(f[2],1) for f in faces],round(inner.area),round(P.area))
for z in ADD: add.append(z);rm.append(z[4])
json.dump(dict(b=bl,f=out,rm=sorted(set(rm+REMOVE)),add=add),open('/home/claude/gt/src2/com101.json','w'),ensure_ascii=False,separators=(',',':'))
# signs of shops that were not on the map
for n,v in NEWSF.items(): SF[n]=v
json.dump(SF,open('/home/claude/gt/src2/shops100.json','w'),ensure_ascii=False,separators=(',',':'))
# paving in front of the shops, wherever the map has only soil or lawn there
from shapely.ops import unary_union
from shapely import constrained_delaunay_triangles as cdt
HARD=('walk','walkg','road','lane','laneb','drive','path','track','pool','court','pitch','play')
CJ='/home/claude/gt/src2/com101.json';J=json.load(open(CJ));pv={};SO=[]
for f in J['f']:
    if not f['s']: continue
    a,b=f['a'],f['b'];L=math.dist(a,b);t=((b[0]-a[0])/L,(b[1]-a[1])/L);nm=(t[1],-t[0]);d=f.get('d',0)
    q=lambda u,o:(a[0]+t[0]*u+nm[0]*o,a[1]+t[1]*u+nm[1]*o)
    W_=17 if f['k']=='arch' and f.get('gab') is not None or f.get('pots') else 3.6
    SO.append(Polygon([q(-.6,-d-.4),q(L+.6,-d-.4),q(L+.6,W_),q(-.6,W_)]))
_n=(.772,.636);SO.append(Polygon([(-141.8-.3,630.3-.3),(-129.2-.3,615-.3),(-129.2+_n[0]*6.5,615+_n[1]*6.5),(-141.8+_n[0]*6.5,630.3+_n[1]*6.5)]))
SU=unary_union(SO)
for k,D in T.items():
    i,j=map(int,k.split('_'));ox,oy=i*320,j*320
    Z=SU.intersection(Polygon([(ox,oy),(ox+320,oy),(ox+320,oy+320),(ox,oy+320)]))
    if Z.is_empty: continue
    H=[]
    for K,v,ix in D['g']:
        if K not in HARD: continue
        for e in range(0,len(ix),3):
            z=Polygon([(ox+v[ix[e+r]*2]/10,oy+v[ix[e+r]*2+1]/10) for r in range(3)])
            if z.area>.01 and z.intersects(Z): H.append(z.buffer(.03))
    if H: Z=Z.difference(unary_union(H))
    V=[];I=[]
    for g in (Z.geoms if hasattr(Z,'geoms') else [Z]):
        if g.geom_type!='Polygon' or g.area<1: continue
        for w in cdt(g.simplify(.05)).geoms:
            if w.area<.02: continue
            c=list((w if w.exterior.is_ccw else Polygon(list(w.exterior.coords)[::-1])).exterior.coords)[:3]
            for x,y in c: I.append(len(V)//2);V+=[round((x-ox)*10,1),round((y-oy)*10,1)]
    if I: pv[k]=[V,I]
J['pv']=pv;json.dump(J,open(CJ,'w'),ensure_ascii=False,separators=(',',':'));print('paving',len(pv),sum(len(v[1])//3 for v in pv.values()))
