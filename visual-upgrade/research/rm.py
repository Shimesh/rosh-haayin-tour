import sys,json
pre=open('/tmp/ba.js').read().split('await V(')[0]
pre+='''window.RQ=async(n,x,y,mode)=>{await LOAD(x,y);const q=[...T.RM.REG.values()].filter(q=>q.name===n).sort((a,b)=>Math.hypot(a.x-x,a.z+y)-Math.hypot(b.x-x,b.z+y))[0];if(!q)return 'no '+n;const go=(u,o)=>{T.st.x=q.x+q.t[0]*u+q.n[0]*o;T.st.z=q.z+q.t[1]*u+q.n[1]*o};go(0,4);for(let i=0;i<6;i++)T.RM.step(1);const s=T.RM.slots.find(s=>s.q===q);if(!s)return n+' D='+T.RM.depth(q);
 for(let i=0;i<4;i++)T.PLC().step(.05);T.plan();T.nearTrees();T.nearCars();const c=T.cam,Y=s.y;const W=(x,z)=>T.PLC().wor(s,x,z);let a,b;if(mode===0){const d=Math.min(7,3+q.w*.45);a=W(q.w*.12,d);b=W(0,-1);c.position.set(a[0],Y+1.7,a[1]);c.lookAt(b[0],Y+1.55,b[1])}else if(mode===1){a=W(q.du,-.5);b=W(q.du>0?-1:1,-s.D);c.position.set(a[0],Y+1.65,a[1]);c.lookAt(b[0],Y+1.2,b[1])}else{a=W(-(q.du>0?1:-1)*(s.b[2]-.6),-s.D+.9);b=W(q.du*.5,0);c.position.set(a[0],Y+1.65,a[1]);c.lookAt(b[0],Y+1.2,b[1])}
 c.updateMatrixWorld(true);T.ren.shadowMap.needsUpdate=true;T.RM.step(0);T.draw();return n+' D='+s.D.toFixed(1)+' tri='+s.G.children.reduce((k,m)=>k+(m.geometry.attributes.position.count/3|0),0)};'''
out=[]
for i,a in enumerate(sys.argv[1:]):
    n,x,y,m=a.split(';');v=f"return await RQ({json.dumps(n,ensure_ascii=False)},{x},{y},{m});/*SHOT*/";out.append((pre+v+'}') if i==0 else 'async()=>{'+v+'}')
open('/tmp/cv.js','w').write('\n//---\n'.join(out))
