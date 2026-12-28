# Blender: leafy twigs of a street tree, photographed from the front with a clear background. Three different ones side by side.
import bpy,math,random,sys
from mathutils import Vector,Matrix
random.seed(5); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=False; sc.render.film_transparent=True; sc.view_settings.view_transform='Standard'
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); W.node_tree.nodes['Background'].inputs[1].default_value=1.15
def mat(n,c,r=.6,vary=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=r; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Specular IOR Level'].default_value=.25
    if vary:
        a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='c'; t.links.new(a.outputs[0],b.inputs['Base Color'])
    return m
LM=mat('leaf',(.1,.2,.04),.45,1); TM=mat('twig',(.16,.11,.07),.9)
def leaf(P,N,U,CV,CC,FC,p,d,up,L):
    d=d.normalized(); s=d.cross(up).normalized(); n=s.cross(d).normalized(); w=L*random.uniform(.36,.46); g=random.uniform(.75,1.25); y=random.random()
    base=(.085*g+.05*(y>.86),.185*g+.05*(y>.86),.035*g); o=len(P); K=7
    for i in range(K+1):
        t=i/K; hw=w/2*math.sin(math.pi*min(1,t**.82))**.85*(1-.12*t) if 0<i<K else .001; bend=-.22*L*t*t; c=p+d*(L*t)+n*bend
        for j in(-1,-.5,0,.5,1): P.append(c+s*(hw*j)+n*(abs(j)*hw*.35)); CC.append(tuple(v*(1.35 if j==0 else 1) for v in base))
    for i in range(K):
        for j in range(4): a=o+i*5+j; FC.append((a,a+1,a+6,a+5))
def twig(cx,kind):
    P=[];F=[];CC=[]
    cu=[]
    def stem(a,dirn,ln,depth,rad):
        n=6; pts=[a]; d=dirn.normalized()
        for i in range(n): d=(d+Vector((random.uniform(-.16,.16),random.uniform(-.12,.12),random.uniform(-.10,.14)))).normalized(); pts.append(pts[-1]+d*ln/n)
        cu.append((pts,rad))
        for i in range(1,n+1):
            if depth and i in(1,2,3,4,5):
                sd=1 if i%2 else -1; q=Matrix.Rotation(sd*random.uniform(.6,1.05),3,'Y')@d; stem(pts[i],q+Vector((0,random.uniform(-.3,.3),0)),ln*(.62-.06*i)*random.uniform(.85,1.1),depth-1,rad*.55)
            for k in range(2 if depth else 3):
                a2=random.uniform(.5,1.2)*(1 if (i+k)%2 else -1); q=Matrix.Rotation(a2,3,'Y')@d; q=(q+Vector((0,random.uniform(-.55,.35),random.uniform(-.25,.1)))); leaf(P,None,None,None,CC,F,pts[i]+Vector((0,random.uniform(-.02,.02),0)),q,Vector((random.uniform(-.5,.5),-1,random.uniform(.1,.8))),random.uniform(.17,.25)*[1,.82,1.12][kind])
    stem(Vector((cx,0,-.93)),Vector((random.uniform(-.1,.1),0,1)),1.62,2 if kind==1 else 1,.018)
    if kind!=1: stem(Vector((cx,.03,-.75)),Vector((.55,0,1)),1.2,1,.012); stem(Vector((cx,.05,-.75)),Vector((-.55,0,1)),1.2,1,.012)
    # keep inside the picture
    m=.97
    kx=min(1,m/max(abs(p.x-cx) for p in P)); kz=min(1,(m+.98)/(max(p.z for p in P)+.98)); Q=[p for c,_ in cu for p in c]
    for p in {id(p):p for p in P+Q}.values(): p.x=cx+(p.x-cx)*kx; p.z=(p.z+.98)*kz-.98
    me=bpy.data.meshes.new('l'); me.from_pydata(P,[],F); at=me.color_attributes.new('c','FLOAT_COLOR','POINT')
    for i,c in enumerate(CC): at.data[i].color=(*c,1)
    for f in me.polygons: f.use_smooth=True
    me.materials.append(LM); bpy.context.collection.objects.link(bpy.data.objects.new('l',me))
    for pts,r in cu:
        c=bpy.data.curves.new('s','CURVE'); c.dimensions='3D'; c.bevel_depth=r; s=c.splines.new('POLY'); s.points.add(len(pts)-1)
        for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=1-.7*i/len(pts)
        c.materials.append(TM); bpy.context.collection.objects.link(bpy.data.objects.new('s',c))
for i in range(3): twig(i*2-2,i)
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=6; co=bpy.data.objects.new('c',cam); co.location=(0,-10,0); co.rotation_euler=(math.pi/2,0,0); bpy.context.collection.objects.link(co); sc.camera=co
su=bpy.data.lights.new('s','SUN'); su.energy=1.2; su.angle=1; so=bpy.data.objects.new('s',su); so.rotation_euler=(.9,.2,.3); bpy.context.collection.objects.link(so)
sc.render.resolution_x=1536; sc.render.resolution_y=512; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath='/tmp/bl/twig.png'; bpy.ops.render.render(write_still=True)
