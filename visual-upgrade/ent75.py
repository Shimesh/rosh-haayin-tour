# 7.5: the other entrances. Satellite and aerial pictures of 2026, Street View 2012-2022
_c5={};_n5=lambda k,v=1:_c5.__setitem__(k,_c5.get(k,0)+v)
def _st5(nm,f=lambda x,y:True):
    o=[]
    for s in C['streets']:
        if s[0]==nm:
            for l in s[1:]:
                if len(l)>3:
                    R=[]
                    for q in range(0,len(l),2):
                        p=(l[q]/10,l[q+1]/10)
                        if f(*p): R.append(p)
                        else:
                            if len(R)>1:o.append(_L4(R))
                            R=[]
                    if len(R)>1:o.append(_L4(R))
    return o
_bg=_st5('שדרות בן גוריון',lambda x,y:x<-170) or _st5('בן גוריון',lambda x,y:x<-170) or _st5('דוד בן גוריון',lambda x,y:x<-170)
_as=_st5('אריאל שרון');_kg=_st5('קיבוץ גלויות',lambda x,y:-460<x<190);_dk=_st5('הדקלים',lambda x,y:x>-420)
print('7.5 streets',len(_bg),len(_as),len(_kg),len(_dk),[s[0] for s in C['streets'] if 'גוריון' in s[0] or 'גלויות' in s[0]])
FAC=[(-26.5,1130),(6.3,1166.4),(30.8,1144.3),(-2,1107.9)]
_o5=(-6.3+0,0)
_sq=lambda px,py:(3.8+(px-300)*.2523,1131.3-(py-450)*.2523)
FWL=[_sq(*p) for p in((262,262),(330,268),(395,318),(442,378),(440,428),(402,492),(355,560),(312,592),(262,592),(205,560),(150,500),(100,420),(88,362),(118,282),(200,262))]
_sa=lambda px,py:(-2137.3+(px-700)*.505,1541+(400-py)*.505)
PK=[_sa(*p) for p in((330,222),(425,238),(600,300),(770,350),(800,395),(798,500),(745,498),(600,462),(480,455),(350,440),(262,455),(290,330))]
PIT=[(-2025.7,1479.1),(-1968.9,1517.2),(-1908.8,1428.1),(-1966.3,1390.2)];SND=[(-2101.5,1532),(-2087,1531),(-2087.5,1512),(-2101.5,1512)];TRB=[(-2014,1449.5),(-2008,1453.3),(-1991.6,1426.8),(-1998,1423)]
_pl=lambda px,py:(-940+px*.22,-1430-py*.22)
LOTP=[_pl(*p) for p in((278,40),(596,106),(583,178),(558,176),(543,245),(523,300),(486,352),(528,394),(470,470),(365,572),(260,645),(130,650),(80,690),(187,97),(262,108))]
LNS=[_L4([_pl(*p) for p in l]) for l in(((275,72),(580,138)),((215,135),(520,203)),((205,218),(478,282)),((195,297),(340,322),(440,375)),((180,377),(330,405),(465,500)),((165,455),(290,480),(360,525)),((145,530),(250,555),(310,585)),((130,608),(245,637)))]
_drv=_u4([_L4([_pl(215,135),_pl(130,608)]),_L4([_pl(522,130),_pl(505,240),_pl(430,370)]),_L4([_pl(440,375),_pl(465,405),_pl(250,637)])]).buffer(3.1)
_pk=_P4(PK);_pond=_Q4(-2282,1548);_clr5=_u4([_P4(FWL).buffer(.6),_P4(PIT).buffer(1.5),_P4(SND).buffer(.6),_P4(TRB).buffer(1),_P4(LOTP).buffer(-.5)])
_pkg=_u4([_pk.difference(_P4([(q[0],q[1]) for q in zip(C['water']['lake'][1][1::2],C['water']['lake'][1][2::2])]).buffer(1)),_P4(FWL).buffer(16).difference(_P4(FWL))])
def _dist(L,p): return min((l.distance(p) for l in L),default=1e9)
def _side(L,p):
    l=min(L,key=lambda l:l.distance(p));s=l.project(p);a=l.interpolate(max(0,s-1));b=l.interpolate(min(l.length,s+1));return (b.x-a.x)*(p.y-a.y)-(b.y-a.y)*(p.x-a.x)
_all=_bg+_as+_kg+_dk;_zb=_u4([l.buffer(16) for l in _all]+[_pk,_clr5])
for (i,j),d in T.items():
    bx=_B4(i*S,j*S,i*S+S,j*S+S)
    if _B4(-2480,-330,-2040,0).intersects(bx):
        bz=_B4(-2480,-330,-2058,0);o=[]
        for k in d['k']:
            if k[0] not in(1,2): o.append(k);continue
            c=k[1:];run=None
            for a in range(0,len(c)-3,2):
                y=3 if bz.contains(_Q4(i*S+(c[a]+c[a+2])/20,j*S+(c[a+1]+c[a+3])/20)) else k[0]
                if run is None or run[0]!=y: run=[y,*c[a:a+2]];o.append(run);_n5('black kerbs',y==3)
                run+=c[a+2:a+4]
        d['k']=o
    if not _zb.intersects(bx): continue
    g0=[g_ for g_ in d['g'] if not(g_[0]=='pitch' and _P4(PIT).buffer(6).intersects(_P4([(i*S+g_[1][a]/10,j*S+g_[1][a+1]/10) for a in range(0,len(g_[1]),2)]).convex_hull))];_n5('old pitch',len(d['g'])-len(g0));d['g']=[]
    r_=_pkg.intersection(bx)
    if not r_.is_empty: _put(d,'park',r_,i,j)
    d['g']+=g0
    d['b']=[b for b in d['b'] if not(b[0]=='pub' and b[1]==2 and abs(i*S+sum(b[2][0::2])/len(b[2])*2/10)<8 and abs(j*S+sum(b[2][1::2])/len(b[2])*2/10-1138)<8)]
    o=[]
    for q in d['t']:
        p=_Q4(i*S+q[0]/10,j*S+q[1]/10);k=q[2]
        if _clr5.contains(p): _n5('cleared');continue
        if _pk.contains(p):
            r_=p.distance(_pond)
            if 17<r_<27 and random.random()<.55: q=[q[0],q[1],6,round(70+50*random.random())]
            elif random.random()<.07: q=[q[0],q[1],6,round(60+40*random.random())]
            else: _n5('park trees out');continue
        elif k==2 and _P4(PIT).buffer(14).contains(p): _n5('palms out');continue
        elif k==2:
            if _dist(_dk,p)<13:
                if p.y>min(_dk,key=lambda l:l.distance(p)).interpolate(min(_dk,key=lambda l:l.distance(p)).project(p)).y: _n5('palms out');continue
            elif _dist(_bg+_as+_kg,p)<14:
                e=sorted(l.distance(p) for l in _bg+_as+_kg);mid=len(e)>1 and e[1]<11
                if mid: q=[q[0],q[1],6,round(45+20*random.random())];_n5('median shrubs')
                elif _dist(_kg,p)<14 or random.random()<.45: _n5('palms out');continue
                else: q=[q[0],q[1],4,round(55+25*random.random())];_n5('small trees')
        o.append(q)
    d['t']=o
# bushes between the yard wall and the road of the loop
_rdx=_u4([_P4(np.array(g_[1],float).reshape(-1,2)[a]/10+[i*S,j*S]).buffer(.8) for (i,j),t in T.items() if _B4(i*S,j*S,i*S+S,j*S+S).distance(_P4(FWL))<30 for g_ in t['g'] if g_[0] in('walk','walkg','road','lane','path') for a in np.array(g_[2]).reshape(-1,3)])
_hwx=_u4([_L4([(h[7][a]/10,h[7][a+1]/10) for a in range(0,len(h[7]),3)]).buffer(h[2]/20+2) for h in C['hw'] if len(h[7])>5])
_rg=_P4(FWL).buffer(17).difference(_u4([_P4(FWL).buffer(1.6),_rdx,_hwx]))
for _ in range(420):
    x,y=random.uniform(-70,60),random.uniform(1065,1200)
    if _rg.contains(_Q4(x,y)): tree(x,y,random.choice((4,6,6)),.5+.5*random.random());_n5('bushes')
_pkg=None
# bays of the car park of Migdal Tzedek, islands of trees between the rows
C['bl']=[];_lp=_P4(LOTP).buffer(-.4);_lb=[l.buffer(3) for l in LNS];_cars=[]
for n,l in enumerate(LNS):
    s_=6
    while s_<l.length-3:
        p=l.interpolate(s_);q=l.interpolate(s_+.3);a=math.atan2(q.y-p.y,q.x-p.x)
        for sd in(-1,1):
            nx,ny=-math.sin(a)*sd,math.cos(a)*sd;A=(p.x+nx*3.1,p.y+ny*3.1);B=(p.x+nx*7.9,p.y+ny*7.9);g_=_L4([A,B])
            if not _lp.contains(g_) or _drv.intersects(g_) or any(b.intersects(g_) for m,b in enumerate(_lb) if m!=n): continue
            C['bl'].append([round(v*10) for v in(*A,*B)])
            c=(p.x+math.cos(a)*1.25+nx*5.4,p.y+math.sin(a)*1.25+ny*5.4)
            if random.random()<.09 and _lp.contains(_Q4(*c).buffer(2)) and not _drv.intersects(_Q4(*c).buffer(1.6)): _cars.append((*c,math.degrees(math.atan2(ny,nx))))
        s_+=2.5
for x,y,a in _cars: i,j=math.floor(x/S),math.floor(y/S);T[i,j]['c'].append([round((x-i*S)*10),round((y-j*S)*10),round(a)])
for a,b in zip(LNS,LNS[1:]):
    n=int(min(a.length,b.length)/9)
    for k in range(1,n):
        p=a.interpolate(k*9.);q=b.interpolate(b.project(p));m=_Q4((p.x+q.x)/2,(p.y+q.y)/2)
        if _lp.contains(m) and not _drv.buffer(.8).intersects(m) and p.distance(q)<21: tree(m.x,m.y,4,.6+.25*random.random());_n5('lot trees')
# guard rails behind the pavement: 444 north-east side, Kibbutz Galuyot on the side of the loop
def _rail5(L,sgn,mx=15):
    ext=_u4([_P4(np.array(g_[1],float).reshape(-1,2)[a]/10+[i*S,j*S]).buffer(.03) for (i,j),t in T.items() if _B4(i*S,j*S,i*S+S,j*S+S).distance(L)<25 for g_ in t['g'] if g_[0] in('walk','walkg','road','lane') for a in np.array(g_[2]).reshape(-1,3)])
    R=[];cur=[];pv=None;s_=0
    while s_<L.length:
        p=L.interpolate(s_);q=L.interpolate(min(L.length,s_+1));l=p.distance(q) or 1;n=(-(q.y-p.y)/l*sgn,(q.x-p.x)/l*sgn);r_=_L4([(p.x,p.y),(p.x+n[0]*mx,p.y+n[1]*mx)]).intersection(ext);h=None
        for g_ in getattr(r_,'geoms',[r_]):
            if g_.geom_type=='LineString' and not g_.is_empty and g_.distance(p)<.3: h=max(math.dist((p.x,p.y),c) for c in g_.coords)
        ok=h is not None and h<mx-.3 and (pv is None or abs(h-pv)<1.2)
        if ok: cur.append((p.x+n[0]*(h+.35),p.y+n[1]*(h+.35)))
        else:
            if len(cur)>4:R.append(cur)
            cur=[]
        pv=h if h is not None else pv
        if not ok: pv=None
        s_+=4
    if len(cur)>4:R.append(cur)
    return R
C['gr75']=[]
_ln=_L4([(-2425,-40),(-2407,-61),(-2384.5,-77),(-2361.7,-89),(-2329.8,-108.5),(-2311.6,-120),(-2270,-149),(-2220,-186),(-2150,-243),(-2100,-284)])
for r_ in _rail5(_ln,1): C['gr75'].append([round(v*10) for p in r_ for v in p])
_k0=max(_kg,key=lambda l:l.length)
for l in _kg:
    for r_ in _rail5(l,1 if _side([l],_Q4(20,1125))>0 else -1,9):
        if _L4(r_).distance(_Q4(0,1135))<95: C['gr75'].append([round(v*10) for p in r_ for v in p])
# signals on an arm over the lanes, as at these junctions in the pictures
C['sa']=[[-2330,-135],[-2048,-345],[-66,1160],[-975,-1385]]
print('7.5 entrances:',_c5,'bays',len(C['bl']),'cars',len(_cars),'rails',[len(r)//2 for r in C['gr75']])
