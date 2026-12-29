# The street cars, second cut: openings really cut round the wheels, a crease along the side, flatter bonnets, spoked wheels with depth. Same idea and format as cars.py.
import numpy as np,json,struct,cv2,sys
src=open('/home/claude/cars/cars.py').read().split("if __name__=='__main__':")[0]
def r(a,b,n=1):
    global src; assert src.count(a)==n,(src.count(a),a[:70]); src=src.replace(a,b)
r("side=PC([0,.10,.30,.56,.66,.86,1],[-.085,-.02,-.004,-.018,-.002,-.012,-.045])","side=PC([0,.08,.16,.30,.50,.66,.755,.785,.82,.90,1],[-.080,-.020,-.003,-.010,-.026,-.022,-.010,.004,-.010,-.022,-.045])")
r("zs=W+side(q1);","fl=sum(np.exp(-np.abs((xs-w)/.44)**4) for w in t['wx'])*(1-ss(.52,.80,q1))*ss(.0,.12,q1); zs=W+side(q1)+.022*fl;")
r("yr=Ey+(Tp-Ey)*(1-(1-q3)**2.6)","flat=ss(t['ws'][1]-.05,t['ws'][1]+.30,xs)+(ss(t['rw'][0]-.02,t['rw'][0]-.25,xs) if t['L']==4.62 else 0); yr=Ey+(Tp-Ey)*(1-(1-q3)**2.6)*(1-flat)+flat*(Tp-Ey)*(.80*(1-(1-np.clip(q3/.34,0,1))**2.4)+.20*(1-(1-q3)**2)-.10*np.exp(-((q3-.46)/.07)**2)*0)")
# lamps: a dark housing, a lens and a line of light, no eyes
i=src.index("inner=np.ones(C.shape)*np.array([.40,.43,.47])");j=src.index("    lay(fill(dl)*F,inner,.5)")
src=src[:i]+"""inner=np.ones(C.shape)*np.array([.085,.092,.105]); cy=(ylo+yhi)/2
    inner=inner+.16*(np.clip((y-ylo)/.10,0,1)*np.clip((h_-.40)/.5,0,1))[...,None]
    for cx,r in((.60,.036),(.745,.040)):
        dx=np.maximum(np.abs(h_-cx)-r*.55,0); rr=np.hypot(dx,(y-cy+.008)); inner=np.where((rr<r)[...,None],np.array([.05,.055,.07])+.75*np.exp(-((h_-cx+.012)**2+(y-cy-.006)**2)/.00016)[...,None],inner); inner=np.where((np.abs(rr-r)<.0045)[...,None],[.60,.63,.67],inner)
    bar=(np.abs(yhi-y-.016)<.0075)|((np.abs(h_-.905-.55*(y-cy))<.010)&(y>ylo+.012)); inner=np.where(bar[...,None],[1.,1.,1.],inner); inner=np.where(((h_>.935)&(h_<1.0)&(np.abs(y-cy)<.016))[...,None],[.75,.40,.10],inner)
"""+src[j:]
# a grille with real slats and a thin bright frame
r("(.02,.02,.022)+.05*(np.abs(((y-gy0)*46)%1-.5)<.17)[...,None],.75)","np.array([.012,.012,.013])+(.16*np.clip(1-np.abs(((y-gy0)*38)%1-.5)/.20,0,1))[...,None],.75); lay(fill(np.abs(dg)-.006)*F*cap,(.50,.52,.54),.75)")
# the opening in the picture is only for the far models; the near one is cut in the shape itself
r("K[(d<t['R']+.052)&on]=0","K[(d<t['R']+.018)&on]=0")
r("d=np.hypot(x-wx,y-t['R']); Ra=t['R']+.052; on=(part<=1)&~cap","d=np.hypot(x-wx,y-t['R']); Ra=t['R']+.040; on=(part<=1)&~cap")
r("lay(lineat(d-Ra-.004,.007)*on*.8,(.04,.04,.04),1)","pass")
# the lower half of nose and tail belongs to the floor strip of the surface: it gets its bumper and intake too
r("F=front&(x>H-.62)&(part>=1)","F=front&(x>H-.62)&((part>=1)|cap)"); r("Rr=(~front)&(x<-H+.60)&(part>=1)","Rr=(~front)&(x<-H+.60)&((part>=1)|cap)")
r("yb=.27-.075*mid+(.05 if t['clad'] else 0)","yb=.235-.060*mid+(.05 if t['clad'] else 0)"); r("sill=yb+.075+(.09 if clad else 0)","sill=yb+.050+(.10 if clad else 0)")
# one wide lower intake with a bright lip instead of two corners
r("np.maximum(.255-y+(.05 if clad else 0),y-ly)","np.maximum(.265-y+(.05 if clad else 0),y-ly)")
ns={'__name__':'c2'}; exec(compile(src,'cars_src','exec'),ns); globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
for k,R in dict(hatch=.328,mini=.300,sedan=.340,suv=.368,van=.342).items(): T[k]['R']=R
def bend(k,f,add):
    T[k][f]=[(x,y+np.interp(x,*zip(*add))) for x,y in T[k][f]]
for k in('hatch','sedan','mini','suv'):
    h=T[k]['L']/2; w=T[k]['ws'][1]; d={'hatch':.085,'sedan':.070,'mini':.060,'suv':.055}[k]
    for f in('top','belt'): bend(k,f,[(w,0),(w+.25,.022),(h-.25,d),(h,d)])
    a,b=T[k]['lampf']; T[k]['lampf']=(a+d*.85,b+d*.95)
T['hatch'].update(top=[(-2.11,.99),(-2.02,1.11),(-1.90,1.28),(-1.72,1.42),(-1.45,1.475)]+[p for p in T['hatch']['top'] if p[0]>-1],rw=(-1.985,-1.70))
T['hatch']['glass']['D']=((-1.66,1.0),(-1.36,1.40)); T['hatch']['glass']['q']=(-1.16,)
T['sedan']['glass']['D']=((-1.56,1.0),(-1.06,1.34))
GAP=.040
SIL,DSK,DRK=(.565,.15),(.565,.33),(.52,.02)
N0=640                       # a row of the picture; PAD lines of it repeat the edge, so nothing of the neighbour shows in the middle of the bonnet
PAD=12
UVv=lambda v,i:(i+(PAD+np.asarray(v)*(N0-2*PAD))/N0)/5
UVu=lambda u:(PAD/2+np.asarray(u)*(2*N0-PAD))/(3*N0)
def cut(t,P,N,U,I):
    """take the wheel openings out of the body with a clean edge; returns the edge as well"""
    P=list(map(np.array,P));N=list(map(np.array,N));U=list(map(np.array,U)); out=[]; edges={}
    Ra=t['R']+GAP; H=t['L']/2-.12
    A=np.array(P)
    d=np.full(len(A),9.); wi=np.zeros(len(A),int)
    for w,wx in enumerate(t['wx']):
        q=np.hypot(A[:,0]-wx,A[:,1]-t['R']); m=q<d; d[m]=q[m]; wi[m]=w
    low=np.array(U)[:,1]<.451; d=np.where(low&(np.abs(A[:,2])>.35),d,9.)-Ra; memo={}
    def mid(a,b):
        k=(min(a,b),max(a,b))
        if k not in memo:
            f=d[a]/(d[a]-d[b]); 
            p=P[a]+(P[b]-P[a])*f; n=N[a]+(N[b]-N[a])*f; n/=np.linalg.norm(n); wx=t['wx'][wi[a]]
            v=p[:2]-[wx,t['R']]; v*=Ra/np.linalg.norm(v); p=np.array([wx+v[0],t['R']+v[1],p[2]]); P.append(p);N.append(n);U.append(U[a]+(U[b]-U[a])*f); memo[k]=len(P)-1
        return memo[k]
    for f in I:
        s=[d[v]<0 for v in f]; c_=sum(s)
        if any(abs(d[v])>5 for v in f) and c_: out.append(f); continue
        if c_==0: out.append(f)
        elif c_<3:
            k=[i for i in range(3) if s[i]==(c_==1)][0]; a,b,c__=f[k],f[(k+1)%3],f[(k+2)%3]; p,q=mid(a,b),mid(a,c__)
            if c_==1: out+= [(p,b,c__),(p,c__,q)]
            else: out.append((a,p,q))
            for m in(p,q): edges.setdefault((wi[a],P[m][2]>0),set()).add(m)
    return np.array(P),np.array(N),np.array(U),np.array(out),edges
def lips(t,P,edges):
    """the turned-in edge of every opening"""
    p_=[];n_=[];u_=[];i_=[]; Ra=t['R']+GAP; col=(.52,.02) if t['clad'] else (.72,.25)
    for (w,pos),E in edges.items():
        wx=t['wx'][w]; sg=1 if pos else -1; th=np.array([np.arctan2(P[e][1]-t['R'],P[e][0]-wx) for e in E]); z=np.array([abs(P[e][2]) for e in E]); th=np.where(th<-np.pi/2,th+2*np.pi,th); o=np.argsort(th); th,z=th[o],z[o]; a=np.linspace(th[0],th[-1],25); zz=np.interp(a,th,z); zz=np.convolve(np.r_[zz[0],zz,zz[-1]],[.25,.5,.25],'valid'); o0=len(p_)
        rows=[(Ra+.016,-.002,(.25,.97)),(Ra+.004,.010,(.1,1.)),(Ra-.008,.006,(-.6,.8)),(Ra-.012,-.012,(-1,.1)),(Ra-.010,-.075,(-1,0))]
        for b,zq in zip(a,zz):
            for rr,dz,(nr,nz) in rows: p_.append((wx+np.cos(b)*rr,t['R']+np.sin(b)*rr,sg*(zq+dz))); n=np.array([np.cos(b)*nr,np.sin(b)*nr,sg*nz]); n_.append(n/np.linalg.norm(n)); u_.append(DRK if p_[-1][1]<.29 else col)
        m=len(rows)
        for i in range(len(a)-1):
            for j in range(m-1):
                q=o0+i*m+j; f=[(q,q+1,q+m+1),(q,q+m+1,q+m)]; i_+= f if sg<0 else [x[::-1] for x in f]
    return np.array(p_),np.array(n_),np.array(u_),np.array(i_)
def wheels(t):
    P=[];N=[];U=[];I=[]; R=t['R']; Wf=c(t['W']); n=28
    def ringstrip(rs,sg,wx,flip=False):
        for (r0,z0,n0,u0),(r1,z1,n1,u1) in zip(rs,rs[1:]):
            o=len(P)
            for a in np.linspace(0,2*np.pi,n+1):
                for rr,z,(nr,nz),u in((r0,z0,n0,u0),(r1,z1,n1,u1)):
                    q=np.array([np.cos(a)*nr,np.sin(a)*nr,sg*nz]); P.append((wx+np.cos(a)*rr,R+np.sin(a)*rr,sg*z));N.append(q/np.linalg.norm(q));U.append(u)
            for i in range(n): f=[(o+2*i,o+2*i+1,o+2*i+3),(o+2*i,o+2*i+3,o+2*i+2)]; I.extend(f if sg>0 else [x[::-1] for x in f])
    tyre=lambda q:(.25+.245*q,.25)
    for wx in t['wx']:
        zo=float(Wf(wx))+.004
        for sg in(1,-1):
            # tread, shoulder, side of the tyre, the edge of the rim, its inside, the back
            ringstrip([(R*.10,zo-.085,(0,1),DSK),(R*.50,zo-.085,(0,1),DSK),(R*.505,zo-.105,(0,1),DRK),(R*.655,zo-.115,(0,1),DRK),(R*.665,zo-.03,(-1,.1),SIL),(R*.69,zo-.006,(-.5,1),SIL),(R*.725,zo-.004,(.4,1),SIL),(R*.735,zo-.014,(0,1),DRK),(R*.84,zo-.001,(0,1),DRK),(R*.94,zo-.008,(.5,.8),DRK),(R*.99,zo-.028,(1,.4),DRK),(R,zo-.06,(1,0),DRK),(R,zo-.20,(1,0),DRK)],sg,wx)
            sp=5
            for k in range(sp):
                for tw in(-1,1):
                    a0=2*np.pi*k/sp+.3; o=len(P)
                    def pt(rr,off,z): 
                        ca,sa=np.cos(a0),np.sin(a0); return (wx+ca*rr-sa*off,R+sa*rr+ca*off,sg*z)
                    r0,r1=R*.13,R*.70; w0,w1=.017*R/.33,.015*R/.33; c0,c1=tw*.018*R/.33,tw*.040*R/.33; z0,z1=zo-.034,zo-.014; dp=.030
                    A=[pt(r0,c0-w0,z0),pt(r0,c0+w0,z0),pt(r1,c1+w1,z1),pt(r1,c1-w1,z1)]; m=[pt(r0,c0,z0+.006),pt(r1,c1,z1+.004)]; B=[pt(r0,c0-w0,z0-dp),pt(r0,c0+w0,z0-dp),pt(r1,c1+w1,z1-dp),pt(r1,c1-w1,z1-dp)]
                    def q4(a,b,c_,d_):
                        nn=np.cross(np.subtract(b,a),np.subtract(d_,a)); nn=nn/np.linalg.norm(nn); 
                        ctr=np.mean([a,b,c_,d_],0)-np.array(pt((r0+r1)/2,(c0+c1)/2,(z0+z1)/2-dp/2)); f=[(0,1,2),(0,2,3)]
                        if nn@ctr<0: nn=-nn; f=[x[::-1] for x in f]
                        o=len(P); P.extend([a,b,c_,d_]);N.extend([nn]*4);U.extend([SIL]*4);I.extend([tuple(o+v for v in x) for x in f])
                    q4(A[0],m[0],m[1],A[3]);q4(m[0],A[1],A[2],m[1]);q4(A[0],A[3],B[3],B[0]);q4(A[1],B[1],B[2],A[2])
            # hub
            ringstrip([(.0005,zo-.018,(0,1),DRK),(R*.085,zo-.019,(0,1),DRK),(R*.09,zo-.022,(.4,1),SIL),(R*.165,zo-.030,(.6,1),SIL),(R*.175,zo-.060,(1,0),SIL)],sg,wx)
            Ra=R+GAP-.004; m=14; o=len(P); zi=zo-.03
            for a in np.linspace(-.30,np.pi+.30,m+1):
                for z in(zi,zo-.44): P.append((wx+np.cos(a)*Ra,R+np.sin(a)*Ra,sg*z));N.append((-np.cos(a),-np.sin(a),0));U.append(DRK)
            for i in range(m): f=[(o+2*i,o+2*i+1,o+2*i+3),(o+2*i,o+2*i+3,o+2*i+2)]; I.extend(f+[x[::-1] for x in f])
            o=len(P); P.append((wx,R,sg*(zo-.42)));N.append((0,0,sg));U.append(DRK)
            for a in np.linspace(-.30,np.pi+.30,m+1): P.append((wx+np.cos(a)*Ra,R+np.sin(a)*Ra,sg*(zo-.42)));N.append((0,0,sg));U.append(DRK)
            I.extend([(o,o+1+i,o+2+i) for i in range(m)]+[(o,o+2+i,o+1+i) for i in range(m)])
    return np.array(P,float),np.array(N,float),np.array(U,float),np.array(I)
def rest(t,hi):
    """plates and mirrors of the first cut"""
    P,N,U,I=extras(t,hi); H=t['L']/2; k=len(P); 
    # wheels come first in extras; everything after the last wheel well is wanted
    last=np.where(np.hypot(P[:,0]-t['wx'][1],P[:,1]-t['R'])<1e-6)[0].max() ; m=13 if hi else 7; s=last+m+1; keep=I[(I>=s).all(1)]-s; return P[s:],N[s:],U[s:],keep
def row(im):      # paste with repeated edges
    h,w=N0-2*PAD,2*N0-PAD; b=cv2.resize(im[...,:3].astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); k=cv2.resize(im[...,3].astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); a=np.dstack([b,k]); return np.pad(a,((PAD,PAD),(PAD//2,PAD//2),(0,0)),mode='edge')
if __name__=='__main__':
    blob=bytearray(); out=[]
    def put(x):
        while len(blob)%4: blob.append(0)
        o=len(blob); blob.extend(np.ascontiguousarray(x).tobytes()); return [o,int(x.size),{'int16':'Int16Array','uint16':'Uint16Array','int8':'Int8Array'}[x.dtype.name]]
    parts=partpic(N0).astype(np.float32); 
    q=N0; parts[int(.02*q):int(.24*q)*1,int(.545*q):int(.60*q)]=[.60,.61,.63,.75]; parts[int(.26*q):int(.40*q),int(.545*q):int(.60*q)]=[.27,.27,.28,.75]
    names=['hatch','sedan','suv','van','mini']; rows=[]
    only=sys.argv[1:] 
    for i,k in enumerate(names):
        t=T[k]; im=tex(t,(4*N0,2*N0)); rows.append(row(im)); o=dict(name=k,len=t['L'])
        for l,(nu,nv) in(('hi',(60,28)),('lo',(26,14))):
            P,N,U,I=mesh(t,nu,nv); hi=l=='hi'
            if hi: P,N,U,I,E=cut(t,P,N,U,I); L=lips(t,P,E)
            U=np.stack([UVu(U[:,0]),UVv(np.clip(U[:,1],0,1),i)],1); X=[wheels(t),L,rest(t,True)] if hi else [extras(t,False)]
            for p,n,u,j in X:
                u=np.stack([(2*N0+u[:,0]*N0)/(3*N0),u[:,1]/5],1); I=np.r_[I,j+len(P)]; P=np.r_[P,p]; N=np.r_[N,n]; U=np.r_[U,u]
            assert len(P)<65536; o[l]=dict(p=put(np.round(P*10000).astype(np.int16)),n=put(np.round(np.c_[N,N[:,0]*0]*127).astype(np.int8)),u=put(np.round(np.clip(U,0,1)*65535).astype(np.uint16)),i=put(I.astype(np.uint16))); o[l+'t']=len(I)
        out.append(o); print(k,o['hit'],o['lot'],flush=True)
    A=np.zeros((5*N0,3*N0,4),np.float32); A[...,3]=.75; A[...,:3]=.02
    for i,im in enumerate(rows): A[i*N0:(i+1)*N0,:2*N0]=im
    A[:N0,2*N0:]=parts; q=np.round(np.clip(A,0,1)*255).astype(np.uint8); D='/home/claude/gt/vu_assets/real/'
    cv2.imwrite(D+'cars2_c.webp',q[...,2::-1],[cv2.IMWRITE_WEBP_QUALITY,86]); cv2.imwrite(D+'cars2_k.webp',cv2.resize(q[...,3],(3*N0//2,5*N0//2),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,101])
    # relief: seams are cuts in the paint
    g=q[...,:3].max(2).astype(np.float32); paint=(q[...,3]>235).astype(np.float32); sm=cv2.GaussianBlur(g,(0,0),9); hgt=.7-np.clip((sm-g)/110,0,1)*.6*paint; hgt[:N0,2*N0:]=.7; hgt=cv2.GaussianBlur(hgt,(0,0),1.1); cv2.imwrite(D+'cars2_h.webp',cv2.resize((np.clip(hgt,0,1)*255).astype(np.uint8),(3*N0//2,5*N0//2),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,90])
    j=json.dumps(dict(a=out),separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(D+'cars2.bin','wb').write(struct.pack('<I',len(j))+j+bytes(blob)); print(len(blob))
