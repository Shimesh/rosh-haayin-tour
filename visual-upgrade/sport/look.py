import bpy,numpy as np,sys,math
from geo import MATS
d=np.load('out/geo.npz')
COL=dict(parquet=(.52,.33,.16),wall=(.70,.63,.49),roof=(.34,.31,.26),beam=(.035,.07,.08),blue=(.03,.10,.34),navy=(.018,.035,.13),red=(.42,.03,.04),black=(.02,.02,.022),metal=(.3,.3,.3),white=(.62,.59,.52),bars=(.42,.25,.11),grey=(.26,.26,.25),teal=(.06,.20,.27),plum=(.07,.025,.06),green=(.02,.07,.06),stage=(.1,.1,.1),cloth=(.1,.1,.1),led=(1,1,1),refl=(.8,.9,1),exit=(.1,.9,.4))
LAMP=DAY=1.
def B(p): p=np.asarray(p); return np.stack([p[...,0],-p[...,2],p[...,1]],-1)
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; c=COL.get(n,(.5,.5,.5)); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.55 if n in('parquet','veneer','stage') else .9; b.inputs['Specular IOR Level'].default_value=.3
    if n in('led','refl','exit'):
        b.inputs['Emission Color'].default_value=(*{'led':(1,.93,.84),'refl':(.80,.90,1),'exit':(.1,1,.4)}[n],1); b.inputs['Emission Strength'].default_value={'led':30*LAMP,'refl':6.5*DAY,'exit':1.5}[n]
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
    if S:
        for x,y,z in d['lamps']: L('SPOT',(x,y-.05,z),(x,0,z),900*S,.2,120,(1,.95,.86),1)
    if K: L('AREA',(0,6.0,16),(0,1.5,0),900*K,(20,1.5))
