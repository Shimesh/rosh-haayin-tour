# 6.2: Kibbutz Einat: houses, halls, streets, paths, lawns and trees, after OpenStreetMap and the 2026 aerial photograph
from shapely import constrained_delaunay_triangles as _cdt
_e=json.load(open('src2/einat62.json'));_ez=box(-2519,-2070,-1690,-985);_ce=collections.Counter()
_PG=lambda l: Polygon(np.array(l).reshape(-1,2)).buffer(0)
_in=[_PG(b[3]) for b in _e['b']];_ib=unary_union(_in);prepare(_ib)
_f=C['far'];C['far']=[v for q in range(0,len(_f),6) if not (_ez.contains(Point(_f[q],_f[q+1]))) for v in _f[q:q+6]]
for _k in ((-7,-6),(-8,-5),(-8,-6)):     # squares of the map that had been empty
    if _k not in T:
        T[_k]={a:[] for a in T[-7,-5]};_fn=next(f for f in F if f.endswith('m11.json'));F[_fn].append([f'{_k[0]}_{_k[1]}',T[_k]]);C['tiles'].append([*_k,0,0])
for q in range(0,len(C['far']),6):      # its western edge lies outside the squares: low houses there too
    x,y,l_,w_,a_,h_=C['far'][q:q+6]
    if -2760<x<-2500 and -1950<y<-1000 and l_*w_<45000: C['far'][q+5]=min(h_,34)
_old=[]
for (i,j),t in T.items():
    if not _ez.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    n=len(t['t']);t['t']=[q for q in t['t'] if not _ez.contains(Point(i*S+q[0]/10,j*S+q[1]/10))];_ce['guessed trees out']+=n-len(t['t'])
    t['b']=[b for b in t['b'] if not _PG(np.array(b[2])/10+np.tile([i*S,j*S],len(b[2])//2)).intersects(_ib)]
    for g in t['g']:
        if g[0] in('road','lane','laneb'):
            V=np.array(g[1],float).reshape(-1,2)/10+[i*S,j*S]
            _old+=[p for p in (Polygon(V[a]) for a in np.array(g[2]).reshape(-1,3)) if p.is_valid and p.area>.05]
def _tile(x,y):
    k=(math.floor(x/S),math.floor(y/S))
    return T.get(k)
_miss=set()
for (kd,lv,red,P),g in zip(_e['b'],_in):
    c=g.centroid;k=(math.floor(c.x/S),math.floor(c.y/S));t=T.get(k)
    if t is None: _miss.add(k);continue
    i,j=k;Q=list(zip(P[::2],P[1::2]))
    if Polygon(Q).exterior.is_ccw is False: Q=Q[::-1]
    L=[v for x,y in Q for v in (round((x-i*S)*10),round((y-j*S)*10))];d=[(L[0]+L[2])//2,(L[1]+L[3])//2]
    if kd=='industrial' or g.area>520: t['b'].append(['shed',2 if g.area>900 else 1,L,d,None,0,None,1]);_ce['halls']+=1
    elif g.area<38: t['b'].append(['shed',1,L,d,None,0,None,1]);_ce['sheds']+=1
    else:
        r=red>.3 and len(Q)<9
        t['b'].append(['house',max(1,lv),L,d,None]+([1,0,1] if r else [0,None,1]));_ce['houses']+=1
# streets: what the map of the app had stays, the rest is laid beside it
_W=dict(residential=5.4,unclassified=6.4,service=4,living_street=5,track=3.2,footway=1.7,path=1.7);_had=unary_union(_old).buffer(.4) if _old else Polygon();_un={}
for h,nm,ids,l in _e['rd']:
    if h not in _W: continue
    _un.setdefault('road' if h in('residential','unclassified','service','living_street') else 'track' if h=='track' else 'path',[]).append(LineString(np.array(l).reshape(-1,2)).buffer(_W[h]/2,cap_style=1))
_un={k:unary_union(v).intersection(_ez) for k,v in _un.items()};_rd=_un['road'].buffer(2).buffer(-2).difference(_had);_al=unary_union([_rd,_had])
_lay=[('road',_rd),('track',_un.get('track',Polygon()).difference(_al.buffer(.1)))];_tk=unary_union([_al,_lay[1][1]]);_lay.append(('path',_un.get('path',Polygon()).difference(_tk.buffer(.1)).difference(_ib)))
_hs=unary_union([p.buffer(17) for (kd,lv,red,P),p in zip(_e['b'],_in) if kd!='industrial' and 38<=p.area<520]).buffer(-5).buffer(12).buffer(-12)
_lay.append(('garden',_hs.difference(unary_union([_tk,_lay[2][1],_ib]).buffer(.15)).buffer(-.2)))
_hl=unary_union([p.buffer(16) for (kd,lv,red,P),p in zip(_e['b'],_in) if kd=='industrial' or p.area>=520]).buffer(-6)
_lay.append(('court',_hl.difference(unary_union([_tk,_hs,_ib]).buffer(.2))))
for k_,nm,l in _e['lu']:
    if k_=='pitch': _lay.append(('pitch',_PG(l)))
    if k_=='swimming_pool': _lay.append(('pool',_PG(l)))
for nm,G_ in _lay:
    if G_.is_empty: continue
    for (i,j),t in T.items():
        bx=box(i*S,j*S,i*S+S,j*S+S)
        if not G_.intersects(bx): continue
        vs=[];ix=[];M={};q0=G_.intersection(bx)
        for a in range(16):
            for b_ in range(16):
                q=q0.intersection(box(i*S+a*20,j*S+b_*20,i*S+a*20+20,j*S+b_*20+20))
                for p in getattr(q,'geoms',[q]):
                    if p.geom_type!='Polygon' or p.area<.1: continue
                    for tr in _cdt(p.simplify(.08)).geoms:
                        if tr.area<.02: continue
                        c=list(tr.exterior.coords)[:3]
                        if (c[1][0]-c[0][0])*(c[2][1]-c[0][1])-(c[2][0]-c[0][0])*(c[1][1]-c[0][1])<0: c=c[::-1]
                        for x,y in c:
                            kk=(round((x-i*S)*10),round((y-j*S)*10))
                            if kk not in M: M[kk]=len(vs)//2;vs.extend(kk)
                            ix.append(M[kk])
        if ix: t['g'].append([nm,vs,ix]);_ce[nm]+=len(ix)//3
# trees where the picture shows a crown
for x,y,k,s_ in _e['t']:
    if _tile(x,y) is None: continue
    if _al.distance(Point(x,y))<.9 or _ib.distance(Point(x,y))<.6: continue
    tree(x,y,k,s_);_ce['trees']+=1
# the streets join the net, so one can drive in and be guided there
_nd={};_K=[(n[0]/10,n[1]/10) for n in C['nodes']]
def _node(ref,p):
    if ref in _nd: return _nd[ref]
    b=min(range(len(_K)),key=lambda q:math.dist(_K[q],p))
    if math.dist(_K[b],p)>3.5: _K.append(p);C['nodes'].append([round(p[0]*10),round(p[1]*10),0]);b=len(_K)-1
    _nd[ref]=b;return b
_use=collections.Counter(a for h,_,ids,_l in _e['rd'] if h in('residential','unclassified') for a in ids)
_exl=unary_union([LineString(np.array(e[4],float).reshape(-1,2)/10) for e in C['edges'] if len(e[4])>3 and -2600<e[4][0]/10<-1600 and -2100<e[4][1]/10<-700]).buffer(2.5)
for h,nm,ids,l in _e['rd']:
    if h not in('residential','unclassified'): continue
    P=list(map(tuple,np.array(l).reshape(-1,2)))
    if LineString(P).intersection(_exl).length>.6*LineString(P).length: continue
    s0=0
    for q in range(1,len(P)):
        if q==len(P)-1 or _use[ids[q]]>1:
            a,b=_node(ids[s0],P[s0]),_node(ids[q],P[q])
            if a!=b and math.dist(P[s0],P[q])>1: C['edges'].append([a,b,0,0,[round(v*10) for p in P[s0:q+1] for v in p]]);_ce['edges']+=1
            s0=q
if not any('עינת' in h[0] for h in C['hoods']): C['hoods'].append(['קיבוץ עינת',-2200,-1480,[-2480,-1130,-1950,-1130,-1700,-1400,-1900,-1800,-2300,-1850,-2480,-1500,-2480,-1130]])
print('einat',dict(_ce),'no tile',_miss)
for q in C['tiles']:
    if (q[0],q[1]) in((-7,-5),(-7,-6),(-8,-5),(-8,-6),(-6,-5),(-6,-6)): q[2:4]=[len(T[q[0],q[1]]['b']),len(T[q[0],q[1]]['b'])]

# the lookouts: where the ground falls away, the trees before one do not stand over the horizon
_h=json.load(open('base25/height1.json'));_z=np.array(_h['d'],float).reshape(_h['h'],_h['w']);_z[1:,0]=np.cumsum(_z[:,0])[1:];_z=np.cumsum(_z,1)/10
_zz=lambda x,y:_z[min(_h['h']-1,max(0,round((y+2560)/20))),min(_h['w']-1,max(0,round((x+2560)/20)))]
_lk=collections.Counter()
for nm,X,Y,up in (('פסגות אפק',1855,-1055,2),('חורבת דיר',1815,306,2),('מגדל צדק',-484,-1704,8)):
    e=_zz(X,Y)+up;open_={a for a in range(0,360,10) if _zz(X+220*math.sin(math.radians(a)),Y+220*math.cos(math.radians(a)))<e-up-7}
    print('lookout',nm,round(e-up),'m, open to',sorted(open_))
    for (i,j),t in T.items():
        if not box(i*S,j*S,i*S+S,j*S+S).intersects(Point(X,Y).buffer(190)): continue
        o=[]
        for q in t['t']:
            x,y=i*S+q[0]/10,j*S+q[1]/10;D_=math.dist((x,y),(X,Y));a=round(math.degrees(math.atan2(x-X,y-Y))/10)*10%360
            if D_<190 and a in open_ and q[2] in(0,1,2,3,8):
                m=(e-D_*.03-_zz(x,y))/(8.4 if q[2]!=3 else 11)
                if q[3]/100>m:
                    _lk[nm]+=1
                    if m<.35: continue
                    q[3]=round(m*100)
            o.append(q)
        t['t']=o
        if nm!='פסגות אפק': continue
        for key in 'fs':                    # the guessed hedge round the hill would close the view
            o=[]
            for l in t[key]:
                R=[]
                for q in range(0,len(l),2):
                    if math.dist((i*S+l[q]/10,j*S+l[q+1]/10),(X,Y))<62:
                        if len(R)>3:o.append(R)
                        R=[];_lk['hedge']+=1
                    else: R+=[l[q],l[q+1]]
                if len(R)>3:o.append(R)
            t[key]=o
print('lookout trees',dict(_lk))
