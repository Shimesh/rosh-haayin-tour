# sprigs that stand out of the clipped hedges, and grass and weeds along the foot of walls, so that no hedge is a smooth box
import json,struct,numpy as np
S=json.load(open('/tmp/hx/street.json')); P=np.array(S['P']).reshape(-1,3,3); L=np.array(S['CL']).reshape(-1,4)[:,0]; r=np.random.default_rng(5)
H=P[L==11]; c=H.mean(1); H=H[(c[:,0]>-114)&(c[:,0]<-56)&(c[:,2]>191)&(c[:,2]<249)]; n=np.cross(H[:,1]-H[:,0],H[:,2]-H[:,0]); a=np.linalg.norm(n,axis=1)/2; n/=np.maximum(1e-9,2*a[:,None]); ok=(n[:,1]>-.3)&(a>1e-4); H,n,a=H[ok],n[ok],a[ok]; print('hedge m2',a.sum())
w_=a*np.where(n[:,1]>.6,3.2,1.); N=19000; t=r.choice(len(a),N,p=w_/w_.sum()); u,v=r.random((2,N)); f=u+v>1; u[f],v[f]=1-u[f],1-v[f]; p=H[t,0]+(H[t,1]-H[t,0])*u[:,None]+(H[t,2]-H[t,0])*v[:,None]; m=n[t]
g=r.normal(size=(N,3))*[.6,.35,.6]+[0,.75,0]+m*.55; g/=np.linalg.norm(g,axis=1,keepdims=True); w=np.cross(g,m+r.normal(size=(N,3))*.55); w/=np.linalg.norm(w,axis=1,keepdims=True); s=r.uniform(.15,.31,N)[:,None]; o=p-g*s*.45-m*.02
# low plants in the bed at the foot of the hedge
B=json.load(open('/tmp/bl/street.json')); Hh=np.array(B['H']).reshape(141,141); Y=lambda x,z:Hh[np.clip(np.round(z-140).astype(int),0,140),np.clip(np.round(x+150).astype(int),0,140)]
f=np.where((np.abs(m[:,1])<.4)&(p[:,1]-Y(p[:,0],p[:,2])<.55))[0]; f=r.choice(f,min(170,len(f)),replace=False); K=9; q=p[f]+m[f]*r.uniform(.25,1.0,len(f))[:,None]; q[:,1]=Y(q[:,0],q[:,2])+.03; q=np.repeat(q,K,0); M_=len(q); an=r.random(M_)*6.283; g2=np.stack([np.cos(an)*.55,np.full(M_,.9),np.sin(an)*.55],1)+r.normal(size=(M_,3))*.15; g2/=np.linalg.norm(g2,axis=1,keepdims=True); w2=np.cross(g2,r.normal(size=(M_,3))); w2/=np.linalg.norm(w2,axis=1,keepdims=True)
o=np.r_[o,q]; g=np.r_[g,g2]; w=np.r_[w,w2]; s=np.r_[s,np.repeat(r.uniform(.22,.5,len(f)),K)[:,None]]; m=np.r_[m,g2*.4+[0,.6,0]]; N+=M_
Q=np.stack([o-w*s/2,o+w*s/2,o+w*s/2+g*s,o-w*s/2+g*s],1); cell=r.integers(0,3,N); fl=r.random(N)<.5; x0=(cell+.004)/3; x1=(cell+.996)/3; x0,x1=np.where(fl,x1,x0),np.where(fl,x0,x1); U=np.stack([np.stack([x0,x0*0+.997],1),np.stack([x1,x0*0+.997],1),np.stack([x1,x0*0+.003],1),np.stack([x0,x0*0+.003],1)],1)
nn=m*.8+g*.3+[0,.2,0]; nn/=np.linalg.norm(nn,axis=1,keepdims=True); k=r.uniform(.42,.80,N)[:,None]*np.array([.62,.62,1.,1.]); C=[-85,82,220]
E=dict(p=np.round((Q.reshape(-1,3)-C)*900).astype(np.int16),n=np.round(np.c_[np.repeat(nn,4,0),np.zeros(N*4)]*127).astype(np.int8),u=np.round(U.reshape(-1,2)*65535).astype(np.uint16),c=np.round(np.clip(k,0,1)*255).astype(np.uint8).ravel(),i=(np.arange(N)[:,None]*4+[0,1,2,0,2,3]).ravel().astype(np.uint32 if N*4>65535 else np.uint16))
b=bytearray(); h={}
for q,x in E.items():
    while len(b)%4:b.append(0)
    h[q]=[len(b),int(x.size),{'int16':'Int16Array','uint16':'Uint16Array','int8':'Int8Array','uint8':'Uint8Array','uint32':'Uint32Array'}[x.dtype.name]]; b.extend(x.tobytes())
j=json.dumps(dict(o=C,**h),separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open('/home/claude/gt/vu_assets/real/hero_h.bin','wb').write(struct.pack('<I',len(j))+j+bytes(b)); print(N,len(b))
