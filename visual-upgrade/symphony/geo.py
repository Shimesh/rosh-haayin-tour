# Symphony hall, Zekharya Moshe 9 (helpers as in the Culture Hall), from what is known of it: a 13 x 12 m stage, a 23 m tower over it, more than 600 seats in 18 curved rows, a box at the side,
# timber on seat backs, parapets and ceiling, black walls with timber wedges and lines of light, hanging white trapezoids. x right, y up, z to the audience; stage edge z=0
import numpy as np, math
MATS=['parquet','veneer','vslat','cslat','black','stage','pit','metal','cloth','hslat','led','refl','exit','wing']
PARQ,VEN,VSL,CSL,BLK,STG,PIT,MET,CLO,HSL,LED,REF,EXI,WNG=range(14)
P=[[] for _ in MATS]; UV=[[] for _ in MATS]; T=[[] for _ in MATS]
def add(m,p,uv,t):
    o=len(P[m]); P[m]+= [tuple(map(float,q)) for q in p]; UV[m]+=[tuple(map(float,q)) for q in uv]; T[m]+=[(a+o,b+o,c+o) for a,b,c in t]
def nrm(a,b,c): return np.cross(np.subtract(b,a),np.subtract(c,a))
def quad(m,a,b,c,d,s=1,rot=0,uv=None):
    """a b c d counter-clockwise seen from the lit side; the grain runs along a-b"""
    a,b,c,d=map(np.array,(a,b,c,d)); u=(b-a)/max(1e-9,np.linalg.norm(b-a)); n=np.cross(u,d-a); v=np.cross(n/np.linalg.norm(n),u)
    q=[((p-a)@u/s,(p-a)@v/s) for p in(a,b,c,d)]
    if rot: q=[(y,x) for x,y in q]
    j=(abs(a.sum())*3.7)%1; add(m,(a,b,c,d),uv or [(x+j,y) for x,y in q],((0,1,2),(0,2,3)))
def poly(m,pts,up,s=1,ang=0,yf=None):
    """a flat polygon given by plan points (x,z); up=1 faces up, -1 faces down"""
    yf=yf or (lambda x,z:0); n=len(pts); A=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n)); q=pts if A<0 else pts[::-1]  # clockwise in xz = faces up
    c,sn=math.cos(ang),math.sin(ang); t=ears(q); t=[x if up>0 else x[::-1] for x in t]
    add(m,[(x,yf(x,z),z) for x,z in q],[((x*c+z*sn)/s,(-x*sn+z*c)/s) for x,z in q],t)
def ears(q):
    I=list(range(len(q))); o=[]; cr=lambda a,b,c:(q[b][0]-q[a][0])*(q[c][1]-q[a][1])-(q[b][1]-q[a][1])*(q[c][0]-q[a][0]); k=0
    while len(I)>3 and k<900:
        k+=1
        for i in range(len(I)):
            a,b,c=I[i-1],I[i],I[(i+1)%len(I)]
            if cr(a,b,c)<0 and not any(cr(a,b,p)<=0 and cr(b,c,p)<=0 and cr(c,a,p)<=0 for p in I if p not in(a,b,c)): o.append((a,b,c)); I.pop(i); break
    o.append(tuple(I)); return o
def slab(m,pts,yf,th=.22,s=1.2,ang=0,edge=VEN):
    """a ceiling panel: underside, timber edge, dark top"""
    poly(m,pts,-1,s,ang,yf); poly(BLK,pts,1,1,0,lambda x,z:yf(x,z)+th); n=len(pts); A=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n)); q=pts if A>0 else pts[::-1]
    for i in range(n):
        a,b=q[i],q[(i+1)%n]; quad(edge,(b[0],yf(*b),b[1]),(a[0],yf(*a),a[1]),(a[0],yf(*a)+th,a[1]),(b[0],yf(*b)+th,b[1]),1.2)
def box(m,c,s,ry=0,sc=1):
    x,y,z=np.array(s)/2; C,S=math.cos(ry),math.sin(ry); f=lambda a,b,d:(c[0]+a*C+d*S,c[1]+b,c[2]-a*S+d*C)
    for q in(((-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)),((x,-y,-z),(-x,-y,-z),(-x,y,-z),(x,y,-z)),((x,-y,z),(x,-y,-z),(x,y,-z),(x,y,z)),((-x,-y,-z),(-x,-y,z),(-x,y,z),(-x,y,-z)),((-x,y,z),(x,y,z),(x,y,-z),(-x,y,-z)),((-x,-y,-z),(x,-y,-z),(x,-y,z),(-x,-y,z))): quad(m,*[f(*p) for p in q],sc)
def tube(m,a,b,r=.02,n=6):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0)); u/=np.linalg.norm(u); v=np.cross(d,u)
    for i in range(n):
        p,q=[u*math.cos(t)*r+v*math.sin(t)*r for t in(i/n*math.tau,(i+1)/n*math.tau)]; quad(m,a+p,b+p,b+q,a+q)
def rail(pts,h=.95,r=.02):
    for a,b in zip(pts,pts[1:]):
        tube(MET,(a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),r)
    for a in pts: tube(MET,a,(a[0],a[1]+h,a[2]),r)
def line(a,b,n,w=.05,m=LED,off=.012):
    """a line of light lying on a surface with normal n"""
    a,b,n=map(lambda v:np.array(v,float),(a,b,n)); n/=np.linalg.norm(n); u=(b-a)/np.linalg.norm(b-a); v=np.cross(n,u)*w/2; a=a+n*off; b=b+n*off; quad(m,a-v,b-v,b+v,a+v)
def ears_any(q,s):
    A=sum(q[i][0]*q[(i+1)%len(q)][1]-q[(i+1)%len(q)][0]*q[i][1] for i in range(len(q)))
    if A<0: return ears(q)
    r=[(a,-b) for a,b in q]; return ears(r)

# 207 seats (published), one raked block in eleven rows; timber panels with lines of light between them, a timber shell round the stage - by the photographs. Sizes are an estimate.
W=7.1; H=7.8; WB=14.6; SY=1.0
hw=lambda z:6.45+.65*min(1,max(0,z/9))
CZ=-26.; at=lambda R,t,y:(R*math.sin(t),y,CZ+R*math.cos(t))
def lim(R,w): return math.asin(min(.99,w/R))
def arc(m,R0,R1,t0,t1,y,n=24,s=1.2):
    p=[];uv=[];t=[]
    for i in range(n+1):
        a=t0+(t1-t0)*i/n
        for R in(R0,R1): p.append(at(R,a,y)); uv.append((R0*a/s,(R-R0)/s+R0*.37))
        if i<n: j=i*2; t+=[(j,j+1,j+3),(j,j+3,j+2)]
    add(m,p,uv,t)
def riser(m,R,t0,t1,y0,y1,out,n=24,s=1.2):
    p=[];uv=[];t=[]
    for i in range(n+1):
        a=t0+(t1-t0)*i/n
        for y in(y0,y1): p.append(at(R,a,y)); uv.append((R*a/s,y/s))
        if i<n: j=i*2; f=[(j,j+2,j+3),(j,j+3,j+1)]; t+=f if out>0 else [x[::-1] for x in f]
    add(m,p,uv,t)
SEATS=[]
L0=29.9; LP=.93; ly=lambda i:.11*i+.0115*i*i
poly(PARQ,[(-6.44,1.2),(6.44,1.2),(7.05,3.7),(-7.05,3.7)],1,1.2)
for i in range(11):
    R=L0+LP*i; a=lim(R,hw(R+CZ)-.03); r0=R-.5; r1=R+LP-.5 if i<10 else R+1.2
    arc(PARQ,r0,r1,-a,a,ly(i)+(.004 if i==0 else 0)); 
    if i: riser(PARQ,r0,-a,a,ly(i-1),ly(i),-1)
    n=19 if i<10 else 17
    for k in range(n): t=(k-(n-1)/2)*.555/R; x,y,z=at(R,t,ly(i)); SEATS.append((x,y,z,t,i+1,k+1,0))
yt=ly(10); ZB=WB
quad(PARQ,(-7.1,yt,ZB-1.4),(-7.1,yt,ZB),(7.1,yt,ZB),(7.1,yt,ZB-1.4),1.2,1)
def qd(m,q,ref,sc=1.3):
    a,b,c,d=q; quad(m,*((a,b,c,d) if nrm(a,b,c)@np.array(ref,float)>0 else (b,a,d,c)),sc)
# ---- side walls: a light wall, timber panels in front of it, a line of light in every gap
def sp(s,z,y,o): k=.65/9 if z<9 else 0; n=np.array([-s,0,k]); n=n/np.linalg.norm(n); return np.array([s*hw(z),y,z])+n*o
def sq(m,s,z0,z1,y0,y1,o,sc=1.3,ya=None,yb=None):
    a,b,c,d=sp(s,z0,y0,o),sp(s,z1,ya if ya is not None else y0,o),sp(s,z1,yb if yb is not None else y1,o),sp(s,z0,y1,o)
    qd(m,(a,b,c,d),(-s,0,0),sc)
def panel(s,z0,z1,y0,y1,o=.13):
    sq(VEN,s,z0,z1,y0,y1,o)
    for y,f in((y0,1),(y1,0)):
        a,b,c,d=sp(s,z0,y,.01),sp(s,z1,y,.01),sp(s,z1,y,o),sp(s,z0,y,o); qd(VEN,(a,b,c,d),(0,-1 if f else 1,0))
    for z,f in((z0,1),(z1,0)):
        a,b,c,d=sp(s,z,y0,.01),sp(s,z,y0,o),sp(s,z,y1,o),sp(s,z,y1,.01); qd(VEN,(a,b,c,d),(0,0,-1 if f else 1))
BANDS=[(2.25,3.15),(3.33,4.23),(4.41,5.31),(5.49,6.55)]
for s in(-1,1):
    for z0,z1 in((0,4.5),(4.5,9),(9,ZB)): sq(PIT,s,z0,z1,0,H,0,2)
    for bi,(y0,y1) in enumerate(BANDS):
        for z0,z1 in((.15,4.5),(4.56,9),(9.06,ZB-.1)): 
            if bi==0 and z0<1: z0=3.3
            panel(s,z0,z1,y0,y1)
        if bi: sq(LED,s,.2 if bi>1 else .2,4.5,y0-.15,y0-.03,.03); sq(LED,s,4.5,9,y0-.15,y0-.03,.03); sq(LED,s,9,ZB-.1,y0-.15,y0-.03,.03)
    sq(LED,s,3.3,4.5,2.1,2.2,.03); sq(LED,s,4.5,9,2.1,2.2,.03); sq(LED,s,9,ZB-.1,2.1,2.2,.03)
    # the lower panel by the door, the white door with its green sign
    panel(s,.25,1.35,1.95,3.15); z=2.35; sq(MET,s,z-.52,z+.52,0,2.12,.03); sq(PIT,s,z-.46,z+.46,.02,2.06,.045); sq(MET,s,z+.30,z+.40,.98,1.03,.07)
    p=sp(s,z,2.55,.07); d=sp(s,z+1,2.55,.07)-p; d/=np.linalg.norm(d); a,b=p-d*.22,p+d*.22; q=(a,b) if s<0 else (b,a); quad(EXI,q[0]-(0,.09,0),q[1]-(0,.09,0),q[1]+(0,.09,0),q[0]+(0,.09,0),uv=[(0,0),(1,0),(1,1),(0,1)])
    rail([tuple(sp(s,z,ly(int(max(0,(z-3.4)/LP))),.16)) for z in(4.4,6.9,9.4,11.9)],.92)
# ---- back wall: timber, the window of the control room, two doors
quad(PIT,(W,yt,ZB),(-W,yt,ZB),(-W,H,ZB),(W,H,ZB),2)
def bw(m,x0,x1,y0,y1,o=.1,sc=1.3): quad(m,(x1,y0,ZB-o),(x0,y0,ZB-o),(x0,y1,ZB-o),(x1,y1,ZB-o),sc)
for x0,x1,y0,y1 in((-5.5,-2.6,yt,6.55),(2.6,5.5,yt,6.55),(-2.6,2.6,yt,yt+1.15),(-2.6,2.6,yt+2.45,6.55),(-7,-5.5,yt+2.2,6.55),(5.5,7,yt+2.2,6.55)): bw(HSL,x0,x1,y0,y1)
bw(BLK,-2.6,2.6,yt+1.15,yt+2.45,.03); box(VEN,(0,yt+1.12,ZB-.16),(5.3,.07,.3)); box(VEN,(0,yt+2.48,ZB-.16),(5.3,.07,.22)); 
for s in(-1,1): bw(MET,s*6.25-.5,s*6.25+.5,yt,yt+2.1,.04); bw(PIT,s*6.25-.44,s*6.25+.44,yt+.02,yt+2.05,.06)
# ---- ceiling: light, with long timber panels that step down toward the stage
poly(PIT,[(-W,-.0),(W,-.0),(W,ZB),(-W,ZB)],-1,2,0,lambda x,z:H)
def leds(yf,L,w=.07):
    for a,b in L:
        d=np.array([-(yf(1,0)-yf(0,0)),1,-(yf(0,1)-yf(0,0))]); line((a[0],yf(*a),a[1]),(b[0],yf(*b),b[1]),-d,w)
for z0,z1,y,ax,k in((1.3,4.4,6.85,.05,5.9),(4.9,8.1,7.0,.04,6.2),(8.6,11.4,7.1,.03,6.3),(11.9,14.2,7.15,.02,6.3)):
    f=(lambda y,ax,z0:lambda x,z:y+ax*(z-z0)*-1+.0*x)(y+.1,ax,z0); slab(VEN,[(-k,z0),(k,z0),(k+.15,z1),(-k-.15,z1)],f,.16,1.4,1.57)
    leds(f,[((x-.5,(z0+z1)/2),(x+.5,(z0+z1)/2)) for x in(-4.2,-1.4,1.4,4.2)],.10)
# ---- the lamp bar over the front rows
for y in(6.35,6.6): tube(MET,(-5.6,y,3.0),(5.6,y,3.0),.025,6)
for x in np.linspace(-5,5,8): box(BLK,(x,6.12,2.95),(.26,.3,.36))
# ---- stage: nearly as wide as the room, a shell of timber at the back and the sides
FR=[(math.sin(t)*16,1.25-16+math.cos(t)*16) for t in np.linspace(-.405,.405,21)]; BX_,BZ=5.5,-9.0
poly(STG,FR+[(6.3,-.056),(-6.3,-.056)],1,2,0,lambda x,z:SY); poly(STG,[(-6.45,-.056),(6.45,-.056),(BX_,BZ),(-BX_,BZ)],1,2,0,lambda x,z:SY)
for a,b in zip(FR,FR[1:]): quad(VEN,(a[0],0,a[1]),(b[0],0,b[1]),(b[0],SY,b[1]),(a[0],SY,a[1]),1.3)
quad(BLK,(-6.45,0,-.02),(6.45,0,-.02),(6.45,SY,-.02),(-6.45,SY,-.02),2)
SB=[(SY,2.55),(2.72,4.27),(4.44,5.99),(6.16,7.8)]
def shell(a,b,n):      # a,b on the plan, seen from the stage
    a=np.array(a,float); b=np.array(b,float); L=np.hypot(*(b-a)); nn=np.array([-(b-a)[1],(b-a)[0]])/L
    f=lambda t,y,o:(a[0]+(b-a)[0]*t+nn[0]*o,y,a[1]+(b-a)[1]*t+nn[1]*o)
    g=-1 if nn@(np.array([0,-4.])-a)<0 else 1; nn*=g
    Q=lambda m,t0,t1,y0,y1,o,sc:qd(m,(f(t0,y0,o),f(t1,y0,o),f(t1,y1,o),f(t0,y1,o)),(nn[0],0,nn[1]),sc)
    Q(PIT,0,1,SY,8.2,0,2)
    for y0,y1 in SB:
        for k in range(n): Q(VEN,k/n+.002,(k+1)/n-.002,y0,y1,.1,1.3)
    return f,Q
f,Q=shell((-BX_,BZ),(BX_,BZ),4)
for t in(.14,.5,.86): Q(BLK,t-.032,t+.032,5.0,5.55,.115,1)
for s in(-1,1): shell((s*6.45,-.1),(s*BX_,BZ),3)
poly(VEN,[(-6.45,-.0),(6.45,-.0),(BX_,BZ),(-BX_,BZ)],-1,1.4,1.57,lambda x,z:7.75+.0*z)
quad(VEN,(-6.45,7.0,0),(6.45,7.0,0),(6.45,H,0),(-6.45,H,0),1.3)
TR=[]
for z in(-1.0,-3.4,-5.6,-7.4):
    for d in((0,0),(0,.25)): tube(MET,(-5.2,6.95+d[1],z),(5.2,6.95+d[1],z),.022,5)
    for x in np.linspace(-4.7,4.7,8): TR.append((x,6.72,z))
for s in(-1,1):
    for k in range(5): box(BLK,(s*5.95,6.1-.3*k,.55+.04*k),(.5,.27,.36))
S=np.array(SEATS); assert len(S)==207,len(S)
np.savez('out/geo.npz',**{f'P{i}':np.array(P[i],np.float32).reshape(-1,3) for i in range(len(MATS))},**{f'U{i}':np.array(UV[i],np.float32).reshape(-1,2) for i in range(len(MATS))},**{f'T{i}':np.array(T[i],np.int32).reshape(-1,3) for i in range(len(MATS))},seats=np.array(SEATS,np.float32),lamps=np.array(TR,np.float32))
if __name__=='__main__':
    S=np.array(SEATS); print('seats',len(S),[int((S[:,6]==b).sum()) for b in(0,1,2)]); print('tris',sum(map(len,T)),[(m,len(t)) for m,t in zip(MATS,T)])
