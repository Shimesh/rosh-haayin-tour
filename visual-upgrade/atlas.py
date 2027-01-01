# sprays of leaves, every leaf modelled: colour + normal atlas, 3x2 cells
import bpy,math,random,sys
import numpy as np
from mathutils import Matrix,Vector,Euler
CELL=512;SS=2
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=40;S.cycles.use_denoising=False;S.render.film_transparent=True
S.view_settings.view_transform='Standard';S.render.resolution_x=CELL*SS;S.render.resolution_y=CELL*SS
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.95
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(cam);S.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=1;cam.location=(0,.5,5)
sun=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));S.collection.objects.link(sun);sun.data.energy=.55;sun.data.angle=.6;sun.rotation_euler=(.5,.35,0)
S.view_layers[0].use_pass_normal=True
def leafmat(name,cols,back,vein,rough=.4):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.75;b.inputs['Specular IOR Level'].default_value=.12
    oi=N.new('ShaderNodeObjectInfo');r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*cols[0],1);r.color_ramp.elements[1].color=(*cols[-1],1)
    for i,c in enumerate(cols[1:-1]): e=r.color_ramp.elements.new((i+1)/(len(cols)-1));e.color=(*c,1)
    L.new(oi.outputs['Random'],r.inputs[0])
    uv=N.new('ShaderNodeUVMap');sx=N.new('ShaderNodeSeparateXYZ');L.new(uv.outputs[0],sx.inputs[0])
    # veins: the midrib and the side veins, from the leaf's own coordinates
    ab=N.new('ShaderNodeMath');ab.operation='ABSOLUTE';su=N.new('ShaderNodeMath');su.operation='SUBTRACT';su.inputs[1].default_value=.5;L.new(sx.outputs[0],su.inputs[0]);L.new(su.outputs[0],ab.inputs[0])
    md=N.new('ShaderNodeMath');md.operation='MULTIPLY_ADD';md.inputs[1].default_value=-1.1;L.new(ab.outputs[0],md.inputs[0]);L.new(sx.outputs[1],md.inputs[2])
    sn=N.new('ShaderNodeMath');sn.operation='SINE';ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=52;L.new(md.outputs[0],ml.inputs[0]);L.new(ml.outputs[0],sn.inputs[0])
    mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.8;mr.inputs[2].default_value=1;mr.inputs[4].default_value=.35;L.new(sn.outputs[0],mr.inputs[0])
    m2=N.new('ShaderNodeMapRange');m2.inputs[1].default_value=.05;m2.inputs[2].default_value=.012;m2.inputs[4].default_value=1;L.new(ab.outputs[0],m2.inputs[0])
    mx=N.new('ShaderNodeMath');mx.operation='MAXIMUM';L.new(mr.outputs[0],mx.inputs[0]);L.new(m2.outputs[0],mx.inputs[1])
    mc=N.new('ShaderNodeMixRGB');L.new(mx.outputs[0],mc.inputs[0]);L.new(r.outputs[0],mc.inputs[1]);mc.inputs[2].default_value=(*vein,1)
    g=N.new('ShaderNodeNewGeometry');mb=N.new('ShaderNodeMixRGB');L.new(g.outputs['Backfacing'],mb.inputs[0]);L.new(mc.outputs[0],mb.inputs[1]);mb.inputs[2].default_value=(*back,1);L.new(mb.outputs[0],b.inputs['Base Color'])
    return m
def leafmesh(name,prof,L,W,fold,curl,mat,seg=8):
    v=[];uv=[];f=[]
    for i in range(seg+1):
        t=i/seg;h=prof(t)*W/2
        for s in (-1,-.5,0,.5,1): v.append((s*h,t*L,abs(s)*h*fold-curl*L*t*t));uv.append((.5+s*.5,t))
    for i in range(seg):
        for k in range(4): a=i*5+k;f.append((a,a+1,a+6,a+5))
    m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);u=m.uv_layers.new()
    for l in m.loops: u.data[l.index].uv=uv[l.vertex_index]
    for p in m.polygons: p.use_smooth=True
    m.materials.append(mat);return m
wood=bpy.data.materials.new('wood');wood.use_nodes=True;wood.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.16,.115,.07,1)
def stem(P,r0,r1):
    c=bpy.data.curves.new('st','CURVE');c.dimensions='3D';c.bevel_depth=1;sp=c.splines.new('POLY');sp.points.add(len(P)-1)
    for i,p in enumerate(P): sp.points[i].co=(*p,1);sp.points[i].radius=r0+(r1-r0)*i/(len(P)-1)
    c.materials.append(wood);o=bpy.data.objects.new('st',c);S.collection.objects.link(o)
def shoot(p,a,L,bend,rng,n=9,lift=0):
    P=[Vector(p)]
    for i in range(n): a+=bend/n+rng.uniform(-.06,.06);P.append(P[-1]+Vector((math.sin(a),math.cos(a),lift+rng.uniform(-.03,.03)))*L/n)
    return P,a
def put(mesh,pos,ang,tilt,roll,s):
    o=bpy.data.objects.new('l',mesh);S.collection.objects.link(o);o.matrix_world=Matrix.Translation(pos)@Matrix.Rotation(-ang,4,'Z')@Matrix.Rotation(tilt,4,'X')@Matrix.Rotation(roll,4,'Y')@Matrix.Scale(s,4)
ell=lambda t:max(.02,math.sin(math.pi*min(1,t**.85))**.75)
rnd=lambda t:max(.02,math.sin(math.pi*t**.7)**.55)
lan=lambda t:max(.02,math.sin(math.pi*t**.8)**1.1)
FIC=leafmat('fic',[(.030,.070,.014),(.045,.100,.020),(.065,.135,.028),(.11,.19,.045)],(.10,.15,.06),(.13,.19,.07))
LGT=leafmat('lgt',[(.07,.135,.022),(.10,.18,.03),(.14,.23,.045),(.20,.28,.06)],(.15,.21,.08),(.20,.28,.10))
PIN=leafmat('pin',[(.055,.115,.025),(.08,.155,.035),(.11,.19,.045)],(.12,.18,.08),(.15,.22,.08))
CIT=leafmat('cit',[(.035,.085,.014),(.05,.115,.018),(.09,.17,.03)],(.09,.15,.05),(.12,.19,.06))
def spray(kind,seed):
    for o in list(S.collection.objects):
        if o not in (cam,sun): bpy.data.objects.remove(o)
    rng=random.Random(seed)
    if kind=='pin': lf=leafmesh('p',ell,.062,.022,.25,.1,PIN,5)
    elif kind=='lgt': lf=leafmesh('g',rnd,.066,.052,.22,.18,LGT)
    elif kind=='cit': lf=leafmesh('c',lan,.105,.042,.35,.2,CIT)
    else: lf=leafmesh('f',ell,.088,.040,.30,.22,FIC)
    main,a=shoot((0,0,0),rng.uniform(-.05,.05),.93,rng.uniform(-.25,.25),rng,14);stem(main,.0075,.0022);SH=[(main,1)]
    ns={'pin':13,'lgt':10,'cit':9}.get(kind,12)
    for i in range(ns):
        t=.10+.84*(i+.5)/ns;k=int(t*14);side=1 if i%2 else -1;L=(.40 if kind!='pin' else .36)*(1.05-.55*abs(t-.38)/.62)*rng.uniform(.85,1.12)
        P,_=shoot(main[k],side*rng.uniform(.75,1.15),L,-side*rng.uniform(.1,.5),rng,8,rng.uniform(-.25,.3));stem(P,.0036,.0012);SH.append((P,0))
        if kind in('fic','lgt','cit') and L>.28:
            for q in (3,5):
                P2,_=shoot(P[q],side*rng.uniform(.3,1.7)*(1 if q==3 else -.3),L*.42,0,rng,5,rng.uniform(-.3,.3));stem(P2,.002,.0009);SH.append((P2,0))
    for P,mn in SH:
        Ln=sum((P[i+1]-P[i]).length for i in range(len(P)-1));st=.021 if kind=='pin' else .030 if kind=='lgt' else .032 if kind=='cit' else .026
        n=int(Ln/st)
        for j in range(n+1):
            t=j/max(1,n)
            if mn and t<.12: continue
            x=t*(len(P)-1);i=min(len(P)-2,int(x));p=P[i].lerp(P[i+1],x-i);d=P[i+1]-P[i];a=math.atan2(d.x,d.y)
            if kind=='pin':
                for s in (-1,1): put(lf,p,a+s*rng.uniform(.95,1.2),rng.uniform(-.25,.25),rng.uniform(-.4,.4),rng.uniform(.8,1.1)*(1.05-.4*t))
            else:
                s=1 if j%2 else -1;e=j==n;put(lf,p+Vector((0,0,rng.uniform(-.012,.02))),a+(0 if e else s*rng.uniform(.55,1.25)),rng.uniform(-.55,.45),rng.uniform(-.7,.7),rng.uniform(.62,1.1)*(1 if t<.7 else .85))
NDL=leafmat('ndl',[(.035,.075,.022),(.055,.105,.03),(.08,.14,.04)],(.05,.09,.03),(.08,.14,.04));PLM=leafmat('plm',[(.06,.105,.03),(.085,.14,.04),(.12,.17,.06)],(.10,.14,.06),(.14,.19,.07))
base=spray
def spray(kind,seed):
    if kind not in('ndl','plm','cyp','bou'): return base(kind,seed)
    for o in list(S.collection.objects):
        if o not in (cam,sun): bpy.data.objects.remove(o)
    rng=random.Random(seed)
    if kind=='cyp':
        lf=leafmesh('cy',lambda t:1-.8*t,.030,.011,.1,.05,CYP,3);main,a=shoot((0,0,0),0,.93,rng.uniform(-.1,.1),rng,14);stem(main,.008,.002);Q=[(main,0)]
        for i in range(34):
            k=int(.5+i*.38);sd=1 if i%2 else -1;L=.40*(1-.55*i/34)*rng.uniform(.75,1.15);P,_=shoot(main[min(k,13)],sd*rng.uniform(.45,.85),L,-sd*rng.uniform(.25,.6),rng,8,rng.uniform(-.25,.25));stem(P,.0035,.001);Q.append((P,0))
            for q in (2,4,6): P2,_=shoot(P[q],sd*rng.uniform(-.3,1.1),L*.36,0,rng,4,rng.uniform(-.2,.2));Q.append((P2,0))
        for P,_ in Q:
            for i in range(len(P)-1):
                d=P[i+1]-P[i];a=math.atan2(d.x,d.y);n=max(1,int(d.length/.009))
                for j in range(n):
                    p=P[i].lerp(P[i+1],j/n)
                    for s in (-1,1): put(lf,p,a+s*rng.uniform(.3,.8),rng.uniform(-.5,.3),0,rng.uniform(.8,1.2))
        return
    if kind=='bou':
        pt=leafmesh('bp',rnd,.060,.050,.25,.25,BOU,6);lf=leafmesh('bl',ell,.07,.042,.25,.2,CIT,6);main,a=shoot((0,0,0),0,.90,rng.uniform(-.2,.2),rng,14);stem(main,.006,.002);Q=[main]
        for i in range(13): sd=1 if i%2 else -1;P,_=shoot(main[1+i],sd*rng.uniform(.7,1.2),.36*(1.1-.05*i)*rng.uniform(.8,1.1),-sd*.3,rng,8,rng.uniform(-.2,.3));stem(P,.003,.001);Q.append(P)
        for P in Q:
            for i in range(1,len(P)):
                for _ in range(3):
                    c=P[i]+Vector((rng.gauss(0,.03),rng.gauss(0,.03),rng.uniform(.0,.05)));a=rng.uniform(0,6.28)
                    if rng.random()<.24: put(lf,c-Vector((0,0,.03)),a,rng.uniform(-.4,.4),rng.uniform(-.5,.5),rng.uniform(.8,1.1));continue
                    for k in range(3): put(pt,c,a+k*2.094+rng.uniform(-.2,.2),rng.uniform(.1,.6),rng.uniform(-.3,.3),rng.uniform(.75,1.1))
        return
    if kind=='plm':
        lf=leafmesh('pl',lambda t:max(.03,min(1,t*9)*(1-t**2.5)),.50,.022,.35,.10,PLM,5);P=[Vector((0,i/12*.84,0)) for i in range(13)];stem(P,.011,.003)
        for i in range(62):
            t=.07+.90*i/61;L=(.45+.55*math.sin(math.pi*min(1,t*.8+.18)))*(1 if t<.65 else 1-(t-.65)*1.75)
            for s in (-1,1): put(lf,Vector((0,t*.84+rng.uniform(-.004,.004),rng.uniform(-.02,.02))),s*(1.22-.75*t+rng.uniform(-.07,.07)),rng.uniform(-.25,.1),rng.uniform(-.5,.5),L*.95)
        return
    lf=leafmesh('n',lambda t:1-.7*t**3,.125,.0042,0,.06,NDL,3);main,a=shoot((0,0,0),rng.uniform(-.05,.05),.80,rng.uniform(-.2,.2),rng,12);stem(main,.010,.004);E=[(main[-1],a)]
    for i in range(13):
        k=2+int(i*.75);sd=1 if i%2 else -1;P,a=shoot(main[min(k,11)],sd*rng.uniform(.6,1.1),.36*(1.1-.055*i)*rng.uniform(.8,1.15),-sd*rng.uniform(.2,.6),rng,7,rng.uniform(-.2,.25));stem(P,.005,.003);E.append((P[-1],a));E.append((P[4],a+sd*.3))
        if i%3==0: P2,a2=shoot(P[3],a+sd*.8,.16,0,rng,4);stem(P2,.003,.002);E.append((P2[-1],a2))
    for p,a in E:
        for q in range(74): put(lf,p-Vector((math.sin(a),math.cos(a),0))*rng.uniform(0,.07),a+rng.gauss(0,.72),rng.uniform(-.9,.9),0,rng.uniform(.7,1.05))
CYP=leafmat('cyp',[(.030,.065,.022),(.045,.09,.03),(.07,.125,.04)],(.05,.085,.03),(.06,.11,.035));BOU=leafmat('bou',[(.42,.012,.16),(.58,.03,.26),(.72,.07,.38)],(.5,.04,.25),(.6,.06,.3))
cells=[('fic',3),('fic',11),('lgt',5),('cyp',7),('cit',9),('bou',21),('ndl',4),('ndl',13),('plm',2)]
A=np.zeros((CELL*3,CELL*3,4),np.float32);NN=np.zeros((CELL*3,CELL*3,3),np.float32);NN[...,2]=1
S.use_nodes=False;S.render.image_settings.file_format='OPEN_EXR_MULTILAYER' if 0 else 'OPEN_EXR';
def img(path):
    i=bpy.data.images.load(path,check_existing=False);a=np.array(i.pixels[:],np.float32).reshape(i.size[1],i.size[0],-1);bpy.data.images.remove(i);return a[::-1]
nm=bpy.data.materials.new('nm');nm.use_nodes=True;T=nm.node_tree;T.nodes.clear();g=T.nodes.new('ShaderNodeNewGeometry');mu=T.nodes.new('ShaderNodeVectorMath');mu.operation='MULTIPLY_ADD';mu.inputs[1].default_value=(.5,.5,.5);mu.inputs[2].default_value=(.5,.5,.5);em=T.nodes.new('ShaderNodeEmission');out=T.nodes.new('ShaderNodeOutputMaterial');T.links.new(g.outputs['Normal'],mu.inputs[0]);T.links.new(mu.outputs[0],em.inputs[0]);T.links.new(em.outputs[0],out.inputs[0])
S.render.image_settings.color_depth='32'
for n,(k,sd) in enumerate(cells):
    spray(k,sd);r,c=divmod(n,3)
    for ps in (0,1):
        S.view_layers[0].material_override=nm if ps else None;S.cycles.samples=12 if ps else 40;S.render.filepath=f'/tmp/sp{n}_{ps}.exr';bpy.ops.render.render(write_still=True);a=img(S.render.filepath)
        a=a.reshape(CELL,SS,CELL,SS,4).mean((1,3))
        sl=(slice(r*CELL,(r+1)*CELL),slice(c*CELL,(c+1)*CELL))
        if ps: NN[sl]=np.where(a[...,3:]>.01,a[...,:3]/np.maximum(a[...,3:],.01),[.5,.5,1])
        else: A[sl]=np.concatenate([a[...,:3]/np.maximum(a[...,3:],1e-3),a[...,3:]],-1)
    print('cell',n,k,A[sl][...,3].mean(),flush=True)
np.savez('/tmp/atlas.npz',A=A,N=NN)
