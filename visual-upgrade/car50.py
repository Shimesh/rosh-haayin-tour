R("HWP=null;\n","HWP=null,CAR=null;\n")
R("bike:['אופניים',()=>bike(),1,3.1,1.3]","bike:['אופניים',()=>bike(),1,3.1,1.3],car:['רכב',()=>CAR.model(),1,7.2,1.25]")
R("bike:'<circle","car:'<path d=\"M3.500 15.500v-3l2-1 1.800-4.200c.2-.5.6-.8 1.200-.8h7c.6 0 1 .3 1.200.8l1.800 4.200 2 1v3h-2.200M15.200 15.500H8.800M5.700 15.500H3.500M6.500 11.500h11\"/><circle cx=\"7.300\" cy=\"15.800\" r=\"1.700\"/><circle cx=\"16.700\" cy=\"15.800\" r=\"1.700\"/>',bike:'<circle")
R("if(k==='bike'&&hit(st.x,st.z))unstick();","if(k==='bike'&&hit(st.x,st.z))unstick();if(k==='car'){CAR.start();W.yaw=st.yaw;W.x=st.x;W.z=st.z}")
R("hint(k==='me'?'':","if(!keep&&k==='car')hint(touch?'אגודל למעלה גז, למטה בלם ורוורס, לצדדים היגוי':'חצים או WASD לנהיגה, רווח לצפצוף');else if(!keep)hint(k==='me'?'':") if s.count("if(!keep)hint(k==='me'?'':")==0 else R("if(!keep)hint(k==='me'?'':","if(!keep&&k==='car')hint(touch?'אגודל למעלה גז, למטה בלם ורוורס, לצדדים היגוי':'חצים או WASD לנהיגה, רווח לצפצוף');else if(!keep)hint(k==='me'?'':")
R("tap(X,Y){const bk=W.k==='bike';if(W.k!=='cat'&&!bk||!W.on())return false;","tap(X,Y){const cr=W.k==='car',bk=W.k==='bike'||cr;if(W.k!=='cat'&&!bk||!W.on())return cr;")
R("if(bk){W.bell();return true}","if(bk){cr?CAR.horn():W.bell();return true}")
R("innerHeight*(bk?.13:.09)))return false;","innerHeight*(bk?.13:.09)))return cr;")
R("if(W.k!=='bike')W.vy=4.3;else if(!(W.rg>U.time.value)){W.rg=U.time.value+1;W.bell()}","if(W.k!=='bike'&&W.k!=='car')W.vy=4.3;else if(!(W.rg>U.time.value)){W.rg=U.time.value+1;W.k==='car'?CAR.horn():W.bell()}")
# the body of a car points where the wheels take it, also in reverse
R("const ty=v>.25?Math.atan2(-st.vx,-st.vz):W.yaw;","const ty=W.k==='car'?CAR.D.h:v>.25?Math.atan2(-st.vx,-st.vz):W.yaw;")
R("dt*(W.fly()?5:W.k==='bike'?4.5:9));","dt*(W.fly()?5:W.k==='bike'?4.5:W.k==='car'?60:9));")
R("const sl=W.fly()?0:Math.atan2(GH(st.x-Math.sin(W.yaw)*.3,st.z-Math.cos(W.yaw)*.3)-GH(st.x+Math.sin(W.yaw)*.3,st.z+Math.cos(W.yaw)*.3),.6);","const wb=W.k==='car'?1.35:.3,sl=W.fly()?0:Math.atan2(GH(st.x-Math.sin(W.yaw)*wb,st.z-Math.cos(W.yaw)*wb)-GH(st.x+Math.sin(W.yaw)*wb,st.z+Math.cos(W.yaw)*wb),wb*2);")
R("q=W.k==='bike'?1.7:","q=W.k==='car'?4.6:W.k==='bike'?1.7:")
R("e=Math.min(1,dt*(any||dest?7:11));st.vx=(st.vx||0)+(tx-(st.vx||0))*e;st.vz=(st.vz||0)+(tz-(st.vz||0))*e;","e=Math.min(1,dt*(any||dest?7:11));st.vx=(st.vx||0)+(tx-(st.vx||0))*e;st.vz=(st.vz||0)+(tz-(st.vz||0))*e;if(WHO.on()&&WHO.k==='car')CAR.drive(dt,Math.max(-1,Math.min(1,k('KeyW')+k('ArrowUp')-k('KeyS')-k('ArrowDown')-joy.y)));")
R("   if(dest){dest.s=Math.hypot(st.x-x0","   if(WHO.on()&&WHO.k==='car')CAR.after(Math.hypot(st.x-x0,st.z-z0),dt);\n   if(dest){dest.s=Math.hypot(st.x-x0")
R(" HWY?.step(Math.min(dt,.1));"," HWY?.step(Math.min(dt,.1));CAR?.ui(dt);")
# choosing a place while at the wheel draws the way instead of jumping there
R("if(drone){goTo(x,z);if(k!=='hood')st.y","if(!drone&&WHOY.k==='car'&&st.mode==='walk'){setDst({n:label,x,z,k,s:sn});CAR.route();hint(CAR.R?'המסלול מסומן על הכביש: '+label:label);return}if(drone){goTo(x,z);if(k!=='hood')st.y")
R("function setDst(o){","function setDst(o){if(!o)CAR?.clear();")
R("window.__back=()=>{","window.__back=()=>{if(CAR&&!CAR.WZ.hidden){CAR.wzOff();return true}")
R("window.__t={","window.__t={CAR,")
# the way on the small map
R(" if(liveT)for(const q of tour.st){const x="," if(CAR?.R){const s2=380/s;mg.beginPath();let on=0;for(const q of CAR.R.pts){if(q.s<(CAR.R.done||0)-12)continue;const x=190+(q.x-st.x)*s2,y=190+(q.z-st.z)*s2;if(Math.abs(x-190)>420||Math.abs(y-190)>420){on=0;continue}on?mg.lineTo(x,y):mg.moveTo(x,y);on=1}mg.strokeStyle='#7b5cff';mg.lineWidth=11;mg.lineJoin='round';mg.stroke()}\n if(liveT)for(const q of tour.st){const x=")

_a="/* ==================== 4.9: the highways"
_i=s.index("/* ---------- loop ---------- */");s=s[:_i]+open('src2/car50.js').read()+"\n"+s[_i:]
