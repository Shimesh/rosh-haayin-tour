# sport.js: the sports hall. Shared pieces (page, files, seats, audience, film curve) are cut from hall.js, the rest is its own.
s=open('/home/claude/gt/vu_assets/hall/hall.js').read()
def cut(a,b,inc=False):
    i=s.index(a); j=s.index(b,i+1); return s[i:j+(len(b) if inc else 0)]
def rp(t,*ab):
    for a,b in ab:
        assert a in t,a[:70]; t=t.replace(a,b)
    return t
o=[]
o.append('''// The sports hall at Begin 69 from the inside: daylight and lamps computed once in Blender, people from Microsoft Rocketbox (MIT)
export async function openHall({THREE,base,weak,touch,onClose}){
const NM='היכל הספורט';
''')
o.append(rp(cut("const $e=(t,a={}","const st=$e('style')"),("sy?'נכנסים לאולם…':'נכנסים להיכל…'","'נכנסים להיכל…'")))
css=cut("const st=$e('style')","root.append(st,cv,ld)")
css=rp(css,("@media(max-width:520px)","#hall .pw{position:absolute;bottom:calc(84px + env(safe-area-inset-bottom));left:50%;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:10px}#hall .pw button{width:136px;min-height:64px;border-radius:32px;background:#e8792b;font-weight:600;font-size:19px;touch-action:none;box-shadow:0 4px 18px #0007}#hall .pw button:active{background:#c9601a}#hall .mt{position:relative;width:min(300px,78vw);height:18px;border-radius:9px;background:#0d1016cc;overflow:hidden;direction:ltr}#hall .mt i{position:absolute;top:0;bottom:0;background:#36c26b}#hall .mt b{position:absolute;top:0;bottom:0;left:0;width:0;background:#ffffffd9;border-radius:9px 0 0 9px}#hall .sc{position:absolute;top:calc(70px + env(safe-area-inset-top));left:0;right:0;margin:0;text-align:center;font-size:17px;font-weight:500;text-shadow:0 1px 6px #000,0 0 2px #000;pointer-events:none;font-variant-numeric:tabular-nums}#hall .say{position:absolute;top:30%;left:0;right:0;text-align:center;margin:0;font-size:38px;font-weight:700;text-shadow:0 2px 14px #000,0 0 3px #000;pointer-events:none;transition:opacity .35s;opacity:0}@media(max-width:520px){#hall .sc{top:calc(130px + env(safe-area-inset-top))}}@media(max-height:480px){#hall .sc{top:60px}#hall .pw{bottom:12px;left:auto;right:16px;transform:none}#hall .say{top:22%}}@media(max-width:520px)"))
o.append(css); o.append(cut("root.append(st,cv,ld)","let H,PP,X;"))
o.append('''let H,PP,X;
try{ren=new THREE.WebGLRenderer({canvas:cv,antialias:false,powerPreference:'high-performance'});
 const r=await Promise.all([bin('sp_hall.bin'),bin('people.bin'),img('sp_lh.webp'),img('sp_ls.webp'),img('parquet.webp',1,1),img('veneer.webp',1,1),img('crowd.webp',1)]);
 [H,PP]=r;X={lh:r[2],ls:r[3],parquet:r[4],veneer:r[5],crowd:r[6]}
''')
o.append(cut("}catch(e){console.warn(e);ld.textContent","// ---------- the light in the room"))
o.append('''// ---------- the light in the room: day from the windows (hT), lamps under the roof (sC)
const U={hT:{value:1},sC:{value:new THREE.Color},kC:{value:new THREE.Color},warm:{value:new V3(...H.warm)},env:{value:null},envK:{value:1},time:{value:0},mir:{value:null},mirK:{value:0},res:{value:new THREE.Vector2},clap:{value:0},up:{value:0},probe:{value:null},ball:{value:new THREE.Vector4(0,-9,0,0)}};
const W3=new THREE.Group;scene.add(W3);
const NOI=`float h2(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}`;
// the lines of the floor, in metres: white basketball, red handball, yellow volleyball
const LINES=`float ln(float d,float w){float a=fwidth(d)*.7+.001;return 1.-smoothstep(w*.5-a,w*.5+a,abs(d));}float bx(vec2 p,vec2 b){vec2 q=abs(p)-b;return length(max(q,0.))+min(max(q.x,q.y),0.);}
 vec3 court(vec3 A,vec2 p){vec2 q=vec2(abs(p.x),p.y);float e=bx(p,vec2(14.,7.5));float blu=smoothstep(.02,.04,e)*step(q.x,15.25)*step(abs(p.y),8.55);A=mix(A,vec3(.045,.13,.33)*(.8+.4*A.r),blu*.93);
  float y=max(ln(bx(p,vec2(9.,4.5)),.05),max(ln(p.x+3.,.05),ln(p.x-3.,.05))*step(abs(p.y),4.5));A=mix(A,vec3(.72,.50,.05),y*.85);
  float r=ln(bx(p,vec2(16.2,8.9)),.05);vec2 g=vec2(16.2-q.x,max(0.,abs(p.y)-1.5));r=max(max(r,ln(length(g)-6.,.05)*step(0.,g.x)),ln(bx(p,vec2(10.6,6.8)),.05));A=mix(A,vec3(.50,.035,.03),r*.85);
  float w=ln(e,.05);w=max(w,ln(p.x,.05)*step(abs(p.y),7.5));w=max(w,ln(length(p)-1.8,.05));w=max(w,ln(bx(vec2(q.x-11.1,p.y),vec2(2.9,2.45)),.05)*step(q.x,14.));w=max(w,ln(length(vec2(q.x-8.2,p.y))-1.8,.05)*step(q.x,8.2));
  vec2 c=vec2(q.x-12.425,p.y);w=max(w,ln(length(c)-6.75,.05)*step(q.x,11.01)*step(abs(p.y),6.62));w=max(w,ln(abs(p.y)-6.6,.05)*step(11.,q.x)*step(q.x,14.));w=max(w,ln(length(c)-1.25,.05)*step(q.x,12.425));
  for(int i=0;i<4;i++){float x=i==0?12.2:i==1?11.0:i==2?10.1:9.2;float k=i==0?.2:.05;w=max(w,(1.-smoothstep(k-.01,k+.01,abs(q.x-x)))*step(2.45,abs(p.y))*step(abs(p.y),2.58));}
  return mix(A,vec3(.80,.79,.74),w*.93);}`;
const hallM=(k,o)=>new THREE.ShaderMaterial({uniforms:{...U,lh:{value:X.lh},ls:{value:X.ls},map:{value:o.map||null},hm:{value:H.hmax},sm:{value:new THREE.Vector2(...H.smax)}},
 vertexShader:`attribute vec2 uv0,uv1;varying vec2 a,b;varying vec3 n,w;void main(){a=uv0;b=uv1;n=normal;w=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
 fragmentShader:`uniform sampler2D lh,ls,map,mir;uniform samplerCube env;uniform vec3 sC,kC;uniform vec4 ball;uniform float hT,hm,envK,mirK,time;uniform vec2 sm,res;varying vec2 a,b;varying vec3 n,w;
 ${NOI}${k==='parquet'?LINES:''}
 void main(){vec3 A=vec3(${o.c||'1.'}),N=normalize(n+1e-5);float ro=${(o.ro??.6).toFixed(2)},ao=1.;${o.fs||''}
 vec3 h=texture2D(lh,b).rgb;h*=h*hm;vec3 s=texture2D(ls,b).rgb;s*=s;vec3 L=(h*hT+s.r*sm.x*sC+s.g*sm.y*kC)*ao;vec3 v=normalize(cameraPosition-w);vec3 c=A*L;
 float f=${(o.f0??.04).toFixed(3)}+(1.-${(o.f0??.04).toFixed(3)})*pow(1.-clamp(dot(N,v),0.,1.),5.)*(1.-ro*.6)*${k==='teal'||k==='beam'?'.25':'1.'};vec3 r=reflect(-v,N);
 ${k==='parquet'?`vec2 q=gl_FragCoord.xy/res;q.x+=(vn(w.xz*vec2(5.,42.))-.5)*.004;float bl=1.6+1.1*vn(w.xz*2.);vec3 m=mirK>0.?textureLod(mir,q,bl).rgb*.55+textureLod(mir,q+vec2(0.,.008),bl+1.3).rgb*.45:textureLod(env,vec3(-r.x,r.yz),2.).rgb*envK;c=c*(1.-f*.7)+m*f*1.35*(.82+.3*vn(w.xz*vec2(1.3,11.)));`:`c+=textureLod(env,vec3(-r.x,r.yz),ro*6.).rgb*f*envK;`}
 gl_FragColor=vec4(c,1.);}`});
const pl=(c,ro=.7,nz=7)=>({c,ro,fs:`A*=.84+.32*vn(a*${nz}.);`});
const HM={parquet:hallM('parquet',{ro:.30,map:X.parquet,f0:.045,fs:`vec2 p=w.xz;float bd=floor(p.y/1.05);vec2 t=vec2(p.x/1.55+h2(vec2(bd,3.))*9.,p.y/1.05);A=textureGrad(map,t,dFdx(p)/vec2(1.55,1.05),dFdy(p)/vec2(1.55,1.05)).rgb;A=pow(A,vec3(1.12))*vec3(1.16,.86,.56);A*=.90+.2*vn(p*.45);A=court(A,p);ro+=.12*vn(p*3.);vec2 bq=p-ball.xz;float br=.11+ball.y*.10;ao*=1.-.62*exp(-dot(bq,bq)/(br*br))*exp(-ball.y*.55)*step(0.,ball.y);`}),
 wall:hallM('wall',{ro:.8,fs:`float u=abs(N.x)>.5?w.z:w.x;vec2 p=vec2(u,w.y);A=mix(vec3(.74,.61,.37),vec3(.80,.73,.57),smoothstep(3.1,3.16,w.y)*.0+step(w.y,3.1)*.55);float j=min(abs(fract(u/2.4+.5)-.5)*2.4,min(abs(w.y-3.1),abs(w.y-5.35)));A*=1.-.22*(1.-smoothstep(.006,.02+fwidth(u),j));A*=.90+.14*vn(p*.8)+.07*vn(p*7.);A*=1.-.16*smoothstep(1.1,.0,w.y)*vn(p*vec2(3.,1.2));`}),
 roof:hallM('roof',{ro:.55,c:'.40,.36,.29',fs:`float q=w.z*(6.2832/.26);float fw=clamp(1.6-fwidth(q)*.55,0.,1.);float rb=sin(q);ao*=1.+fw*(.34*rb-.06);N=normalize(N+vec3(0.,0.,cos(q)*.55*fw));A*=.92+.12*vn(w.xz*vec2(.4,2.));`}),
 beam:hallM('beam',pl('.040,.078,.088',.5,3)),blue:hallM('blue',pl('.030,.105,.36',.55,5)),navy:hallM('navy',pl('.020,.045,.17',.6,5)),red:hallM('red',pl('.40,.030,.035',.55,5)),black:hallM('black',pl('.020,.020,.022',.6,20)),metal:hallM('metal',pl('.3,.3,.3',.4)),white:hallM('white',pl('.62,.58,.49',.65,2)),bars:hallM('bars',{map:X.veneer,ro:.5,fs:'A=texture2D(map,a).rgb*vec3(1.05,.85,.66);'}),grey:hallM('grey',pl('.25,.25,.245',.8,9)),teal:hallM('teal',pl('.065,.215,.29',.38,3)),plum:hallM('plum',pl('.075,.028,.065',.6,5)),green:hallM('green',pl('.022,.075,.065',.6,5))};HM.stage=HM.cloth=HM.black;
const shell=new THREE.Group;W3.add(shell);let floor;
''')
o.append(rp(cut("{const q=H.hall,P=","const emi="),("if(k==='vslat')for(let i=0;i<U0.length;i+=2){const t=U0[i];U0[i]=U0[i+1];U0[i+1]=t}",""),("shell.add(new THREE.Mesh(g,HM[k]))","const m=new THREE.Mesh(g,HM[k]);shell.add(m);if(k==='parquet')floor=m")))
o.append(rp(cut("const emi=","emi('led'"),("viewMatrix*vec4(position,1.)","modelViewMatrix*vec4(position,1.)"),("varying vec2 u;void main(){u=uv;","varying vec2 u;varying vec3 w;void main(){u=uv;w=position;"),("varying vec2 u;void main(){vec3 c;","varying vec2 u;varying vec3 w;${NOI}void main(){vec3 c;")))
o.append('''emi('led','c=vec3(1.,.95,.86)*(.25+9.*sC.r);');
// outside the high windows: sky, and low down the trees of the yard
emi('refl','float y=w.y;float tr=smoothstep(.0,.5,y-5.35-.9*vn(vec2(w.x*1.6+w.z,1.))-.25*vn(w.xy*7.));vec3 sky=mix(vec3(1.0,1.06,1.10),vec3(.66,.84,1.08),clamp((y-5.)/2.2,0.,1.))*5.2;vec3 gr=vec3(.30,.40,.20)*(.7+1.3*vn(w.xy*9.))*1.5;c=mix(gr,sky,y<2.?.35:mix(.25,1.,tr))*hT+vec3(.010,.014,.024);');
''')
sb=cut("// ---------- seats, each lit","// ---------- the audience")
sb=rp(sb,("viewMatrix*vec4(w,1.)","modelViewMatrix*vec4(w,1.)"),("${BEAM}",""),("beams(w,N)","0."),("value:X.veneer","value:X.parquet"),("shell.add(m);CH=m","W3.add(m);CH=m"),
 ("${sy?'vec3(.19,.012,.016)':'vec3(.017,.018,.021)'}","vec3(.022,.075,.30)*(.86+.28*j)"),("${sy?'vec3(.74,.62,.52)':'vec3(1.12,1.02,.9)'}","vec3(.5)"),("q==1?.012:.04+.5*","q==1?.045+.30*pow(1.-clamp(dot(N,v),0.,1.),5.):.02+.08*"),("q==1?6.:3.","q==1?3.2:3."))
o.append(sb)
cr=cut("// ---------- the audience","// ---------- the stage:")
cr=rp(cr,("viewMatrix*vec4(w,1.)","modelViewMatrix*vec4(w,1.)"),("${BEAM}",""),("+beams(w,N)",""),("vec3(0.,4.,-3.)","vec3(0.,8.,0.)"),("scene.add(o)","W3.add(o)"))
o.append(cr)
o.append('''// ---------- baskets, banner, scoreboard: things with real lamps
const props=new THREE.Group;W3.add(props);const std=(c,ro=.6,me=0,x={})=>new THREE.MeshStandardMaterial({color:c,roughness:ro,metalness:me,...x});
const add=(g,geo,m,x=0,y=0,z=0,rx=0,ryy=0,rz=0)=>{const o=new THREE.Mesh(geo,m);o.position.set(x,y,z);o.rotation.set(rx,ryy,rz);g.add(o);return o},B=(w,h,d)=>new THREE.BoxGeometry(w,h,d);
const hemi=new THREE.HemisphereLight('#fff','#8a6a44',1),sun=new THREE.DirectionalLight('#fff',1);sun.position.set(1,5,-3);scene.add(hemi,sun);
const tx=(w,h,f,srgb=1)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');f(g,w,h);const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=weak?2:8;return t};
const RX=12.425,RY=3.05,RR=.225,BR=.12,BXX=12.8;
const gl_=new THREE.MeshStandardMaterial({color:'#dfeaf0',roughness:.06,transparent:true,opacity:.20,depthWrite:false,side:THREE.DoubleSide}),mk=new THREE.MeshStandardMaterial({color:'#fff',roughness:.5,side:THREE.DoubleSide}),org=std('#e2501c',.35,.2),tl=std('#3f8fae',.4);
const netT=tx(256,128,(g,w,h)=>{g.clearRect(0,0,w,h);g.strokeStyle='#fff';g.lineWidth=3.4;for(let i=-1;i<13;i++){const x=i*w/12;g.beginPath();g.moveTo(x,0);g.lineTo(x+w/12*2.5,h);g.moveTo(x+w/12*2.5,0);g.lineTo(x,h);g.stroke()}});netT.wrapS=THREE.RepeatWrapping;const netU={k:{value:0}};
const netM=new THREE.MeshStandardMaterial({map:netT,alphaTest:.3,side:THREE.DoubleSide,roughness:.9});netM.onBeforeCompile=m=>{m.uniforms.k=netU.k;m.vertexShader=m.vertexShader.replace('#include <common>','#include <common>\\nuniform float k;').replace('#include <begin_vertex>','vec3 transformed=position;float q_=clamp(-position.y/.42,0.,1.);transformed.xz*=1.+k*.55*sin(q_*3.14);transformed.y+=abs(k)*.16*q_*q_;')};
const nets=[];for(const s of[-1,1]){const g=new THREE.Group;g.scale.x=s;props.add(g);add(g,B(.02,1.05,1.8),gl_,BXX-.005,3.425,0).renderOrder=3;for(const[y,z,h,w]of[[3.42,0,.045,.59],[2.99,0,.045,.59],[3.205,-.295,.45,.045],[3.205,.295,.45,.045]])add(g,B(.006,h,w),mk,BXX-.02,y,z);for(const[y,z,h,w]of[[3.93,0,.04,1.8],[2.92,0,.04,1.8],[3.425,-.88,1.05,.04],[3.425,.88,1.05,.04]])add(g,B(.006,h,w),mk,BXX-.02,y,z);
 add(g,new THREE.TorusGeometry(RR+.009,.009,8,36),org,RX,RY,0,Math.PI/2);add(g,B(.15,.09,.16),org,BXX-.07,RY-.03,0);const n=add(g,new THREE.CylinderGeometry(RR,.135,.42,24,6,true),netM.clone(),RX,RY-.21,0);n.material.onBeforeCompile=netM.onBeforeCompile;n.geometry.translate(0,-.21,0);n.position.y=RY;nets.push(n)}
// two folding baskets on the long wall, for training
for(const x of[-5,5]){const g=new THREE.Group;g.position.set(x,0,-9.58);g.rotation.y=Math.PI/2;props.add(g);add(g,B(.02,.9,1.2),gl_,-.55,3.35,0).renderOrder=3;for(const[y,z,h,w]of[[3.8,0,.05,1.25],[2.9,0,.05,1.25],[3.35,-.6,.95,.05],[3.35,.6,.95,.05]])add(g,B(.05,h,w),tl,-.56,y,z);for(const z of[-.45,.45]){add(g,B(.56,.04,.04),tl,-.28,3.7,z);add(g,B(.56,.04,.04),tl,-.28,3.0,z)}add(g,new THREE.TorusGeometry(RR,.009,8,30),org,-.82,2.95,0,Math.PI/2)}
// gymnastics rings by the wall bars
for(const x of[-10.4,-9.9]){add(props,B(.03,3.6,.006),std('#c9b48a',.9),x,4.25,-8.4);add(props,new THREE.TorusGeometry(.10,.014,8,24),std('#a5713c',.5),x,2.36,-8.4)}
const heb=(g,t,x,y,f)=>{g.font=f;g.textAlign='center';g.textBaseline='middle';g.direction='rtl';g.fillText(t,x,y)};
const ban=tx(1024,128,(g,w,h)=>{g.fillStyle='#f1c40c';g.fillRect(0,0,w,h);g.fillStyle='#14203f';heb(g,'היכל פיס לספורט ראש העין',w/2,h/2+4,'700 74px Rubik,Arial')});for(const s of[-1,1])add(props,B(.03,.95,7.4),[0,0,0,0,0,0].map((_,i)=>i===(s>0?1:0)?std('#fff',.7,0,{map:ban}):std('#f1c40c',.7)),s*17.57,5.05,s<0?-1:-1);
// the scoreboard works: it shows the game
const SB=document.createElement('canvas');SB.width=512;SB.height=360;const SBt=new THREE.CanvasTexture(SB);SBt.colorSpace=THREE.SRGBColorSpace;const sbM=new THREE.MeshBasicMaterial({map:SBt,toneMapped:false});for(const x of[-9.75,9.75])add(props,new THREE.PlaneGeometry(1.82,1.28),sbM,x,5.0,-9.415);
const board=()=>{const g=SB.getContext('2d');g.fillStyle='#07080a';g.fillRect(0,0,512,360);const t=game.on?Math.ceil(game.left):60;g.fillStyle='#ffb02e';g.shadowColor='#ff8a00';g.shadowBlur=14;g.font='700 130px Rubik,Arial';g.textAlign='center';g.textBaseline='middle';g.direction='ltr';g.fillText(mode==='play'?(t>=60?'1:00':'0:'+String(t).padStart(2,'0')):'0:00',256,92);g.fillStyle='#ff4b36';g.fillText(String(game.pts).padStart(2,'0'),138,268);g.fillStyle='#45e07c';g.fillText(String(game.best).padStart(2,'0'),374,268);g.shadowBlur=0;g.fillStyle='#d8dbe2';g.direction='rtl';g.font='500 34px Rubik,Arial';g.fillText('נקודות',138,184);g.fillText('שיא',374,184);SBt.needsUpdate=true};
// ---------- the ball
const ballT=tx(512,256,(g,w,h)=>{g.fillStyle='#c8622a';g.fillRect(0,0,w,h);for(let i=0;i<5200;i++){g.fillStyle=i&1?'#00000022':'#ffffff14';g.beginPath();g.arc(Math.random()*w,Math.random()*h,1.5,0,7);g.fill()}g.strokeStyle='#1a1210';g.lineWidth=5;g.beginPath();g.moveTo(0,h/2);g.lineTo(w,h/2);for(const x of[0,w/2,w]){g.moveTo(x,0);g.lineTo(x,h)}for(const x of[w/4,3*w/4]){for(let i=0;i<=40;i++){const y=i/40*h,q=x+Math.sin(i/40*Math.PI)*0+(i/40-.5)*(i/40-.5)*150-38;i?g.lineTo(q,y):g.moveTo(q,y)}for(let i=0;i<=40;i++){const y=i/40*h,q=x-(i/40-.5)*(i/40-.5)*150+38;i?g.lineTo(q,y):g.moveTo(q,y)}}g.stroke()});
const ball=add(props,new THREE.SphereGeometry(BR,36,24),std('#fff',.62,0,{map:ballT}));const bp=ball.position,bv=new V3,bw=new V3;bp.set(3,BR,2);
// a rack with the other balls, by the line
{const g=new THREE.Group;g.position.set(-15.9,0,6.0);props.add(g);for(const y of[.35,.75]){for(const z of[-.16,.16])add(g,B(1.3,.03,.03),tl,0,y,z);for(let i=0;i<5;i++){const b=add(g,ball.geometry,ball.material,-.5+i*.25,y+.12,0);b.rotation.set(i*1.3,i*2.1+y,i)}}for(const x of[-.65,.65])for(const z of[-.18,.18])add(g,B(.035,.95,.035),tl,x,.475,z)}
''')
post=cut("// ---------- picture: high dynamic range","// ---------- the evening")
post=rp(post,("RM.setSize(W>>1,Hh>>1)","RM.setSize(Math.max(2,Math.round(W*.6)),Math.max(2,Math.round(Hh*.6)))"))
o.append(post)
o.append(r'''// ---------- day and game
let mode='',zoom=1,yaw=0,pitch=0,exT=1,ex=1,T=0,cheer=0;const T3=new V3;
const now={h:1,s:0},to={h:1,s:0};const game={on:false,left:60,pts:0,best:0,spot:0,held:true,shots:0,hits:0,run:0};try{game.best=+localStorage.getItem('rosh-hoops')||0}catch{}
function setMode(m,quick){mode=m;fill=m==='play'?.72:0;for(const b of tabs.children)b.setAttribute('aria-pressed',b.dataset.m===m);to.h=m==='play'?.10:1;to.s=m==='play'?1:.34;exT=m==='play'?1.25:1.0;if(quick){now.h=to.h;now.s=to.s;ex=exT}seatPeople(true);envAt=0;envN=0;pw.hidden=sc.hidden=m!=='play';bot.hidden=m==='play';if(m==='play'){reset();stand(0,quick?.01:1.5)}else{game.on=false;game.held=false;bp.set(3,BR,2);bv.set(0,0,0);cheer=0}board();caption()}
let envAt=0,envN=0;
function lights(dt){const k=1-Math.exp(-dt*2.2);now.h+=(to.h-now.h)*k;now.s+=(to.s-now.s)*k;ex+=(exT-ex)*k;U.hT.value=now.h;U.sC.value.setRGB(now.s,now.s*.97,now.s*.90);cheer=Math.max(0,cheer-dt*.42);U.clap.value=Math.min(1.05,cheer*1.3);U.up.value=Math.max(0,cheer-.75)*1.6;hemi.intensity=1.5*now.h+1.25*now.s;sun.intensity=.9*now.h+1.5*now.s;sun.position.set(1,5,-3*now.h+.5)}
// ---------- looking around
''')
o.append(cut("const lens=()=>","const VIEW="))
o.append(r'''const VIEW={back:[[9.6,3.75,13.9],[-7.5,1.9,-3.2]],floor:[[2.2,1.65,4.2],[-13,2.9,-3.5]],under:[[11.0,1.7,1.3],[-6,2.6,5.5]]};
const view=(k,s)=>{mySeat=-1;const[p,t]=VIEW[k];go(p,...lookTo(p,t),1,s);vb.forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===k));lp.x=1e9;caption()};
function sit(i,s=1.5){const q=S(i);mySeat=i;yS=q.t;const p=[q.x,q.y+1.25,q.z-.12];go(p,...lookTo(p,[q.x*.35,1.6,-1.5]),1,s);vb.forEach(b=>b.setAttribute('aria-pressed',false));lp.x=1e9;caption()}
const caption=()=>{if(mySeat<0){cap.textContent=mode==='hall'?'נגיעה בכיסא מושיבה אותך ביציע':'';return}const q=S(mySeat);cap.textContent=`שורה ${q.row}, כיסא ${q.num}`};
''')
o.append(cut("const pickAt=","// controls"))
o.append(r'''// controls
const tabs=$e('div',{class:'bar top',role:'group','aria-label':'מה קורה באולם'}),bot=$e('div',{class:'bar bot'}),cap=$e('p',{class:'cap',role:'status'});
for(const[m,n]of[['hall','האולם'],['play','קליעות לסל']])tabs.append($e('button',{'data-m':m,on:{onclick:()=>{setMode(m);if(m==='hall')view('back')}}},n));
const vb=[['back','מהיציע'],['floor','מהפרקט'],['under','מתחת לסל']].map(([v,n])=>$e('button',{'data-v':v,on:{onclick:()=>view(v)}},n));bot.append(...vb);
const mt=$e('div',{class:'mt','aria-hidden':'true'},$e('i'),$e('b')),tb=$e('button',{},'זריקה'),pw=$e('div',{class:'pw'},mt,tb),sc=$e('p',{class:'sc',role:'status'}),say=$e('p',{class:'say','aria-live':'polite'});root.append(cap,tabs,bot,pw,sc,say);
let sayT=0;const tell=(t,s=1.1)=>{say.textContent=t;say.style.opacity=1;sayT=s};
// ---------- the game: a minute, five places, hold and let go on the green
const SPOT=[[8.2,0],[9.6,3.5],[6.35,2.6],[9.6,-3.5],[5.5,-1.2],[8.0,5.35],[8.0,-5.35]];let chg=-1,pow=0,flyT=0,scored=false,prevY=0,wait=0;
const eye=new V3;function stand(i,s=.7){game.spot=i%SPOT.length;const[x,z]=SPOT[game.spot],dx=x-RX,dz=z,d=Math.hypot(dx,dz);eye.set(x+dx/d*.45,1.78,z+dz/d*.45);const p=[eye.x,eye.y,eye.z],t=cam.aspect<1?[RX,2.75,0]:[RX,2.6,0];go(p,...lookTo(p,t),cam.aspect<1?1.25:1.12,s);game.held=true;scored=false;flyT=0;mt.firstChild.style.cssText=`left:${(SWEET-.045)*100}%;width:9%`}
const SWEET=.72;function reset(){Object.assign(game,{on:false,left:60,pts:0,shots:0,hits:0,run:0});show();board()}
const show=()=>{sc.textContent=`${game.pts} נקודות · ${Math.ceil(game.left)} שניות · שיא ${game.best}`};
const three=()=>{const[x,z]=SPOT[game.spot];return Math.hypot(x-RX,z)>6.75};
const hold=()=>{if(mode!=='play'||!game.held||fly||wait>0)return;chg=0;audio()};
const loose=()=>{if(chg<0)return;const p=pow;chg=-1;if(p<.12){pow=0;return}if(!game.on){game.on=true;if(game.left<=0)reset(),game.on=true}throwBall(p)};
function aim(){const d=Math.hypot(RX-bp.x,bp.z),h=RY+.02-bp.y,a=(d>5?52:56)*Math.PI/180,v=Math.sqrt(9.81*d*d/(2*Math.cos(a)**2*(d*Math.tan(a)-h)));return{v,a,d}}
function throwBall(p){const{v,a,d}=aim(),e=p-SWEET,off=Math.abs(e)<.045?e*.04:e*.42,V=v*(1+off),side=(Math.random()-.5)*Math.max(0,Math.abs(e)-.045)*.05;const ux=(RX-bp.x)/d,uz=-bp.z/d;bv.set((ux-uz*side)*Math.cos(a)*V,Math.sin(a)*V,(uz+ux*side)*Math.cos(a)*V);bw.set(-uz*9,0,ux*9).multiplyScalar(-1);game.held=false;game.shots++;flyT=0;scored=false;prevY=bp.y;pow=0}
tb.onpointerdown=e=>{e.preventDefault();try{tb.setPointerCapture(e.pointerId)}catch{}hold()};tb.onpointerup=loose;tb.onpointercancel=()=>{chg=-1;pow=0};tb.oncontextmenu=e=>e.preventDefault();
const kd=e=>{if(e.code==='Space'&&mode==='play'){e.preventDefault();e.stopPropagation();if(!e.repeat&&chg<0)hold()}},ku=e=>{if(e.code==='Space'&&mode==='play'){e.preventDefault();e.stopPropagation();loose()}};addEventListener('keydown',kd,true);addEventListener('keyup',ku,true);
const thud=new V3;function hit(nx,ny,nz,pen,rest,snd_){bp.x+=nx*pen;bp.y+=ny*pen;bp.z+=nz*pen;const vn_=bv.x*nx+bv.y*ny+bv.z*nz;if(vn_>=0)return;bv.x-=(1+rest)*vn_*nx;bv.y-=(1+rest)*vn_*ny;bv.z-=(1+rest)*vn_*nz;if(vn_<-.5)snd_(Math.min(1,-vn_/6))}
function step(dt){prevY=bp.y;bv.y-=9.81*dt;bp.addScaledVector(bv,dt);
 for(const s of[-1,1]){const x=bp.x*s;if(x<10)continue;
  // board
  if(Math.abs(bp.z)<.9+BR&&bp.y>2.9-BR&&bp.y<3.95+BR&&Math.abs(x-BXX)<BR+.015){const d=x<BXX?-1:1;hit(d*s,0,0,BR+.015-Math.abs(x-BXX),.62,v=>sfx.board(v))}
  // rim: nearest point of the ring
  const dx=x-RX,dz=bp.z,r=Math.hypot(dx,dz)||1e-4,px=dx/r*(RR+.009),pz=dz/r*(RR+.009),ax=dx-px,ay=bp.y-RY,az=dz-pz,l=Math.hypot(ax,ay,az);if(l<BR+.009&&l>1e-5)hit(ax/l*s,ay/l,az/l,BR+.009-l,.48,v=>sfx.rim(v));
  if(prevY>=RY&&bp.y<RY&&r<RR){netHit=s;netK=1;if(!scored&&!game.held&&mode==='play'&&s>0){scored=true;win()}sfx.net()}
  // the net slows it down
  if(r<RR&&bp.y<RY&&bp.y>RY-.42){bv.x*=1-9*dt;bv.z*=1-9*dt;if(bv.y<-3)bv.y*=1-5*dt}}
 if(bp.y<BR){hit(0,1,0,BR-bp.y,.74,v=>sfx.floor(v));bv.x*=.985;bv.z*=.985;if(Math.abs(bv.y)<.25)bv.y=0;bw.set(bv.z/BR,0,-bv.x/BR)}
 if(Math.abs(bp.x)>17.1)hit(-Math.sign(bp.x),0,0,Math.abs(bp.x)-17.1,.5,v=>sfx.floor(v));if(bp.z<-9.4)hit(0,0,1,-9.4-bp.z,.5,v=>sfx.floor(v));if(bp.z>9.2)hit(0,0,-1,bp.z-9.2,.4,v=>sfx.floor(v))}
let netK=0,netHit=1;
function win(){const p=three()?3:2;game.pts+=p;game.hits++;game.run++;cheer=Math.min(1.5,.85+game.run*.16);tell(game.run>=3?`${game.run} ברצף!`:p===3?'שלשה!':'סל!');sfx.cheer(Math.min(1,.5+game.run*.15));if(game.pts>game.best){game.best=game.pts;try{localStorage.setItem('rosh-hoops',game.best)}catch{}}show();board()}
const qd=new THREE.Quaternion,ax_=new V3;let bT=-1;
function play(dt){if(sayT>0&&(sayT-=dt)<=0)say.style.opacity=0;
 if(mode==='play'){if(game.on){game.left-=dt;const c=Math.ceil(game.left);if(c!==bT){bT=c;show();board()}if(game.left<=0&&(game.held||flyT>2.2||scored)){game.on=false;game.left=0;chg=-1;pow=0;wait=3.2;sfx.horn();tell(game.pts&&game.pts>=game.best?`שיא חדש: ${game.pts}`:`נגמר הזמן: ${game.pts} נקודות`,3);cheer=1.1}}
  if(wait>0&&(wait-=dt)<=0){reset();stand(0)}
  if(chg>=0){chg+=dt;pow=.5-.5*Math.cos(Math.min(chg*1.55,99)*2)}mt.lastChild.style.width=pow*100+'%';
  if(game.held){cam.getWorldDirection(T3);const y=cam.aspect<1?.25:.36,k=chg>=0?pow*.06:0;bp.copy(cam.position).addScaledVector(T3,cam.aspect<1?1.25:1);bp.y-=y+k;const t=T3.set(RX-bp.x,0,-bp.z).normalize();ball.rotation.set(.3,Math.atan2(-t.x,-t.z),0);}
  else{flyT+=dt;if(wait<=0&&((scored&&flyT>1.0&&bp.y<1.6)||flyT>3.0)){if(!scored)game.run=0;stand(game.spot+1,.55)}}}
 if(!game.held){let n=Math.max(1,Math.ceil(dt*300));if(bv.lengthSq()>1e-4||bp.y>BR+.002)for(let i=0;i<n;i++)step(dt/n);const a=bw.length();if(a>.05){qd.setFromAxisAngle(ax_.copy(bw).divideScalar(a),a*dt);ball.quaternion.premultiply(qd)}if(bp.y<BR+.01){bv.x*=1-.5*dt;bv.z*=1-.5*dt}}
 netK=Math.max(0,netK-dt*1.7);netU.k.value=Math.sin(netK*9)*netK;U.ball.value.set(bp.x,bp.y-BR,bp.z,0)}
// ---------- sounds, made here
let sfx={},ac=null,snOn=true;{let g,nb;const q=()=>ac&&snOn&&ac.state==='running',ns=(t,d,v,type,f,Q=1,at=.004)=>{const a=ac.createBufferSource(),e=ac.createGain(),l=ac.createBiquadFilter();a.buffer=nb;a.loop=true;l.type=type;l.frequency.value=f;l.Q.value=Q;e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(v,t+at);e.gain.exponentialRampToValueAtTime(.0005,t+d);a.connect(l).connect(e).connect(g);a.start(t,Math.random());a.stop(t+d+.05)},no=(f,t,d,v,ty='sine',to_)=>{const a=ac.createOscillator(),e=ac.createGain();a.type=ty;a.frequency.setValueAtTime(f,t);if(to_)a.frequency.exponentialRampToValueAtTime(to_,t+d*.6);e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(v,t+.004);e.gain.exponentialRampToValueAtTime(.0005,t+d);a.connect(e).connect(g);a.start(t);a.stop(t+d+.05)};
 let lf=0;const gate=(d=.05)=>{if(!q()||ac.currentTime-lf<d)return 0;return lf=ac.currentTime};
 sfx={floor:v=>{const t=gate();if(t){no(150,t,.16,.55*v,'sine',82);ns(t,.05,.16*v,'lowpass',900)}},rim:v=>{const t=gate();if(t){for(const f of[410,655,1130])no(f,t,.32,.11*v,'triangle');ns(t,.04,.12*v,'bandpass',2100,2)}},board:v=>{const t=gate();if(t){no(210,t,.14,.4*v,'sine',150);ns(t,.05,.2*v,'bandpass',700,1)}},net:()=>{if(q())ns(ac.currentTime,.28,.30,'bandpass',3600,.8,.05)},
  cheer:v=>{if(!q())return;const t=ac.currentTime+.08;ns(t,2.2,.30*v,'bandpass',950,.7,.25);ns(t,1.8,.16*v,'bandpass',2100,.8,.3);for(let i=0;i<46*v;i++)ns(t+.1+Math.random()*1.7,.03,.11*v*Math.random(),'bandpass',1300+Math.random()*1300,1.5,.001)},horn:()=>{if(q()){const t=ac.currentTime;no(233,t,.9,.13,'sawtooth');no(311,t,.9,.1,'sawtooth')}}};
 var audio=()=>{if(!ac){try{ac=new(window.AudioContext||webkitAudioContext)}catch{return}g=ac.createGain();g.gain.value=.8;const d=ac.createDelay(1),f=ac.createGain(),l=ac.createBiquadFilter();d.delayTime.value=.085;f.gain.value=.34;l.type='lowpass';l.frequency.value=2600;g.connect(ac.destination);g.connect(d).connect(l).connect(f).connect(ac.destination);f.connect(d);nb=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate);const a=nb.getChannelData(0);for(let i=0;i<a.length;i++)a[i]=Math.random()*2-1}if(snOn)ac.resume()}}
const sb=$e('button',{class:'x',style:'right:auto;left:12px','aria-label':'צליל','aria-pressed':'false',title:'צליל'});const sbi=()=>{sb.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9.500v5h3.500l5 4v-13l-5 4z"/>${snOn?'<path d="M16 9a4.500 4.500 0 0 1 0 6M18.500 6.500a8 8 0 0 1 0 11"/>':'<path d="M16.500 9.500l5 5M21.500 9.500l-5 5"/>'}</svg>`;sb.setAttribute('aria-label',snOn?'השתקת הצליל':'הפעלת הצליל')};sbi();sb.removeAttribute('aria-pressed');sb.onclick=()=>{snOn=!snOn;sbi();if(ac)snOn?ac.resume():ac.suspend()};root.append(sb);
snd=v=>{if(!v){if(dead){ac?.close();removeEventListener('keydown',kd,true);removeEventListener('keyup',ku,true)}}};
''')
o.append(cut("{const P=new Map;let mv=0","// ---------- a small song").replace("if(tap){","if(tap&&mode==='hall'){").replace("fly=null;const k=cam.fov","if(mode==='play')return;fly=null;const k=cam.fov").replace("cv.onwheel=e=>{e.preventDefault();","cv.onwheel=e=>{e.preventDefault();if(mode==='play')return;").replace("if(P.size>=2){","if(P.size>=2&&mode!=='play'){"))
fr=cut("// ---------- frames","ren.setRenderTarget(R0);ren.render(scene,cam);",True)
i=fr.index(" cam.rotation.set(pitch,yaw,0)")
o.append(fr[:i]+r''' cam.rotation.set(pitch,yaw,0);cam.updateMatrixWorld();lights(dt);play(dt);seatPeople();
 if(T>envAt){envAt=T+1;envN++;const cv_=crowd.map(c=>c.o.visible);for(const c of crowd)c.o.visible=false;props.visible=CH.visible=false;const e=U.env.value,mk_=U.mirK.value;U.env.value=null;U.envK.value=0;U.mirK.value=0;cubC.position.set(0,2.2,0);cubC.update(ren,scene);U.env.value=cube.texture;U.envK.value=1;scene.environment=null;props.visible=CH.visible=true;crowd.forEach((c,i)=>c.o.visible=cv_[i]);if(envN>4)envAt=1e9}
 // the varnished floor: the room once more, upside down
 if(!weak){W3.scale.y=-1;W3.updateMatrixWorld(true);floor.visible=false;U.mirK.value=0;ren.setRenderTarget(RM);ren.setClearColor(0,1);ren.render(scene,cam);floor.visible=true;W3.scale.y=1;W3.updateMatrixWorld(true);U.mirK.value=1}
 ren.setRenderTarget(R0);ren.render(scene,cam);''')
j=s.index("ren.setRenderTarget(R0);ren.render(scene,cam);")+len("ren.setRenderTarget(R0);ren.render(scene,cam);"); k=s.index("{const[p,t]=VIEW.back",j)
o.append(s[j:k])
o.append(r'''{const[p,t]=VIEW.back;cam.position.set(...p);[yaw,pitch]=lookTo(p,t)}size();setMode('hall',true);vb[0].setAttribute('aria-pressed',true);addEventListener('resize',size);ld.remove();cv.focus();
const api={close,setMode,sit,view,frame,cam,S,NS,size,ren,game,ball,bv,hold,loose,stand,throwBall,setPow:v=>{pow=v;chg=0},set:(p,t,z=1)=>{fly=null;cam.position.set(...p);[yaw,pitch]=lookTo(p,t);zoom=z;lens();lp.x=1e9},U,now,to};window.__hall=api;if(!window.__hold)raf=requestAnimationFrame(loop);return api}
''')
open('/home/claude/gt/vu_assets/hall/sport.js','w').write(''.join(o)); print('ok',len(''.join(o)))
