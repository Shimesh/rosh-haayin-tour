# whole trees from the sprays: limbs that fork, a spray at the end of every twig, light inside the crown by rays
import math,random,json,struct
import numpy as np
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def tree(seed,h,Ht,Rd,w,cells,cs,nL,nS,nT,prof,shell=70,sag=.0,seg=8,lean=.15):
    r=random.Random(seed);U=r.uniform;bp=[];bn=[];bu=[];bi=[];cards=[]
    def tube(P,r0,r1,sg,flare=0):
        b=len(bp);L=0
        for i,p in enumerate(P):
            t=i/(len(P)-1);d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();a=d.cross(Vector((.3,1,.2)) if abs(d.y)<.9 else Vector((1,0,.1))).normalized();c=d.cross(a)
            if i: L+=(P[i]-P[i-1]).length
            R=r0+(r1-r0)*t**.8
            for k in range(sg+1):
                q=k/sg*2*math.pi;rr=R*(1+(flare*max(0,1-L/.55)**2*(1+.35*math.sin(q*3+seed)) if flare else 0)+.05*math.sin(q*2+L*3));n=a*math.cos(q)+c*math.sin(q);bp.append(p+n*rr);bn.append(n);bu.append((((.02+k/sg*.96)+(seed in(41,52)))/2,L*.45))
        for i in range(len(P)-1):
            for k in range(sg): x=b+i*(sg+1)+k;bi.extend((x,x+sg+1,x+1,x+1,x+sg+1,x+sg+2))
    def curve(a,b,up,n,wob):
        m=(a+b)/2+Vector((U(-wob,wob),up,U(-wob,wob)));return [a*(1-t)**2+m*2*t*(1-t)+b*t*t for t in [i/n for i in range(n+1)]]
    T0=Vector((U(-lean,lean),h,U(-lean,lean)));tr=curve(Vector((0,-.12,0)),T0,0,5,.10);tube(tr,w,w*.74,seg+1,.55)
    lead=Vector((T0.x+U(-.3,.3),h+(Ht-h)*.66,T0.z+U(-.3,.3)));ld=curve(T0,lead,0,4,.12);tube(ld,w*.66,w*.2,6)
    tips=[]
    def at(P,t): x=t*(len(P)-1);i=min(len(P)-2,int(x));return P[i].lerp(P[i+1],x-i)
    def surf(a,v,k): R=Rd*prof(v)*k;return Vector((math.cos(a)*R,h+(Ht-h)*v,math.sin(a)*R))
    for i in range(nL):
        u=(i+.5)/nL;a=i*2.39996+U(-.35,.35);b0=at(ld,u*.8);v=.10+.68*u+U(-.07,.07);e=surf(a,v,U(.55,.72));P=curve(b0,e,.22*Rd*.4,5,.14);tube(P,w*(.44-.2*u),w*.12,5)
        for j in range(nS):
            a2=a+(j-(nS-1)/2)*(.95/max(1,nS/3))+U(-.2,.2);v2=min(.95,max(.03,v+U(-.16,.24)));q=surf(a2,v2,U(.74,.92));s0=at(P,U(.45,1) if j else 1);Q=curve(s0,q,.10,4,.10);tube(Q,w*.13,.016,3)
            for m in range(nT):
                t=.35+.65*(m+1)/nT;o=at(Q,t);a3=math.atan2(o.z,o.x)+U(-.5,.5);d=Vector((math.cos(a3),U(-.15,.9),math.sin(a3))).normalized();tips.append((o,(d+(Q[-1]-Q[-2]).normalized()*.7).normalized()))
    for i in range(shell):
        v=(i+.5)/shell;v=.04+.95*v;a=i*2.39996+U(-.4,.4);k=U(.52,.86);o=surf(a,v,k);d=Vector((math.cos(a),(v-.32)*1.5+U(-.4,.4),math.sin(a))).normalized();tips.append((o,d))
    for i in range(int(shell*.3)):
        a=i*2.39996;k=math.sqrt((i+.5)/(shell*.3))*.62;o=Vector((math.cos(a)*Rd*k,h+(Ht-h)*(.93-.42*k*k-U(0,.13)),math.sin(a)*Rd*k));tips.append((o,Vector((math.cos(a)*(.4+k),U(.1,.8),math.sin(a)*(.4+k))).normalized()))
    for i in range(nL*2): o=at(ld,U(.55,1));tips.append((o,Vector((U(-1,1),U(.5,1.4),U(-1,1))).normalized()))
    cen=Vector((0,h+(Ht-h)*.45,0))
    for o,d in tips:
        for s in range(3):
            f=(d+Vector((U(-.75,.75),U(-.55,.55)-sag,U(-.75,.75)))).normalized();L=cs*U(.72,1.15)*(1 if s else .9);side=f.cross(Vector((U(-1,1),U(-.35,1),U(-1,1))));side=side.normalized() if side.length>.05 else Vector((1,0,0));cards.append((o-f*L*.06,f,side,L,r.choice(cells)))
    if h>1.5: cards=[q for q in cards if min(q[0].y,(q[0]+q[1]*q[3]).y)-q[3]*.18>1.95]
    V,N,UV,I,F=mesh(cards,cen,Rd,Ht-h)
    return fin(seed,V,N,UV,I,F,bp,bn,bu,bi,len(cards))
def fin(seed,V,N,UV,I,F,bp,bn,bu,bi,nc):
    bv=BVHTree.FromPolygons(V,F);D=[]
    for i in range(40): y=1-2*(i+.5)/40;q=i*2.39996;s=math.sqrt(1-y*y);D.append((Vector((math.cos(q)*s,y,math.sin(q)*s)),max(.12,.45+.55*y)))
    def light(p,n):
        t=W=0
        for d,k in D:
            if d.dot(n)<-.25: continue
            o=p+d*.05;v=1.
            for _ in range(6):
                h_=bv.ray_cast(o,d,9)
                if h_[0] is None: break
                v*=.64;o=h_[0]+d*.02
            t+=v*k;W+=k
        return t/W
    lc=[light(p,n) for p,n in zip(V,N)];hi=sorted(lc)[int(len(lc)*.93)];lc=[min(1.,(.30 if seed in(41,52) else .13)+.87*(x/hi)**(.9 if seed in(41,52) else 1.25)) for x in lc];bc=[light(p+n*.03,n) for p,n in zip(bp,bn)];bc=[min(1,.35+.65*x/hi) for x in bc]
    print(seed,'cards',nc,'leaf tris',len(I)//3,'bark tris',len(bi)//3,'H',max(v.y for v in V),'R',max(math.hypot(v.x,v.z) for v in V),flush=True)
    return (V,N,UV,lc,I),(bp,bn,bu,bc,bi)
rnd=lambda v:math.sqrt(max(.06,1-((v-.44)/.64)**2));vase=lambda v:(.5+1.05*v if v<.45 else math.sqrt(max(.08,1-((v-.52)/.56)**2)))
def mesh(cards,cen,Rd,span):
    V=[];N=[];UV=[];I=[];F=[]
    for o,f,sd,L,c in cards:
        up=sd.cross(f);up=up if up.y>0 else -up;rr,cc=divmod(c,3);b=len(V);mid=o+f*L*.5
        for t in (0,1):
            for s in (-.5,.5):
                p=o+f*L*t+sd*L*s+up*(-.10*L*(t*t)-.05*L*abs(s)*2+.05*L);V.append(p);g=(p-cen);g=Vector((g.x/Rd,g.y/span*1.5,g.z/Rd));n=(g*1.0+up*.55+Vector((0,.15,0))).normalized();N.append(n);UV.append(((cc+.004+(s+.5)*.992)/3,(rr+1-.004-t*.992)/3))
        for t in (0,): F.append((b+t,b+t+1,b+t+3,b+t+2));I.extend((b+t,b+t+1,b+t+3,b+t,b+t+3,b+t+2))
    return V,N,UV,I,F
def stick(P,r0,r1,bp,bn,bu,bi,sg=5):
    b=len(bp)
    for i,p in enumerate(P):
        for k in range(sg+1): q=k/sg*6.2832;n=Vector((math.cos(q),.05,math.sin(q)));R=r0+(r1-r0)*i/(len(P)-1);bp.append(p+n*R);bn.append(n.normalized());bu.append(((.02+k/sg*.96)/2,p.y*.45))
    for i in range(len(P)-1):
        for k in range(sg): x=b+i*(sg+1)+k;bi.extend((x,x+sg+1,x+1,x+1,x+sg+1,x+sg+2))
def side_(f,r): s=f.cross(Vector((r.uniform(-1,1),r.uniform(-.35,1),r.uniform(-1,1))));return s.normalized() if s.length>.05 else Vector((1,0,0))
def cypress(seed,H_,R_,n):
    r=random.Random(seed);U=r.uniform;bp=[];bn=[];bu=[];bi=[];cards=[];stick([Vector((0,-.1,0)),Vector((.02,1,0)),Vector((0,H_*.8,.02))],.13,.03,bp,bn,bu,bi,7)
    for i in range(n):
        v=((i+.5)/n)**.92;y=.25+v*(H_-.95);R=R_*min(1,.45+v*3.2)*max(.0,1-v**1.9)**.8;a=i*2.39996+U(-.3,.3);k=U(.45,.78);f=Vector((math.cos(a)*U(.12,.42),1,math.sin(a)*U(.12,.42))).normalized();sd=f.cross(Vector((math.cos(a+U(-.9,.9)),0,math.sin(a+U(-.9,.9))))).normalized();cards.append((Vector((math.cos(a)*R*k,y,math.sin(a)*R*k)),f,sd,U(.62,1.0)*(1-.25*v),3))
    V,N,UV,I,F=mesh(cards,Vector((0,H_*.45,0)),R_,H_);N=[Vector((v.x*1.4+n.x*.5,n.y*.25+.12,v.z*1.4+n.z*.5)).normalized() for v,n in zip(V,N)];return fin(seed,V,N,UV,I,F,bp,bn,bu,bi,n)
def bush(seed,H_,R_,cells,cs,n,st=5,low=-.85):
    r=random.Random(seed);U=r.uniform;bp=[];bn=[];bu=[];bi=[];cards=[];c0=H_*.44
    for i in range(st): a=i*6.283/st+U(-.4,.4);stick([Vector((math.cos(a)*.05,-.05,math.sin(a)*.05)),Vector((math.cos(a)*R_*.3,c0*.8,math.sin(a)*R_*.3)),Vector((math.cos(a)*R_*.55,H_*.72,math.sin(a)*R_*.55))],.025,.008,bp,bn,bu,bi,3)
    for i in range(n):
        y=1-(1-low)*(i+.5)/n;a=i*2.39996+U(-.3,.3);s=math.sqrt(max(0,1-y*y));k=U(.25,.72);lump=.84+.16*math.sin(a*3+seed)*math.cos(y*4);d=Vector((math.cos(a)*s,y,math.sin(a)*s));o=Vector((d.x*(R_-cs*.45)*k*lump,max(.08,c0+d.y*((H_-c0-cs*.35) if d.y>0 else c0)*k*lump),d.z*(R_-cs*.45)*k*lump));f=(d+Vector((U(-.6,.6),U(-.2,.7),U(-.6,.6)))).normalized();cards.append((o,f,side_(f,r),cs*U(.75,1.2),r.choice(cells)))
    V,N,UV,I,F=mesh(cards,Vector((0,c0*.6,0)),R_,H_)
    for v in V: v.y=max(.02,v.y)
    return fin(seed,V,N,UV,I,F,bp,bn,bu,bi,n)
umb=lambda v:(.62+1.0*v if v<.35 else math.sqrt(max(.06,1-((v-.45)/.60)**2)))
def palm(seed,h,lean,nF,Lf,w):
    r=random.Random(seed);U=r.uniform;bp=[];bn=[];bu=[];bi=[];V=[];N=[];UV=[];I=[];F=[];top=Vector((lean,h,lean*.4))
    ring=18;sg=10
    for i in range(ring*2+1):
        t=i/(ring*2);c=Vector((lean*t*t,h*t-.1*(1-t),lean*.4*t*t));R=w*(1.0+.5*max(0,1-t*7)**2-.12*t+(.10 if i%2 else 0))*(1.25 if t>.95 else 1)
        for k in range(sg+1): q=k/sg*6.2832;n=Vector((math.cos(q),.25 if i%2 else -.25,math.sin(q))).normalized();bp.append(c+Vector((math.cos(q)*R,0,math.sin(q)*R)));bn.append(n);bu.append(((.02+k/sg*.96)/2,t*h*.45))
        if i:
            for k in range(sg): x=(i-1)*(sg+1)+k;bi.extend((x,x+sg+1,x+1,x+1,x+sg+1,x+sg+2))
    for i in range(nF):
        u=i/(nF-1);a=i*2.39996+U(-.2,.2);an=1.38-u*1.75+U(-.1,.1);L=Lf*(.80+.28*math.sin(math.pi*min(1,u*.9+.15)))*U(.92,1.08);d=Vector((math.cos(a),0,math.sin(a)));sd=Vector((-d.z,0,d.x));p=top+d*.10;n=6;b=len(V);roll=U(-.35,.35)
        for s in range(n+1):
            t=s/n;tg=(d*math.cos(an)+Vector((0,1,0))*math.sin(an));up=sd.cross(tg);up=up if up.y>0 or an>1.2 else -up
            if s: p=p+tg*L/n
            S_=(sd*math.cos(roll*t)+up*math.sin(roll*t));W=L*.23
            for q in (-1,0,1): V.append(p+S_*q*W+up*(-abs(q)*W*(.45-.75*(1-t)*0)+ (0 if q else .0)));N.append((up*.9+S_*q*.5+Vector((0,.35,0))+d*.2).normalized());UV.append(((2+.004+(q*.5+.5)*.992)/3,(3-.004-t*.992)/3))
            an-=(.13+.20*t)*(1.15 if u<.7 else .7)
        for s in range(n):
            for q in (0,1): x=b+s*3+q;F.append((x,x+1,x+4,x+3));I.extend((x,x+1,x+4,x,x+4,x+3))
    return fin(seed,V,N,UV,I,F,bp,bn,bu,bi,nF)
K=[(0,tree(5,1.95,6.3,2.25,.125,[2],.84,7,4,3,rnd,115)),(0,tree(23,2.1,6.5,2.35,.135,[0,1,0],.84,7,4,3,rnd,115)),(8,tree(8,2.4,8.7,4.0,.27,[1,0,1,0],1.0,9,5,3,vase,190,.25)),(8,tree(31,2.3,8.4,3.9,.30,[0,1],1.08,9,5,3,rnd,200)),(4,tree(14,.9,3.3,1.5,.075,[4,4],.60,5,3,3,rnd,60)),(3,tree(41,4.7,9.2,3.15,.21,[6,7],1.02,9,5,3,umb,210)),(3,tree(52,5.2,8.9,2.9,.19,[7,6],.98,8,5,3,rnd,190)),(2,palm(61,6.1,.25,46,3.3,.19)),(2,palm(72,5.4,-.15,50,3.0,.22)),(1,cypress(81,8.7,.92,520)),(5,bush(91,2.05,1.5,[4,0,4],.60,300)),(5,bush(93,1.9,1.45,[2],.58,300)),(6,bush(95,1.2,1.15,[2,4],.42,170,4)),(6,bush(97,1.15,1.15,[0,5,0],.42,170,4)),(7,bush(99,1.75,1.2,[5,5,5,4],.50,230,4))]
out=[];B=bytearray()
def put(a): 
    while len(B)%4: B.append(0)
    o=len(B);B.extend(a.tobytes());return [o,a.size,{'i2':'Int16Array','u2':'Uint16Array','i1':'Int8Array','u1':'Uint8Array'}[a.dtype.str[1:]]]
HG={1:(8.8,2.1),5:(2.1,3.1),6:(1.25,2.4),7:(1.8,2.4),0:(6.5,5.6),8:(8.8,8.6),4:(3.3,3.4),3:(9.2,6.4),2:(8.6,7.)}
for k,(L,Bk) in K:
    hh=max(v.y for v in L[0]);rr=max(max(abs(v.x),abs(v.z)) for v in L[0]);sy=min(1.04,HG[k][0]*.99/hh);sx=min(1.04,HG[k][1]*.495/rr);print(k,'scale',round(sx,3),round(sy,3))
    for q in (L[0],Bk[0]):
        for v in q: v.x*=sx;v.z*=sx;v.y*=sy
    e={'k':k}
    for nm,(p,n,u,c,i),us in (('leaf',L,65535),('bark',Bk,8192)):
        n4=np.zeros((len(n),4));n4[:,:3]=np.array([list(x) for x in n])
        e[nm]={'p':put(np.round(np.array([list(x) for x in p])*3000).astype('<i2').ravel()),'n':put(np.round(n4*127).astype('<i1').ravel()),'u':put(np.clip(np.round(np.array(u)*us),0,65535).astype('<u2').ravel()),'c':put(np.round(np.array(c)*255).astype('<u1')),'i':put(np.array(i).astype('<u2'))}
    out.append(e)
h=json.dumps({'a':out}).encode();h+=b' '*((-len(h))%4);open('tree3.bin','wb').write(struct.pack('<I',len(h))+h+bytes(B));print(len(B))
