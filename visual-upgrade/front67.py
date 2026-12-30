# 6.7: every shop can be reached from the pavement. Where a guessed fence or wall ran across the way to a shop front it is opened, and the ground in front is paved.
# Shabazi 185-187 (Psagot Afek) after the 2026 aerial photograph: paving, not gardens, along the row of shops. Boutique Central is a cafe there, not a centre.
from shapely.geometry import Polygon,Point,LineString,box
from shapely.strtree import STRtree
_W=[]
for (i,j),d in T.items():
    for e in d['g']:
        if e[0] in('walk','walkg','road','lane','laneb','path','court'):
            V=np.array(e[1],float).reshape(-1,2)/10+[i*S,j*S];_W+=[Polygon(V[a]) for a in np.array(e[2]).reshape(-1,3)]
_wt=STRtree(_W);_F=[(ij,k,LineString([(ij[0]*S+l[q]/10,ij[1]*S+l[q+1]/10) for q in range(0,len(l)-1,2)])) for ij,d in T.items() for k in 'fs' for l in d[k] if len(l)>3];_ft=STRtree([f[2] for f in _F])
_ways=[];C['fp']=[]
for (i,j),d in T.items():
    for o in d.get('o',[]):
        x,y=i*S+o[0]/10,j*S+o[1]/10;a=o[2]/100;n=(math.cos(a),math.sin(a));w=min(4.5,o[3]/10-.6)
        if o[4]=='בית העלמין': continue
        r=next((r for r in np.arange(1,18,.5) if len(_wt.query(Point(x+n[0]*r,y+n[1]*r),'intersects'))),None)
        if r is None: continue
        l=LineString([(x+n[0]*.5,y+n[1]*.5),(x+n[0]*(r+.4),y+n[1]*(r+.4))])
        if len(_ft.query(l,'intersects')): _ways.append(l.buffer(w/2,cap_style='flat'));C['fp'].append([round(v,2) for v in (x+n[0]*.1,y+n[1]*.1,n[0],n[1],r+.3,w)])
_row=[[(420,-1279.2),(420,-1261),(427.9,-1261),(427.9,-1267.9),(459.4,-1267.9),(459.4,-1279.2)],[(463.4,-1279.2),(463.4,-1267.9),(492.1,-1267.9),(492.1,-1244.5),(497.4,-1244.5),(497.9,-1262),(495,-1276.6),(487.2,-1279.2)]]
C['fr']=[[v for p in r for v in p] for r in _row];_cut=unary_union(_ways+[Polygon(r).buffer(1.2) for r in _row]);_n7=[0,0]
for (i,j),d in T.items():
    if not _cut.intersects(box(i*S-2,j*S-2,i*S+S+2,j*S+S+2)): continue
    for k in 'fs':
        o=[]
        for l in d[k]:
            if len(l)<4: o.append(l);continue
            L_=LineString([(i*S+l[q]/10,j*S+l[q+1]/10) for q in range(0,len(l)-1,2)])
            if not L_.intersects(_cut): o.append(l);continue
            _n7[0]+=1;D=L_.difference(_cut)
            for g_ in getattr(D,'geoms',[D]):
                if g_.length>.5: o.append([round(v) for p in g_.coords for v in ((p[0]-i*S)*10,(p[1]-j*S)*10)])
        d[k]=o
    m=len(d['t']);d['t']=[q for q in d['t'] if not _cut.contains(Point(i*S+q[0]/10,j*S+q[1]/10))];_n7[1]+=m-len(d['t'])
for x in (424,434,444,454,468,478): tree(x,-1278.2,0,.8)
C['more']=[m for m in C['more'] if m[0]!='בוטיק סנטרל, פסגות אפק'];print('6.7 fronts opened',len(C['fp']),'fences cut, bushes out',_n7)
