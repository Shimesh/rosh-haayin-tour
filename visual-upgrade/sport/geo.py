# The Rosh HaAyin Culture Hall, from what is known of it: a 13 x 12 m stage, a 23 m tower over it, more than 600 seats in 18 curved rows, a box at the side,
# timber on seat backs, parapets and ceiling, black walls with timber wedges and lines of light, hanging white trapezoids. x right, y up, z to the audience; stage edge z=0
import numpy as np, math
MATS=['parquet', 'wall', 'roof', 'beam', 'blue', 'navy', 'red', 'black', 'metal', 'white', 'bars', 'grey', 'teal', 'plum', 'green', 'stage', 'cloth', 'led', 'refl', 'exit']
PARQUET,WALL,ROOF,BEAM,BLUE,NAVY,RED,BLACK,METAL,WHITE,BARS,GREY,TEAL,PLUM,GREEN,STAGE,CLOTH,LED,REFL,EXIT=range(20)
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
def slab(m,pts,yf,th=.22,s=1.2,ang=0,edge=WHITE):
    """a ceiling panel: underside, timber edge, dark top"""
    poly(m,pts,-1,s,ang,yf); poly(BLACK,pts,1,1,0,lambda x,z:yf(x,z)+th); n=len(pts); A=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n)); q=pts if A>0 else pts[::-1]
    for i in range(n):
        a,b=q[i],q[(i+1)%n]; quad(edge,(b[0],yf(*b),b[1]),(a[0],yf(*a),a[1]),(a[0],yf(*a)+th,a[1]),(b[0],yf(*b)+th,b[1]),1.2)
def box(m,c,s,ry=0,sc=1):
    x,y,z=np.array(s)/2; C,S=math.cos(ry),math.sin(ry); f=lambda a,b,d:(c[0]+a*C+d*S,c[1]+b,c[2]-a*S+d*C)
    for q in(((-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)),((x,-y,-z),(-x,-y,-z),(-x,y,-z),(x,y,-z)),((x,-y,z),(x,-y,-z),(x,y,-z),(x,y,z)),((-x,-y,-z),(-x,-y,z),(-x,y,z),(-x,y,-z)),((-x,y,z),(x,y,z),(x,y,-z),(-x,y,-z)),((-x,-y,-z),(x,-y,-z),(x,-y,z),(-x,-y,z))): quad(m,*[f(*p) for p in q],sc)
def tube(m,a,b,r=.02,n=6):
    a,b=np.array(a,float),np.array(b,float); d=(b-a)/np.linalg.norm(b-a); u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0)); u/=np.linalg.norm(u); v=np.cross(d,u)
    for i in range(n):
        p,q=[u*math.cos(t)*r+v*math.sin(t)*r for t in(i/n*math.tau,(i+1)/n*math.tau)]; quad(m,a+q,b+q,b+p,a+p)
def rail(pts,h=.95,r=.02):
    for a,b in zip(pts,pts[1:]):
        tube(METAL,(a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),r)
    for a in pts: tube(METAL,a,(a[0],a[1]+h,a[2]),r)
def line(a,b,n,w=.05,m=LED,off=.012):
    """a line of light lying on a surface with normal n"""
    a,b,n=map(lambda v:np.array(v,float),(a,b,n)); n/=np.linalg.norm(n); u=(b-a)/np.linalg.norm(b-a); v=np.cross(n,u)*w/2; a=a+n*off; b=b+n*off; quad(m,a-v,b-v,b+v,a+v)

# The sports hall at Begin 69, by the photographs: a 28 x 15 m court, one stand of blue seats, tin roof on dark steel, a round air duct, high windows. Sizes are an estimate.
def qd(m,q,ref,sc=1.3):
    a,b,c,d=q; quad(m,*((a,b,c,d) if nrm(a,b,c)@np.array(ref,float)>0 else (b,a,d,c)),sc)
X=17.6; Z0=-9.6; Z1=17.0; E_=7.7; RD=9.3; ZR=3.7
ry=lambda z:E_+(RD-E_)*(1-abs(z-ZR)/(Z1-ZR))
poly(PARQUET,[(-X,Z0),(X,Z0),(X,9.55),(-X,9.55)],1,1.0)
# ---- walls with their openings: pieces round every window
def wallz(z,s,holes,y1=None):   # a wall along x; s=1 faces +z
    y1=y1 or E_; xs=sorted({-X,X,*[v for h in holes for v in h[:2]]})
    for a,b in zip(xs,xs[1:]):
        ys=[0]; 
        for h in sorted([h for h in holes if h[0]<=a+1e-6 and h[1]>=b-1e-6],key=lambda h:h[2]): ys+=[h[2],h[3]]
        ys.append(y1)
        for k in range(0,len(ys),2):
            if ys[k+1]-ys[k]>1e-4: qd(WALL,((a,ys[k],z),(b,ys[k],z),(b,ys[k+1],z),(a,ys[k+1],z)),(0,0,s),2)
    for x0,x1,y0,y2 in holes:
        o=z-s*.22; qd(REFL,((x0,y0,o),(x1,y0,o),(x1,y2,o),(x0,y2,o)),(0,0,s),1)
        for q,r in((((x0,y0,z),(x1,y0,z),(x1,y0,o),(x0,y0,o)),(0,1,0)),(((x0,y2,z),(x1,y2,z),(x1,y2,o),(x0,y2,o)),(0,-1,0)),(((x0,y0,z),(x0,y2,z),(x0,y2,o),(x0,y0,o)),(1,0,0)),(((x1,y0,z),(x1,y2,z),(x1,y2,o),(x1,y0,o)),(-1,0,0))): qd(WALL,q,r,2)
        n=max(2,round((x1-x0)/1.25)); w=.06
        for i in range(n+1): x=x0+(x1-x0)*i/n; box(TEAL,(min(x1-w/2,max(x0+w/2,x)),(y0+y2)/2,z-s*.16),(w,y2-y0,.07))
        for y in((y0+w/2,y2-w/2)+(((y0+y2)/2,) if y2-y0>1 else ())): box(TEAL,((x0+x1)/2,y,z-s*.16),(x1-x0,w,.07))
HI=[(-16.4,-13.9,5.55,7.05),(-13.5,-11.0,5.55,7.05),(-8.6,-5.4,5.75,7.05),(-4.9,-1.7,5.75,7.05),(1.7,4.9,5.75,7.05),(5.4,8.6,5.75,7.05),(11.0,13.5,5.55,7.05),(13.9,16.4,5.55,7.05)]
LO=[(-16.4,-13.9,3.7,5.25),(-13.5,-11.0,3.7,5.25),(11.0,13.5,3.7,5.25),(13.9,16.4,3.7,5.25)]; SL=[(x,x+2.3,.62,1.12) for x in(-9.2,-6.4,-3.6,-.8,2.0,4.8,7.6)]
wallz(Z0,1,HI+LO+SL); wallz(Z1,-1,[(x,x+2.6,5.3,6.9) for x in(-14.5,-9.5,-4.5,2,7,12)])
for s in(-1,1):
    n=10; zs=np.linspace(Z0,Z1,n+1)
    for a,b in zip(zs,zs[1:]): qd(WALL,((s*X,0,a),(s*X,0,b),(s*X,ry(b),b),(s*X,ry(a),a)),(-s,0,0),2)
# ---- roof: corrugated tin, dark steel frames across, purlins and braces
for a,b in((Z0,ZR),(ZR,Z1)):
    for x0 in np.arange(-X,X-.1,4.4): qd(ROOF,((x0,ry(a),a),(x0+4.4,ry(a),a),(x0+4.4,ry(b),b),(x0,ry(b),b)),(0,-1,0),1.2)
FR=np.linspace(-X+2.9,X-2.9,6)
for x in FR:
    for a,b in((Z0,ZR),(ZR,Z1)):
        for o,w in((-.5,.24),(-.02,.24)):
            p=lambda z,dx,dy:(x+dx,ry(z)+o+dy,z)
            qd(BEAM,(p(a,-w/2,-.02),p(a,w/2,-.02),p(b,w/2,-.02),p(b,-w/2,-.02)),(0,-1,0))
        for s in(-1,1): qd(BEAM,((x+s*.03,ry(a)-.5,a),(x+s*.03,ry(b)-.5,b),(x+s*.03,ry(b),b),(x+s*.03,ry(a),a)),(s,0,0))
        for s in(-1,1): qd(BEAM,((x+s*.12,ry(a)-.52,a),(x+s*.12,ry(b)-.52,b),(x+s*.12,ry(b)-.48,b),(x+s*.12,ry(a)-.48,a)),(s,0,0))
for i,(a,b) in enumerate(zip(FR,FR[1:])):
    if i in(0,2,4):
        for z0,z1 in((-9,-3),(-3,3.2),(4.2,10),(10,16)): tube(TEAL,(a,ry(z0)-.3,z0),(b,ry(z1)-.3,z1),.045,5); tube(TEAL,(b,ry(z0)-.3,z0),(a,ry(z1)-.3,z1),.045,5)
box(WHITE,(0,7.35,9.35),(2*X,1.0,.5))
for x in(-X+.25,-5.9,5.9,X-.25): box(WHITE,(x,3.45,9.35) if abs(x)>6 else (x,-9,9.35),(.5,6.9,.5))
# ---- the round duct along three walls
def duct(a,b,r=.46): tube(WHITE,a,b,r,18)
Y=6.55; DX=X-.85; DZ=Z0+.0
duct((-DX,Y,8.9),(-DX,Y,Z0+1.0)); duct((DX,Y,8.9),(DX,Y,Z0+1.0))
Y2=7.42; 
for z in np.arange(-7,8.5,2.2):
    for s in(-1,1): box(GREY,(s*(DX-.42),Y-.08,z),(.10,.2,.75))
# ---- lamps: bright boxes under the steel
LP_=[]
for x in(-12,-7.2,-2.4,2.4,7.2,12):
    for z in(-5.2,1.0,6.6): box(BLACK,(x,ry(z)-.72,z),(.55,.14,.42)); qd(LED,((x-.22,ry(z)-.80,z-.16),(x+.22,ry(z)-.80,z-.16),(x+.22,ry(z)-.80,z+.16),(x-.22,ry(z)-.80,z+.16)),(0,-1,0)); LP_.append((x,ry(z)-.82,z))
# ---- end walls: pads, mats, doors, frames of the baskets
for s in(-1,1):
    for k in range(7): z=-6.1+1.62*k; box(NAVY,(s*(X-.05),1.25,z+.4),(.1,1.9,1.6))
    box(GREY,(s*(X-.03),2.28,-.9),(.06,.08,11.5)); 
    # wall-hung basket: two triangles of pipe and the glass board frame
    bx=12.8; 
    for z in(-.55,.55):
        tube(TEAL,(s*(X-.02),4.15,z),(s*(bx+.12),3.75,z*.9),.035,6); tube(TEAL,(s*(X-.02),2.75,z),(s*(bx+.12),3.0,z*.9),.035,6); tube(TEAL,(s*(X-.02),2.75,z),(s*(bx+2.2),3.92,z*.95),.028,5); tube(TEAL,(s*(X-.06),2.6,z),(s*(X-.06),4.3,z),.04,6)
    tube(TEAL,(s*(X-.06),2.75,-.55),(s*(X-.06),2.75,.55),.03,5); tube(TEAL,(s*(X-.06),4.15,-.55),(s*(X-.06),4.15,.55),.03,5); tube(TEAL,(s*(X-.02),4.15,-.55),(s*(bx+.12),3.75,.5),.022,5)
    for y in(2.9,3.95): box(TEAL,(s*(bx+.03),y,0),(.05,.05,1.85))
    for z in(-.9,.9): box(TEAL,(s*(bx+.03),3.425,z),(.05,1.05,.05))
    box(BLUE,(s*(bx+.03),2.9,0),(.07,.10,1.86))
# left: a double door near the stand, standing mats and rolls in the corner
box(BLACK,(-X+.03,1.1,8.0),(.06,2.25,2.3)); 
for z in(7.45,8.55): box(WHITE,(-X+.06,1.08,z),(.06,2.1,1.04))
for z,w,h,m in((5.55,2.2,1.55,PLUM),(3.35,2.05,1.5,BLUE),(1.25,1.9,1.75,PLUM),(-.75,1.8,1.45,GREEN)): box(m,(-X+.33,h/2+.02,z),(.3,h,w),0,1); box(NAVY,(-X+.33,h+.03,z),(.31,.03,w+.01))
for z,r,h in((-2.5,.33,1.8),(-3.25,.3,1.75),(-7.9,.34,1.85),(-8.7,.32,1.7)):
    for i in range(14): a=i/14*math.tau; b=(i+1)/14*math.tau; c=(-X+.55,z); qd(GREY,((c[0]+r*math.cos(a),0,c[1]+r*math.sin(a)),(c[0]+r*math.cos(b),0,c[1]+r*math.sin(b)),(c[0]+r*math.cos(b),h,c[1]+r*math.sin(b)),(c[0]+r*math.cos(a),h,c[1]+r*math.sin(a))),(math.cos(a),0,math.sin(a)),.6)
    poly(GREY,[(-X+.55+r*math.cos(i/14*math.tau),z+r*math.sin(i/14*math.tau)) for i in range(14)],1,1,0,lambda x,zz,h=h:h)
for k in range(5): box((NAVY,BLUE)[k%2],(-X+.95,.28+.21*k,-5.5),(1.5,.19,2.5),.02*(k%3-1))
box(TEAL,(-X+.95,.1,-5.5),(1.55,.08,2.6))
# right: a red thick mat and a blue one leaning, a gym bench
box(RED,(X-.4,.9,4.6),(.36,1.8,2.6)); box(BLUE,(X-.36,.85,1.6),(.3,1.7,2.2)); box(GREEN,(X-.34,.75,-1.3),(.28,1.5,2.0)); box(BLACK,(X-.03,1.1,8.0),(.06,2.25,1.3)); box(WHITE,(X-.06,1.08,8.0),(.06,2.1,1.1))
for x in(-5.0,-.2,4.6): box(BARS,(x,.42,Z0+.35),(3.6,.05,.3)); [box(BARS,(x+d,.2,Z0+.35),(.06,.4,.26)) for d in(-1.5,1.5)]
# ---- wall bars on the far wall
for x0 in(-13.6,-12.6,-11.6,11.0,12.0,13.0):
    for d in(0,.95): box(BARS,(x0+d,1.32,Z0+.13),(.045,2.6,.11))
    for k in range(14): tube(BARS,(x0,.22+.18*k,Z0+.16),(x0+.95,.22+.18*k,Z0+.16),.017,5)
# scoreboard and the boxes beside it
box(BLACK,(-9.75,5.0,Z0+.09),(1.9,1.35,.16)); box(BLACK,(9.75,5.0,Z0+.09),(1.9,1.35,.16))
# ---- the stand: eight steps of concrete, aisles with small steps, blue seats, rails
ZS=9.55; RW=.82; RH=.40; N=8; y_=lambda i:.38+RH*i; AI=[-15.2,-5.2,5.2,15.2]; AW=.62
for i in range(N):
    z=ZS+RW*i; a=y_(i); b=0 if i==0 else y_(i-1); e=z+RW if i<N-1 else Z1
    qd(GREY,((-X,b,z),(X,b,z),(X,a,z),(-X,a,z)),(0,0,-1),2); poly(GREY,[(-X,z),(X,z),(X,e),(-X,e)],1,2,0,lambda x,zz,a=a:a)
    for c in AI: box(GREY,(c,b+(a-b)/4,z-.2),(AW*2,(a-b)/2,.4)) if i else None
SEATS=[]
for i in range(N):
    z=ZS+RW*i+.44; num=0
    for lo,hi in((-14.45,-5.95),(-4.45,4.45),(5.95,14.45)):
        n=int((hi-lo)/.5+1e-6); 
        for k in range(n): num+=1; SEATS.append(((lo+hi)/2+(k-(n-1)/2)*.5,y_(i),z,0.,i+1,num,0))
def fence(x0,x1,z,y,h=1.0,m=TEAL):
    n=max(1,round((x1-x0)/1.9)); w=(x1-x0)/n
    for k in range(n):
        a,b=x0+w*k+.05,x0+w*(k+1)-.05; tube(m,(a,y+h,z),(b,y+h,z),.026,6); tube(m,(a,y+h*.52,z),(b,y+h*.52,z),.018,5)
        for x in(a,b): tube(m,(x,y,z),(x,y+h,z),.026,6)
for x0,x1 in((-14.5,-5.9),(-4.5,4.5),(5.9,14.5)): fence(x0,x1,9.38,0)
for c in AI[1:3]:
    for s in(-1,1): 
        x=c+s*.66
        for i in(1,3,5): tube(TEAL,(x,y_(i),ZS+RW*i+.1),(x,y_(i)+.9,ZS+RW*i+.1),.022,5); tube(TEAL,(x,y_(i)+.9,ZS+RW*i+.1),(x,y_(i+1)+.9,ZS+RW*(i+1)+.1),.022,5); tube(TEAL,(x,y_(i+1),ZS+RW*(i+1)+.1),(x,y_(i+1)+.9,ZS+RW*(i+1)+.1),.022,5)
TR=LP_
np.savez('out/geo.npz',**{f'P{i}':np.array(P[i],np.float32).reshape(-1,3) for i in range(len(MATS))},**{f'U{i}':np.array(UV[i],np.float32).reshape(-1,2) for i in range(len(MATS))},**{f'T{i}':np.array(T[i],np.int32).reshape(-1,3) for i in range(len(MATS))},seats=np.array(SEATS,np.float32),lamps=np.array(TR,np.float32))
if __name__=='__main__':
    S=np.array(SEATS); print('seats',len(S),[int((S[:,6]==b).sum()) for b in(0,1,2)]); print('tris',sum(map(len,T)),[(m,len(t)) for m,t in zip(MATS,T)])
