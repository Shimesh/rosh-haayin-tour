# 3.8: Shapir Center and Migdal Tzedek stand in the city itself: one walks in from the street and sees the city around
import shutil as _s,os as _o,glob as _gl
for _f in _gl.glob('pages/app/venues/*'): _o.remove(_f)
for _f in ('place.js','mallE.gz','mallW.gz','fort2.gz','show.js'):
    if _o.path.exists('/home/claude/venues/'+_f): _s.copy('/home/claude/venues/'+_f,'pages/app/venues/'+_f.replace('.gz','.bin'))
# the ground: the square between the two buildings is level
R("for(let i=0;i<hz.length;i++)hz[i]/=10;","""for(let i=0;i<hz.length;i++)hz[i]/=10;
const MALLS=[{f:'mallE.bin',x:1645.3,z:1125.6,y:122.5,a:-28.6*Math.PI/180,b:[5,0,70,95],hole:0},{f:'mallW.bin',x:1509,z:1031.7,y:122.65,a:-31.5*Math.PI/180,b:[0,0,60,98],hole:1}],HOL={b:[0,1,2].map(()=>new THREE.Vector4(1e6,1e6,1,0)),s:[0,1,2].map(()=>new THREE.Vector4(0,0,0,0))};let PLC=null,SHW=null;const OLDP={k:null},OLDM={};
{const lc=(o,X,Z)=>{const c=Math.cos(o.a),s=Math.sin(o.a);X-=o.x;Z-=o.z;return[X*c-Z*s,X*s+Z*c]};for(let r=0;r<HH;r++)for(let c=0;c<HW;c++){const X=HT.x0+c*HG,Z=-(HT.y0+r*HG);if(Math.abs(X-1590)>140||Math.abs(Z-1120)>140)continue;const [a,b]=lc(MALLS[0],X,Z),[d,e]=lc(MALLS[1],X,Z);if(d>44&&a<24&&b<72&&e<72){const m=Math.max(b,e),k=Math.max(0,Math.min(1,(m-44)/22));if(m>-10)hz[r*HW+c]=122.5*(1-k)+hz[r*HW+c]*k}}}
const LIFTED=[[1635,1173.4,133.6,6,0],[1632.5,1216,133.6,0,-4],[1532.2,1094.5,133.75,-6,0],[1480.2,1107.9,133.75,0,0]];""")
R("s.fragmentShader='#define SKYL\\n'","if(m.userData.hole){s.uniforms.hoB={value:HOL.b};s.uniforms.hoS={value:HOL.s};s.vertexShader='varying vec2 vHo;\\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\nvHo=(modelMatrix*vec4(transformed,1.)).xz;');s.fragmentShader='uniform vec4 hoB[3],hoS[3];varying vec2 vHo;\\n'+s.fragmentShader.replace('void main() {','void main() {\\nfor(int i=0;i<3;i++){vec2 q=vHo-hoB[i].xy;q=vec2(q.x*hoB[i].z-q.y*hoB[i].w,q.x*hoB[i].w+q.y*hoB[i].z);if(q.x>hoS[i].x&&q.x<hoS[i].z&&q.y>hoS[i].y&&q.y<hoS[i].w)discard;}')}s.fragmentShader='#define SKYL\\n'")
R("w.toString=()=>'skyl'+","w.toString=()=>'skyl'+(m.userData.hole?'hole':'')+")
R("const KERB=.125,mWalk=photo({ground:1});","const KERB=.125,mWalk=photo({ground:1,userData:{hole:1}});")
R("mGround=photo({ground:1,","mGround=photo({userData:{hole:1},ground:1,");R("mLand=photo({ground:1,","mLand=photo({userData:{hole:1},ground:1,")
R("const m=new THREE.MeshStandardMaterial({map:t,roughness:1,polygonOffset:true,polygonOffsetFactor:2","const m=new THREE.MeshStandardMaterial({userData:{hole:1},map:t,roughness:1,polygonOffset:true,polygonOffsetFactor:2")
# towers stand on the roofs of the shops
R("P.push([ox+raw[i]/10,oz-raw[i+1]/10]);if(solid)solid(P);\n let top=-1e9,low=1e9;for(const p of P){const h=H(p[0],p[1]);top=Math.max(top,h);low=Math.min(low,h)}","P.push([ox+raw[i]/10,oz-raw[i+1]/10]);let UPL=null;if(b[0]==='apt'&&b[1]===19&&P[0][0]>1440&&P[0][1]>1040&&P[0][1]<1250){const X=P.reduce((s,p)=>s+p[0],0)/P.length,Z=P.reduce((s,p)=>s+p[1],0)/P.length;UPL=LIFTED.find(l=>Math.hypot(l[0]-X,l[1]-Z)<14);if(UPL){const o=Z>1150||X>1600?MALLS[0]:MALLS[1],c=Math.cos(o.a),s=Math.sin(o.a);for(const p of P){p[0]+=UPL[3]*c+UPL[4]*s;p[1]+=-UPL[3]*s+UPL[4]*c}ao=null}}if(solid&&!UPL)solid(P);\n let top=-1e9,low=1e9;for(const p of P){const h=UPL?UPL[2]:H(p[0],p[1]);top=Math.max(top,h);low=Math.min(low,h)}")
R("one(P,b[1],{main:1,tile:b[5]===1,rr:b[6],ox,oz})}\nconst OLDC","one(P,UPL?16:b[1],{main:1,tile:b[5]===1,rr:b[6],ox,oz})}\nconst OLDC")
# the outside models give way to the ones that can be entered
R(" const solidP=P=>{const b="," const solidP=P=>{if(OLDP.k)(OLDP[OLDP.k]??=[]).push(P);const b=")
R(" mall(E,W(1644.5"," done();const c0=scene.children.length;OLDP.k='mall';mall(E,W(1644.5")
R("  // the square: grey stone with darker polygons","  for(const [x,z,a,P] of [[1645.3,1125.6,-28.6,[[-20,2],[5,2],[5,46],[-20,46]]],[1509,1031.7,-31.5,[[59,-2],[76,-2],[76,56],[59,56]]]]){const c=Math.cos(a*Math.PI/180),s=Math.sin(a*Math.PI/180);pad(P.map(([u,v])=>[x+u*c+v*s,z-u*s+v*c]),'#ffffff',ROAD,2.6,.055)}done();OLDM.mall=scene.children.slice(c0);OLDP.k=null;\n  // the square: grey stone with darker polygons")
R("  // the edge of a roof after two centuries","  done();const c1=scene.children.length;OLDP.k='fort';\n  // the edge of a roof after two centuries")
R("  // the long low wing down the slope","  done();OLDM.fort=scene.children.slice(c1);OLDP.k=null;OLDM.Y=Y;\n  // the long low wing down the slope")
# old mall boards never appear: they hung in the air and shimmered against the new walls
R("const board=(t,p,n,y,w,o={})=>bd.push(","const board=(t,p,n,y,w,o={})=>OLDP.k==='mall'||bd.push(")
# walking
R("let WHOY={y:-1e9};const hit=(x,z)=>[[0,0]","let WHOY={y:-1e9};const hit=(x,z)=>{if(SHW&&!drone&&SHW.hit(x,z))return true;if(PLC&&!drone&&WHOY.y<-1e8){const r=PLC.hit(x,z,st.g??H(x,z));if(r!==null)return r}return hit0(x,z)},hit0=(x,z)=>[[0,0]")
R("const g=H(st.x,st.z)+(drone?0:lift(st.x,st.z));","const pg=drone||!PLC||WHO.on()&&WHO.fly()?null:PLC.ground(st.x,st.z,st.g),g=pg??H(st.x,st.z)+(drone?0:lift(st.x,st.z));")
R("up=drone?0:Math.atan2(","up=drone||pg!==null?0:Math.atan2(")
R(":run?17:7+6*st.hold;",":PLC?.inside()?(run?7:3.5+1.8*st.hold):run?17:7+6*st.hold;")
R(" sky.position.copy(cam.position);const high="," SHW?.step(dt);if(PLC?.step(dt,drone))last.set(1e9,0,0);\n sky.position.copy(cam.position);const high=")
R(" const s=solar(clockH),day=sstep(3,13,s.el)"," const s=solar(clockH);SOLEL=s.el;const day=sstep(3,13,s.el)")
R("function paint(force){","let SOLEL=40;function paint(force){")
R("return{o,fr:g.attributes.fr,st:q","let best=0,bw=1e9;for(let f=0;f<F;f++){let a=1e9,b=-1e9;for(let i=0;i<V;i++)if(p[(f*V+i)*3+1]<960){a=Math.min(a,p[(f*V+i)*3+2]);b=Math.max(b,p[(f*V+i)*3+2])}if(b-a<bw){bw=b-a;best=f}}return{mat:L=>{const k=m.clone();k.onBeforeCompile=s=>{pose(s);s.uniforms.lA=L.a;s.uniforms.lB=L.b;s.fragmentShader='uniform vec3 lA,lB;\\n'+s.fragmentShader.replace('#include <opaque_fragment>','outgoingLight+=diffuseColor.rgb*(lA+lB)*.16;\\n#include <opaque_fragment>')};k.customProgramCacheKey=()=>'crowd';return k},best,o,fr:g.attributes.fr,st:q")
R("run.ready=()=>!!P;","run.ready=()=>!!P;run.P=()=>P;")
# the entrance button stays for the hall alone
_a=s.index("{k:'fort',x:-484");_b=s.index("];let inAt=null;");s=s[:_a].rstrip(',')+s[_b:]
R("for(const k of ['fort','mall','lake'])$('in-'+k).onclick=()=>enterHall(undefined,k);","$('in-fort').onclick=()=>visit('fort');$('in-mall').onclick=()=>visit('mall');$('in-lake').onclick=()=>show('lake');")
R("const vk=location.hash.match(/^#(fort|mall|lake)$/)?.[1];if(vk){const v=INSIDE.find(v=>v.k===vk);begin('walk');goTo(v.x,v.z);enterHall(undefined,vk);return}","const vk=location.hash.match(/^#(fort|mall|lake)$/)?.[1];if(vk){begin('walk');vk==='lake'?show('lake'):visit(vk);return}")
R("async function enterHall(","""// the places inside the city: loaded once the city itself stands
const unsolid=o=>{const k=o.kind;for(const P of OLDP[k]||[])for(const S_ of solids.values())S_.delete(P);if(k==='mall')for(const m of OLDM.mall||[])m.visible=false};
let plcP=null;const placesLoad=()=>plcP??=(async()=>{const m=await import(new URL('./venues/place.js',document.baseURI).href);PLC=m.places({THREE,scene,cam,ren,weak,touch,H,U,st,WX,HO:HOL,peds:()=>walkers.P(),unsolid,old:(o,v)=>{if(o.kind==='fort')for(const q of OLDM.fort||[])q.visible=v},
 lum:L=>{const e=SOLEL,d=.05+.95*Math.pow(sstep(-7,30,e),.85)*(1-WX.cloud*.2-WX.rain*.25),w=1-sstep(2,22,e);L.d.value.setRGB(d*1.0,d*(1-.1*w),d*(1-.22*w)).multiplyScalar(1.15);L.k.value=1.3}});
 await PLC.load({kind:'fort',f:'fort2.bin',x:-483.9,z:1704,y:OLDM.Y,a:-15.6*Math.PI/180,b:[-29.6,-17.4,28.4,20.2],hb:[-29.4,-17.3,28.2,19.8],hole:2,crowd:8,kb:3.5,out:p=>p[1]<-13.6&&(p[0]<-28||p[0]>14)});for(const q of MALLS)await PLC.load({kind:'mall',crowd:22,...q});last.set(1e9,0,0);return PLC})().catch(e=>{console.warn(e);plcP=null});
const FROM=(()=>{const F=(x,z,a,u,v,dx,dz)=>{const c=Math.cos(a),s=Math.sin(a),X=dx*c+dz*s,Z=-dx*s+dz*c;return[x+u*c+v*s,z-u*s+v*c,Math.atan2(-X,-Z)]};return{fort:F(-483.9,1704,-15.6*Math.PI/180,-7.4,-23,0,1),mall:F(1645.3,1125.6,-28.6*Math.PI/180,-9,31,1,.05)}})();
setTimeout(function go(){if(!loaded||window.__hold)return window.__hold?0:setTimeout(go,1500);setTimeout(placesLoad,2500)},1500);
const show=async()=>{menuTo(null);if(st.mode==='intro')begin('walk');if(!SHW){const m=await import(new URL('./venues/show.js',document.baseURI).href);SHW=m.lakeShow({THREE,scene,H,st,peds:()=>walkers.P(),weak,sound:()=>SND.on})}
 if(SHW.on()&&Math.hypot(st.x-148,st.z+449)<140){SHW.set(false);setTime('now');hint('ההופעה הסתיימה. הבמה ירדה והפארק חזר להיות פארק');last.set(1e9,0,0);return}if(drone)setDrone(false);setTime(20.75);SHW.set(true);const [x,z]=SHW.wor(1.5,19);goTo(x,z,SHW.A);last.set(1e9,0,0);hint(SND.on?'ערב הופעה על הדשא. הבמה עולה רק כשיש הופעה':'ערב הופעה על הדשא. למוזיקה: חיי העיר, צלילי העיר')};
const visit=async k=>{menuTo(null);if(st.mode==='intro')begin('walk');if(drone)setDrone(false);if(k==='fort')goTo(...FROM.fort);else goTo(...FROM.mall);setTimeout(()=>hint(k==='fort'?'השער לפניך. אפשר להיכנס ולטייל בכל המבצר':'שני הבניינים פתוחים. מדרגות נעות ומעלית עולות לקומה השנייה'),400);await placesLoad()};
async function enterHall(""")
R("window.__t={","window.__t={show,SHW:()=>SHW,placesLoad,visit,PLC:()=>PLC,FROM,")


R(" /* ===== Shapir Center: two white malls on both sides of the square ===== */",open('src2/carts38.js').read()+open('src2/gis39.js').read()+" /* ===== Shapir Center: two white malls on both sides of the square ===== */")

# 3.9: the British watchtowers as in the photographs: an open frame of silicate-brick piers with concrete floors, and one may climb up
R("const LM=[];","const LM=[],TWR=[];let UPT=null;")
_a=s.index(" for(const [x,y,n] of CITY.towers||[]){");_b=s.index("\n",_a);s=s[:_a]+open('src2/tower39.js').read().rstrip()+s[_b:]
R("];let inAt=null;","];let inAt=null;for(const t of TWR)INSIDE.push({k:'tower',x:t.x,z:t.z,r:9,b:'לטפס למגדל השמירה',t});const climb=v=>{if(UPT||!v){const t=UPT;UPT=null;inAt=null;if(t)goTo(t.t.dx,t.t.dz,t.t.yaw+Math.PI);return}if(drone)setDrone(false);UPT=v;st.vx=st.vz=0;st.x=v.x;st.z=v.z;st.yaw=v.t.yaw;st.g=undefined;hint('מגדל שמירה בריטי משנות ה-40, לבני סיליקט. השומרים צפו מכאן על כל הסביבה')};")
R("if(HALL.on||HALL.t++%20)return;","if(HALL.on||HALL.t++%20)return;if(UPT){$('gohall').textContent='לרדת מהמגדל';$('gohall').hidden=false;return}")
R("$('gohall').onclick=()=>","$('gohall').onclick=()=>UPT||inAt?.k==='tower'?climb(UPT?null:inAt):")
R("const hit=(x,z)=>{","const hit=(x,z)=>{if(UPT&&!drone)return Math.hypot(x-UPT.x,z-UPT.z)>.8;")
R("const pg=drone||","const pg=UPT&&!drone?UPT.t.y:drone||")
R("function goTo(x,z,yaw){","function goTo(x,z,yaw){UPT=null;")
R("function setDrone(v){","function setDrone(v){if(v)UPT=null;")
# the heritage trail says what stands beside the road
R("if(st.mode==='tour'){tour.s+=dt*8*speed;","if(st.mode==='tour'){tour.s+=dt*8*speed;if(tour.name==='שביל המורשת')trail();")
R("function goTo(x,z,yaw){","const HER=[...(CITY.more||[]).filter(m=>m[3]==='history').map(m=>[m[0],m[1],-m[2]]),...TWR.map(t=>['מגדל שמירה בריטי, רחוב '+t.n,t.x,t.z])],NOTE=[['מגדל שמירה','לבני סיליקט, שריד לבסיס חיל האוויר הבריטי'],['מורשת יהדות','מבנה מהבסיס הבריטי, אחר כך בית תינוקות לעולי תימן']];let trS=null,trT=0;const trail=()=>{if(tour.s<30)trS=null;trS??=new Set;const n=performance.now();if(n<trT)return;let b=null,d=52;for(const h of HER)if(!trS.has(h)){const k=Math.hypot(h[1]-st.x,h[2]-st.z);if(k<d){d=k;b=h}}if(b){trS.add(b);trT=n+3800/Math.max(1,speed);const t=NOTE.find(q=>b[0].includes(q[0]));hint(b[0]+(t?'. '+t[1]:''))}};\nfunction goTo(x,z,yaw){")
R("window.__t={","window.__t={hallNear,climb,H,INSIDE,TWR,UPT:()=>UPT,")

_ip='pages/app/index.html';_h=open(_ip).read()
if 'שמות גינות וכיכרות' not in _h:
    assert 'גובה פני השטח: NASA SRTM.' in _h;_h=_h.replace('גובה פני השטח: NASA SRTM.','שמות גינות וכיכרות ואתרי מורשת: מערכת ה-GIS של עיריית ראש העין. גובה פני השטח: NASA SRTM.',1);open(_ip,'w').write(_h)
