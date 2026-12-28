import numpy as np,cv2
sky=np.load('/tmp/hx/sky.npy').mean(-1); sun=[np.load(f'/tmp/hx/sun{i}.npy').mean(3) for i in range(3)]   # z,y,x,dir / z,y,x,rgb
print(sky.shape,sky.mean((0,1,2)).round(3),[s.mean((0,1,2)).round(3) for s in sun])
bad=sky.max(-1)<.012; print('inside walls',bad.mean())
def fill(a):
    a=a.copy(); b=bad.copy()
    for _ in range(6):
        if not b.any(): break
        s=np.zeros_like(a); w=np.zeros(b.shape)
        for ax in(0,1,2):
            for d in(1,-1): g=~np.roll(b,d,ax); s+=np.roll(a,d,ax)*g[...,None]; w+=g
        n=b&(w>0); a[n]=s[n]/w[n][...,None]; b=b&~n
    return a
from scipy.ndimage import gaussian_filter
sky=fill(sky); sun=[gaussian_filter(fill(s),(.6,.5,.6,0)) for s in sun]; sky=gaussian_filter(sky,(.45,.4,.45,0))
S=[sky[...,:3],sky[...,3:]]+[s*1.6 for s in sun]   # slabs of 16 heights
A=np.concatenate(S,1); A=np.sqrt(np.clip(A,0,1)); nz,ny,nx,_=A.shape; W=np.zeros((8*nz,10*nx,3),np.uint8)
for y in range(ny): W[y//10*nz:(y//10+1)*nz,y%10*nx:(y%10+1)*nx]=(A[:,y]*255).round()
cv2.imwrite('/home/claude/gt/vu_assets/real/hero_v.webp',W[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,95]); cv2.imwrite('/tmp/e.png',W[...,::-1])
