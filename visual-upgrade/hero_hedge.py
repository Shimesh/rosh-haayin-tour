# Blender: a clipped hedge seen straight on, small leaves in depth; repeats over 1.2 m
import bpy,math,random,numpy as np
from mathutils import Vector,Matrix
random.seed(3); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; M=1.2
def leafmesh(i):
    P=[];F=[];K=6;L=1;w=random.uniform(.42,.56)
    for a in range(K+1):
        t=a/K; hw=w/2*math.sin(math.pi*min(1,t**.85))**.8 if 0<a<K else .004
        for j in(-1,-.5,0,.5,1): P.append((hw*j,L*t,-.20*t*t+abs(j)*hw*.45))
    for a in range(K):
        for j in range(4): q=a*5+j; F.append((q,q+1,q+6,q+5))
    m=bpy.data.meshes.new('l%d'%i); m.from_pydata(P,[],F)
    for f in m.polygons: f.use_smooth=True
    return m
mats=[]
for c in((.055,.105,.026),(.040,.080,.020),(.075,.125,.032),(.105,.150,.040),(.050,.090,.030),(.13,.12,.045)):
    m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.5; mats.append(m)
ms=[]
for i in range(18):
    m=leafmesh(i); m.materials.append(mats[[0,0,0,1,1,1,2,2,4,4,0,1,2,4,3,0,1,5][i]]); ms.append(m)
for i in range(6200):
    x,y=random.uniform(0,M),random.uniform(0,M); z=-abs(random.gauss(0,.055)); s=random.uniform(.030,.052); m=ms[random.randrange(18)]
    R=Matrix.Rotation(random.uniform(0,6.283),4,'Z')@Matrix.Rotation(random.gauss(-.25,.45),4,'X')@Matrix.Rotation(random.gauss(0,.5),4,'Y')
    for dx in(-M,0,M):
        for dy in(-M,0,M):
            if -.08<x+dx<M+.08 and -.08<y+dy<M+.08: o=bpy.data.objects.new('o',m); o.matrix_world=Matrix.Translation((x+dx,y+dy,z))@R@Matrix.Scale(s,4); bpy.context.collection.objects.link(o)
bm=bpy.data.materials.new('b'); bm.use_nodes=True; bm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.012,.015,.007,1); g=bpy.data.meshes.new('g'); g.from_pydata([(-1,-1,-.2),(3,-1,-.2),(3,3,-.2),(-1,3,-.2)],[],[(0,1,2,3)]); g.materials.append(bm); bpy.context.collection.objects.link(bpy.data.objects.new('g',g))
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=M; o=bpy.data.objects.new('c',c); o.location=(M/2,M/2,3); bpy.context.collection.objects.link(o); sc.camera=o
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=False; sc.render.resolution_x=sc.render.resolution_y=1024; sc.view_settings.view_transform='Raw'; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_depth='16'
def shot(name,f):
    sc.render.filepath='/tmp/hx/hedge_'+name+'.png'; f(); bpy.ops.render.render(write_still=True)
def emit(m,build):
    t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); build(t,e); t.links.new(e.outputs[0],o.inputs[0])
cols=[(m,tuple(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value)) for m in mats+[bm]]
def alb():
    for m,c0 in cols: emit(m,lambda t,e:e.inputs[0].__setattr__('default_value',c0))
def nor():
    def b(t,e):
        g=t.nodes.new('ShaderNodeNewGeometry'); k=t.nodes.new('ShaderNodeVectorMath'); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=(.5,.5,.5); k.inputs[2].default_value=(.5,.5,.5); t.links.new(g.outputs['Normal'],k.inputs[0]); t.links.new(k.outputs[0],e.inputs[0])
    for m,_ in cols: emit(m,b)
def pos():
    def b(t,e):
        g=t.nodes.new('ShaderNodeNewGeometry'); s=t.nodes.new('ShaderNodeSeparateXYZ'); a=t.nodes.new('ShaderNodeAmbientOcclusion'); a.inputs['Distance'].default_value=.25; k=t.nodes.new('ShaderNodeMath'); k.operation='MULTIPLY_ADD'; k.inputs[1].default_value=5; k.inputs[2].default_value=.9; q=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(g.outputs['Position'],s.inputs[0]); t.links.new(s.outputs[2],k.inputs[0]); t.links.new(a.outputs['AO'],q.inputs[0]); t.links.new(k.outputs[0],q.inputs[1]); t.links.new(q.outputs[0],e.inputs[0])
    for m,_ in cols: emit(m,b)
shot('c',alb); shot('n',nor); shot('a',pos)
