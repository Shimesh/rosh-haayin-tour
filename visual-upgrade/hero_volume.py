# Blender: light in the air of the trial stretch. In a grid of 0.5 x 0.6 x 0.5 m, six directions each: how much sky arrives, and how much sunlight comes back from walls, paving and gardens at three hours of the day.
import bpy,json,struct,math,numpy as np,cv2,time
S=json.load(open('/tmp/hx/street.json')); B=json.load(open('/tmp/bl/street.json')); T=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]
b=open('/home/claude/gt/vu_assets/real/tree2.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; h=json.loads(b[4:4+n]); D=dict(Int16Array='<i2',Uint16Array='<u2',Int8Array='i1',Uint8Array='u1'); A=lambda a:np.frombuffer(b,D[a[2]],a[1],4+n+a[0])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.transparent_max_bounces=16; sc.cycles.max_bounces=4; sc.cycles.diffuse_bounces=4; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; bg=W.node_tree.nodes['Background']; bg.inputs[0].default_value=(1,1,1,1); col=bpy.context.collection.objects
def mat(c):
    m=bpy.data.materials.new('m'); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*c,1); p.inputs['Specular IOR Level'].default_value=0; return m
# walls in their own colours
P=T(np.array(S['P']).reshape(-1,3)); C=np.array(S['CL'],float).reshape(-1,4); L=C[:,0]; c=C[:,1:].copy()
for l,k in((7,(.45,.39,.28)),(8,(.42,.37,.28)),(11,(.045,.08,.025)),(9,(.36,.17,.11)),(10,(.4,.38,.34)),(5,(.13,.095,.06)),(15,(.18,.12,.08))): c[L==l]=k
c[(L==6)]*=.8; c[(L==14)]*=.85; c=np.clip(c,.01,.82)
me=bpy.data.meshes.new('s'); me.from_pydata(P.tolist(),[],np.arange(len(P)).reshape(-1,3).tolist()); ca=me.color_attributes.new('c','FLOAT_COLOR','CORNER'); ca.data.foreach_set('color',np.repeat(np.c_[c,c[:,0]*0+1],3,0).ravel().astype(np.float32)); m=mat((.5,.5,.5)); v=m.node_tree.nodes.new('ShaderNodeVertexColor'); v.layer_name='c'; m.node_tree.links.new(v.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); col.link(bpy.data.objects.new('s',me))
H=np.array(B['H']).reshape(141,141)
g=bpy.data.meshes.new('g'); g.from_pydata([(-150+i,-(140+j),H[j,i]) for j in range(141) for i in range(141)],[],[(j*141+i,(j+1)*141+i,(j+1)*141+i+1,j*141+i+1) for j in range(140) for i in range(140)]); g.materials.append(mat((.24,.165,.115))); col.link(bpy.data.objects.new('g',g))
bark=mat((.12,.09,.06)); ml=mat((.07,.12,.035)); im=ml.node_tree.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('/tmp/bl/twig.png'); ml.node_tree.links.new(im.outputs[1],ml.node_tree.nodes['Principled BSDF'].inputs['Alpha']); M={}
for q in h['a']:
    for w,m in(('leaf',ml),('bark',bark)):
        e=q[w]; p=T(A(e['p']).reshape(-1,3)/3000.); i=A(e['i']).reshape(-1,3); u=A(e['u']).reshape(-1,2)/65535.; me=bpy.data.meshes.new(w); me.from_pydata(p.tolist(),[],i.tolist()); uv=me.uv_layers.new(name='u'); uv.data.foreach_set('uv',np.c_[u[i.ravel(),0],1-u[i.ravel(),1]].ravel()); me.materials.append(m); M[q['k'],w]=me
bm=bpy.data.meshes.new('e'); vs=[(math.sin(math.pi*i/6)*math.cos(.628*j)*.5,math.sin(math.pi*i/6)*math.sin(.628*j)*.5,.5-.5*math.cos(math.pi*i/6)) for i in range(7) for j in range(10)]; bm.from_pydata(vs,[],[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(6) for j in range(10)]); bm.materials.append(mat((.05,.085,.03)))
HG=[6.5,8.8,8.6,9.2,3.3,2.1,1.25,1.8,8.8]; WD=[5.6,2.1,7,6.4,3.4,3.1,2.4,2.4,8.6]
for x,z,k,s,j,a,y in B['tr']:
    if k==2: continue
    for me,q in ([(M[0 if k==3 else k,w],s*(1.35 if k==3 else 1)) for w in('leaf','bark')] if k in(0,8,4,3) else [(bm,None)]):
        o=bpy.data.objects.new('t',me); o.location=(x,-z,y); o.rotation_euler=(0,0,a); o.scale=(q,q,q*j) if q else (WD[k]*s*.8,WD[k]*s*.8,HG[k]*s*j*.92); col.link(o)
X0,Z0,NX,NY,NZ=-115.,190.,120,16,120; xs=X0+(np.arange(NX)+.5)*.5; zs=Z0+(np.arange(NZ)+.5)*.5; hs=.25+np.arange(NY)*.6
def Hh(x,z): u,v=x+150,z-140; i,j=np.floor(u).astype(int),np.floor(v).astype(int); a,c=u-i,v-j; return (H[j,i]*(1-a)+H[j,i+1]*a)*(1-c)+(H[j+1,i]*(1-a)+H[j+1,i+1]*a)*c
zz,yy,xx=np.meshgrid(zs,hs,xs,indexing='ij'); Q=np.stack([xx,Hh(xx,zz)+yy,zz],-1).reshape(-1,3); V=T(Q)
DI=T(np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],float)); tri=[]
for d in DI: a=np.cross(d,[.31,.77,.55]); a/=np.linalg.norm(a); e=np.cross(d,a); tri.append(np.stack([V,V+a*.01,V+e*.01],1))
R=np.stack(tri,1).reshape(-1,3); r=bpy.data.meshes.new('r'); r.vertices.add(len(R)); r.vertices.foreach_set('co',R.astype(np.float32).ravel()); r.loops.add(len(R)); r.loops.foreach_set('vertex_index',np.arange(len(R),dtype=np.int32)); r.polygons.add(len(R)//3); r.polygons.foreach_set('loop_start',np.arange(0,len(R),3,dtype=np.int32)); r.polygons.foreach_set('material_index',np.zeros(len(R)//3,np.int32)); r.update(); r.validate()
r.color_attributes.new('b','FLOAT_COLOR','CORNER'); r.color_attributes.active_color_index=0; r.color_attributes.render_color_index=0; r.materials.append(mat((.5,.5,.5))); ro=bpy.data.objects.new('r',r); col.link(ro)
for v in('diffuse','glossy','transmission','shadow','camera'): setattr(ro,'visible_'+v,False)
def bake(sp,f):
    t=time.time(); sc.cycles.samples=sp; ro.select_set(True); bpy.context.view_layer.objects.active=ro; bpy.ops.object.bake(type='DIFFUSE',pass_filter=f,target='VERTEX_COLORS',use_clear=True); a=np.zeros(len(R)*4,np.float32); r.color_attributes['b'].data.foreach_get('color',a); print('bake',time.time()-t,flush=True); return a.reshape(NZ,NY,NX,6,3,4)[...,:3].mean(4)
sky=bake(16,{'DIRECT','INDIRECT'}); np.save('/tmp/hx/sky.npy',sky)
bg.inputs[0].default_value=(0,0,0,1); su=bpy.data.lights.new('s','SUN'); su.energy=math.pi; su.angle=.02; so=bpy.data.objects.new('s',su); col.link(so); from mathutils import Vector
def solar(hh,doy=363):
    Bb=(doy-81)*2*math.pi/365; eq=(9.87*math.sin(2*Bb)-7.53*math.cos(Bb)-1.5*math.sin(Bb))/60; dec=.4093*math.sin(Bb); la=32.096*math.pi/180; H0=(hh-2+34.962/15+eq-12)*15*math.pi/180; se=math.sin(la)*math.sin(dec)+math.cos(la)*math.cos(dec)*math.cos(H0); el=math.asin(se); az=math.atan2(-math.sin(H0)*math.cos(dec),math.cos(la)*math.sin(dec)-math.sin(la)*math.cos(dec)*math.cos(H0)); return Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))
for i,hh in enumerate((8.6,11.7,15.0)):
    d=solar(hh); print(hh,tuple(d)); so.rotation_euler=d.to_track_quat('Z','Y').to_euler(); np.save(f'/tmp/hx/sun{i}.npy',bake(12,{'INDIRECT'}))
