# 5.3: memory. Phones close a page that takes too much; what has gone to the graphics chip is not kept twice, and an iPhone gets lighter pictures
R("const img=async n=>{const r=await fetch('a/'+n+'.webp')","""const IOS=/iP(hone|ad|od)/.test(navigator.userAgent)||navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1;
// how light to run: 0 full, 1 iPhone and small phones, 2 after the page was closed on us while it was on screen
const LITE=(()=>{let n=IOS||touch&&navigator.deviceMemory<=4?1:0;const q=/[?&]lite=(\\d)/.exec(location.search);if(q)return +q[1];if(touch)try{const L=localStorage,o=JSON.parse(L.heavy||'null');if(o&&Date.now()-o<3*864e5)n=2;const on=+L.alive||0;if(on&&Date.now()-on<36e5){L.heavy=Date.now();n=Math.min(2,Math.max(n,1)+1)}const up=()=>{try{document.hidden?L.removeItem('alive'):L.alive=Date.now()}catch{}};up();document.addEventListener('visibilitychange',up);addEventListener('pagehide',()=>{try{L.removeItem('alive')}catch{}});addEventListener('pageshow',up)}catch{}return n})();
// once a picture or a shape is on the graphics chip, the copy in the memory of the page is let go
const bye=t=>{t.onUpdate=()=>{t.onUpdate=null;const i=t.image;if(!i)return;if(i.close)i.close();else if(i.getContext)i.width=i.height=1;else if(i.data)i.data=null};return t};
const freeUp=function(){this.array=null},thin=g=>{g.computeBoundingSphere();for(const a of Object.values(g.attributes))a.onUpload(freeUp);return g};
const img=async n=>{const s=LITE&&/^\\.\\.\\/(map|ground)$/.exec(n),r=await fetch(s?'real/s_'+s[1]+'.webp':'a/'+n+'.webp')""")
R("i.test(gpu)||!!window.__weak;","i.test(gpu)||!!window.__weak||LITE>1;")
R("t.needsUpdate=true;return t}\nconst aCol=","t.needsUpdate=true;c.width=c.height=1;bmp.close?.();return bye(t)}\nconst aCol=")
R("t.flipY=false;t.anisotropy=8;t.needsUpdate=true;const m=new THREE.MeshStandardMaterial({userData:{hole:1},map:t","t.flipY=false;t.anisotropy=8;t.needsUpdate=true;bye(t);const m=new THREE.MeshStandardMaterial({userData:{hole:1},map:t")
R("leafT.anisotropy=4;leafT.needsUpdate=true;","leafT.anisotropy=4;leafT.needsUpdate=true;bye(leafT);")
R("sun.shadow.mapSize.set(weak?1024:2048,weak?1024:2048)","sun.shadow.mapSize.set(weak||LITE?1024:2048,weak||LITE?1024:2048)")
R("const N=weak&&touch?1024:2048,q=N/4","const N=weak&&touch||LITE?1024:2048,q=N/4")
R("NEAR=weak?48:touch?60:80","NEAR=weak||LITE?48:touch?60:80")
R("...['real/cars_c.webp','real/cars_k.webp']","...(LITE?['real/s_cars_c.webp','real/s_cars_k.webp']:['real/cars_c.webp','real/cars_k.webp'])")
R("load('real/peds.webp'","load(LITE?'real/s_peds.webp':'real/peds.webp'")
R("fetch('topo.webp')","fetch(LITE?'real/s_topo.webp':'topo.webp')")
R("drone?(weak?520:900):weak||tier?340:480,RH=high?0:tier>1?60:weak||tier?95:175;","drone?(LITE>1?380:weak||LITE?520:900):LITE>1?240:weak||tier||LITE?340:480,RH=high?0:tier>1||LITE>1?60:weak||tier||LITE?95:175;")
R("requestAnimationFrame(frame);skyLoad();","requestAnimationFrame(frame);if(LITE<2)skyLoad();window.__open?.();")
# shapes: to the chip as soon as they are ready
import re as _r53
_n=len(_r53.findall(r"\n geo\(\)\{const g=new THREE\.BufferGeometry,n=this\.n;",s)); assert _n==1,_n
i=s.index("\n geo(){const g=new THREE.BufferGeometry,n=this.n;");j=s.index("return g}}",i);s=s[:j]+"return thin(g)}}"+s[j+len("return g}}"):]
R("const T=all[i];T.D=await pack(T);const it=buildBase(T,T.D);while(!it.next().done);for(const m of T.low)scene.add(m);","const T=all[i];T.D=await pack(T);const it=buildBase(T,T.D);while(!it.next().done);for(const m of T.low)scene.add(m);toChip(T.low);")
R("function work(ms){","""// sends new shapes to the graphics chip without drawing them
const CHIP={s:new THREE.Scene,c:new THREE.Camera,m:new THREE.MeshBasicMaterial,t:new THREE.WebGLRenderTarget(1,1)};
function toChip(L){const q=[];for(const o of L||[])o.traverse?.(m=>{const g=m.geometry;if(!m.isMesh||m.isInstancedMesh||!g||!g.attributes.position?.array||q.some(e=>e[0]===g))return;const r={...g.drawRange},x=new THREE.Mesh(g,CHIP.m);x.frustumCulled=false;g.setDrawRange(0,0);CHIP.s.add(x);q.push([g,r])});if(!q.length)return;const a=ren.shadowMap.needsUpdate,b=ren.getRenderTarget();ren.shadowMap.needsUpdate=false;ren.setRenderTarget(CHIP.t);ren.render(CHIP.s,CHIP.c);ren.setRenderTarget(b);ren.shadowMap.needsUpdate=a;CHIP.s.clear();for(const [g,r] of q)g.setDrawRange(r.start,r.count)}
function work(ms){""")
R("done:o=>{T.midJob=0;T.mid=o;for(const m of o)scene.add(m);shade()}","done:o=>{T.midJob=0;T.mid=o;for(const m of o)scene.add(m);if(touch)toChip(o);shade()}")
R("done:o=>{T.hiJob=0;T.hi=o;for(const m of o)scene.add(m);shade()}","done:o=>{T.hiJob=0;T.hi=o;for(const m of o)scene.add(m);if(touch)toChip(o);shade()}")
R("window.__t={","window.__t={LITE,")
a=s.index("ch=128,c=document.createElement('canvas');c.width=1024;c.height=THREE");b=s.index("scene.add(new THREE.Mesh(G,",a);q=s[a:b]
q=q.replace("ch=128,c=document","ch=128,ks=LITE?.5:1,c=document",1).replace("c.width=1024;c.height=THREE.MathUtils.ceilPowerOfTwo(names.length*ch);const x=c.getContext('2d');","const cH=THREE.MathUtils.ceilPowerOfTwo(names.length*ch);c.width=1024*ks;c.height=cH*ks;const x=c.getContext('2d');x.scale(ks,ks);",1);assert q.count(")/c.height)")==1;q=q.replace(")/c.height)",")/cH)").replace("t.anisotropy=8;","t.anisotropy=8;bye(t);",1)
s=s[:a]+q+s[b:]
R("const m=new THREE.Mesh(L.geo(),mLeaf)","const m=new THREE.Mesh(thin(L.geo()),mLeaf)")
R("const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const p=[],u=[],nn=[],ix=[];const put=","const cH=c.height,tx=bye(new THREE.CanvasTexture(c));tx.colorSpace=THREE.SRGBColorSpace;tx.anisotropy=8;const p=[],u=[],nn=[],ix=[];const put=")
R("1-(i*ch+(1-b)/2*ch)/c.height)","1-(i*ch+(1-b)/2*ch)/cH)")
# the working space for shapes goes round instead of being thrown away and asked for again
R("class Buf{constructor(n=3000){","const BIN=new Map;\nclass Buf{constructor(n=3000){")
a=s.index(" g(n){const o=this;const F=(T,k,a)=>");b=s.index("\n",a)
s=s[:a]+" g(n){const o=this;n=2**Math.ceil(Math.log2(n));const w=BIN.get(n)?.pop()||[new Float32Array(n*3),new Int8Array(n*3),new Uint8Array(n*3),new Float32Array(n*3)],old=o.p&&[o.p,o.q,o.c,o.t];if(old){old.forEach((v,i)=>w[i].set(v));Buf.back(old,o.cap)}[o.p,o.q,o.c,o.t]=w;o.cap=n}\n static back(w,n){if(!BIN.has(n))BIN.set(n,[]);const l=BIN.get(n);if(l.length<(n>3e5?0:n>7e4?2:4))l.push(w)}"+s[b:]
R("return thin(g)}}","Buf.back([this.p,this.q,this.c,this.t],this.cap);this.p=this.q=this.c=this.t=null;this.cap=this.n=0;return thin(g)}}")
R("loaded=true}\nawait cityLights();","loaded=true;BIN.clear()}\nawait cityLights();")

R("j.done(s.value);","j.done(s.value);if(!jobs.length)BIN.clear();")
# no second copy on the way either: the graphics chip reads straight from the working space, which then goes round again
i=s.index("\n geo(){const g=new THREE.BufferGeometry,n=this.n;");j=s.index("return thin(g)}}",i)
s=s[:i]+"""
 geo(){const g=new THREE.BufferGeometry,n=this.n,w=[this.p,this.q,this.c,this.t],cap=this.cap,sub=Buf.sub;this.p=this.q=this.c=this.t=null;this.cap=this.n=0;let k=4;[['position',0],['normal',1],['color',1],['tx',0]].forEach(([a,nm],i)=>g.setAttribute(a,new THREE.BufferAttribute(sub?w[i].subarray(0,n*3):w[i].slice(0,n*3),3,!!nm)));
  if(!sub){Buf.back(w,cap);return thin(g)}g.computeBoundingSphere();for(const a of Object.values(g.attributes))a.onUpload(function(){if(!this.array)return;this.array=null;if(!--k)Buf.back(w,cap)});return g}}"""+s[j+len("return thin(g)}}"):]
R("loaded=true;BIN.clear()}","loaded=true;BIN.clear();Buf.sub=touch}")
R("const BIN=new Map;","const BIN=new Map;/* Buf.sub: shapes go to the chip at once, no copy */")
R("let done=0;const one=new Map(names","Buf.sub=true;let done=0;const one=new Map(names")
