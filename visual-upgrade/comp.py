import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as N
import os
O='/home/claude/gt/pages/app/real/'
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
G={ # sky ramp top..horizon, how much of the drawn sky stays, city tint shadows/lights, contrast, ground ink
 'd':dict(top='#2f7fc4',mid='#8fc4e6',hor='#fbe6c4',keep=.55,sh='#6f86ad',li='#fff3df',c=1.12,g=1.06),
 's':dict(top='#2b2a5c',mid='#c0566a',hor='#ffb35c',keep=.62,sh='#4a3f73',li='#ffcf9a',c=1.22,g=.92),
 'n':dict(top='#060d22',mid='#10234c',hor='#3a5488',keep=.55,sh='#16244a',li='#d9e4ff',c=1.35,g=.72)}
tot=0
for k,p in G.items():
    K=np.asarray(Image.open(f'/tmp/po/{k}_K.png').convert('RGB')).astype(float)/255;H,W=K.shape[:2]
    m=K.max(2);dark=m<.016;lab,n=N.label(dark);top=set(np.unique(lab[0]))-{0};sky=np.isin(lab,list(top))
    # pockets of sky between towers, high in the picture
    sz=N.sum(dark,lab,range(1,n+1));cy=N.center_of_mass(dark,lab,range(1,n+1))
    for i,(s,c) in enumerate(zip(sz,cy)):
        if s>250 and c[0]<H*.52:sky|=lab==i+1
    a=1-sky.astype(float);edge=N.binary_dilation(sky,iterations=2)&~sky
    mx=np.stack([N.maximum_filter(K[...,c],5) for c in range(3)],2);r=np.clip(m/np.maximum(mx.max(2),.05),0,1)
    a=np.where(edge,np.clip(r*1.15,0,1),a);col=np.where(edge[...,None],mx,K)
    # light
    L=col@np.array([.3,.6,.1]);x=np.clip((col-.5)*p['c']+.5,0,1)
    y=np.linspace(0,1,H)[:,None];t=np.clip(L,0,1)[...,None]
    tint=hexc(p['sh'])*(1-t)+hexc(p['li'])*t
    x=x*(.45+.55*tint/ tint.max(2,keepdims=True))*p['g'] if k!='n' else x*(.35+.65*tint/tint.max(2,keepdims=True))*p['g']
    if k=='n':       # the windows stay warm and bright
        N_=np.asarray(Image.open('/tmp/po/n_K.png').convert('RGB')).astype(float)/255;w=sm(.10,.24,N_[...,0]-N_[...,2]*.92)*sm(.62,.8,N_[...,0]);x=x*(1-w[...,None])+np.array([1,.80,.48])*w[...,None]
        gl=np.stack([N.gaussian_filter(w,9)*c for c in(1,.62,.25)],2);x=np.clip(x+gl*.5,0,1)
    if k=='s':       # sun from behind on the right half, warm rims
        x=x*(1+.10*np.linspace(-1,1,W)[None,:,None]);b=sm(.55,.9,L)[...,None];x=x*(1-b*.25)+np.array([1,.72,.45])*b*.25*1.2
    ink=hexc('#0a1222');f=sm(.52,1.0,y)[...,None]*.78;x=x*(1-f)+ink*f
    im=Image.fromarray((np.dstack([np.clip(x,0,1),a])*255).astype('uint8'),'RGBA').crop((0,60,W,H))
    im=im.resize((2000,round(im.height*2000/W)),3);im.save(O+f'open_{k}.webp',quality=80,alpha_quality=88,method=6)
    S=np.asarray(Image.open(f'/tmp/po/{k}_sky.png').convert('RGB')).astype(float)/255;S=S[:int(H*.76)]
    h=S.shape[0];y=np.linspace(0,1,h)[:,None,None]
    ramp=np.where(y<.55,hexc(p['top'])*(1-y/.55)+hexc(p['mid'])*(y/.55),hexc(p['mid'])*(1-(y-.55)/.45)+hexc(p['hor'])*((y-.55)/.45))
    SL=S@np.array([.3,.6,.1]);base=N.gaussian_filter(SL,(20,260));d=(SL-base)[...,None]
    if k=='n':z=ramp+np.clip(d,0,1)*1.3
    else:z=ramp*(1+d*2.4*p['keep']/.6)+np.clip(d,0,1)*np.array([1,.72,.5])*(1.1 if k=='s' else .9)
    Image.fromarray((np.clip(z,0,1)*255).astype('uint8')).resize((1400,round(h*1400/W)),3).save(O+f'opsky_{k}.webp',quality=72,method=6)
    s=[os.path.getsize(O+f'{q}_{k}.webp')//1024 for q in('open','opsky')];tot+=sum(s);print(k,im.size,s)
print(tot)
