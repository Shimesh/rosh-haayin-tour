# 7.4: Shabazi (old part) after the 2026 aerial picture and Street View, the main entrance on road 444, the fire station lot (modelled in places74.js)
from shapely.geometry import Polygon as _P4,Point as _Q4,LineString as _L4,box as _B4
from shapely.ops import unary_union as _u4
import math as _m
_tw=[dict(pod=[(-1937.1,293.3),(-1905.7,246.2),(-1925.6,233.4),(-1946.6,268.6),(-1957.8,277.2)],tow=[(-1947.2,268.9),(-1927.8,239.4),(-1948,228.6),(-1967,256.5)]),
     dict(pod=[(-1900.5,238.9),(-1876.4,203.1),(-1893.4,196.4),(-1915.4,221.8),(-1916.9,228.4)],tow=[(-1915.6,221.8),(-1897.4,196.2),(-1916.9,182.9),(-1934.8,207.8)])]
FSL=[(-1956,-233.5),(-1912,-202.5),(-1887.5,-206.5),(-1871.5,-225),(-1876,-229.5),(-1901.5,-246),(-1935,-265.5)]      # the station's lot
_rub=[(-1980.6,-251),(-1957,-233.5),(-1935.5,-265.5),(-1938,-268.5),(-1951.5,-275),(-1961,-276)]                       # the empty lot beside it
_scu=[(-2072.5,-306),(-2066,-300),(-2034,-300),(-2027,-309),(-2027,-318),(-2031,-324.5),(-2041,-326),(-2054,-324.5),(-2064,-318)]
_cor=[(-1972.5,-328.5),(-1949,-307),(-1938,-319),(-1961.7,-340.5)]
_prk=[(-1933,-300.5),(-1878,-264.5),(-1872,-272),(-1880,-285),(-1898,-301),(-1920,-320.5)]
_lot=_P4(FSL);_c4={}
_n=lambda k,v:_c4.__setitem__(k,_c4.get(k,0)+v)
_old=[_P4(t['pod']).union(_P4(t['tow'])).buffer(1) for t in _tw];_clr=_u4([_lot.buffer(1),_P4(_rub).buffer(.5)]);_trz=_u4([_lot.buffer(.8),_P4(_rub),_P4(_scu),_P4(_cor).buffer(1),*_old]);_gnd=_u4([_lot,_P4(_rub),_P4(_scu)])
def _bput(typ,fl,P,extra):
    cx=sum(p[0] for p in P)/len(P);cy=sum(p[1] for p in P)/len(P);i,j=_m.floor(cx/S),_m.floor(cy/S)
    T[i,j]['b'].append([typ,fl,[v for x,y in P for v in (round((x-i*S)*10),round((y-j*S)*10))],[round((P[0][0]+P[1][0])/2*10-i*S*10),round((P[0][1]+P[1][1])/2*10-j*S*10)],*extra])
_l6=max((l for st in C['streets'] if st[0]=='הרב שלום שבזי' for l in st[1:] if len(l)>3 and abs(l[0]/10+1645)<3 and abs(l[-2]/10+1049)<8),key=len)
_shl=_L4([(-1979,369)]+[(l_x,l_y) for l_x,l_y in zip([v/10 for v in _l6[0::2]],[v/10 for v in _l6[1::2]])])
for (i,j),d in T.items():
    bx=_B4(i*S,j*S,i*S+S,j*S+S);near=_shl.distance(bx)<20
    if not(_trz.intersects(bx) or near): continue
    XY=lambda q:_Q4(i*S+q[0]/10,j*S+q[1]/10)
    o=[]
    for b in d['b']:
        q=np.array(b[2]).reshape(-1,2)/10+[i*S,j*S];p=_Q4(*q.mean(0))
        if (b[0]=='pub' and b[1]==5 and any(z.buffer(8).contains(p) for z in _old)) or _clr.contains(p) or (b[0]=='apt' and b[1]==1 and _P4(_cor).contains(p)): _n('houses out',1);continue
        o.append(b)
    d['b']=o
    if _trz.intersects(bx):
        m=len(d['t']);d['t']=[q for q in d['t'] if not _trz.contains(XY(q))];_n('trees out',m-len(d['t']))
        for k in 'uco':
            m=len(d.get(k,[]));d[k]=[q for q in d.get(k,[]) if not(isinstance(q[0],(int,float)) and (_trz.buffer(3) if k=='o' else _trz).contains(XY(q)))];_n(k+' out',m-len(d[k]))
        fz=_u4([_lot.buffer(3.5),_P4(_rub).buffer(3),_P4(_scu),_P4(_cor).buffer(.5)])
        for key in 'fs':
            o=[]
            for l in d[key]:
                R=[]
                for q in range(0,len(l),2):
                    if fz.contains(_Q4(i*S+l[q]/10,j*S+l[q+1]/10)):
                        if len(R)>3:o.append(R)
                        R=[];_n('fence points',1)
                    else: R+=[l[q],l[q+1]]
                if len(R)>3:o.append(R)
            d[key]=o
        # the generic yards under the station, the empty lot and the garden of the sculpture
        z_=_gnd.intersection(bx);G_=d['g'];d['g']=[]
        for g_ in G_:
            if g_[0] in('road','lane','laneb','walk','walkg') or z_.is_empty: d['g'].append(g_);continue
            V=np.array(g_[1],float).reshape(-1,2)/10+[i*S,j*S];keep=[];hit=0
            for a in np.array(g_[2]).reshape(-1,3):
                t=_P4(V[a])
                if t.is_valid and t.area>.01 and t.intersects(z_): hit=1;r_=t.difference(z_);keep+=[q for q in getattr(r_,'geoms',[r_]) if q.geom_type=='Polygon' and q.area>.02]
                else: keep.append(t)
            if not hit: d['g'].append(g_);continue
            class _m4: geoms=[k for k in keep if k.is_valid]
            _put7(d,g_[0],_m4,i,j) if '_put7' in globals() else _put(d,g_[0],_m4,i,j)
            _n('ground cut',1)
    # grey pavement south of Shmuel Hanavi, as in the pictures
    if near:
        o=[]
        for g_ in d['g']:
            if g_[0]!='walk': o.append(g_);continue
            V=np.array(g_[1],float).reshape(-1,2)/10+[i*S,j*S];A=[];B=[]
            for a in np.array(g_[2]).reshape(-1,3).tolist():
                p=_Q4(*V[a].mean(0));e=_shl.distance(p);s_=_shl.project(p);(B if e<13 and 645<s_<1500 else A).extend(a)
            if A: o.append(['walk',g_[1],A])
            if B: o.append(['walkg',g_[1],B]);_n('grey triangles',len(B)//3)
        d['g']=o
        for q in d['l']:
            p=XY(q)
            if _shl.distance(p)<15 and 25<_shl.project(p)<640 and (len(q)<4 or q[3]==0): q[:]=[*q[:3],1];_n('blue lamps',1)
for t_ in _tw: _bput('mall',1,t_['pod'],[None,0]);_bput('apt',10,t_['tow'],[None,0])
# the shops of the two buildings, in the order seen on the map
def _shop(A,B,k,w,name,kind,z):
    x=A[0]+(B[0]-A[0])*k;y=A[1]+(B[1]-A[1])*k;i,j=_m.floor(x/S),_m.floor(y/S);T[i,j].setdefault('o',[]).append([round((x-i*S)*10),round((y-j*S)*10),59,round(w*10),name,kind,z])
_a,_b=_tw[0]['pod'][:2];_shop(_a,_b,.27,12,'סופר-פארם',0,0);_shop(_a,_b,.72,6,'גולדה',1,1);_shop(_a,_b,.9,5.2,'קליית יבגי',0,1)
_a,_b=_tw[1]['pod'][:2];_shop(_a,_b,.2,7,'זול סטוק',0,1)
# date palms and bushes on the narrow median
_P=lambda s:(-1976+.574*s,369-.819*s);C['md74']=[]
for a,b in((92,156),(171,222)):
    C['md74'].append([*_P(a),*_P(b)]);s_=a+4
    while s_<b-2: tree(*_P(s_),2,.92+.16*random.random());s_+=11.5
# red diamonds in the grey pavement: middle of the pavement, both sides
C['sd']=[];_wg=[]
for (i,j),d in T.items():
    if _shl.distance(_B4(i*S,j*S,i*S+S,j*S+S))<20:
        for g_ in d['g']:
            if g_[0]=='walkg':
                V=np.array(g_[1],float).reshape(-1,2)/10+[i*S,j*S];_wg+=[_P4(V[a]) for a in np.array(g_[2]).reshape(-1,3)]
_wg=_u4([w.buffer(.02) for w in _wg if w.is_valid and _shl.distance(w)<14])
_bh=_u4([_P4([(b[2][q]/10+i*S,b[2][q+1]/10+j*S) for q in range(0,len(b[2]),2)]).buffer(.3) for (i,j),t in T.items() if _shl.distance(_B4(i*S,j*S,i*S+S,j*S+S))<20 for b in t['b'] if len(b[2])>5])
for k in range(int((1495-655)/7)):
    s_=655+k*7;p=_shl.interpolate(s_);q=_shl.interpolate(s_+.5);tx,ty=(q.x-p.x)/.5,(q.y-p.y)/.5
    for sd in(-1,1):
        r_=_L4([(p.x-ty*sd*2,p.y+tx*sd*2),(p.x-ty*sd*13,p.y+tx*sd*13)]).intersection(_wg);r_=max(getattr(r_,'geoms',[r_]),key=lambda e:e.length,default=None)
        if r_ is None or r_.length<1.7: continue
        c_=r_.interpolate(.5,normalized=True)
        if not _wg.contains(c_.buffer(.72)): continue
        C['sd'].append([round(c_.x,1),round(c_.y,1),round(_m.atan2(ty,tx),2)])
# the car park across the boulevard, trees of the entrance
for x,y,a in [(-1922.5,-296.5,-20),(-1919.8,-294.8,-20),(-1911,-289,-20),(-1908.2,-287.2,-20),(-1897,-280,-20),(-1894.2,-278.2,-20),(-1888.6,-274.6,-20),(-1912.6,-307.5,60),(-1905.6,-300.6,60),(-1903.3,-298.4,60),(-1888.5,-286,60)]:
    i,j=_m.floor(x/S),_m.floor(y/S);T[i,j]['c'].append([round((x-i*S)*10),round((y-j*S)*10),a])
for x,y,k,s_ in [(-2064.6,-309.3,2,1.0),(-2031.5,-309.5,2,1.05),(-2035.5,-302.6,2,.9),(-2046,-302,2,.95),(-1935.6,-262.6,0,.8),(-1882.5,-228.5,0,.75),(-1891,-222.5,0,.8),(-1899.6,-243,0,.55)]: tree(x,y,k,s_)
_out=[(-1957,-339.5),(-1947,-331.5)]
C['more']+=[['תחנת כבאות והצלה ראש העין',-1922,-235,'place','שדרות שלמה המלך'],['סופר-פארם שבזי',-1929,282,'health','הרב שלום שבזי']] if not any(m[0].startswith('סופר-פארם') and abs(m[1]+1929)<40 for m in C['more']) else [['תחנת כבאות והצלה ראש העין',-1922,-235,'place','שדרות שלמה המלך']]
print('7.4 Shabazi and the entrance:',_c4,'diamonds',len(C['sd']))
