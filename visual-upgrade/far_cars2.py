# Blender (bpy): the far version of every car, about 150 triangles. Body: the 20x12 surface of cars.py without wheels and mirrors, welded and collapsed with its picture coordinates kept; wheels: four flat hexagons.
import bpy,sys,json,struct,numpy as np
sys.path.insert(0,'/home/claude/cars2'); import cars2 as cars
GOAL=int(sys.argv[1]) if len(sys.argv)>1 else 126
blob=bytearray(); out=[]
def put(x):
    while len(blob)%4: blob.append(0)
    o=len(blob); blob.extend(np.ascontiguousarray(x).tobytes()); return [o,int(x.size),{'int16':'Int16Array','uint16':'Uint16Array','int8':'Int8Array'}[x.dtype.name]]
for i,k in enumerate(['hatch','sedan','suv','van','mini']):
    t=cars.T[k]; P,N,U,I=cars.mesh(t,26,14); U=np.stack([cars.UVu(U[:,0]),cars.UVv(np.clip(U[:,1],0,1),i)],1)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    me=bpy.data.meshes.new(k); F=[tuple(map(int,f)) for f in I if len(set(f))==3]; me.from_pydata([tuple(p) for p in P],[],F); uv=me.uv_layers.new(name='uv')
    for l in me.loops: uv.data[l.index].uv=U[l.vertex_index]
    ob=bpy.data.objects.new(k,me); bpy.context.collection.objects.link(ob); bpy.context.view_layer.objects.active=ob; ob.select_set(True)
    w=ob.modifiers.new('w','WELD'); w.merge_threshold=.0008; bpy.ops.object.modifier_apply(modifier='w')
    n=len(ob.data.polygons); d=ob.modifiers.new('d','DECIMATE'); d.ratio=GOAL/n; d.use_symmetry=True; d.symmetry_axis='Z'; d.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d')
    me=ob.data; me.calc_loop_triangles(); uv=me.uv_layers[0].data; V={}; p_=[];n_=[];u_=[];j_=[]
    # the shading normal comes from the true surface at the nearest point, so a coarse body still shades like the round one
    from scipy.spatial import cKDTree; kd=cKDTree(P)
    for tr in me.loop_triangles:
        for li in tr.loops:
            v=me.vertices[me.loops[li].vertex_index]; q=tuple(uv[li].uv); key=(v.index,round(q[0],4),round(q[1],4))
            if key not in V:
                V[key]=len(p_); p_.append(tuple(v.co)); _,ix=kd.query(tuple(v.co)); u_.append(q); n_.append(N[ix])
            j_.append(V[key])
    b=len(j_)//3; Wf=cars.c(t['W']); R=t['R']
    for wx in t['wx']:
        z=float(Wf(wx))+.012
        for sg in(1,-1):
            o=len(p_)
            for a in np.linspace(0,2*np.pi,7)[:-1]+np.pi/6: p_.append((wx+np.cos(a)*R*1.05,R*1.02+np.sin(a)*R*1.05,sg*z)); n_.append((0,0,sg)); u_.append(((1024+(.25+np.cos(a)*.24)*512)/1536,(.25-np.sin(a)*.24)*512/2560))
            f=[(o,o+1,o+2),(o,o+2,o+3),(o,o+3,o+4),(o,o+4,o+5)]; [j_.extend(x if sg>0 else x[::-1]) for x in f]
    p_=np.array(p_);n_=np.array(n_);u_=np.array(u_)
    out.append(dict(name=k,p=put(np.round(p_*10000).astype(np.int16)),n=put(np.round(np.c_[n_,n_[:,0]*0]*127).astype(np.int8)),u=put(np.round(np.clip(u_,0,1)*65535).astype(np.uint16)),i=put(np.array(j_).astype(np.uint16)))); print(k,n,'->',b,'+16, vertices',len(p_))
j=json.dumps(dict(a=out),separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open('/home/claude/gt/vu_assets/real/cars2_far.bin','wb').write(struct.pack('<I',len(j))+j+bytes(blob)); print(len(blob))
