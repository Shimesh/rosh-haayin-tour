# 6.9: the railways beside the city (OpenStreetMap, December 2026), Rosh HaAyin North station, the roads that pass over the rails,
# and the open country all round from the Copernicus Sentinel-2 picture of 22 December 2026
import pickle,heapq,numpy as np,cv2,math,json
from shapely.geometry import LineString,Polygon,Point,box,MultiPolygon
from shapely.ops import unary_union
from shapely import constrained_delaunay_triangles as _cdt
_W,_PT=pickle.load(open('rail/w.pkl','rb'))
RX0,RX1,RY0,RY1=-4400,-1640,-2560,4400
# ---- heights: the city's own grid, and beyond its edge the coarse one, joined without a step
_hj=json.load(open(OUT[0]+'height.json'));_hw,_hh=_hj['w'],_hj['h'];_d=np.array(_hj['d'],float).reshape(_hh,_hw);_d[:,0]=np.cumsum(_d[:,0]);_ZC=np.cumsum(_d,1)/10
_F=np.array(_hj['far']['z'],float).reshape(65,65)
def _bil(Z,u,v):
    u=np.clip(u,0,Z.shape[1]-1.001);v=np.clip(v,0,Z.shape[0]-1.001);c=u.astype(int);r=v.astype(int);a=u-c;b=v-r
    return (Z[r,c]*(1-a)+Z[r,c+1]*a)*(1-b)+(Z[r+1,c]*(1-a)+Z[r+1,c+1]*a)*b
_nx,_ny=(RX1-RX0)//20+1,(RY1-RY0)//20+1
_gx,_gy=np.meshgrid(RX0+20.*np.arange(_nx),RY0+20.*np.arange(_ny))
_cx=np.clip(_gx,-2560,-2560+20*(_hw-1));_cy=np.clip(_gy,-2560,-2560+20*(_hh-1));_edge=_bil(_ZC,(_cx+2560)/20,(_cy+2560)/20);_out=np.hypot(_gx-_cx,_gy-_cy)
_far=cv2.GaussianBlur(_bil(_F,(_gx+8000)/250,(_gy+8000)/250),(0,0),4);_fe=_bil(_F,(_cx+8000)/250,(_cy+8000)/250)
_sm=cv2.GaussianBlur(_edge,(0,0),6);_t=np.clip(_out/160,0,1);_e2=_edge*(1-_t)+_sm*_t
_k=np.clip(_out/500,0,1);_k=_k*_k*(3-2*_k);G=np.where(_out>0,_e2*(1-_k)+_far*_k,_edge)
# the bed of the tracks between the platforms lies a metre lower
for j in range(_ny):
    for i in range(_nx):
        if _gx[j,i] in(-2640,-2620) and 2500<=_gy[j,i]<=2920: G[j,i]-=.95
G=np.round(G,1)
def gz(x,y):    # the same triangles the picture is drawn with
    u=min(max((x-RX0)/20,0),_nx-1.001);v=min(max((y-RY0)/20,0),_ny-1.001);c=int(u);r=int(v);a=u-c;b=v-r;h=G[r,c];d=G[r+1,c+1]
    return h+(G[r,c+1]-h)*a+(d-G[r,c+1])*b if a>=b else h+(G[r+1,c]-h)*b+(d-G[r+1,c])*a
_GS=cv2.GaussianBlur(G,(0,0),5)
def rz(x,y): return float(_bil(_GS,np.array([(x-RX0)/20]),np.array([(y-RY0)/20]))[0])+.75   # head of the rail
_i=np.round(G*10).astype(int);_dd=_i.copy();_dd[:,1:]-=_i[:,:-1];_dd[1:,0]-=_i[:-1,0]
C['wg']=dict(x=RX0,y=RY0,w=_nx,h=_ny,d=_dd.ravel().tolist())
# ---- tracks
def dens(P,st):
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        n=max(1,math.ceil(math.dist(a,b)/st))
        o+=[(a[0]+(b[0]-a[0])*q/n,a[1]+(b[1]-a[1])*q/n) for q in range(1,n+1)]
    return o
_reg=box(RX0+5,RY0+5,RX1,RY1-5);rl=[]
_nd={};_ed=[]
for i,(t,P,_,_) in _W.items():
    r=t.get('railway')
    if r not in('rail','construction') or len(P)<2: continue
    k=2 if r=='construction' else 0 if t.get('electrified')=='contact_line' else 1 if t.get('name') or t.get('usage')=='main' else 3
    if k!=2 and (k<2): _ed.append((i,P,t))
    g=LineString(P).intersection(_reg)
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='LineString' or q.length<4: continue
        D=dens(list(q.coords),12);br=bool(t.get('bridge'))
        rl.append([k+(10 if br else 0)]+[v for x,y in D for v in(round(x*10),round(y*10),round(rz(x,y)*100))])
C['rl']=rl;print('tracks',len(rl),round(sum(LineString([(r[1+q]/10,r[2+q]/10) for q in range(0,len(r)-1,3)]).length for r in rl)))
# the four ways a train goes: along the rails, on the track of its direction
_A=collections.defaultdict(list)
for i,P,t in _ed:
    pen=1 if t.get('usage')=='main' or t.get('name') else 6;fw=t.get('railway:preferred_direction','both')
    for a,b in zip(P,P[1:]):
        l=math.dist(a,b);_A[a].append((b,l*pen*(1 if fw!='backward' else 3),[a,b]));_A[b].append((a,l*pen*(1 if fw!='forward' else 3),[b,a]))
def _rp(a,b,el=None):
    D={a:0};Q=[(0,a)];B={}
    while Q:
        d,u=heapq.heappop(Q)
        if u==b: break
        if d>D[u]: continue
        for v,l,p in _A[u]:
            if d+l<D.get(v,1e18): D[v]=d+l;B[v]=(u,p);heapq.heappush(Q,(d+l,v))
    if b not in D: return None
    o=[]
    while b!=a: u,p=B[b];o=p[:-1]+o if o else p;b=u
    return o
_E=lambda x,y:min(_A,key=lambda p:math.dist(p,(x,y)))
_N1,_N2=(-3775.7,7759.6),(-4434.0,7944.5);_S1,_S2=(-13098.0,814.4),(-9242.2,1157.1)
_cand=[]
for n in (_N1,_N2):
    for s_ in (_S1,_S2):
        for a,b,dr in ((n,s_,'S'),(s_,n,'N')):
            p=_rp(_E(*a),_E(*b))
            if p: _cand.append((dr,LineString(p).length,p))
rt=[]
def cost(p):
    c=0
    for a,b in zip(p,p[1:]):
        for i,P,t in _ed:
            if a in P and b in P:
                f=t.get('railway:preferred_direction')
                if f and (P.index(a)<P.index(b))!=(f=='forward'): c+=math.dist(a,b)
                break
    return c
for dr in 'SN':
    b=min((q for q in _cand if q[0]==dr),key=lambda q:cost(q[2]));print([round(q[1]) for q in _cand if q[0]==dr],[round(cost(q[2])) for q in _cand if q[0]==dr],[round(x) for y in(2700,) for g in [LineString(b[2]).intersection(LineString([(-2700,y),(-2500,y)]))] for x in [g.x]],[round(LineString(b[2]).intersection(LineString([(x,1400),(x,1900)])).y) for x in(-3500,-5000)]);print('sharon',dr,round(b[1]),'against',round(cost(b[2])));rt.append(['sharon'+dr,b[2]])
for nm,a,b in (('eastS',(1756.4,15878.7),(-2553.4,1496.3)),('eastN',(-2547.7,1498.6),(1761.9,15877.5))):
    p=_rp(_E(*a),_E(*b));print(nm,p and round(LineString(p).length));rt.append([nm,p])
_q=box(-6500,-1000,-1000,7000);RT=[]
for n,p in rt:
    if n[-1]=='S' and n[0]=='e': p=p
    g=LineString(p).intersection(_q);g=max(getattr(g,'geoms',[g]),key=lambda q:q.length);D=dens(list(g.coords),15);RT.append([n]+[v for x,y in D for v in(round(x*10),round(y*10),round(rz(x,y)*100))])
C['rr']=RT
# ---- the roads outside the old edge of the map
def rdk(t):
    h=t.get('highway','')
    if h in('motorway','trunk'): return 0
    if h in('motorway_link','trunk_link'): return 1
    if h in('primary','secondary','tertiary','primary_link','secondary_link','tertiary_link','unclassified'): return 2
R9=[];_new9=set();_in9=box(-2552,2200,-1880,2540)
_have9=unary_union([LineString([(h[7][q]/10,h[7][q+1]/10) for q in range(0,len(h[7]),3)]).buffer(7) for h in C['hw']])
_old=box(-2552,-2540,2872,2540);_out9=_reg.difference(_old)
for i,(t,P,_,_) in _W.items():
    k=rdk(t)
    if k is None or len(P)<2: continue
    if k==2 and t.get('highway')=='unclassified' and not(t.get('bridge') or -2480<P[0][0]<-2440 and 2700<P[0][1]<3300 or i in('36872344','36872293','36872325')): continue
    g=LineString(P).intersection(_out9);gi=LineString(P).intersection(_in9)
    # 7.3: links of the interchange that were built after the older map: whole, not cut at its edge
    if gi.length>12 and gi.difference(_have9).length>.6*gi.length: g=LineString(P).intersection(_out9.union(_in9));_new9.add(i)
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='LineString' and q.length>3: R9.append([i,k,t,dens(list(q.coords),10)])
# how high above the ground: over the rails by the height of the wires, down again at one in eighteen
_key=lambda p:(round(p[0],1),round(p[1],1));_adj=collections.defaultdict(list)
for r in R9:
    for a,b in zip(r[3],r[3][1:]): l=math.dist(a,b);_adj[_key(a)].append((_key(b),l));_adj[_key(b)].append((_key(a),l))
_rails=unary_union([LineString([(r[1+q]/10,r[2+q]/10) for q in range(0,len(r)-1,3)]) for r in rl if r[0]%10<3])
UP={};Q=[]
for i,k,t,P in R9:
    if t.get('bridge') and LineString(P).distance(_rails)<1:
        for p in P:
            z=rz(*p)+7.7
            UP[_key(p)]=max(UP.get(_key(p),0),z);
# and over the roads that pass below
_lay=lambda t:int(t.get('layer') or (1 if t.get('bridge') else 0))
_low=[(LineString(P),_lay(t),None,i) for i,k,t,P in R9 if len(P)>1]+[(LineString([(h[7][q]/10,h[7][q+1]/10) for q in range(0,len(h[7]),3)]),1 if h[1] else 0,h,None) for h in C['hw']]
_ov=0
for i,k,t,P in R9:
    if not t.get('bridge') or len(P)<2: continue
    L_=LineString(P)
    for g2,l2,h2,i2 in _low:
        if i2==i or l2>=_lay(t) or not L_.crosses(g2): continue
        X_=L_.intersection(g2)
        for c in getattr(X_,'geoms',[X_]):
            if c.geom_type!='Point': continue
            zz=gz(c.x,c.y)+.05
            if h2 is not None: b_=min(range(0,len(h2[7]),3),key=lambda q:math.dist((h2[7][q]/10,h2[7][q+1]/10),(c.x,c.y)));zz=h2[7][b_+2]/100
            _ov+=1
            for p in P:
                if math.dist(p,(c.x,c.y))<16: UP[_key(p)]=max(UP.get(_key(p),0),zz+6.8)
print('over roads',_ov,'new links',len(_new9))
for k_,z in UP.items(): heapq.heappush(Q,(-z,k_))
while Q:
    z,u=heapq.heappop(Q);z=-z
    if z<UP.get(u,0)-1e-6: continue
    for v,l in _adj[u]:
        w=z-l*.055
        if w>max(UP.get(v,0),gz(*v)+.1): UP[v]=w;heapq.heappush(Q,(-w,v))
# where they meet the roads already there: those are raised with them, more gently still
_ho=C['hw'];_jo=[]
def ends_near(p,tol=3.):
    o=[]
    for h in _ho:
        for e in(0,-3):
            q=h[7][-3:] if e else h[7][:3]
            if math.dist((q[0]/10,q[1]/10),p)<tol: o.append((h,e))
    return o
_lift={}
for r in R9:
    for e in(0,-1):
        p=r[3][e]
        if abs(p[0]+2552)<.5 or abs(p[1]-2540)<.5 or r[0] in _new9:
            z=UP.get(_key(p),gz(*p)+.05)
            for h,e2 in ends_near(p):
                q=h[7][-3:] if e2 else h[7][:3];_lift[_key((q[0]/10,q[1]/10))]=max(z-q[2]/100,0)
# spread over the old roads
_a2=collections.defaultdict(list);_kn=lambda x,y:(round(x/10,1),round(y/10,1))
for h in _ho:
    p=h[7]
    for q in range(3,len(p),3): a,b=_kn(p[q-3],p[q-2]),_kn(p[q],p[q+1]);l=math.dist(a,b);_a2[a].append((b,l));_a2[b].append((a,l))
Q=[(-z,k) for k,z in _lift.items()];heapq.heapify(Q);n_=0
_zz={}
for h in _ho:
    for q in range(0,len(h[7]),3): _zz[_kn(h[7][q],h[7][q+1])]=h[7][q+2]/100
_abs={k:_zz.get(k,30)+z for k,z in _lift.items()};Q=[(-z,k) for k,z in _abs.items()];heapq.heapify(Q)
while Q:
    z,u=heapq.heappop(Q);z=-z
    if z<_abs[u]-1e-6: continue
    for v,l in _a2[u]:
        w=z-l*.05
        if w>max(_abs.get(v,0),_zz[v]): _abs[v]=w;heapq.heappush(Q,(-w,v))
for h in _ho:
    p=h[7]
    for q in range(0,len(p),3):
        z=_abs.get(_kn(p[q],p[q+1]))
        if z and z*100>p[q+2]+1: p[q+2]=round(z*100);n_+=1
_z2={}
for h in _ho:
    for q in range(0,len(h[7]),3): _z2[_kn(h[7][q],h[7][q+1])]=h[7][q+2]/100
new=0;_NEWF=[]
for i,k,t,P in R9:
    Z=[UP.get(_key(p),gz(*p)+.05) for p in P]
    # land exactly on the level of the road it continues
    S=[0]
    for a,b in zip(P,P[1:]): S.append(S[-1]+math.dist(a,b))
    for e in(0,-1):
        p=P[e]
        if abs(p[0]+2552)<.5 or abs(p[1]-2540)<.5 or i in _new9:
            for h,e2 in ends_near(p):
                q=h[7][-3:] if e2 else h[7][:3];dz=q[2]/100-Z[e]
                for m in range(len(Z)): d=abs(S[m]-S[e]);Z[m]+=dz*max(0,1-d/60)
                P[e]=(q[0]/10,q[1]/10);break
    # soften the changes of slope
    Z=np.array(Z);
    for _ in range(3): Z[1:-1]=Z[1:-1]*.5+.25*(Z[:-2]+Z[2:])
    ln=int((t.get('lanes') or {'motorway':3,'trunk':3}.get(t['highway']) or (1 if '_link' in t['highway'] else 2)));one=t.get('oneway')=='yes'
    w=ln*3.6+4.2 if k==0 else ln*3.7+2.6 if k==1 else max(6.6,ln*3.3+.8)
    ref=t.get('ref','');br=1 if t.get('bridge') and UP.get(_key(P[len(P)//2]),0)>gz(*P[len(P)//2])+3 else 0
    _ho.append([k,br,round(w*10),ln,1 if one else 0,ref,t.get('name',''),[v for p,z in zip(P,Z) for v in(round(p[0]*10),round(p[1]*10),round(float(z)*100))]]);new+=1
    if i in _new9: _NEWF.append(unary_union([LineString([a,b]).buffer(w/2+1+1.65*max(0,z-gz(*a)) if not br else w/2+.6) for a,b,z in zip(P,P[1:],Z)]))
print('roads beyond the edge',new,'old points raised',n_)
# ---- the station: ground, parking, trees, lamps, parked cars, in squares like the rest of the city
rng9=np.random.default_rng(69);AIS=[];RDS=[];PK=None
ST9=box(-2600,2440,-2435,2850)
for i,(t,P,_,_) in _W.items():
    h=t.get('highway')
    if t.get('amenity')=='parking' and len(P)>3 and ST9.contains(Polygon(P).centroid): PK=Polygon(P)
    if h in('service','unclassified') and len(P)>1 and LineString(P).intersects(ST9):
        w=5.6 if t.get('service')=='parking_aisle' else 6.4 if h=='unclassified' else 5.5
        RDS.append(LineString(P).buffer(w/2,cap_style=2 if h=='service' else 1))
        if t.get('service')=='parking_aisle': AIS.append(LineString(P))
STB=Polygon(_W['96329520'][1]);_ais=unary_union([a.buffer(8,cap_style=2) for a in AIS])
road9=unary_union(RDS+[_ais]+([PK.intersection(_ais.buffer(9))] if PK is not None else [])).intersection(ST9).buffer(.6).buffer(-.6)
hard=box(-2601.5,2640,-2560,2800)
walk9=hard.difference(road9).difference(STB.buffer(.02)).union(unary_union([LineString(P).buffer(1.4) for i,(t,P,_,_) in _W.items() if t.get('highway')=='footway' and t.get('tunnel') is None and ST9.contains(LineString(P))]).difference(road9).difference(STB))
gard=ST9.difference(road9).difference(walk9).difference(STB).difference(box(-2650,2400,-2598.5,2900)).intersection(unary_union([road9.buffer(7),walk9.buffer(5)]))
S=320;_new=set()
def tile(i,j):
    if (i,j) not in T:
        T[i,j]={k:[] for k in 'gbfstclndzkurpho'};C['tiles'].append([i,j,0,0]);_new.add((i,j));f=f'm{(i+12)//4}{(j+12)//4}.json';F_=[q for q in F if q.endswith(f)]
        if F_: F[F_[0]].append([f'{i}_{j}',T[i,j]])
        else: F['pages/app/'+f if False else B0+f]=[[f'{i}_{j}',T[i,j]]]
    return T[i,j]
def lay(kind,g):
    for i in range(-9,-7):
        for j in range(7,9):
            q=g.intersection(box(i*S,j*S,i*S+S,j*S+S))
            if q.is_empty: continue
            V=[];I=[];ix={}
            for t in _cdt(q).geoms:
                if t.area<.02: continue
                c=list(t.exterior.coords)[:3];c=c if t.exterior.is_ccw else c[::-1]
                for p in c:
                    k=(round((p[0]-i*S)*10),round((p[1]-j*S)*10))
                    if k not in ix: ix[k]=len(V)//2;V+=k
                    I.append(ix[k])
            if I: tile(i,j)['g'].append([kind,V,I])
lay('garden',gard);lay('road',road9);lay('walk',walk9)
def put9(key,x,y,rest): i,j=math.floor(x/S),math.floor(y/S);tile(i,j)[key].append([round((x-i*S)*10),round((y-j*S)*10)]+rest)
nc=0;_blk=unary_union([r for r in RDS])
for a in AIS:
    s=3
    while s<a.length-2:
        p,q=a.interpolate(s),a.interpolate(s+.5);dx,dy=(q.x-p.x)*2,(q.y-p.y)*2
        for o in(-1,1):
            x,y=p.x-dy*o*5.3,p.y+dx*o*5.3;c=Point(x,y)
            if not ST9.contains(c) or c.distance(_blk)<2.1: continue
            u,v=p.x-dy*o*2.9,p.y+dx*o*2.9;U,V_=p.x-dy*o*7.6,p.y+dx*o*7.6;i,j=math.floor(x/S),math.floor(y/S);h=(dx*1.28,dy*1.28)
            tile(i,j)['d'].append([round((v_-k_)*10) for v_,k_ in((u-h[0],i*S),(v-h[1],j*S),(U-h[0],i*S),(V_-h[1],j*S))])
            if rng9.random()<.62: put9('c',x,y,[round((math.atan2(dx*o,-dy*o)+(math.pi if rng9.random()<.3 else 0))*100)]);nc+=1
        s+=2.56
nt=0
for q in getattr(gard,'geoms',[gard]):
    x0,y0,x1,y1=q.bounds
    for x in np.arange(x0+1,x1,6.5):
        for y in np.arange(y0+1,y1,6.5):
            c=Point(x+rng9.uniform(-2,2),y+rng9.uniform(-2,2))
            if q.buffer(-1.2).contains(c) and c.x>-2590 and rng9.random()<.72: put9('t',c.x,c.y,[0 if rng9.random()<.6 else 3,round(rng9.uniform(75,125))]);nt+=1
nl=0
for y in range(2470,2830,34):
    for x in(-2556,-2500):
        c=Point(x,y)
        if ST9.contains(c) and not road9.buffer(.3).contains(c): put9('l',x,y,[0]);nl+=1
print('station: cars',nc,'trees',nt,'lamps',nl,'new squares',_new)
# nothing generic may stand on the rails, on the old station, or on the new one
_rb=_rails.buffer(3.2);_os=Point(-2593,944).buffer(22).union(STB.buffer(3));_n9=[0,0]
for (i,j),t in T.items():
    if i>-8: continue
    q=[]
    for b in t['b']:
        g_=Polygon([(i*S+b[2][k]/10,j*S+b[2][k+1]/10) for k in range(0,len(b[2]),2)]).buffer(0)
        if g_.intersects(_rb) or _os.contains(g_.centroid): _n9[0]+=1
        else: q.append(b)
    t['b'][:]=q;t['t'][:]=[v for v in t['t'] if not _rails.buffer(2.6).contains(Point(i*S+v[0]/10,j*S+v[1]/10))]
_f9=C['far'];_o9=[]
for k in range(0,len(_f9),6):
    c=Point(_f9[k],_f9[k+1])
    if _f9[k]<-2300 and (c.distance(_rails)<max(_f9[k+2],_f9[k+3])/20+2.5 or _os.contains(c)): _n9[1]+=1;continue
    _o9+=_f9[k:k+6]
C['far']=_o9;print('off the rails',_n9)
# ---- pictures of the ground
def tone(a): return (np.clip(np.clip(a[...,::-1]/10000*1.55,.02,.42),0,1)**(1/2.2)*255)
_w9=tone(np.load('rail/wide.npy')).astype(np.uint8);_g=np.random.default_rng(5)
_v9=tone(np.load('rail/west.npy')).astype(np.float32);_hh9,_ww9=_v9.shape[:2]
_v9*=np.exp(cv2.GaussianBlur(_g.standard_normal((_hh9,_ww9)).astype(np.float32),(0,0),.8)*.10)[...,None]
_pp=lambda P:np.int32(np.round((np.array(P)-[RX0,RY1])*[1/3,-1/3]*16))
for i,(t,P,_,_) in _W.items():
    h=t.get('highway');P2=P
    if h in('track','path','service','residential','living_street','unclassified','tertiary') and len(P)>1 and not t.get('tunnel'):
        w,c={'track':(2.6,(118,142,164)),'path':(1.5,(120,142,160))}.get(h,(5.2,(112,112,112)));m=np.zeros((_hh9,_ww9),np.uint8)
        cv2.polylines(m,[_pp(P)],False,255,max(1,round(w/3)),cv2.LINE_AA,4);k=(m/255.*(.45 if w<3 else .8))[...,None];_v9=_v9*(1-k)+np.array(c)*k
_v9=np.clip(_v9,0,255).astype(np.uint8)
for o in OUT:
    cv2.imwrite(o+'wide.webp',_w9,[cv2.IMWRITE_WEBP_QUALITY,72]);cv2.imwrite(o+'west.webp',_v9,[cv2.IMWRITE_WEBP_QUALITY,74])
print('pictures',[os.path.getsize(OUT[0]+f) for f in('wide.webp','west.webp')])
C['more']+=[['תחנת הרכבת ראש העין צפון',-2566,2706,'place','סמוך למחלף קסם'],['תחנת הרכבת ראש העין דרום',-2583,944,'history','תחנה היסטורית, סגורה לנוסעים']]
