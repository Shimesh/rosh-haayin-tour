# Blender: three street trees grown from a trunk, with the twig pictures of twig.py on folded cards.
# How much sky reaches every card, through all the leaves around it, is worked out by Cycles and kept in the vertex colours.
import bpy,math,random,json,struct,numpy as np
from mathutils import Vector,Matrix
KIND={0:dict(h=1.95,H=6.4,R=2.75,n=270,s=1.45,w=.15,limbs=6),8:dict(h=2.3,H=8.7,R=4.1,n=430,s=1.9,w=.27,limbs=8),4:dict(h=.75,H=3.25,R=1.6,n=150,s=.95,w=.09,limbs=5)}
V=lambda *a:Vector(a); blob=bytearray(); out=[]
def put(x):
    while len(blob)%4: blob.append(0)
    o=len(blob); blob.extend(np.ascontiguousarray(x).tobytes()); return [o,int(x.size),{'int16':'Int16Array','uint16':'Uint16Array','int8':'Int8Array','uint8':'Uint8Array'}[x.dtype.name]]
for k,K in KIND.items():
    random.seed(40+k); r=random.uniform; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
    lp,lu,ln,bp,bu,bn=[],[],[],[],[],[]; H,R,h=K['H'],K['R'],K['h']; cen=V(0,0,h+(H-h)*.45)
    def tube(pts,r0,r1,seg):
        L=0; ring=[]
        for i,p in enumerate(pts):
            d=(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]).normalized(); a=d.cross(V(.3,.9,.1)).normalized(); b=d.cross(a); q=r0+(r1-r0)*i/(len(pts)-1); L+=(p-pts[i-1]).length if i else 0
            ring.append([(p+a*(math.cos(t)*q)+b*(math.sin(t)*q),a*math.cos(t)+b*math.sin(t),(((j/seg)*.96+.02)/2,L*.45)) for j,t in enumerate(np.linspace(0,2*math.pi,seg+1))])
        for A,B in zip(ring,ring[1:]):
            for j in range(seg):
                for x in(A[j],A[j+1],B[j+1],A[j],B[j+1],B[j]): bp.append(x[0]);bn.append(x[1]);bu.append(x[2])
    env=lambda z:math.sqrt(max(.06,1-((min(1,max(0,(z-h)/(H-h)))-.44)/.62)**2))
    tips=[]; rp,ru=[],[]
    def grow(a,d,L,rad,lev,seg):
        n=5 if lev<2 else 3; pts=[a]; d=d.normalized()
        for i in range(n):
            d=(d+V(r(-.16,.16),r(-.16,.16),r(-.02,.14))).normalized(); p=pts[-1]+d*L/n; q=math.hypot(p.x,p.y); m=R*env(p.z)*.86
            if q>m: p.x*=m/q; p.y*=m/q
            p.z=min(p.z,H-.5*K['s']); pts.append(p)
        if lev<2 and rad>.012: tube(pts[::2] if lev else pts,rad,rad*.45,seg)
        for i in range(1,n+1):
            dd=(pts[i]-pts[i-1]); 
            if dd.length<1e-4: continue
            dd.normalize()
            if lev<2:
                for _ in range(2 if lev else 1+(i>2)):
                    s=dd.cross(V(r(-1,1),r(-1,1),r(-.4,1))).normalized(); (lev==0 or random.random()<.7) and grow(pts[i],(dd*.55+s*r(.7,1.1)+V(pts[i].x,pts[i].y,0)*.12/R),L*r(.42,.6),rad*(1-.5*i/n)*.5,lev+1,3 if lev else 4)
            if lev>=1: tips.append((pts[i],dd,lev))
    trunk=[V(0,0,-.05),V(.02,.01,h*.35),V(.06,-.02,h*.7),V(.05,.03,h)]
    # the foot of the trunk spreads
    tube([V(0,0,-.05),V(.004,0,.10),V(.01,.005,.3)],K['w']*1.55,K['w']*1.02,8); tube([V(.01,.005,.28)]+trunk[1:],K['w']*1.03,K['w']*.74,8)
    grow(trunk[-1],V(.1,-.05,1),(H-h)*.72,K['w']*.6,0,6)
    for i in range(K['limbs']): a=i*2.39996+r(-.3,.3); z=trunk[-1]+V(0,0,r(-.12,.3)*(i%3)); grow(z,V(math.cos(a),math.sin(a),r(.35,1.05)),R*r(.85,1.1),K['w']*r(.38,.5),0 if i<K['limbs']-2 else 1,5)
    random.shuffle(tips); C=[]
    while len(C)<K['n']*4: C+= tips
    done=0
    for p,d,lev in C:
        o=(p-cen); o.z*=R/((H-h)*.5); od=o.normalized(); u=(d*.6+od*.75+V(r(-.5,.5),r(-.5,.5),r(-.35,.45))).normalized(); s=K['s']*r(.7,1.15); f=u.cross(V(r(-1,1),r(-1,1),r(-1,1))).normalized(); w=u.cross(f).normalized(); f=w.cross(u)
        b=p-u*s*.12; c=random.randrange(3); fl=random.random()<.5; x0,x1=(c+.004)/3,(c+.996)/3; x0,x1=(x1,x0) if fl else (x0,x1); xm=(x0+x1)/2; droop=V(0,0,-.10*s)
        A=[b-w*s*.5+f*s*.16,b,b+w*s*.5+f*s*.16,b+u*s-w*s*.5+f*s*.16+droop,b+u*s+droop,b+u*s+w*s*.5+f*s*.16+droop]; T=[(x0,.997),(xm,.997),(x1,.997),(x0,.003),(xm,.003),(x1,.003)]
        if min(q.z for q in A)<h+.12*h or done>=K['n']: continue
        done+=1
        n0=(od*.8+u*.35+V(0,0,.30)).normalized()
        for h2 in(.12,.5,.88):
            c0=b+u*s*h2+droop*h2+n0*.02; e1=n0.cross(V(.3,.8,.5)).normalized(); e2=n0.cross(e1); rp.extend([c0,c0+e1*.03,c0+e2*.03]); ru.extend([(0,0)]*3)
        for q in(0,1,4,0,4,3,1,2,5,1,5,4): lp.append(A[q]);lu.append(T[q]);ln.append((n0+w*(.25 if q%3==2 else -.25 if q%3==0 else 0)).normalized())
    # light
    def obj(nm,P,Uv,m):
        me=bpy.data.meshes.new(nm); me.from_pydata([tuple(p) for p in P],[],[(i,i+1,i+2) for i in range(0,len(P),3)]); uv=me.uv_layers.new(name='u')
        for i,q in enumerate(Uv): uv.data[i].uv=(q[0],1-q[1])
        me.color_attributes.new('b','FLOAT_COLOR','CORNER'); me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; me.materials.append(m); ob=bpy.data.objects.new(nm,me); bpy.context.collection.objects.link(ob); return ob
    ml=bpy.data.materials.new('l'); ml.use_nodes=True; t=ml.node_tree; t.nodes.clear(); O=t.nodes.new('ShaderNodeOutputMaterial'); mx=t.nodes.new('ShaderNodeMixShader'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); df=t.nodes.new('ShaderNodeBsdfDiffuse'); tl=t.nodes.new('ShaderNodeBsdfTranslucent'); m2=t.nodes.new('ShaderNodeMixShader'); im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('/tmp/bl/twig.png')
    df.inputs[0].default_value=(.5,.5,.5,1); tl.inputs[0].default_value=(.4,.5,.3,1); m2.inputs[0].default_value=.4; t.links.new(df.outputs[0],m2.inputs[1]); t.links.new(tl.outputs[0],m2.inputs[2]); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(m2.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],O.inputs[0])
    mb=bpy.data.materials.new('b'); mb.use_nodes=True; mb.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.3,.3,.3,1)
    rm=bpy.data.materials.new('r'); rm.use_nodes=True; lf=obj('leaf',lp,lu,ml); ob=[obj('rec',rp,ru,rm),obj('bark',bp,bu,mb)]; rc=ob[0]; rc.visible_diffuse=rc.visible_glossy=rc.visible_transmission=rc.visible_shadow=rc.visible_camera=False
    gm=bpy.data.meshes.new('g'); gm.from_pydata([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[],[(0,1,2,3)]); bpy.context.collection.objects.link(bpy.data.objects.new('g',gm))
    sc.render.engine='CYCLES'; sc.cycles.samples=64; sc.cycles.max_bounces=4; sc.cycles.transparent_max_bounces=32; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1)
    sc.render.bake.target='VERTEX_COLORS'; res=[]
    # light is measured on the outward normal of the crown, both sides of a card alike
    for o in ob:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(target='VERTEX_COLORS',type='AO' if o is ob[1] else 'DIFFUSE',pass_filter=set() if o is ob[1] else {'DIRECT','INDIRECT'},use_clear=True)
        a=np.array([d.color[:3] for d in o.data.color_attributes['b'].data]).mean(1); res.append(a)
    # leaves: average the light over a whole card half, seen from outside, then stretch to the useful range
    a=res[0].reshape(-1,3,3).mean(2); lo,hi=np.percentile(a,4),np.percentile(a,95); a=np.clip((a-lo)/(hi-lo),0,1); a=a*.7+a.mean(1,keepdims=True)*.3; leafc=.30+.78*np.array([[c[0] if q<3 else c[2] for q in(0,1,4,0,4,3,1,2,5,1,5,4)] for c in a]).reshape(-1)
    b=.35+.6*np.clip(res[1],0,1); print(k,'leaf tris',len(lp)//3,'bark tris',len(bp)//3,'light',lo,hi)
    E={}
    for nm,P,N,U,C in(('leaf',lp,ln,lu,leafc),('bark',bp,bn,bu,b)):
        P=np.array(P); N=np.array(N); Q=np.c_[P[:,0],P[:,2],-P[:,1]]; M=np.c_[N[:,0],N[:,2],-N[:,1]]; row=np.c_[np.round(Q*3000),np.round(M*127),np.round(np.array(U)*(65535 if nm=='leaf' else 8192)),np.round(np.clip(C,0,1.1)/1.1*255)]; u_,inv=np.unique(row,axis=0,return_inverse=True); inv=inv.ravel()
        E[nm]=dict(p=put(u_[:,:3].astype(np.int16)),n=put(np.c_[u_[:,3:6],u_[:,3]*0].astype(np.int8)),u=put(np.clip(u_[:,6:8],0,65535).astype(np.uint16)),c=put(u_[:,8].astype(np.uint8)),i=put(inv.astype(np.uint16)))
    out.append(dict(k=k,**E))
j=json.dumps(dict(a=out),separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open('/home/claude/gt/vu_assets/real/tree2.bin','wb').write(struct.pack('<I',len(j))+j+bytes(blob)); print(len(blob))
