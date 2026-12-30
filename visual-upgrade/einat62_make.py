# reads the 2026 aerial view of Kibbutz Einat: red roofs that the map lacks, the colour of each mapped roof, and the crowns of trees
import cv2,numpy as np,json,math,xml.etree.ElementTree as E
from shapely.geometry import Polygon,Point,LineString,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
R=1.028
def grid():
    W,H=900,1130;out=np.zeros((H,W,3),np.uint8);yy,xx=np.mgrid[:H,:W];X=-2520+xx;Y=-960-yy   # one metre a pixel
    for f,cy in (('/tmp/einN.jpg',-1200),('/tmp/einS.jpg',-1880)):
        im=cv2.imread(f);u=(684.5+(X+2100)/R).astype(np.float32);v=(440-(Y-cy)/R).astype(np.float32);ok=(v>86)&(v<790)&(u>98);s=cv2.remap(im,u,v,cv2.INTER_LINEAR);ok&=(out.sum(2)==0);out[ok]=s[ok]
    return out
A=grid();cv2.imwrite('/tmp/ein.png',A);px=lambda x,y:(int(round(x+2520)),int(round(-960-y)))
r=E.parse('city.osm').getroot();N={n.get('id'):((float(n.get('lon'))-34.9621599)*94304,(float(n.get('lat'))-32.0961997)*110900) for n in r.iter('node')}
B=[];RD=[];LU=[]
for w in r.iter('way'):
    ids=[a.get('ref') for a in w.iter('nd') if a.get('ref') in N];q=[N[a] for a in ids]
    if len(q)<2: continue
    x=sum(p[0] for p in q)/len(q);y=sum(p[1] for p in q)/len(q);t={a.get('k'):a.get('v') for a in w.iter('tag')}
    if 'highway' in t and any(-2500<p[0]<-1690 and -2080<p[1]<-990 for p in q): RD.append((t['highway'],t.get('name',''),ids,q))
    if not(-2500<x<-1690 and -2080<y<-990): continue
    if 'building' in t and len(q)>3: B.append((t,Polygon(q).buffer(0)))
    for k in('landuse','leisure'):
        if k in t and len(q)>3: LU.append((t[k],t.get('name',''),q))
hsv=cv2.cvtColor(A,cv2.COLOR_BGR2HSV).astype(int);b,g,rr=[A[...,i].astype(int) for i in range(3)]
# the picture against the map: shift by which the roofs are brightest
M=np.zeros(A.shape[:2],np.uint8)
for t,p in B: cv2.fillPoly(M,[np.int32([px(*c) for c in p.exterior.coords])],1)
gr=cv2.GaussianBlur((g.astype(np.float32)-(rr+b)/2),(0,0),1);best=min(((gr[40+dy:-40+dy,40+dx:860+dx][M[40:-40,40:860]>0].mean(),dx,dy) for dx in range(-12,13) for dy in range(-12,13)));print('shift',best)
dx,dy=best[1:]
A=np.roll(A,(-dy,-dx),(0,1));b,g,rr=[A[...,i].astype(int) for i in range(3)]
red=((rr-b>26)&(rr-g>14)&(rr>95)).astype(np.uint8)
res=dict(b=[],t=[],rd=[],lu=[])
B=[(t,p) for t,p in B if not (p.area>1500 and p.contains(Point(-2140,-1500)))]
for t,p in B:
    m=np.zeros(M.shape,np.uint8);cv2.fillPoly(m,[np.int32([px(*c) for c in p.exterior.coords])],1);f=red[m>0].mean() if m.any() else 0
    res['b'].append([t['building'],int(t.get('building:levels',0) or 0),round(float(f),2),[round(v,1) for c in list(p.exterior.coords)[:-1] for v in c]])
liv=unary_union([p.buffer(28) for t,p in B if t['building'] in('house','yes')]).buffer(-6);bu=unary_union([p.buffer(1.5) for t,p in B]);rdU=unary_union([LineString(q).buffer(3) for h,_,_,q in RD if h not in('footway','path')])
wk=cv2.GaussianBlur(A,(0,0),.8).astype(int);red2=((wk[...,2]-wk[...,0]>21)&(wk[...,2]-wk[...,1]>12)&(wk[...,2]>84)).astype(np.uint8)
k=cv2.morphologyEx(red2,2,np.ones((3,3),np.uint8));cs,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);n=0
for c in cs:
    a=cv2.contourArea(c)
    if not 45<a<330: continue
    (cx,cy),(w,h),an=cv2.minAreaRect(c)
    if a/(w*h+1)<.55 or min(w,h)<5.5: continue
    P=Polygon([(x-2520,-960-y) for x,y in cv2.boxPoints(((cx,cy),(w+1,h+1),an))])
    if not liv.contains(P.centroid) or P.intersection(bu).area>.08*P.area or P.intersection(rdU).area>2: continue
    res['b'].append(['house',0,1.0,[round(v,1) for c in list(P.exterior.coords)[:-1] for v in c]]);n+=1;bu=bu.union(P.buffer(1.5))
print('mapped',len(B),'roofs added',n)
s=b+g+rr+1;ex=(2*g-rr-b)/s;V=s/3
grn=((ex>.03)&(V<112)|(V<72)&(g>=b-2)).astype(np.uint8);grn=cv2.morphologyEx(grn,2,np.ones((3,3),np.uint8));D=cv2.distanceTransform(grn,2,5);D=cv2.GaussianBlur(D,(0,0),.8);T=[]
bs=[p for p in bu.geoms];st=STRtree(bs)
while len(T)<2600:
    i=int(D.argmax());y,x=divmod(i,D.shape[1]);v=float(D[y,x])
    if v<1.2: break
    q=min(5.5,v+.8);cv2.circle(D,(x,y),int(q*1.25)+1,0,-1);P=Point(x-2520,-960-y)
    if rdU.contains(P) or any(bs[o].distance(P)<.8 for o in st.query(P.buffer(1.2))): continue
    T.append([round(P.x,1),round(P.y,1),3 if V[y,x]<62 and v>2 else 0,round(min(1.25,max(.45,q/4)),2)])
res['t']=T;print('trees',len(T))
for h,nm,ids,q in RD: res['rd'].append([h,nm,ids,[round(v,1) for p in q for v in p]])
for k_,nm,q in LU: res['lu'].append([k_,nm,[round(v,1) for p in q for v in p]])
json.dump(res,open('src2/einat62.json','w'),ensure_ascii=False);print([ (h,nm) for h,nm,_,_ in RD if nm][:20],[l[:2] for l in res['lu']])
o=A.copy()
for q in res['b']: cv2.polylines(o,[np.int32([px(*q[3][i:i+2]) for i in range(0,len(q[3]),2)])],True,(0,0,255) if q[2]>.35 else (255,200,0),1)
for q in res['rd']: cv2.polylines(o,[np.int32([px(*q[3][i:i+2]) for i in range(0,len(q[3]),2)])],False,(0,255,255),1)
for x,y,k,s_ in T: cv2.circle(o,px(x,y),max(1,int(s_*3)),(0,255,0),1)
cv2.imwrite('/tmp/c.png',cv2.resize(o,None,fx=1.6,fy=1.6))
