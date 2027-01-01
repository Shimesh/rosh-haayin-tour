import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt
z=np.load('/tmp/atlas.npz');A=z['A'];N=z['N'];C=512
srgb=lambda x:np.where(x<=.0031308,12.92*x,1.055*np.clip(x,0,None)**(1/2.4)-.055)
O=np.zeros(A.shape,np.uint8);M=np.zeros(N.shape,np.uint8)
for r in range(3):
  for c in range(3):
    s=(slice(r*C,r*C+C),slice(c*C,c*C+C));a=A[s];al=a[...,3];i=distance_transform_edt(al<.5,return_distances=False,return_indices=True)
    rgb=np.where(al[...,None]>.5,a[...,:3],a[...,:3][i[0],i[1]]);n=N[s]*2-1;n[n[...,2]<0]*=-1;n=np.where(al[...,None]>.5,n,n[i[0],i[1]])
    al=al.copy();al[:3]=al[:, :3]=al[:, -3:]=0
    O[s]=np.concatenate([np.clip(srgb(rgb*1.25),0,1),al[...,None]],-1)*255;M[s]=np.clip(n*.5+.5,0,1)*255
Image.fromarray(O).save('twig3.webp',quality=86,alpha_quality=90,exact=True,method=6);Image.fromarray(M).resize((768,768),3).save('twig3n.webp',quality=82,method=6)
v=Image.new('RGB',(1536,1536),(150,175,205));v.paste(Image.fromarray(O),(0,0),Image.fromarray(O));v.save('/tmp/tw3.jpg')
