from look import *
import chair,time,sys
which=sys.argv[1]; N=int(sys.argv[2]); spp=int(sys.argv[3]); s=init(); s.cycles.samples=spp; s.cycles.use_denoising=False; s.cycles.max_bounces=6; s.cycles.diffuse_bounces=6; s.cycles.sample_clamp_indirect=6
import look; look.LAMP=0; look.DAY=1. if which=='H' else 0.
M=[mat(n) for n in MATS]; EM=[MATS.index(x) for x in('led','refl','exit')]
P,U,T,MI=hall(); em=np.isin(MI,EM)
if which=='H': obj('em',mesh('em',P,T[em],M,None,MI[em]))
keep=~em; me=mesh('hall',P,T[keep],M,U,MI[keep]); ho=obj('hall',me); bpy.context.view_layer.objects.active=ho; ho.select_set(True)
if which=='H':
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); l=me.uv_layers.new(name='lm'); me.uv_layers.active=l
    bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=0,area_weight=0,correct_aspect=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
    # what is black needs less room
    uv=np.zeros(len(me.loops)*2,np.float32); me.uv_layers['lm'].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); mi=np.zeros(len(me.polygons),int); me.polygons.foreach_get('material_index',mi); ln=np.repeat(mi,[p.loop_total for p in me.polygons]); uv[np.isin(ln,[MATS.index(x) for x in('black','cloth','metal','stage')])]*=.45
    me.uv_layers['lm'].data.foreach_set('uv',uv.ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); t=time.time(); bpy.ops.uv.pack_islands(rotate=True,margin_method='FRACTION',margin=.0014,shape_method='AABB'); print('pack',time.time()-t); bpy.ops.object.mode_set(mode='OBJECT')
    n=len(me.loops); co=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.zeros(n,int); me.loops.foreach_get('vertex_index',vi); u0=np.zeros(n*2,np.float32); me.uv_layers['uv0'].data.foreach_get('uv',u0); u1=np.zeros(n*2,np.float32); me.uv_layers['lm'].data.foreach_get('uv',u1); mi=np.zeros(len(me.polygons),int); me.polygons.foreach_get('material_index',mi)
    np.savez('out/mesh.npz',co=co,vi=vi,u0=u0.reshape(-1,2),u1=u1.reshape(-1,2),mi=mi)
else:
    q=np.load('out/mesh.npz'); bpy.data.objects.remove(ho); me=bpy.data.meshes.new('h2'); me.from_pydata(q['co'].tolist(),[],q['vi'].reshape(-1,3).tolist())
    for m in M: me.materials.append(m)
    me.polygons.foreach_set('material_index',q['mi']); l=me.uv_layers.new(name='uv0'); l.data.foreach_set('uv',q['u0'].ravel()); l=me.uv_layers.new(name='lm'); l.data.foreach_set('uv',q['u1'].ravel()); me.uv_layers.active=l; me.update(); ho=obj('hall',me)
# seats
km=[mat('navy'),mat('blue'),mat('metal'),mat('navy')]; cm=mesh('chair',chair.P,chair.T,km,None,chair.K[chair.T[:,0]]); S=d['seats']; CH=[]
for x,y,z,t,*_ in S: o=obj('c',cm); o.location=B((x,y,z)); o.rotation_euler=(0,0,t); CH.append(o)
# light at every seat, from six sides
c=[];ct=[]
for x,y,z,t,*_ in S:
    f=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*.09; C,Sn=math.cos(t),math.sin(t); f=np.stack([f[:,0]*C+f[:,2]*Sn,f[:,1],-f[:,0]*Sn+f[:,2]*C],1)+[x-math.sin(t)*.1,y+1.12,z-math.cos(t)*.1]
    for q in((1,2,6,5),(0,4,7,3),(3,7,6,2),(0,1,5,4),(4,5,6,7),(0,3,2,1)): o=len(c); c+=f[list(q)].tolist(); ct+=[(o,o+1,o+2),(o,o+2,o+3)]
wm=mat('white'); pm=mesh('probe',np.array(c),np.array(ct),[wm]); po=obj('probe',pm)
for a in('visible_diffuse','visible_glossy','visible_shadow','visible_transmission'): setattr(po,a,False)
H,St,K={'H':(1,0,0),'S':(0,1,0),'K':(0,0,1)}[which]; spots(H,St,K)
b=s.render.bake; b.use_pass_color=False; b.use_pass_direct=True; b.use_pass_indirect=True; b.use_clear=True; b.margin=3
at=pm.color_attributes.new('Col','FLOAT_COLOR','CORNER'); pm.color_attributes.active_color=at
bpy.ops.object.select_all(action='DESELECT'); po.select_set(True); bpy.context.view_layer.objects.active=po; b.target='VERTEX_COLORS'; s.cycles.samples=400; t=time.time(); bpy.ops.object.bake(type='DIFFUSE'); v=np.zeros(len(at.data)*4,np.float32); at.data.foreach_get('color',v); v=v.reshape(-1,4)[:,:3].reshape(len(S),6,6,3).mean(2); np.save(f'out/probe{which}.npy',v); print('probes',time.time()-t,v.mean((0,2)))
s.cycles.samples=spp; po.hide_render=True
im=bpy.data.images.new('lm',N,N,float_buffer=True,alpha=True); im.colorspace_settings.name='Non-Color'
for m in M:
    n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; m.node_tree.nodes.active=n
bpy.ops.object.select_all(action='DESELECT'); ho.select_set(True); bpy.context.view_layer.objects.active=ho; b.target='IMAGE_TEXTURES'; t=time.time(); bpy.ops.object.bake(type='DIFFUSE'); a=np.zeros(N*N*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(N,N,4); np.save(f'out/lm{which}.npy',a); print('bake',time.time()-t,a.mean((0,1)),(a[...,3]>0).mean())
