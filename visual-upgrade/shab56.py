# 5.6: Shabazi opposite the museum and its eastern part, after Street View (2012), the 2026 aerial photograph and Google's satellite picture
from shapely.geometry import Point,Polygon,LineString,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
_J=json.load(open('src2/shab56.json'));_nz=unary_union([Polygon(p).buffer(0) for p in _J['zone']+_J['band']])
_c=[0,0,0,0]
# the houses first: the tower at no. 155 stands on two floors of shops; it had been drawn as one low block
def _put(typ,fl,P,extra):
    cx=sum(p[0] for p in P)/len(P);cy=sum(p[1] for p in P)/len(P);i,j=math.floor(cx/S),math.floor(cy/S);b=[typ,fl,[v for x,y in P for v in (round((x-i*S)*10),round((y-j*S)*10))],[round((P[0][0]+P[1][0])/2*10-i*S*10),round((P[0][1]+P[1][1])/2*10-j*S*10)],*extra];T[i,j]['b'].append(b)
_ho=[]
for (i,j),t in T.items():
    o=[]
    for b in t['b']:
        q=np.array(b[2]).reshape(-1,2)/10+[i*S,j*S];c=q.mean(0)
        if b[0]=='pub' and math.dist(c,(-518,-1030))<25: _c[0]+=1;continue
        if b[0]=='house' and math.dist(c,(-887,-958))<5: _c[0]+=1;_or=q.tolist();continue
        if b[0]=='mall' and math.dist(c,(-943,-882))<8: b[0]='house';b[1]=2;b[3:]=[b[3],None,0,0,21]
        o.append(b);_ho.append(Polygon(q))
    t['b']=o
_put('mall',2,[(-528,-1040),(-505,-1017),(-488,-1034),(-494,-1050),(-499,-1065),(-508,-1069),(-522,-1061)],[None,0])
_put('apt',12,[(-506,-1060),(-517.5,-1045.5),(-505,-1028.5),(-493.5,-1043)],[None,0])
# walls, hedges and trees that had been guessed along these stretches go; what the pictures show comes
for (i,j),t in T.items():
    if not _nz.intersects(box(i*S,j*S,i*S+S,j*S+S)): continue
    n=len(t['t']);t['t']=[q for q in t['t'] if not _nz.contains(Point(i*S+q[0]/10,j*S+q[1]/10))];_c[1]+=n-len(t['t'])
    for key in 'fs':
        o=[]
        for l in t[key]:
            R=[]
            for q in range(0,len(l),2):
                if _nz.contains(Point(i*S+l[q]/10,j*S+l[q+1]/10)):
                    if len(R)>3:o.append(R)
                    R=[];_c[2]+=1
                else: R+=[l[q],l[q+1]]
            if len(R)>3:o.append(R)
        t[key]=o
_ht6=STRtree(_ho)
for x,y,k,s_ in _J['trees']:
    p=Point(x,y)
    if any(_ho[q].distance(p)<.8 for q in _ht6.query(p.buffer(2))): print('tree in a house',x,y);continue
    tree(x,y,k,s_);_c[3]+=1
for key,rows in _J['rows'].items():
    nm,n_=key.split('|');l_=[l for l in [s for s in C['streets'] if s[0]==nm][0][1:] if len(l)>3][int(n_)];C['hs'].append([[v/10 for v in l_],rows])
# the cars in front of the tower and along its brick drive
for y in np.arange(-1042,-1098,-2.9):
    i,j=math.floor(-487.6/S),math.floor(y/S);T[i,j]['c'].append([round((-487.6-i*S)*10),round((y-j*S)*10),0])
for k in range(8):
    x,y=-535+k*3.05,-1077.5-k*1.35;i,j=math.floor(x/S),math.floor(y/S);T[i,j]['c'].append([round((x-i*S)*10),round((y-j*S)*10),115])
print('shabazi: houses',_c[0],'trees off',_c[1],'fence points off',_c[2],'trees',_c[3])
_pb=Polygon([(-530,-1040),(-505,-1015),(-486,-1034),(-492,-1050),(-497,-1066),(-508,-1071),(-524,-1062)])
for (i,j),t in T.items():
    if _pb.intersects(box(i*S,j*S,i*S+S,j*S+S)): t['t']=[q for q in t['t'] if not _pb.contains(Point(i*S+q[0]/10,j*S+q[1]/10))]
