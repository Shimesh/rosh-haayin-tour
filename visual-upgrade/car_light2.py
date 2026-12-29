# Blender: how much sky reaches every point of the detailed cars standing on the ground, and the soft shadow they leave on it.
import bpy,json,struct,numpy as np,cv2
b=open('/home/claude/gt/vu_assets/real/cars2.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; h=json.loads(b[4:4+n]); D=dict(Int16Array='<i2',Uint16Array='<u2',Int8Array='i1')
A=lambda a:np.frombuffer(b,D[a[2]],a[1],4+n+a[0]); blob=bytearray(); out=[]; sh=[]
for q in h['a']:
    P=A(q['hi']['p']).reshape(-1,3)/10000; I=A(q['hi']['i']).reshape(-1,3); N=A(q['hi']['n']).reshape(-1,4)[:,:3]/127.
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=96; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); W.light_settings.distance=30
    X=np.c_[P[:,0],-P[:,2],P[:,1]]; M=np.c_[N[:,0],-N[:,2],N[:,1]]
    m=bpy.data.materials.new('m'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.5,.5,.5,1)
    me=bpy.data.meshes.new('car'); me.from_pydata([tuple(p) for p in X],[],[tuple(map(int,i)) for i in I]); me.materials.append(m); ob=bpy.data.objects.new('car',me); bpy.context.collection.objects.link(ob)
    # receivers: a speck on every point, just off the surface
    a=np.cross(M,[.31,.77,.55]); a/=np.maximum(1e-6,np.linalg.norm(a,axis=1,keepdims=True)); c=np.cross(M,a); O=X+M*.012; R=np.stack([O,O+a*.004,O+c*.004],1).reshape(-1,3)
    r=bpy.data.meshes.new('r'); r.from_pydata([tuple(p) for p in R],[],[(i,i+1,i+2) for i in range(0,len(R),3)]); r.color_attributes.new('b','FLOAT_COLOR','CORNER'); r.materials.append(m); ro=bpy.data.objects.new('r',r); bpy.context.collection.objects.link(ro)
    for v in('diffuse','glossy','transmission','shadow','camera'): setattr(ro,'visible_'+v,False)
    L,WD=q['len']*1.16,2.3; g=bpy.data.meshes.new('g'); g.from_pydata([(-L/2,-WD/2,0),(L/2,-WD/2,0),(L/2,WD/2,0),(-L/2,WD/2,0)],[],[(0,1,2,3)]); u=g.uv_layers.new(name='u')
    for i,t in enumerate([(0,0),(1,0),(1,1),(0,1)]): u.data[i].uv=t
    gm=bpy.data.materials.new('g'); gm.use_nodes=True; im=bpy.data.images.new('i',128,64,float_buffer=True); im.colorspace_settings.name='Non-Color'; t=gm.node_tree.nodes.new('ShaderNodeTexImage'); t.image=im; gm.node_tree.nodes.active=t; g.materials.append(gm); go=bpy.data.objects.new('g',g); bpy.context.collection.objects.link(go)
    big=bpy.data.meshes.new('b'); big.from_pydata([(-20,-20,-.004),(20,-20,-.004),(20,20,-.004),(-20,20,-.004)],[],[(0,1,2,3)]); big.materials.append(m); bpy.context.collection.objects.link(bpy.data.objects.new('b',big))
    def bake(o,**k): bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(use_clear=True,margin=0,**k)
    bake(ro,type='AO',target='VERTEX_COLORS'); v=np.array([d.color[0] for d in r.color_attributes['b'].data]).reshape(-1,3).mean(1)
    sc.cycles.samples=256; bake(go,type='AO',target='IMAGE_TEXTURES'); s=np.array(im.pixels[:]).reshape(64,128,4)[...,0]; s=(s+s[::-1])/2; sh.append(s)
    # the mirrored half gets the same light
    while len(blob)%4: blob.append(0)
    out.append(dict(name=q['name'],o=len(blob),n=len(v))); blob.extend(np.clip(v*255,0,255).astype(np.uint8).tobytes()); print(q['name'],'sky',v.min().round(2),v.mean().round(2),'shadow',s.min().round(3),s[0].mean().round(2),s[:,0].mean().round(2))
j=json.dumps(dict(a=out),separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open('/home/claude/gt/vu_assets/real/cars2_sky.bin','wb').write(struct.pack('<I',len(j))+j+bytes(blob))
s=np.mean(sh,0); e=np.minimum(1,s/np.r_[s[0],s[-1]].mean()); yy,xx=np.mgrid[0:64,0:128]; ed=np.minimum(np.minimum(xx,127-xx)/14,np.minimum(yy,63-yy)/9).clip(0,1); e=1-(1-e)*ed**.7
cv2.imwrite('/home/claude/gt/vu_assets/real/cars2_shadow.png',(np.clip(e,0,1)*255).astype(np.uint8)); cv2.imwrite('/tmp/e.png',cv2.resize((e*255).astype(np.uint8),(768,384)))
