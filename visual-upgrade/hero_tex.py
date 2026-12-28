# Six surfaces of the trial stretch, made from height fields (nothing photographed goes in). Colours follow what the street looks like: worn mixed pavers with sandy joints, pale jagged rubble, coarse sprayed plaster, brown earth with dry leaves.
import numpy as np,cv2
from scipy.ndimage import gaussian_filter as G
from scipy.spatial import cKDTree
N=1024; R=np.random.default_rng(7)
def noise(o0=2,n=7,p=.55,seed=0):
    r=np.random.default_rng(seed); a=np.zeros((N,N)); w=1.;s=0
    for i in range(n):
        k=o0*2**i
        if k>N//2: break
        g=r.random((k,k)); g=np.pad(g,2,mode='wrap'); m=-(-N//k); b=cv2.resize(g.astype(np.float32),((k+4)*m,(k+4)*m),interpolation=cv2.INTER_CUBIC)[2*m:2*m+k*m,2*m:2*m+k*m]; b=b if k*m==N else cv2.resize(b,(N,N),interpolation=cv2.INTER_LINEAR); a+=w*b; s+=w; w*=p
    a/=s; return (a-a.min())/(a.max()-a.min())
blur=lambda a,s:G(a,s,mode='wrap')
def finish(name,col,h,m,rough,ns=1.,aos=((6,1.2),(22,.9))):
    """h in metres, m = metres across the tile"""
    px=m/N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px)*ns; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px)*ns
    n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
    ao=np.ones_like(h)
    for s,k in aos: ao*=np.clip(1-np.maximum(0,blur(h,s)-h)/(s*px)*k,.12,1)
    hh=(h-h.min())/(h.max()-h.min()); C=np.clip(col*(.25+.75*ao)[...,None],0,1)
    s=np.where(C<=.0031308,C*12.92,1.055*C**(1/2.4)-.055); np.savez_compressed(f'/tmp/hx/{name}.npz',c=(s*255).round().astype(np.uint8),n=((n[...,:2]*.5+.5)*255).round().astype(np.uint8),h=(hh*255).round().astype(np.uint8),r=(np.clip(rough,0,1)*255).round().astype(np.uint8)); print(name,s.reshape(-1,3).mean(0).round(2))
lin=lambda *c:np.array([(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in c])
n1,n2,n3=noise(2,8,.6,1),noise(8,7,.6,2),noise(64,4,.7,3)
yy,xx=np.mgrid[0:N,0:N]
# ---------- pavers 10 x 20 cm, herringbone, 1.6 m across
c=N/16; wx=xx+ (blur(R.random((N,N)),9)-.5)*26; wy=yy+(blur(R.random((N,N)),9)-.5)*26; i=np.floor(wx/c).astype(int); j=np.floor(wy/c).astype(int); k=(i-j)%4; fx,fy=wx/c-i,wy/c-j
hor=k<2; x0=np.where(k==1,i-1,i); y0=np.where(k==2,j,np.where(k==3,j+1,j)); 
u=np.where(hor,np.where(k==1,fx+1,fx),fx); v=np.where(hor,fy,np.where(k==2,fy+1,fy)) ; L=np.where(hor,2,1); H=np.where(hor,1,2)
y0=np.where(k==2,j-1,np.where(k==3,j,j)); d=np.minimum(np.minimum(u,L-u),np.minimum(v,H-v))*100   # millimetres from the joint
bid=((x0%16)*16+(y0%16))+hor*256; rr=np.random.default_rng(11); T=rr.random((512,4)); t=T[bid]
wear=noise(4,6,.6,9); d2=d-1.5-3.5*n2*(n3>.45); body=np.clip(d2/7,0,1)**.55
h=body*.006+(t[...,1]-.5)*.0028+(u-L/2)*(t[...,2]-.5)*.0016+(v-H/2)*(t[...,3]-.5)*.0016+n3*.0011+n2*.0008-np.where(d2<0,.0015*(1-n2),0)
pal=np.array([lin(.62,.44,.35),lin(.55,.38,.31),lin(.60,.49,.40),lin(.47,.42,.38),lin(.66,.52,.42),lin(.52,.36,.30)]); pi=(t[...,0]*6).astype(int); col=pal[pi]*(.80+.42*n2+.25*(n3-.5))[...,None]*(.86+.28*t[...,1])[...,None]
dirt=np.clip((wear-.45)*2.2,0,1)[...,None]*.45; col=col*(1-dirt)+lin(.60,.53,.44)*dirt
sand=lin(.66,.58,.47)*(.6+.6*n3)[...,None]; e=np.clip(1-d2/1.6,0,1)[...,None]; col=col*(1-e)+sand*e
oil=np.clip((n1-.72)*5,0,1)[...,None]; col*=1-.35*oil
finish('paver',col,h,1.6,.86-.1*body+.06*n3)
# ---------- rubble: pale broken stones, 2.4 m across
def stones(cnt,seed,asp=1.45,relax=6):
    r=np.random.default_rng(seed); P=r.random((cnt,2))
    for _ in range(relax):
        q=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]); g=np.stack(np.meshgrid(np.arange(0,1,1/160),np.arange(0,1,1/160)),-1).reshape(-1,2); _,ix=cKDTree(q*[1,asp]).query(g*[1,asp]); ix%=cnt
        off=(g-P[ix]+.5)%1-.5; P=np.array([(P[z]+off[ix==z].mean(0)*.8)%1 if (ix==z).any() else P[z] for z in range(cnt)])
    q=np.concatenate([P+[a,b] for a in(-1,0,1) for b in(-1,0,1)]); w=np.stack([xx/N+(noise(4,6,.6,seed+1)-.5)*.055,yy/N+(noise(4,6,.6,seed+2)-.5)*.045],-1); D,ix=cKDTree(q*[1,asp]).query((w*[1,asp]).reshape(-1,2),k=2)
    a,b=q[ix[:,0]],q[ix[:,1]]; mid=(a+b)/2*[1,asp]; dr=(b-a)*[1,asp]; dr/=np.linalg.norm(dr,axis=1,keepdims=True); d=((mid-(w*[1,asp]).reshape(-1,2))*dr).sum(1); return d.reshape(N,N),(ix[:,0]%cnt).reshape(N,N),(w-a.reshape(N,N,2))
d,ix,off=stones(96,27,1.9,1); r=np.random.default_rng(22); T=r.random((96,8)); t=T[ix]; big=np.clip((d*2400-3)/26,0,1)
# every stone is a broken lump: the highest of several random planes, cut by finer breaks
A=off[...,0]*2.4; B=off[...,1]*2.4; lump=np.full((N,N),9.)
for q in range(5): Q=r.random((96,3))[ix]; lump=np.minimum(lump,.030+Q[...,2]*.045+A*(Q[...,0]-.5)*.75+B*(Q[...,1]-.5)*.95)
rid=1-np.abs(2*noise(5,8,.6,31)-1); rid2=1-np.abs(2*noise(14,7,.62,32)-1); step=noise(7,5,.55,34); step=np.floor(step*9)/9+np.clip((step*9%1-.8)*5,0,1)/9
h=np.clip(lump,-.01,.09)*big**.45+(rid*.022+rid2*.010+step*.020)*big**.6+n3*.0022; mort=d*2400<1.2+11*np.clip(noise(5,6,.6,35)-.42,0,1)*2; h=np.where(mort,.006+n2*.012+n3*.003,h)
pal=np.array([lin(.80,.755,.665),lin(.77,.725,.64),lin(.82,.78,.70),lin(.74,.68,.58),lin(.78,.715,.60),lin(.73,.70,.64)]); hi=blur(h,1)-blur(h,14); col=pal[(t[...,0]*6).astype(int)]*(.70+.36*n2+.2*(rid2-.5)+.22*(n3-.5)+np.clip(hi*9,-.2,.25))[...,None]
st=np.clip((noise(3,7,.62,33)-.50)*3,0,1)[...,None]; col=col*(1-.45*st)+lin(.47,.42,.35)*.45*st; warm=np.clip((noise(6,6,.6,36)-.6)*3,0,1)[...,None]; col=col*(1-.35*warm)+lin(.70,.55,.38)*.35*warm; col=np.where(mort[...,None],lin(.66,.60,.51)*(.62+.55*n3)[...,None],col)
finish('rubble',col,blur(h,.8),2.4,.93+0*h,1.05,((3,.45),(12,.6),(45,.75)))
# ---------- sprayed plaster, 2 m
sp=noise(96,3,.7,41); lump=np.clip((noise(128,3,.6,42)-.42)*3,0,1); h=lump*.0022+sp*.0012+n1*.004; col=np.ones((N,N,3))*lin(.90,.885,.86)*(.88+.13*noise(3,6,.6,43)+.06*lump)[...,None]
stain=np.clip((noise(5,6,.6,44)-.6)*3,0,1)[...,None]; col*=1-.10*stain*np.array([.7,.9,1.2]); finish('plaster',col,h,2.,.95+0*h,1.,((3,.8),(9,.5)))
# ---------- earth with dry leaves, twigs and pebbles, 1.6 m
h=noise(6,8,.62,51)*.035+n3*.004; col=np.ones((N,N,3))*lin(.40,.31,.235)*(.55+.75*noise(12,7,.65,52))[...,None]; col=col.copy(); top=np.zeros((N,N),np.float32); layer=col.astype(np.float32).copy(); hz=h.astype(np.float32).copy(); r=np.random.default_rng(53)
def stamp(poly,colr,hgt):
    p=np.array(poly); lo=np.floor(p.min(0)).astype(int)-1; hi=np.ceil(p.max(0)).astype(int)+2; s=hi-lo; m=np.zeros((s[1],s[0]),np.uint8); cv2.fillPoly(m,[np.round((p-lo)*16).astype(np.int32)],255,cv2.LINE_AA,4); a=m/255.; Y=(np.arange(lo[1],hi[1])%N)[:,None]; X=(np.arange(lo[0],hi[0])%N)[None]
    shade=np.linspace(.8,1.15,s[0])[None,:,None]; layer[Y,X]=layer[Y,X]*(1-a[...,None])+np.array(colr)*shade*a[...,None]; hz[Y,X]=hz[Y,X]*(1-a)+(hz[Y,X].max()*.35+hz[Y,X]*.65+hgt)*a
for _ in range(1500):
    x,y=r.random(2)*N; a=r.random()*6.283; k=r.random(); ca,sa=np.cos(a),np.sin(a); rot=lambda P:[(x+p*ca-q*sa,y+p*sa+q*ca) for p,q in P]
    if k<.62:
        l=r.uniform(14,34); w=l*r.uniform(.17,.27); q=[(l*(s-.5),w*np.sin(np.pi*s)**.8*z) for z,S in((1,np.linspace(0,1,9)),(-1,np.linspace(1,0,9))) for s in S]; c0=[lin(.56,.42,.27),lin(.46,.33,.21),lin(.62,.52,.36),lin(.38,.29,.2),lin(.42,.42,.24)][r.integers(5)]; stamp(rot(q),c0*r.uniform(.6,1.15),.004)
    elif k<.82: l=r.uniform(20,75); w=r.uniform(.9,2.2); b=r.uniform(-.12,.12)*l; stamp(rot([(-l/2,-w),(0,b-w),(l/2,-w),(l/2,w),(0,b+w),(-l/2,w)]),lin(.42,.34,.26)*r.uniform(.6,1.2),.004)
    else: s=r.uniform(3,10); stamp(rot([(s*np.cos(z)*r.uniform(.75,1.1),s*np.sin(z)*r.uniform(.6,.95)) for z in np.linspace(0,5.6,8)]),lin(.62,.57,.49)*r.uniform(.6,1.1),.006)
finish('earth',layer.astype(float),blur(hz.astype(float),.6),1.6,.97+0*h,.8)
# ---------- cast concrete, 2 m
h=n1*.002+n3*.0009-np.clip((noise(128,2,.6,61)-.80)*8,0,1)*.0025; col=np.ones((N,N,3))*lin(.66,.64,.60)*(.72+.36*noise(3,8,.62,62)+.12*(n3-.5))[...,None]; finish('concrete',col,h,2.,.9+0*h)
