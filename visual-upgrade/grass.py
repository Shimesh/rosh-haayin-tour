# four tufts of roadside grass and weeds, every blade modelled -> one strip
src=open('atlas.py').read();exec(src[:src.index('wood=bpy')].replace("CELL=512","CELL=256"))
import numpy as np
cam.location=(0,-5,.5);cam.rotation_euler=(math.pi/2,0,0);sun.rotation_euler=(.75,.3,0)
S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='32'
GR=leafmat('gr',[(.10,.15,.03),(.16,.22,.05),(.24,.27,.08)],(.14,.19,.06),(.18,.24,.08));DR=leafmat('dr',[(.34,.27,.13),(.48,.39,.20),(.58,.49,.28)],(.4,.33,.17),(.5,.42,.24));WD=leafmat('wd',[(.05,.11,.02),(.09,.16,.03),(.13,.21,.05)],(.10,.15,.05),(.16,.22,.08))
def blade(rng,mat,h,w,x,y):
    a=rng.uniform(0,6.283);b=rng.uniform(.15,.75);V=[];F=[];n=7
    for i in range(n+1):
        t=i/n;r=b*h*t*t*.8;z=h*t*(1-.28*b*t);c=(x+math.cos(a)*r,y+math.sin(a)*r,z);ww=w*(1-t**2.2)*.5+.0006;V+= [(c[0]-math.sin(a+.5)*ww,c[1]+math.cos(a+.5)*ww,c[2]),(c[0]+math.sin(a+.5)*ww,c[1]-math.cos(a+.5)*ww,c[2])]
        if i: k=2*i;F.append((k-2,k-1,k+1,k))
    m=bpy.data.meshes.new('b');m.from_pydata(V,[],F);m.uv_layers.new();m.materials.append(mat);o=bpy.data.objects.new('b',m);S.collection.objects.link(o)
A=np.zeros((256,1024,4),np.float32)
for n,(g,d,hh) in enumerate([(70,45,.62),(25,95,.8),(110,20,.5),(40,20,.4)]):
    for o in list(S.collection.objects):
        if o not in (cam,sun): bpy.data.objects.remove(o)
    rng=random.Random(n+3)
    for i in range(g+d): blade(rng,GR if i<g else DR,hh*rng.uniform(.45,1.15),rng.uniform(.010,.022),rng.gauss(0,.10),rng.gauss(0,.08))
    if n==3:
        lf=leafmesh('w',lambda t:max(.02,math.sin(math.pi*t**.8)**.6),.17,.085,.3,.35,WD)
        for i in range(46): o=bpy.data.objects.new('l',lf);S.collection.objects.link(o);a=rng.uniform(0,6.28);o.location=(math.cos(a)*rng.uniform(0,.22),math.sin(a)*.1,rng.uniform(.0,.34));o.rotation_euler=(rng.uniform(.1,1.0),0,a);o.scale=(s:=rng.uniform(.6,1.1),s,s)
    S.render.filepath='/tmp/g.exr';bpy.ops.render.render(write_still=True);i=bpy.data.images.load('/tmp/g.exr',check_existing=False);a=np.array(i.pixels[:],np.float32).reshape(512,512,-1)[::-1];bpy.data.images.remove(i);a=a.reshape(256,2,256,2,4).mean((1,3));A[:,n*256:n*256+256]=np.concatenate([a[...,:3]/np.maximum(a[...,3:],1e-3),a[...,3:]],-1)
from PIL import Image
from scipy.ndimage import distance_transform_edt
al=A[...,3];ix=distance_transform_edt(al<.5,return_distances=False,return_indices=True);rgb=np.where(al[...,None]>.5,A[...,:3],A[...,:3][ix[0],ix[1]])
srgb=lambda x:np.where(x<=.0031308,12.92*x,1.055*np.clip(x,0,None)**(1/2.4)-.055)
al=al.copy();al[:2]=0
for k in range(5): al[:,max(0,k*256-2):k*256+2]=0
O=(np.concatenate([np.clip(srgb(rgb*1.2),0,1),al[...,None]],-1)*255).astype(np.uint8);im=Image.fromarray(O);im.save('tuft.webp',quality=86,exact=True,method=6);v=Image.new('RGB',(1024,256),(170,150,120));v.paste(im,(0,0),im);v.save('/tmp/h.jpg')
