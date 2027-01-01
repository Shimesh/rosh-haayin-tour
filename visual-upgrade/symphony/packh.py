# everything the hall page loads: hall.bin (shapes, light at the seats), light maps, materials, people
import numpy as np,json,struct,cv2,math,oidn,sys
from geo import MATS
import chair
O=sys.argv[1] if len(sys.argv)>1 else 'out/web/'
import os; os.makedirs(O,exist_ok=True)
q=np.load('out/mesh.npz'); d=np.load('out/geo.npz'); blob=bytearray(); hd={}
def put(x):
    global blob
    while len(blob)%4: blob+=b'\0'
    o=len(blob); blob+=np.ascontiguousarray(x).tobytes(); return [o,int(x.size),{'int16':'Int16Array','uint16':'Uint16Array','int8':'Int8Array','uint8':'Uint8Array','float32':'Float32Array'}[x.dtype.name]]
def smooth(P,lim=.86):
    """P: triangles (n,3,3) -> normals that round the curves and keep the edges"""
    f=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); L=np.linalg.norm(f,axis=1,keepdims=True); u=f/np.maximum(L,1e-12); key=np.round(P.reshape(-1,3)*500).astype(int); D={}
    for i,k in enumerate(map(tuple,key)): D.setdefault(k,[]).append(i//3)
    N=np.zeros((len(P)*3,3))
    for i,k in enumerate(map(tuple,key)):
        a=u[i//3]; js=D[k]; n=sum((f[j] for j in js if u[j]@a>lim),np.zeros(3)); N[i]=n/max(1e-12,np.linalg.norm(n))
    return N
co=q['co']; T=np.stack([co[:,0],co[:,2],-co[:,1]],1)[q['vi']].reshape(-1,3,3); mi=q['mi']; G=[]
o=np.argsort(mi,kind='stable'); T=T[o]; mi=mi[o]; ix=(o[:,None]*3+np.arange(3)).ravel(); u0=q['u0'][ix]; u1=q['u1'][ix]; N=np.concatenate([smooth(T[mi==m]) for m in np.unique(mi)])
for m in np.unique(mi): w=np.where(mi==m)[0]; G.append([MATS[m],int(w[0]*3),int(len(w)*3)])
# keep texture offsets small
for g in G:
    a=slice(g[1],g[1]+g[2]); u0[a]-=np.floor(u0[a].min(0))
hd['hall']=dict(p=put(np.round(T.reshape(-1,3)*1000).astype(np.int16)),n=put(np.round(np.c_[N,N[:,:1]*0]*127).astype(np.int8)),u=put(np.clip(np.round(u0*1000),-32767,32767).astype(np.int16)),l=put(np.round(np.clip(u1,0,1)*65535).astype(np.uint16)),g=G)
for k,n in(('led','led'),('refl','refl'),('exit','exit')):
    i=MATS.index(n); P,U,t=d[f'P{i}'],d[f'U{i}'],d[f'T{i}']; hd[k]=dict(p=put(np.round(P*1000).astype(np.int16)),u=put(U.astype(np.float32)),i=put(t.astype(np.uint16)))
P=chair.P[chair.T]; N=smooth(P,.6); hd['chair']=dict(p=put(np.round(P.reshape(-1,3)*8000).astype(np.int16)),n=put(np.round(np.c_[N,N[:,:1]*0]*127).astype(np.int8)),u=put(chair.U[chair.T].reshape(-1,2).astype(np.float32)),k=put(chair.K[chair.T].reshape(-1,1).astype(np.uint8)))
S=d['seats']; hd['seats']=put(S.astype(np.float32)); hd['lamps']=put(d['lamps'].astype(np.float32))
pb=[np.load(f'out/probe{x}.npy') for x in 'HSK']; lum=lambda a:a@np.array([.3,.59,.11]); pr=np.stack([lum(a) for a in pb],-1); mx=[float(np.percentile(pr[...,i],99.7)) for i in range(3)]; hd['pmax']=mx; hd['probe']=put(np.round(np.sqrt(np.clip(pr/mx,0,1))*255).astype(np.uint8)); c=pb[0].reshape(-1,3).mean(0); hd['warm']=(c/lum(c)).tolist()
def clean(a):
    a=a.astype(np.float32); m=(a[...,3]>0).astype(np.uint8); rgb=np.nan_to_num(a[...,:3]); 
    # fill the unused gaps from the nearest island, then remove the grain
    _,lab=cv2.distanceTransformWithLabels(1-m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); src=np.zeros((lab.max()+1,3),np.float32); src[lab[m>0]]=rgb[m>0]; rgb=np.ascontiguousarray(src[lab]); out=np.zeros_like(rgb)
    D=oidn.NewDevice(); oidn.CommitDevice(D); F=oidn.NewFilter(D,'RTLightmap'); oidn.SetSharedFilterImage(F,'color',rgb,oidn.FORMAT_FLOAT3,rgb.shape[1],rgb.shape[0]); oidn.SetSharedFilterImage(F,'output',out,oidn.FORMAT_FLOAT3,rgb.shape[1],rgb.shape[0]); oidn.CommitFilter(F); oidn.ExecuteFilter(F); e=oidn.GetDeviceError(D); print('oidn',e)
    return np.maximum(out,0)
L={x:clean(np.load(f'out/lm{x}.npy')) for x in 'HSK'}
hm=float(np.percentile(L['H'],99.6)); hd['hmax']=hm; e=lambda a,m:np.round(np.sqrt(np.clip(a/m,0,1))*255).astype(np.uint8)
cv2.imwrite(O+'lh.webp',e(L['H'],hm)[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,88])
sm=[float(np.percentile(lum(L[x]),99.6)) for x in 'SK']; hd['smax']=sm; cv2.imwrite(O+'ls.webp',np.stack([np.zeros(L['S'].shape[:2],np.uint8),e(lum(L['K']),sm[1]),e(lum(L['S']),sm[0])],-1),[cv2.IMWRITE_WEBP_QUALITY,88])
# ---- timber
rd=lambda n:np.fromfile('tx/'+n+'.rgba',np.uint8).reshape(512,512,4)[...,:3]
W=rd('Wood06_c').astype(float); W=W/W.mean((0,1))*np.array([196,141,92]); W=W.mean((0,1))+(W-W.mean((0,1)))*1.25
w8=lambda n,a,qv=84:cv2.imwrite(O+n+'.webp',np.clip(a,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,qv])
w8('veneer',W)
Pq=rd('classic-parquet-10_c').astype(float); w8('parquet',Pq/Pq.mean((0,1))*np.array([196,158,110]))
# battens 4 cm wide with 2 cm of shadow between them; one tile = 1.2 m = 20 battens, 1024 px
n=1024; big=cv2.resize(W.astype(np.uint8),(n,n)).astype(float); sl=np.zeros((n,n,3)); h=np.zeros((n,n)); rn=np.random.RandomState(1); y=np.arange(n)/n*20
for k in range(20):
    f=y-k; m=(f>=.17)&(f<.83); t=(f[m]-.17)/.66; r=np.roll(big,(rn.randint(n),rn.randint(n)),(0,1)); sl[m]=r[m]*(.86+.28*rn.rand())*np.clip(.55+3.2*np.minimum(t,1-t),0,1)[:,None,None]; h[m]=np.clip(np.minimum(t,1-t)*7,0,1)[:,None]
    g=(f>=0)&(f<1)&~m; sl[g]=big[g]*.055
w8('slat',sl,82); gy=np.gradient(cv2.GaussianBlur(h,(0,0),1.5),axis=0)*9; nm=np.stack([gy*0,gy,np.ones_like(gy)],-1); nm/=np.linalg.norm(nm,axis=-1,keepdims=True); w8('slatn',nm*127+128,86)
c=cv2.imread('out/crowd.png',-1); cv2.imwrite(O+'crowd.webp',c,[cv2.IMWRITE_WEBP_QUALITY,84])
import glob
for p in glob.glob('out/*_*_0*.png')+glob.glob('out/*_*_1*.png'): cv2.imwrite(O+os.path.basename(p)[:-4].lower()+'.webp',cv2.imread(p,-1),[cv2.IMWRITE_WEBP_QUALITY,84])
import shutil; shutil.copy('out/people.bin',O+'people.bin')
j=json.dumps(hd,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(O+'hall.bin','wb').write(struct.pack('<I',len(j))+j+bytes(blob))
print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O))},hm,sm,mx,hd['warm'])
