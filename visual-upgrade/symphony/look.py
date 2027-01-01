import bpy,numpy as np,sys,math
from geo import MATS
d=np.load('out/geo.npz')
COL=dict(parquet=(.62,.42,.24),veneer=(.42,.235,.125),vslat=(.42,.25,.13),cslat=(.42,.25,.13),black=(.022,.022,.024),stage=(.26,.13,.07),pit=(.66,.64,.60),metal=(.03,.03,.03),cloth=(.012,.012,.014),hslat=(.42,.25,.13),led=(1,1,1),refl=(1,1,1),exit=(.1,.9,.4),wing=(0,0,0))
def B(p): p=np.asarray(p); return np.stack([p[...,0],-p[...,2],p[...,1]],-1)
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; c=COL.get(n,(.5,.5,.5)); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.55 if n in('parquet','veneer','stage') else .9; b.inputs['Specular IOR Level'].default_value=.3
    if n in('led','refl','exit'):
        b.inputs['Emission Color'].default_value=(*{'led':(1,.93,.84),'refl':(1,.97,.93),'exit':(.1,1,.4)}[n],1); b.inputs['Emission Strength'].default_value={'led':17,'refl':3.2,'exit':1.5}[n]
    return m
def mesh(name,P,T,mats,uv=None,mi=None):
    me=bpy.data.meshes.new(name); me.from_pydata(B(P).tolist(),[],T.tolist()); 
    for m in mats: me.materials.append(m)
    if uv is not None: l=me.uv_layers.new(name='uv0'); l.data.foreach_set('uv',uv[T.ravel()].ravel())
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    me.update(); return me
def obj(name,me): o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); return o
def hall():
    P=[];U=[];T=[];MI=[];o=0
    for i in range(len(MATS)):
        p,u,t=d[f'P{i}'],d[f'U{i}'],d[f'T{i}']; P.append(p);U.append(u);T.append(t+o);MI+=[i]*len(t);o+=len(p)
    return np.concatenate(P),np.concatenate(U),np.concatenate(T),np.array(MI)
def init():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.render.threads_mode='AUTO'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1); s.view_settings.view_transform='AgX'; return s
def spots(H=1,S=0,K=0):
    """house lights H, stage lamps S, picture wall K"""
    def L(kind,p,to,e,size=.1,ang=60,col=(1,1,1),bl=.6):
        l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
        if kind=='SPOT': l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=size
        else: l.shape='RECTANGLE'; l.size,l.size_y=size
        o=obj('l',None); o=bpy.data.objects.new('l',l); bpy.context.collection.objects.link(o); from mathutils import Vector
        a,b=Vector(B(p)),Vector(B(to)); o.location=a; o.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); return o
    W=(1,.86,.68)
    if H:
        for z in(2.8,6.5,10,13):
            for x in(-4.2,-1.4,1.4,4.2): L('SPOT',(x,6.6,z),(x,0,z-.2),190*H,.12,110,W,1)
        for x in(-4,0,4): L('SPOT',(x,6.5,-4),(x,1,-4.2),150*H,.12,110,W,1)
    if S:
        for x,y,z in d['lamps']: L('SPOT',(x,y-.1,z),(x*.8,1,z-.3+(1.2 if z>-2 else 0)),230*S,.1,66)
        for x in np.linspace(-5,5,8): L('SPOT',(x,5.95,2.9),(x*.7,1,-3),420*S,.08,44)
    if K:
        for x in np.linspace(-4.6,4.6,7): L('SPOT',(x,1.15,-7.9),(x,5.0,-9.0),260*K,.1,95,(1,1,1),1)
        for s_ in(-1,1):
            for z in(-1.5,-4,-6.5): L('SPOT',(s_*4.9,1.15,z),(s_*6.1,4.6,z),200*K,.1,95,(1,1,1),1)
