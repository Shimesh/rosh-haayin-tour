# Blender: the soft shade on the ground of Tapuach street and its gardens: how much sky every 14 cm sees past the houses, walls, hedges and trees.
import bpy,json,struct,math,numpy as np,cv2
S=json.load(open('/tmp/bl/street.json')); T=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]
b=open('/home/claude/gt/vu_assets/real/tree2.bin','rb').read(); n=struct.unpack('<I',b[:4])[0]; h=json.loads(b[4:4+n]); D=dict(Int16Array='<i2',Uint16Array='<u2',Int8Array='i1',Uint8Array='u1'); A=lambda a:np.frombuffer(b,D[a[2]],a[1],4+n+a[0])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=160; sc.cycles.transparent_max_bounces=24; sc.cycles.max_bounces=3; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
col=bpy.context.collection.objects
def mat(c):
    m=bpy.data.materials.new('m'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(c,c,c,1); return m
wall=mat(.55); P=T(np.array(S['P']).reshape(-1,3)); me=bpy.data.meshes.new('s'); me.from_pydata(P.tolist(),[],np.arange(len(P)).reshape(-1,3).tolist()); me.materials.append(wall); col.link(bpy.data.objects.new('s',me))
ml=bpy.data.materials.new('l'); ml.use_nodes=True; t=ml.node_tree; pb=t.nodes['Principled BSDF']; pb.inputs['Base Color'].default_value=(.1,.16,.05,1); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('/tmp/bl/twig.png'); t.links.new(im.outputs[1],pb.inputs['Alpha'])
M={}
for q in h['a']:
    for w,m in(('leaf',ml),('bark',wall)):
        e=q[w]; p=T(A(e['p']).reshape(-1,3)/3000.); i=A(e['i']).reshape(-1,3); u=A(e['u']).reshape(-1,2)/65535.; me=bpy.data.meshes.new(w); me.from_pydata(p.tolist(),[],i.tolist()); uv=me.uv_layers.new(name='u'); uv.data.foreach_set('uv',np.c_[u[i.ravel(),0],1-u[i.ravel(),1]].ravel()); me.materials.append(m); M[q['k'],w]=me
bm=bpy.data.meshes.new('e'); vs=[];fs=[]
for i in range(7):
    for j in range(10): a=math.pi*i/6; c=2*math.pi*j/10; vs.append((math.sin(a)*math.cos(c)*.5,math.sin(a)*math.sin(c)*.5,.5-.5*math.cos(a)))
for i in range(6):
    for j in range(10): fs.append((i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j))
bm.from_pydata(vs,[],fs); bm.materials.append(wall)
HG=[6.5,8.8,8.6,9.2,3.3,2.1,1.25,1.8,8.8]; WD=[5.6,2.1,7,6.4,3.4,3.1,2.4,2.4,8.6]
for x,z,k,s,j,a,y in S['tr']:
    if k in(0,8,4,3): L=[(M[0 if k==3 else k,w],s*(1.35 if k==3 else 1)) for w in('leaf','bark')]
    elif k==2: continue
    else: L=[(bm,None)]
    for m,q in L:
        o=bpy.data.objects.new('t',m); o.location=(x,-z,y); o.rotation_euler=(0,0,a); o.scale=(q,q,q*j) if q else (WD[k]*s*.8,WD[k]*s*.8,HG[k]*s*j*.92); col.link(o)
N=1024; H=np.array(S['H']).reshape(141,141); V=[(-150+i,-(140+j),H[j,i]+.17) for j in range(141) for i in range(141)]; F=[(j*141+i,(j+1)*141+i,(j+1)*141+i+1,j*141+i+1) for j in range(140) for i in range(140)]
g=bpy.data.meshes.new('g'); g.from_pydata(V,[],F); u=g.uv_layers.new(name='u'); vi=np.zeros(len(g.loops),int); g.loops.foreach_get('vertex_index',vi); u.data.foreach_set('uv',np.c_[(vi%141)/140,1-(vi//141)/140].ravel())
gm=mat(.35); img=bpy.data.images.new('i',N,N,float_buffer=True); img.colorspace_settings.name='Non-Color'; tn=gm.node_tree.nodes.new('ShaderNodeTexImage'); tn.image=img; gm.node_tree.nodes.active=tn; g.materials.append(gm); go=bpy.data.objects.new('g',g); col.link(go)
bpy.context.view_layer.objects.active=go; go.select_set(True); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='IMAGE_TEXTURES',margin=2,use_clear=True)
a=np.array(img.pixels[:],np.float32).reshape(N,N,4)[...,0][::-1]; np.save('/tmp/bl/ground.npy',a); print('sky',a.min(),a.max(),a.mean())
