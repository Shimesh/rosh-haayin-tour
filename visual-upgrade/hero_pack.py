import numpy as np,cv2
R=lambda k:cv2.imread(f'/tmp/hx/hedge_{k}.png',-1)[...,2::-1].astype(np.float32)/65535
d,n=R('c'),R('n')*2-1; q=R('a'); a,z=q[...,0],q[...,1]
n=np.where(n[...,2:]<0,-n,n); n/=np.maximum(1e-5,np.linalg.norm(n,axis=-1,keepdims=True)); a=np.clip(a/np.percentile(a,99),0,1)
c=np.clip(d*2.1*(.10+.90*a[...,None]**1.1),0,1); s=np.where(c<=.0031308,c*12.92,1.055*c**(1/2.4)-.055); h=np.clip(z,0,1)
np.savez_compressed('/tmp/hx/hedge.npz',c=(s*255).astype(np.uint8),n=((n[...,:2]*.5+.5)*255).astype(np.uint8),h=(h*255).astype(np.uint8),r=(h*0+200).astype(np.uint8)); print(s.reshape(-1,3).mean(0))
O=['paver','rubble','plaster','earth','hedge','concrete']; C=[];M=[]
for k in O: q=np.load(f'/tmp/hx/{k}.npz'); C.append(q['c'][...,::-1]); M.append(np.dstack([q['n'][...,1],q['n'][...,0],q['h']]))
D='/home/claude/gt/vu_assets/real/'
cv2.imwrite(D+'hero_c.webp',np.vstack(C),[cv2.IMWRITE_WEBP_QUALITY,84]); cv2.imwrite(D+'hero_n.webp',np.vstack(M),[cv2.IMWRITE_WEBP_QUALITY,88])
import os; print([os.path.getsize(D+f) for f in('hero_c.webp','hero_n.webp')])
