# 8.1 nothing builds up in front of the player: the start is finished behind the opening screen, far jumps behind a short curtain,
# trees change from picture to model through a fine grain, and shadows fade out at the edge of their field
_K("let got=0;const count=p=>","const BG=[];let got=0;const count=p=>")
_K("if(HERO.on)(async()=>{const im=f=>","if(HERO.on)BG.push((async()=>{const im=f=>")
_K("HERO.w.value=1})().catch(e=>console.warn('hero',e));","HERO.w.value=1})().catch(e=>console.warn('hero',e)));")
_K("if(TRY.on)(async()=>{const [b,tx]=","if(TRY.on)BG.push((async()=>{const [b,tx]=")
_K("TRY.map.value=g;TRY.b.value.w=1})().catch(e=>console.warn(e));","TRY.map.value=g;TRY.b.value.w=1})().catch(e=>console.warn(e)));")
_K(" (async()=>{try{const [b,t]=await Promise.all([fetch('real/peds.bin')"," BG.push((async()=>{try{const [b,t]=await Promise.all([fetch('real/peds.bin')")
_K(",1);P=PP}catch(e){console.warn(e)}})();",",1);P=PP}catch(e){console.warn(e)}})());")
# the shadow field ends softly
if 'SHFADE' not in s:
    i=s.index("if(weak&&!LITE&&!touch){const Q=THREE.ShaderChunk")
    s=s[:i]+"{const Q=THREE.ShaderChunk,a='return mix( 1.0, shadow, shadowIntensity );';/*SHFADE*/Q.shadowmap_pars_fragment=Q.shadowmap_pars_fragment.replace(a,'{vec2 eF=abs(shadowCoord.xy-.5)*2.;return mix(1.0,shadow,shadowIntensity*(1.-smoothstep(.80,.985,max(eF.x,eF.y))));}')}\n"+s[i:]
# trees: picture and model share a band of a few metres
_K("userData:{def:'#define LEAF\\n'},map:leafT","userData:{def:'#define LEAF\\n#define TFADE\\n',tf:1},map:leafT")
_K("mBark=new THREE.MeshStandardMaterial({...soft,map:barkT})","mBark=new THREE.MeshStandardMaterial({...soft,map:barkT,userData:{def:'#define TFADE\\n',tf:1}})")
_K("f&&f.call(m,s,r);if(m.userData.hole){","""f&&f.call(m,s,r);if(m.userData.tf){s.uniforms.near=U.near;s.vertexShader='#ifdef USE_INSTANCING\\nuniform vec3 near;varying float vTf;\\n#endif\\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\n#ifdef USE_INSTANCING\\nvTf=(distance(instanceMatrix[3].xz,near.xy)-near.z+NBAND)/NBAND;if(vTf>1.)gl_Position=vec4(2.,2.,2.,0.);\\n#endif').replaceAll('NBAND',NBAND);s.fragmentShader='#ifdef USE_INSTANCING\\nvarying float vTf;\\n#endif\\n'+s.fragmentShader.replace('void main() {','void main() {\\n#ifdef USE_INSTANCING\\nif(vTf>fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;\\n#endif')}if(m.userData.hole){""")
_K("const U={night:{value:0},","const NBAND=LITE?'6.':'9.',U={night:{value:0},")
_K("s.vertexShader='uniform vec3 near,sunD;varying float vBk;","s.vertexShader='uniform vec3 near,sunD;varying float vBk,vTf;")
_K("if(distance(iO.xz,near.xy)<near.z)gl_Position=vec4(2.,2.,2.,0.);')","vTf=(distance(iO.xz,near.xy)-near.z+'+NBAND+')/'+NBAND+';if(near.z>0.&&vTf<=0.)gl_Position=vec4(2.,2.,2.,0.);if(near.z<=0.)vTf=2.;')")
_K("s.fragmentShader='varying float vBk;varying vec2 vC;\\n'+s.fragmentShader.replace('#include <color_fragment>'","s.fragmentShader='varying float vBk,vTf;varying vec2 vC;\\n'+s.fragmentShader.replace('void main() {','void main() {\\nif(vTf<=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715)))))discard;').replace('#include <color_fragment>'")
_K("U.near.value.set(st.x,st.z,R);const n=","U.near.value.set(st.x,st.z,R?Math.max(6,R-5):0);const n=")
_K(" if(Math.hypot(treeAt.x-st.x,treeAt.z-st.z)>(high?60:7)){"," if(!high&&U.near.value.z>0){U.near.value.x=st.x;U.near.value.y=st.z}if(Math.hypot(treeAt.x-st.x,treeAt.z-st.z)>(high?60:5)){")
# what is near stays built while looking from above or at the opening screen, only out of sight
_K("RH=high||LITE>2?0:LITE>1?45:tier>1?60:LITE?75:weak||tier?95:175,","RHW=LITE>2?0:LITE>1?45:tier>1?75:LITE?75:touch?125:weak||tier?110:175,RH=high?0:RHW,")
_K("for(const T of TILES.values()){T.d=dist(T);","{const v=Math.hypot(st.x-PL.x,st.z-PL.z);if(!high&&!FOL&&!UPT&&!(WHO.on()&&WHO.fly())&&(v>60||PL.h))setTimeout(cover);const j=v>25||high?0:7/.35;PL.ax=(st.x-PL.x)*j;PL.az=(st.z-PL.z)*j;PL.x=st.x;PL.z=st.z;PL.h=high}\n for(const T of TILES.values()){T.d=dist(T);const da=Math.min(T.d,Math.hypot(Math.max(0,Math.abs(T.x-st.x-PL.ax)-S/2),Math.max(0,Math.abs(T.z-st.z-PL.az)-S/2)));")
_K("if(T.mid&&T.d>RM*1.25+160){","if(T.mid&&st.mode!=='intro'&&T.d>RM*1.25+160){")
_K("!T.hiJob&&RH&&T.d<RH&&T.n","!T.hiJob&&RH&&da<RH&&T.n")
_K("if(T.hi&&(T.d>RH+150||high)){drop(T.hi);T.hi=null}","if(T.hi&&(T.d>RHW+150)&&st.mode!=='intro'){drop(T.hi);T.hi=null}if(T.hi&&!!T.hv!==!high){T.hv=!high;for(const o of T.hi){if(T.hv){if(o.userData.hv0!==undefined)o.visible=o.userData.hv0}else{o.userData.hv0=o.visible;o.visible=false}}shade()}")
_K("for(const m of T.low||[])m.visible=!T.hi&&!T.away;if(T.fen)T.fen.visible=!T.hi}","for(const m of T.low||[])m.visible=!(T.hi&&!high)&&!T.away;if(T.fen)T.fen.visible=!(T.hi&&!high)}")
_K("for(const m of j.T.low||[])m.visible=!j.T.hi;if(j.T.fen)j.T.fen.visible=!j.T.hi;","if(j.hi)j.T.hv=true;{const hg=drone||st.mode==='intro';for(const m of j.T.low||[])m.visible=!j.T.hi||hg;if(j.T.fen)j.T.fen.visible=!j.T.hi||hg}")
_K("function plan(){if(!loaded)return;","""const PL={x:1e9,z:1e9,ax:0,az:0,h:true};
/* a short curtain over a far jump, until everything around the new place is standing */
const CURT={on:0,el:null,t:0,near:()=>jobs.some(j=>j.T.d<(j.hi?130:170))};
function cover(){if(CURT.on||st.mode==='intro'||window.__hold||document.hidden||drone||!CURT.near())return;let e=CURT.el;if(!e){e=CURT.el=document.createElement('div');e.id='veil';e.innerHTML='<i></i>';document.body.append(e)}CURT.on=1;CURT.t=performance.now();e.className='on'}
function unveil(){if(!CURT.on)return;if(CURT.on===1&&(!CURT.near()||performance.now()-CURT.t>14000)){treeAt.set(1e9,0,0);carAt.set(1e9,0,0);shade();CURT.on=2;return}if(CURT.on>1&&++CURT.on>5){CURT.on=0;CURT.el.className=''}}
function plan(){if(!loaded)return;""")
_K("work(st.mode==='intro'?14:jobs.length>8?11:6);","work(CURT.on?60:st.mode==='intro'?14:jobs.length>8?11:6);unveil();")
# the start
_K("DLN.open=true;$('intro').classList.add('ready');","""if(!window.__hold||window.__pre)try{const t0=performance.now(),wait=ms=>new Promise(r=>setTimeout(r,ms));say('מכין אנשים, עצים ואור…');if(LITE<2)BG.push(Promise.resolve(skyLoad()));await Promise.race([Promise.all(BG),wait(45000)]);
 const keep={...st},p=on(tour.s),q=on(tour.s+12);st.mode='walk';st.x=p[0];st.z=p[1];st.yaw=Math.atan2(p[0]-q[0],p[1]-q[1]);st.pitch=0;st.y=1.68;st.g=undefined;plan();const all=Math.max(1,jobs.length);while(jobs.length&&performance.now()-t0<90000){work(70);say(`בונה את הרחובות… ${Math.round((1-jobs.length/all)*100)}%`);await wait(0)}
 say('עוד רגע…');treeAt.set(1e9,0,0);carAt.set(1e9,0,0);last.set(1e9,0,0);holes();plains();roster();for(let i=0;i<4;i++){step(.02);NAV?.step(st.x,st.z);walkers(.02)}await Promise.race([ripe(scene,POST.on?POST.k?.rt:null,12),wait(12000)]);for(let i=0;i<3;i++){ren.shadowMap.needsUpdate=true;draw();await wait(0)}
 for(const k in st)if(!(k in keep))delete st[k];Object.assign(st,keep);PL.h=true;treeAt.set(1e9,0,0);carAt.set(1e9,0,0);last.set(1e9,0,0);window.__preMs=performance.now()-t0}catch(e){console.warn('pre',e)}
DLN.open=true;$('intro').classList.add('ready');""")
_K("requestAnimationFrame(frame);if(LITE<2)skyLoad();","requestAnimationFrame(frame);if(LITE<2&&window.__hold&&!window.__pre)skyLoad();")
_K("window.__t={HPN,","window.__t={CURT,PL,BG,cover,HPN,")
_K("if(HERO.on)fetch('real/hero_h.bin').then(","if(HERO.on)BG.push(fetch('real/hero_h.bin').then(")
_K("await ripe(G,null,1);scene.add(m)}).catch(e=>console.warn(e));","await ripe(G,null,1);scene.add(m)}).catch(e=>console.warn(e)));")
