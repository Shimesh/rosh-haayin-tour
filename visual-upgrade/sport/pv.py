from look import *
import chair
s=init(); P,U,T,MI=hall(); M=[mat(n) for n in MATS]; obj('hall',mesh('hall',P,T,M,U,MI)); S=d['seats']
km=[mat('navy'),mat('blue'),mat('metal'),mat('navy')]
cm=mesh('chair',chair.P,chair.T,km,None,chair.K[chair.T[:,0]])
for x,y,z,t,*_ in S: o=obj('c',cm); o.location=B((x,y,z)); o.rotation_euler=(0,0,t)
spots(*map(float,sys.argv[1].split(',')))
c=bpy.data.cameras.new('c'); c.lens_unit='FOV'; co=obj('cam',c); s.camera=co; from mathutils import Vector
s.render.resolution_x,s.render.resolution_y=760,500; s.cycles.samples=20; s.cycles.use_denoising=True; s.view_settings.exposure=float(sys.argv[2])
for i,(p,to,f) in enumerate([((11,3.3,13.5),(-9,2.4,-4),84),((-6,1.7,-7),(6,3.2,14),88)]):
    a,b=Vector(B(p)),Vector(B(to)); co.location=a; co.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); c.angle=math.radians(f); s.render.filepath=f'/tmp/pv{i}.png'; bpy.ops.render.render(write_still=True)
