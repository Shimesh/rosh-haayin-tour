# 5.8: Tapuach 4 and the stepped path to Etrog street, after the owner's own photographs of 26 Dec 2026 and the aerial picture
_az=Polygon([(-105.5,-160),(-104.3,-166),(-101.5,-174.5),(-103.2,-175),(-101.3,-183),(-97.5,-186),(-94.5,-191.5),(-88,-188.2),(-82,-183.6),(-76,-182.2),(-76,-175),(-78.6,-172),(-78.8,-160),(-80.8,-148.8),(-86,-149),(-98,-157),(-104,-155.5),(-109,-153.2),(-110,-156)]).buffer(0);_n=[0,0,0]
from shapely.affinity import translate as _tl
_az=_tl(_az,-1.9,3.7).buffer(.3)
for (i,j),t in T.items():
    if not _az.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    k=len(t['b']);t['b']=[b for b in t['b'] if math.dist((np.array(b[2]).reshape(-1,2)/10+[i*S,j*S]).mean(0),(-90.6,-165.1))>3];_n[0]+=k-len(t['b'])
    k=len(t['t']);t['t']=[q for q in t['t'] if not _az.contains(Point(i*S+q[0]/10,j*S+q[1]/10))];_n[1]+=k-len(t['t'])
    t['c']=[q for q in t['c'] if not _az.contains(Point(i*S+q[0]/10,j*S+q[1]/10))]
    t['u']=[q for q in t.get('u',[]) if not _az.contains(Point(i*S+q[0]/10,j*S+q[1]/10))]
    for q in t.get('h',[]):
        if q[3]==4 and math.dist((i*S+q[0]/10,j*S+q[1]/10),(-84.9,-171.8))<3: q[0],q[1],q[2]=round((-83.9-i*S)*10),round((-172.92-j*S)*10),-157
    for key in 'fs':
        o=[]
        for l in t[key]:
            R=[]
            for q in range(0,len(l),2):
                if _az.buffer(.6).contains(Point(i*S+l[q]/10,j*S+l[q+1]/10)):
                    if len(R)>3:o.append(R)
                    R=[];_n[2]+=1
                else: R+=[l[q],l[q+1]]
            if len(R)>3:o.append(R)
        t[key]=o
for x,y,k,s_ in ((-78.2,-177.6,1,1.2),(-77,-176.2,1,1.15),(-87.4,-181.3,4,1.75),(-85.2,-181.9,4,1.9),(-83.2,-181,4,1.7),(-98.9,-182,1,.62),(-99.9,-180.1,1,.66),(-100.7,-178,1,.7),(-101.6,-176,1,.68),(-102.4,-173.6,1,.72),(-103.3,-171.2,1,.66),(-89.2,-178.2,4,.75),(-85.4,-178.1,4,.7),(-83.5,-149.4,8,.95),(-78.7,-157,0,1.1),(-78.9,-166.5,2,.55),(-101.6,-155.2,4,1.6),(-97.6,-153.2,4,1.5),(-93.6,-156.6,2,.95),(-89.6,-151.2,4,.9),(-103.5,-106,1,1.15),(-101.2,-104.5,1,1.25),(-99,-105.5,1,1.1),(-97,-103.5,1,1.3),(-94.6,-186.6,5,.8),(-93.4,-184.2,4,.62),(-88.9,-180.6,7,.7),(-82.2,-179.9,7,.75)): tree(x-1.9,y+3.7,k,s_)
_i,_j=math.floor(-95.5/S),math.floor(-176.1/S);T[_i,_j]['c'].append([round((-95.5-_i*S)*10),round((-176.1-_j*S)*10),165]);
for q in C['sq']:                       # the pole of the electric company stands west of the drive, by the lamp
    for k in range(0,len(q),2):
        if math.dist(q[k:k+2],(-87,-181))<9: print('pole',q[k:k+2]);q[k:k+2]=[-98.9,-179.8]
for (i,j),t in T.items():
    if not _az.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    o=[]
    for l in t.get('k',[]):
        R=[l[0]]
        for q in range(1,len(l),2):
            if _az.contains(Point(i*S+l[q]/10,j*S+l[q+1]/10)):
                if len(R)>4:o.append(R)
                R=[l[0]]
            else: R+=[l[q],l[q+1]]
        if len(R)>4:o.append(R)
    t['k']=o
_wz=unary_union([Polygon([(-96.4,-177.3),(-91,-177.3),(-90.8,-181),(-86,-185.6),(-91,-191),(-92.6,-186.5),(-95.2,-182.6)]),Polygon([(-90.7,-177.4),(-81.6,-177.4),(-81.7,-181),(-83.2,-182.6),(-86.4,-183.4),(-89.6,-181.6)]),Polygon([(-95.6,-183.4),(-93.1,-184.6),(-91.9,-187.6),(-92.6,-190),(-94.6,-188.6),(-95.7,-186)]),LineString([(-93.4,-191.4),(-95.9,-188),(-96.6,-184),(-97.9,-180.6),(-104,-162.3),(-107.4,-154)]).buffer(1.4)]);_wz=_tl(_wz,-1.9,3.7)
_w=0
for (i,j),t in T.items():
    if not _wz.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    for e in t['g']:
        if e[0] not in('walk','walkg'): continue
        V=np.array(e[1],float).reshape(-1,2)/10+[i*S,j*S];I=np.array(e[2]).reshape(-1,3);o=[]
        for a in I:
            P_=Polygon(V[a])
            if P_.is_valid and P_.area>0 and P_.intersection(_wz).area>.45*P_.area: _w+=1
            else: o+=a.tolist()
        e[2]=o
    t['g']=[e for e in t['g'] if e[2]]
_lo=[]
# the ground between the hedge and the first roof to the north: only what the photographs from the yard show stays there
for (i,j),t in T.items():
    if not box(i*S,j*S,i*S+S,j*S+S).intersects(Point(-110,-120).buffer(75)): continue
    t['t']=[q for q in t['t'] if math.dist((i*S+q[0]/10,j*S+q[1]/10),(-146,-97))>4.5]
    for q in t['t']:
        x,y=i*S+q[0]/10+97.5,j*S+q[1]/10+168.5;D_=math.hypot(x,y);b_=math.degrees(math.atan2(x,y))
        if 11<D_<120 and -72<b_<0 and q[2] in(0,1,3,8): _lo.append((q,(x-97.5,y-168.5),D_))
import numpy as _np
_h=json.load(open('base25/height1.json'));_z=_np.array(_h['d'],float).reshape(_h['h'],_h['w']);_z[1:,0]=_np.cumsum(_z[:,0])[1:];_z=_np.cumsum(_z,1)/10
for q,(x,y),D_ in _lo:                 # from the yard one sees over them, down to the plain
    g_=_z[int(round((y+2560)/20)),int(round((x+2560)/20))];m_=max(.45,(80.9-D_*.03-g_)/8.4)
    if q[3]/100>m_: _n.append(0);q[3]=round(m_*100)
print('tapuach 4 lowered trees',len(_n)-3,'of',len(_lo));_n=_n[:3]
print('tapuach 4',_n,'pavement pieces',_w)

for (i,j),t in T.items():
    for q in t.get('l',[]):
        if math.dist((i*S+q[0]/10,j*S+q[1]/10),(-97,-182.6))<1: q[0],q[1]=round((-98.3-i*S)*10),round((-180.4-j*S)*10)
