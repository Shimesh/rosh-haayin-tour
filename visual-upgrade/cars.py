# Cars of no particular make, in the shapes that fill Israeli streets. Every body is one smooth surface S(u,v); everything drawn on it (glass, lamps, seams)
# is worked out from the real position of each point, so front, side and roof meet without a seam. x ahead, y up, z to the right; half a car, mirrored.
import numpy as np,json,struct,cv2,sys
from scipy.interpolate import PchipInterpolator as PC
c=lambda pts:(lambda f:(lambda x:f(np.clip(x,pts[0][0],pts[-1][0]))))(PC(*zip(*pts)))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
T={}
T['hatch']=dict(L=4.22,wx=(1.32,-1.27),R=.318,glass=dict(A=((1.02,.93),(.34,1.41)),D=((-1.50,1.0),(-1.18,1.38)),B=(-.33,),q=(-1.12,)),ws=(.40,1.13),rw=(-1.98,-1.66),doors=((.86,.30),(-.32,.30),(-1.02,.62)),
 top=[(-2.11,.96),(-2.02,1.05),(-1.90,1.20),(-1.70,1.385),(-1.45,1.455),(-.7,1.505),(0,1.50),(.36,1.455),(.75,1.255),(1.12,1.025),(1.45,.965),(1.85,.875),(2.11,.76)],
 belt=[(-2.11,.93),(-1.7,.985),(-.9,.955),(.4,.915),(1.05,.905),(1.5,.875),(1.85,.80),(2.11,.70)],
 rw_=[(-2.11,.60),(-1.8,.59),(-1.2,.60),(.35,.60),(.75,.66),(1.12,.745),(1.6,.70),(2.11,.58)],
 W=[(-2.11,.70),(-1.9,.81),(-1.35,.875),(0,.885),(1.35,.878),(1.8,.82),(2.11,.68)],clad=0,lampr=(.76,1.0),lampf=(.62,.76))
T['mini']=dict(L=3.62,wx=(1.14,-1.13),R=.288,glass=dict(A=((.98,.98),(.36,1.42)),D=((-1.38,1.05),(-1.18,1.40)),B=(-.26,),q=(-1.02,)),ws=(.42,1.08),rw=(-1.72,-1.50),doors=((.84,.30),(-.25,.30),(-.92,.62)),
 top=[(-1.81,.98),(-1.76,1.10),(-1.68,1.24),(-1.52,1.42),(-1.3,1.475),(-.6,1.50),(0,1.495),(.36,1.46),(.7,1.28),(1.06,1.05),(1.35,.985),(1.62,.90),(1.81,.78)],
 belt=[(-1.81,.95),(-1.5,1.02),(-.7,.985),(.4,.94),(1.0,.92),(1.35,.89),(1.62,.82),(1.81,.72)],
 rw_=[(-1.81,.54),(-1.5,.55),(-1,.555),(.35,.555),(.7,.60),(1.06,.68),(1.4,.64),(1.81,.54)],
 W=[(-1.81,.68),(-1.6,.76),(-1.15,.80),(0,.805),(1.15,.80),(1.55,.76),(1.81,.64)],clad=0,lampr=(.80,1.10),lampf=(.64,.80))
T['sedan']=dict(L=4.62,wx=(1.42,-1.30),R=.325,glass=dict(A=((1.02,.93),(.28,1.36)),D=((-1.46,1.0),(-.98,1.34)),B=(-.36,),q=(-1.12,)),ws=(.34,1.14),rw=(-1.72,-1.02),doors=((.90,.30),(-.35,.30),(-1.05,.64)),
 top=[(-2.31,.98),(-2.2,1.045),(-2.0,1.065),(-1.74,1.085),(-1.35,1.275),(-1.0,1.385),(-.5,1.44),(0,1.445),(.30,1.405),(.7,1.205),(1.14,.985),(1.6,.93),(2.0,.845),(2.31,.72)],
 belt=[(-2.31,.94),(-2.0,1.0),(-1.5,.99),(-.8,.955),(.4,.905),(1.1,.885),(1.6,.85),(2.0,.775),(2.31,.66)],
 rw_=[(-2.31,.62),(-1.95,.68),(-1.7,.70),(-1.3,.63),(-.9,.585),(.3,.585),(.7,.65),(1.14,.76),(1.7,.72),(2.31,.58)],
 W=[(-2.31,.71),(-2.05,.83),(-1.4,.89),(0,.90),(1.45,.89),(1.95,.83),(2.31,.68)],clad=0,lampr=(.76,.93),lampf=(.60,.72))
T['suv']=dict(L=4.48,wx=(1.36,-1.32),R=.352,glass=dict(A=((1.02,1.09),(.36,1.56)),D=((-1.66,1.16),(-1.42,1.54)),B=(-.34,),q=(-1.14,)),ws=(.42,1.13),rw=(-2.12,-1.84),doors=((.88,.38),(-.33,.38),(-1.04,.74)),
 top=[(-2.24,1.10),(-2.17,1.20),(-2.08,1.34),(-1.9,1.535),(-1.65,1.61),(-.8,1.655),(0,1.65),(.36,1.605),(.72,1.42),(1.12,1.185),(1.5,1.13),(1.95,1.045),(2.24,.92)],
 belt=[(-2.24,1.07),(-1.8,1.135),(-.9,1.10),(.4,1.065),(1.05,1.055),(1.5,1.03),(1.95,.96),(2.24,.86)],
 rw_=[(-2.24,.64),(-1.9,.625),(-1.2,.635),(.35,.635),(.72,.69),(1.12,.78),(1.7,.75),(2.24,.63)],
 W=[(-2.24,.76),(-2.0,.87),(-1.4,.915),(0,.92),(1.4,.915),(1.95,.87),(2.24,.73)],clad=1,lampr=(.93,1.12),lampf=(.80,.90))
T['van']=dict(L=4.75,wx=(1.55,-1.42),R=.33,glass=dict(A=((1.62,1.12),(.98,1.72)),D=((.02,1.10),(.02,1.72)),B=(),q=()),ws=(1.02,1.78),rw=(9,9),doors=((1.42,.34),(.02,.34),(-1.02,.34)),
 top=[(-2.38,1.60),(-2.355,1.80),(-2.28,1.88),(-2.1,1.91),(-1,1.925),(.4,1.915),(.95,1.86),(1.35,1.58),(1.78,1.20),(2.05,1.10),(2.25,1.0),(2.38,.88)],
 belt=[(-2.38,1.10),(-1,1.09),(.6,1.08),(1.4,1.06),(1.8,1.02),(2.1,.94),(2.38,.82)],
 rw_=[(-2.38,.74),(-2.1,.775),(-1,.785),(.9,.77),(1.35,.76),(1.78,.80),(2.38,.62)],
 W=[(-2.38,.84),(-2.25,.90),(-1.5,.92),(0,.925),(1.5,.915),(2.05,.87),(2.38,.72)],clad=0,lampr=(.86,1.32),lampf=(.74,.98))
CAP=.10
def surf(t,U,V):
    """U,V in 0..1 -> position and what part of the section it is on: 0 floor 1 side 2 glasshouse 3 roof/bonnet, with the place along that part"""
    h=t['L']/2; top,belt,rw,Wf=c(t['top']),c(t['belt']),c(t['rw_']),c(t['W']); van=t['L']==4.75
    a,b=.17,.83; s=np.where(U<a,U/a,np.where(U>b,(1-U)/(1-b),1.)); xe=np.clip((U-a)/(b-a),0,1); 
    e=lambda q:.5-.5*np.cos(np.pi*q); xs=-(h-CAP)+(2*h-2*CAP)*(.72*xe+.28*e(xe))
    W=Wf(xs); B=belt(xs); Tp=np.maximum(top(xs),B+.015); rW=np.minimum(rw(xs),W-.05); mid=np.exp(-((xs/(h*.72))**8)); yb=.27-.075*mid+(.05 if t['clad'] else 0)
    side=PC([0,.10,.30,.56,.66,.86,1],[-.085,-.02,-.004,-.018,-.002,-.012,-.045])
    v0,v1,v2=.07,.45,.70; part=np.where(V<v0,0,np.where(V<v1,1,np.where(V<v2,2,3))); q0=np.clip(V/v0,0,1); q1=np.clip((V-v0)/(v1-v0),0,1); q2=np.clip((V-v1)/(v2-v1),0,1); q3=np.clip((V-v2)/(1-v2),0,1)
    z=np.where(part==0,(W-.085)*q0,0.); y=np.where(part==0,yb,0.)
    zs=W+side(q1); ys=yb+(B-yb)*q1; z=np.where(part==1,zs,z); y=np.where(part==1,ys,y)
    P0z=W-.045; dr=np.minimum(.055,(Tp-B)*.35); Ez=rW; Ey=Tp-dr
    k=q2; bow=.022*np.sin(np.pi*k)*np.clip((Tp-B)/.4,0,1); r=.22
    zz=P0z+(Ez-P0z)*k+bow; yy=B+(Ey-B)*k
    # round the edge between the side windows and the roof
    zr=Ez*(1-q3); yr=Ey+(Tp-Ey)*(1-(1-q3)**2.6)
    f=np.clip((k-(1-r))/r,0,1); zz=zz-f*f*.018; g=np.clip(1-q3/.16,0,1); yr=yr-0*g; zr=zr-g*g*.018
    z=np.where(part==2,zz,np.where(part==3,zr,z)); y=np.where(part==2,yy,np.where(part==3,yr,y))
    # ends: the section closes over a rounded face
    x=xs.copy(); cap=s<1; fr=U>b; ym=np.where(fr,.56 if not t['clad'] else .66,.68 if not van else 1.05); sq=np.clip(s,0,1)
    bul=CAP*(1-sq**8)**(1/2.2); z=np.where(cap,z*sq,z); y=np.where(cap,ym+(y-ym)*sq,y); x=x+np.where(fr,1,-1)*np.where(cap,bul,0)
    yb2=.52 if not t['clad'] else .60; nose=np.where(y>yb2+.06,.22*np.clip(y-yb2-.06,0,1),0)+np.where(y<.36,.35*np.clip(.36-y,0,1),0); tail=np.where(y>.66,.13*np.clip(y-.66,0,1),0)*(0 if van else 1)+np.where(y<.40,.30*np.clip(.40-y,0,1),0)
    x=x-np.where(cap&fr,nose*(1-sq**6),0)+np.where(cap&~fr,tail*(1-sq**6),0)
    return x,y,z,part,(q1,q2,q3),xs,(B,Tp,W,rW,yb),s
def inpoly(x,y,P,aa=.004):
    d=np.full(x.shape,-1e9)
    n=len(P); A=sum(P[i][0]*P[(i+1)%n][1]-P[(i+1)%n][0]*P[i][1] for i in range(n)); sg=1 if A>0 else -1
    for i in range(n):
        (ax,ay),(bx,by)=P[i],P[(i+1)%n]; l=np.hypot(bx-ax,by-ay); d=np.maximum(d,sg*((by-ay)*(x-ax)-(bx-ax)*(y-ay))/l)
    return d      # signed distance, inside < 0 (convex)
def tex(t,N=(2048,1024)):
    w,h=N; U,V=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h); x,y,z,part,(q1,q2,q3),xs,(B,Tp,W,rW,yb),s=surf(t,U,V); L=t['L']; H=L/2; van=L==4.75; clad=t['clad']; g=t['glass']
    C=np.ones((h,w,3))*.93; K=np.ones((h,w))      # colour, class: 1 paint .75 plastic .5 lamp .25 glass 0 hole
    def lay(m,col,k):
        m=np.clip(m,0,1)[...,None]; col=np.asarray(col); col=col if col.ndim==3 else np.broadcast_to(col,C.shape); C[:]=C*(1-m)+col*m; kk=k if np.ndim(k) else np.full(K.shape,float(k)); K[:]=np.where(m[...,0]>.96,kk,K)
    aa=.0035; fill=lambda d,e=aa:np.clip(.5-d/e/2,0,1); lineat=lambda d,wd=.0035:np.clip(1.4-np.abs(d)/wd,0,1)
    cap=s<1; front=(U>.5); side=(part==1)|(part==2)
    # soft shade of the lower body, creases
    C*= (1-.16*ss(.52,.24,y)*((part==1)|(part==0)))[...,None]
    # sills, bumpers, cladding
    sill=yb+.075+(.09 if clad else 0); lay(fill(y-sill),(.055,.056,.06),.75)
    lay(((part==0)&(s>.93))*1.,(.03,.03,.032),.75)
    for wx in t['wx']:
        d=np.hypot(x-wx,y-t['R']); Ra=t['R']+.052; on=(part<=1)&~cap
        if clad: lay(fill(d-Ra-.062)*on,(.055,.056,.06),.75)
        lay(lineat(d-Ra-.004,.007)*on*.8,(.04,.04,.04),1)
    # front: lamps that wrap round the corner, grille, lower intake
    H1=H-.0; h_=z+1.05*np.clip(H-.11-x,0,1)*front*1.0; F=front&(x>H-.62)&(part>=1)
    y0,y1=t['lampf']; hb=np.clip((h_-.34)/.72,0,1); ylo=y0+.035*hb+.0; yhi=y1-.045*(1-hb)+.055*hb; dl=np.maximum(np.maximum(ylo-y,y-yhi),np.maximum(.36-h_+.6*(yhi-y),h_-1.06+(.8*(y-ylo)))) if not van else np.maximum(np.maximum(ylo-y,y-yhi),np.maximum(.46-h_,h_-1.12+.3*(y-ylo)))
    lay(fill(dl-.010)*F,(.02,.02,.022),.75); inner=np.ones(C.shape)*np.array([.40,.43,.47]); cy=(ylo+yhi)/2
    for cx,r in((.56,.045),(.72,.050)):
        rr=np.hypot(h_-cx,(y-cy)); inner=np.where((rr<r)[...,None],np.array([.10,.11,.13])+.55*np.exp(-((h_-cx+.013)**2+(y-cy-.014)**2)/.00022)[...,None],inner); inner=np.where((np.abs(rr-r)<.006)[...,None],[.86,.88,.90],inner)
    inner=np.where((np.abs(y-ylo-.013)<.0065)[...,None],[1.,1.,1.],inner); inner=np.where(((h_>.86)&(h_<.98)&(y>cy-.01))[...,None],[.95,.55,.18],inner)
    lay(fill(dl)*F,inner,.5)
    gy0,gy1=(y0-.005,y1-.055) if not van else (.70,.80); dg=np.maximum(np.maximum(gy0-y,y-gy1),z-(.36-.5*(gy1-y))); lay(fill(dg)*F*cap,(.02,.02,.022)+.05*(np.abs(((y-gy0)*46)%1-.5)<.17)[...,None],.75); lay(lineat(y-gy1-.006,.006)*(z<.36)*F*cap,(.62,.64,.66),.75)
    ly=.43 if not clad else .50; di=np.maximum(np.maximum(.255-y+(.05 if clad else 0),y-ly),z-(.50+.35*(y-.25))); mesh=((np.abs((z*30+y*30)%1-.5)<.15)|(np.abs((z*30-y*30)%1-.5)<.15)); lay(fill(di)*F*cap,(.018,.018,.02)+.055*mesh[...,None],.75)
    fg=np.hypot((z-.66)*1.0,(y-(ly-.075))*1.5); lay(fill(fg-.060)*F,(.03,.03,.032),.75); lay(fill(fg-.034)*F,(.78,.80,.83),.5)
    lay(lineat(y-.52-(.06 if clad else 0)-.05*z,.003)*F*cap*.35*(z>.40),(.25,.25,.25),1)
    # rear: lamps, bumper, lid
    Rr=(~front)&(x<-H+.60)&(part>=1); hr=z+1.05*np.clip(x+H-.11,0,1); a0,a1=t['lampr']
    if van: dr=np.maximum(np.maximum(a0-y,y-a1),np.maximum(.70-z,x+H-.20))
    else: dr=np.maximum(np.maximum(a0+.03*(1-np.clip((hr-.4)/.5,0,1))-y,y-a1+.02*np.clip(hr-.5,0,1)),np.maximum(.38-hr+.5*(a1-y),hr-1.02+.5*(y-a0)))
    red=np.ones(C.shape)*np.array([.27,.006,.010]); ym=(a0+a1)/2; red=np.where((np.abs(y-ym-.02)<.011)[...,None],[.72,.035,.03],red); red=np.where(((np.abs(y-a0-.045)<.018)&(hr>.50)&(hr<.78))[...,None],[.62,.60,.58],red); red=red*(.82+.30*(np.abs((hr*42)%1-.5)<.33))[...,None]
    lay(fill(dr-.008)*Rr,(.03,.02,.02),.75); lay(fill(dr)*Rr,red,.5)
    by=.36 if not clad else .46; db=np.maximum(y-by,z-.70); lay(fill(db)*Rr*cap,(.05,.05,.053),.75); rf=np.maximum(np.abs(y-by-.045)-.014,np.abs(z-.60)-.075); lay(fill(rf)*Rr*cap,(.55,.03,.03),.5)
    lay(lineat(y-(.60 if not van else .52),.0045)*Rr*cap*(z<.62)*.9,(.05,.05,.05),1); lay(lineat(z-(.62 if not van else .0),.0045)*Rr*cap*(y>.58)*.8,(.05,.05,.05),1)
    # windscreen, rear window
    x0,x1=t['ws']; up=part==3; zin=z/np.maximum(rW,.1); dw=np.maximum(np.maximum(x0-x,x-x1),(zin-.985)*rW); lay(fill(dw)*up*~cap,(.012,.012,.014),.75)
    tint=lambda n:np.ones(C.shape)*np.array([.030,.036,.040])*n; dash=np.clip((x-(x1-.33))/.33,0,1); gl=tint(1+.9*dash[...,None]); lay(fill(dw+.035)*up*~cap,gl,.25)
    for za,zb in((.05,.60),): lay(lineat(x-(x1-.045-.05*z),.007)*up*(z<.62)*~cap*.9,(.02,.02,.02),.75)
    if t['rw'][0]<5:
        r0,r1=t['rw']; dq=np.maximum(np.maximum(r0-x,x-r1),(zin-.96)*rW); lay(fill(dq)*up*~cap,(.012,.012,.014),.75); heat=(np.abs((x*28)%1-.5)<.05)*.018; lay(fill(dq+.03)*up*~cap,tint(1.)+heat[...,None],.25)
    else:
        dq=np.maximum(np.maximum(1.22-y,y-1.70),np.maximum(z-.66,.06-z)); lay(fill(dq-.02)*Rr*cap,(.02,.02,.02),.75); lay(fill(dq)*Rr*cap,tint(1.),.25)
    # bonnet and boot seams
    lay(lineat(x-(x1+.035),.004)*(up)*.8,(.06,.06,.06),1); lay(lineat(z-(rW-.035),.0035)*up*(x>x1+.03)*(~cap)*.7,(.08,.08,.08),1)
    if t is T['sedan']: lay(lineat(z-(rW-.05),.0035)*up*(x<t['rw'][0]-.04)*.7,(.08,.08,.08),1); lay(lineat(x-(t['rw'][0]-.05),.004)*up*.7,(.06,.06,.06),1)
    # side windows: one dark band, glass inside it
    if True:
        (ax,ay),(bx,by_)=g['A']; (dx,dy),(ex,ey)=g['D']; gs=part==2; lo=B+.028; hi=Tp-.075; fa=x-(ax+(bx-ax)*(y-ay)/(by_-ay)); fd=(dx+(ex-dx)*(y-dy)/(ey-dy))-x; ds=np.maximum(np.maximum(lo-y,y-hi),np.maximum(fa,fd)); lay(fill(ds-.018)*gs*~cap,(.014,.014,.016),.75)
        dgw=ds+.004
        for b in g['B']: dgw=np.maximum(dgw,.040-np.abs(x-b))
        for b in g['q']: dgw=np.maximum(dgw,.018-np.abs(x-b+(.10*(y-1.1))))
        dgw=np.maximum(dgw,.018-np.abs(x-(g['A'][0][0]-.30))) if not van else dgw
        seat=np.zeros(x.shape); 
        for sx in((.12,-.78) if not van else (.42,)): seat=np.maximum(seat,ss(.012,-.012,np.maximum(np.abs(x-sx)-.075,np.abs(y-(Tp-.30))-.085)))
        gl=tint(1.)*(1+1.2*ss(.0,.35,(hi-y))[...,None]*0+.7*seat[...,None]); lay(fill(dgw)*gs*~cap,gl,.25); lay(lineat(y-lo+.012,.006)*gs*(fa<.02)*(fd<.02)*~cap,(.10,.10,.105),.75)
    # doors
    D=t['doors']; sd=(part==1)&~cap; under=sill+.02
    for i,(px,slope) in enumerate(D):
        w_=x-(px-(.05*np.sin((y-under)*3)) ); dd=np.abs(w_); lay(lineat(dd,.0042)*sd*(y>under)*(np.hypot(x-t['wx'][0],y-t['R'])>t['R']+.09)*(np.hypot(x-t['wx'][1],y-t['R'])>t['R']+.09)*.92,(.035,.035,.035),1)
    lay(lineat(y-under,.0042)*sd*(x<D[0][0])*(x>D[-1][0])*.9,(.035,.035,.035),1)
    hy=B-.085; 
    for px in([D[1][0]+.14,D[2][0]+.17] if not van else [D[1][0]+.14,D[1][0]-.16]):
        dh=np.maximum(np.abs(x-px)-.092,np.abs(y-hy)-.0135); lay(fill(dh-.010)*sd*.55,(.30,.30,.30),1); lay(fill(dh)*sd,(.86,.86,.86),1); lay(fill(np.maximum(np.abs(x-px)-.09,np.abs(y-hy+.014)-.004))*sd*.8,(.15,.15,.15),1)
    lay(lineat(np.hypot(x-(t['wx'][1]-.12),y-(B-.13))-.075,.0035)*sd*.6*(0 if van else 1),(.08,.08,.08),1)
    if van: lay(lineat(y-1.02,.006)*sd*(x<-.05)*.55,(.10,.10,.10),1)
    # wheel openings
    for wx in t['wx']:
        d=np.hypot(x-wx,y-t['R']); on=(part<=1)&~cap; K[(d<t['R']+.052)&on]=0
    C=np.clip(C,0,1); a=np.dstack([C,K]); half=cv2.resize(a[...,:3].astype(np.float32),(w//2,h//2),interpolation=cv2.INTER_AREA); k2=np.maximum(np.maximum(K[::2,::2],K[1::2,::2]),np.maximum(K[::2,1::2],K[1::2,1::2]))*np.where(np.minimum(np.minimum(K[::2,::2],K[1::2,::2]),np.minimum(K[::2,1::2],K[1::2,1::2]))==0,0,1)
    k2=cv2.dilate(k2.astype(np.float32),np.ones((3,3))); srgb=np.where(half<=.0031308,half*12.92,1.055*half**(1/2.4)-.055); return np.dstack([srgb,k2])
def mesh(t,nu,nv,uu=None):
    b=(.17,.83); us=np.r_[np.linspace(0,1,max(3,nu//7))**.75*.17,np.linspace(.17,.83,nu)[1:-1],1-(np.linspace(0,1,max(3,nu//7))**.75*.17)[::-1]]
    vs=np.r_[np.linspace(0,.07,2)[:-1],np.linspace(.07,.45,max(4,int(nv*.36)))[:-1],np.linspace(.45,.70,max(4,int(nv*.30)))[:-1],np.linspace(.70,1,max(4,int(nv*.32)))]
    U,V=np.meshgrid(us,vs,indexing='ij'); x,y,z,*_=surf(t,U,V); P=np.stack([x,y,z],-1); n,m=U.shape; I=[]
    for i in range(n-1):
        for j in range(m-1): a=i*m+j; I+=[(a,a+m,a+m+1),(a,a+m+1,a+1)]
    P=P.reshape(-1,3); uv=np.stack([U,V],-1).reshape(-1,2); I=np.array(I); 
    # smooth normals from the surface itself
    e=1e-3; f=lambda du,dv:np.stack(surf(t,np.clip(U+du,.0005,.9995),np.clip(V+dv,.0005,.9995))[:3],-1); A=f(e,0)-f(-e,0); Bq=f(0,e*2)-f(0,-e*2); N=np.cross(Bq,A).reshape(-1,3)
    fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); Q=np.zeros_like(P)
    for k in range(3): np.add.at(Q,I[:,k],fn)
    l=np.linalg.norm(N,axis=1,keepdims=True); N=np.where(l>1e-9,N/np.maximum(l,1e-12),0); ql=np.linalg.norm(Q,axis=1,keepdims=True); Q=Q/np.maximum(ql,1e-12)
    if (Q[:,1]*(P[:,1]>1)).sum()<0: I=I[:,::-1]; Q=-Q
    N=np.where((N*Q).sum(1,keepdims=True)<0,-N,N); N=np.where((np.abs((N*Q).sum(1,keepdims=True))<.5),Q,N)
    cl=np.abs(P[:,2])<1e-6; N[cl,2]=0; N/=np.maximum(1e-9,np.linalg.norm(N,axis=1,keepdims=True))
    M=P*[1,1,-1]; o=len(P); return np.r_[P,M],np.r_[N,N*[1,1,-1]],np.r_[uv,uv],np.r_[I,I[:,::-1]+o]
def extras(t,hi):
    """wheels, wheel wells, mirrors, plates: uv into the shared parts picture"""
    P=[];N=[];U=[];I=[]
    def quad(p,uv,n=None):
        o=len(P); nn=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0])); nn=nn/np.linalg.norm(nn) if n is None else n
        for a,b in zip(p,uv): P.append(a);N.append(nn);U.append(b)
        I.extend([(o,o+1,o+2),(o,o+2,o+3)])
    R=t['R']; Wf=c(t['W']); n=26 if hi else 10; dark=(.52,.02); cx,cy,cr=.25,.25,.245
    for wx in t['wx']:
        zo=float(Wf(wx))-.012
        for sg in(1,-1):
            ring=lambda r,z,nz,nr:[((wx+np.cos(a)*r,R+np.sin(a)*r,sg*z),(np.cos(a)*nr,np.sin(a)*nr,sg*nz),(cx+np.cos(a)*cr*r/R,cy-np.sin(a)*cr*r/R)) for a in np.linspace(0,2*np.pi,n+1)]
            rr=[ring(0,zo-.055,1,0),ring(R*.60,zo-.035,1,0),ring(R*.68,zo-.012,.9,-.4),ring(R*.72,zo-.004,1,0),ring(R*.90,zo,1,.2),ring(R*.985,zo-.018,.6,.8)] if hi else [ring(0,zo-.045,1,0),ring(R*.70,zo-.008,1,0),ring(R*.985,zo-.006,.9,.4)]
            tr=[(p,q,dark) for p,q,_ in ring(R*1.0,zo-.05,0,1)]; tb=[(p,q,dark) for p,q,_ in ring(R*1.0,zo-.22,0,1)]; rr+= [tr,tb] if hi else [tb]
            for A,Bb in zip(rr,rr[1:]):
                o=len(P)
                for a,b in zip(A,Bb): 
                    for p,q,u in(a,b): P.append(p);N.append(np.array(q)/max(1e-9,np.linalg.norm(q)));U.append(u)
                for i in range(n): f=[(o+2*i,o+2*i+1,o+2*i+3),(o+2*i,o+2*i+3,o+2*i+2)]; I.extend(f if sg>0 else [x[::-1] for x in f])
            # the dark inside of the wheel opening
            Ra=R+.055; m=12 if hi else 6; o=len(P)
            for a in np.linspace(-.25,np.pi+.25,m+1):
                for z in(zo+.004,zo-.42): P.append((wx+np.cos(a)*Ra,R+np.sin(a)*Ra,sg*z));N.append((-np.cos(a),-np.sin(a),0));U.append(dark)
            for i in range(m): f=[(o+2*i,o+2*i+1,o+2*i+3),(o+2*i,o+2*i+3,o+2*i+2)]; I.extend(f+[x[::-1] for x in f])
            o=len(P); P.append((wx,R,sg*(zo-.40)));N.append((0,0,sg));U.append(dark)
            for a in np.linspace(-.25,np.pi+.25,m+1): P.append((wx+np.cos(a)*Ra,R+np.sin(a)*Ra,sg*(zo-.40)));N.append((0,0,sg));U.append(dark)
            I.extend([(o,o+1+i,o+2+i) for i in range(m)]+[(o,o+2+i,o+1+i) for i in range(m)])
    H=t['L']/2
    def yz(U0,yy):
        us=np.full(400,U0); vs=np.linspace(0,1,400); x,y,z,*_=surf(t,us,vs); return x
    # plates lie just outside the body; find how far it reaches at that height
    us,vs=np.meshgrid(np.linspace(0,.17,40),np.linspace(0,1,200)); xr,yr,zr,*_=surf(t,us,vs); xf,yf,zf,*_=surf(t,1-us,vs)
    def reach(x,y,z,yy,sgn): m=(np.abs(y-yy)<.05)&(z<.25); return (x[m]*sgn).max()+.012
    yp=.475 if not t['clad'] else .56; X=reach(xf,yf,zf,yp,1); quad([(X,yp-.055,.26),(X,yp-.055,-.26),(X,yp+.055,-.26),(X,yp+.055,.26)],[(.02,.72),(.98,.72),(.98,.52),(.02,.52)])
    yp=.70 if not t['clad'] else .80; yp=.62 if t['L']==4.75 else yp; X=reach(xr,yr,zr,yp,-1); quad([(-X,yp-.055,-.26),(-X,yp-.055,.26),(-X,yp+.055,.26),(-X,yp+.055,-.26)],[(.02,.72),(.98,.72),(.98,.52),(.02,.52)])
    # mirrors
    mx=t['glass']['A'][0][0]-.22; my=float(c(t['belt'])(mx))+.075; mz=float(Wf(mx))-.03
    for sg in(1,-1):
        k=8 if hi else 4; o=len(P); C0=np.array([mx,my,sg*(mz+.13)]); S=np.array([.075,.068,.125])
        for i in range(k+1):
            for j in range(k+1):
                a,b=np.pi*i/k,2*np.pi*j/k; q=np.array([np.cos(a),np.sin(a)*np.cos(b),np.sin(a)*np.sin(b)]); q2=np.sign(q)*np.abs(q)**.62; p=C0+q2*S; p[0]=max(p[0],mx-.045); P.append(tuple(p));N.append(q);U.append((.75,.25) if q[0]>-.55 else (.90,.40))
        for i in range(k):
            for j in range(k): a=o+i*(k+1)+j; f=[(a,a+k+1,a+k+2),(a,a+k+2,a+1)]; I.extend(f)
        quad([(mx-.03,my-.05,sg*(mz-.03)),(mx+.05,my-.05,sg*(mz-.03)),(mx+.03,my-.02,sg*(mz+.05)),(mx-.03,my-.02,sg*(mz+.05))],[dark]*4); a=len(P)-4; I.extend([(a,a+2,a+1),(a,a+3,a+2)])
    return np.array(P,float),np.array(N,float),np.array(U,float),np.array(I)
def partpic(n=512):
    """a wheel, a yellow plate, paint, mirror glass"""
    m=n*2; a=np.zeros((m,m,4)); y,x=np.mgrid[0:m,0:m]/m+.5/m; a[...,:3]=.012; a[...,3]=.75
    r=np.hypot(x-.25,y-.25)/.245; th=np.arctan2(y-.25,x-.25); W=lambda q,k:np.clip(.5-q/k,0,1); px=.006
    C=np.ones((m,m,3))*.020; C=np.where((r<.70)[...,None],.018,C); 
    f=(th/(2*np.pi)*5)%1-.5; ang=f*2*np.pi/5; d1=np.abs(np.abs(ang)*r-.075-.02*r); sp=W(d1-.040+.012*r,px)*(r<.66)*(r>.10); shade=.50+.24*np.cos(th-2.2)+.10*(1-r); C=C*(1-sp[...,None])+(np.array([.62,.64,.67])*shade[...,None])*sp[...,None]
    rim=W(np.abs(r-.675)-.035,px); C=C*(1-rim[...,None])+np.array([.60,.62,.65])*(.62+.35*np.cos(th-2.2))[...,None]*rim[...,None]; hub=W(r-.13,px); C=C*(1-hub[...,None])+np.array([.42,.44,.46])*hub[...,None]; cap=W(r-.075,px); C=C*(1-cap[...,None])+np.array([.10,.10,.11])*cap[...,None]
    for k in range(5): q=np.hypot(x-.25-.245*.105*np.cos(k*1.2566+.63),y-.25-.245*.105*np.sin(k*1.2566+.63))/.245; C=np.where((q<.014)[...,None],.03,C)
    disc=((r<.50)&(r>.16)&(sp<.4)); C=np.where(disc[...,None],.075+.03*np.cos(th*2+1)[...,None],C)
    ty=(r>.72); C=np.where(ty[...,None],.022+.010*(np.abs((r*40)%1-.5)<.12)[...,None]+.012*((np.abs(r-.86)<.03)&(np.abs((th*9)%1-.5)<.28))[...,None],C); b=(x<.5)&(y<.5); a[b,:3]=C[b]
    b=(x>.62)&(x<.84)&(y<.5); a[b]=[.93,.93,.93,1]; b=(x>=.84)&(y<.5); a[b]=[.10,.13,.16,.25]
    im=np.zeros((m//4,m,3),np.uint8); im[:]=(32,196,240); hh,ww=im.shape[:2]; cv2.rectangle(im,(3,3),(ww-4,hh-4),(20,20,20),5); cv2.rectangle(im,(8,8),(int(ww*.085),hh-9),(150,60,20),-1); cv2.putText(im,'123-45-678',(int(ww*.125),int(hh*.78)),cv2.FONT_HERSHEY_DUPLEX,hh/62,(18,18,18),max(3,hh//17),cv2.LINE_AA)
    im=cv2.resize(im,(int(m*.96),int(m*.20)),interpolation=cv2.INTER_AREA)[...,::-1]/255.; im=np.where(im<=.04045,im/12.92,((im+.055)/1.055)**2.4); y0=int(m*.52); a[y0:y0+im.shape[0],int(m*.02):int(m*.02)+im.shape[1],:3]=im; a[y0:y0+im.shape[0],:,3]=.75
    c_=cv2.resize(a[...,:3].astype(np.float32),(n,n),interpolation=cv2.INTER_AREA); k=a[::2,::2,3]; s=np.where(c_<=.0031308,c_*12.92,1.055*np.maximum(c_,1e-9)**(1/2.4)-.055); return np.dstack([s,k])
if __name__=='__main__':
    blob=bytearray(); out=[]
    def put(x):
        global blob
        while len(blob)%4: blob+=b'\0'
        o=len(blob); blob+=np.ascontiguousarray(x).tobytes(); return [o,int(x.size),{'int16':'Int16Array','uint16':'Uint16Array','int8':'Int8Array'}[x.dtype.name]]
    parts=partpic(); names=['hatch','sedan','suv','van','mini']; rows=[]
    for i,k in enumerate(names):
        t=T[k]; im=tex(t); rows.append(im); r=dict(name=k,len=t['L'])
        for l,(nu,nv) in(('hi',(58,26)),('lo',(20,12))):
            P,N,U,I=mesh(t,nu,nv); p,n,u,j=extras(t,l=='hi'); U=np.stack([U[:,0]*1024/1536,(U[:,1]*510/512+1/512+i)/5],1); u=np.stack([(1024+u[:,0]*512)/1536,u[:,1]*512/2560],1); J=np.r_[I,j+len(P)]; P=np.r_[P,p]; N=np.r_[N,n]; U=np.r_[U,u]
            r[l]=dict(p=put(np.round(P*10000).astype(np.int16)),n=put(np.round(np.c_[N,N[:,0]*0]*127).astype(np.int8)),u=put(np.round(np.clip(U,0,1)*65535).astype(np.uint16)),i=put(J.astype(np.uint16))); r[l+'t']=len(J)
        out.append(r); print(k,r['hit'],r['lot'])
    A=np.zeros((2560,1536,4)); A[...,3]=.75; A[...,:3]=.02
    for i,im in enumerate(rows): A[i*512:i*512+512,:1024]=im
    A[:512,1024:]=parts; A=np.clip(A,0,1); q=np.round(A*255).astype(np.uint8)
    cv2.imwrite('cars_c.webp',q[...,2::-1],[cv2.IMWRITE_WEBP_QUALITY,88]); cv2.imwrite('cars_k.png',q[...,3])
    cv2.imwrite('/tmp/ct.png',np.vstack([r[...,2::-1]*255 for r in rows[:3]])); j=json.dumps(dict(a=out),separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open('cars.bin','wb').write(struct.pack('<I',len(j))+j+bytes(blob)); print(len(blob))
