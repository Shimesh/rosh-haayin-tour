# 7.6: no long frames after the start. Shader programs are made ready beforehand and off the main path; new shapes go to the chip one a frame
_K("class Buf{constructor(n=3000)","""const FR=Symbol('frame'),aFrame=()=>new Promise(r=>document.hidden||window.__hold?setTimeout(r,8):requestAnimationFrame(r));
// makes the programs of everything under root for one target, a few a frame, and waits until the driver has them
const ripe=async(root,rt=null,per=3)=>{const seen=new Set,L=[],old=new Set(ren.info.programs);for(const R of [].concat(root))R.traverse(o=>{if(!(o.isMesh||o.isPoints||o.isLine||o.isSprite)||!o.geometry)return;for(const m of [].concat(o.material)){const a=o.geometry.attributes,k=[m.uuid,!!o.isInstancedMesh,!!o.instanceColor,o.receiveShadow,a.color?.itemSize,!!a.tangent].join();if(m&&!seen.has(k)){seen.add(k);L.push(o);return}}});
 for(let i=0;i<L.length;i+=per){const b=ren.getRenderTarget();ren.setRenderTarget(rt);for(const o of L.slice(i,i+per))try{ren.compile({traverse:f=>f(o),traverseVisible(){}},cam,scene)}catch(e){console.warn(e)}ren.setRenderTarget(b);await aFrame()}
 const N=ren.info.programs.filter(p=>!old.has(p)),t=performance.now();while(N.some(p=>!p.isReady())&&performance.now()-t<9000)await new Promise(r=>setTimeout(r,30));return N.length};
class Buf{constructor(n=3000)""")
_K("ren.shadowMap.enabled=LITE<3;","ren.debug.checkShaderErrors=!!window.__hold;ren.shadowMap.enabled=LITE<3;")
# one new mesh a frame
_K("function work(ms){const end=performance.now()+ms;while(jobs.length&&performance.now()<end){const j=jobs[0];const s=j.it.next();","function* onChip(it){const o=yield* it;let L=[],z=0;const go=()=>{toChip(L);L=[];z=0};for(const m of o||[]){const w=(m.geometry?.attributes.position?.count||0)*28;if(z&&z+w>12e5){yield FR;go()}L.push(m);z+=w}if(L.length){yield FR;go()}yield FR;return o}\nfunction work(ms){const end=performance.now()+ms;while(jobs.length&&performance.now()<end){const j=jobs[0];const s=j.it.next();if(!s.done&&s.value===FR)break;")
_K("it:buildMid(T,T.D),done:o=>{T.midJob=0;T.mid=o;for(const m of o)scene.add(m);if(touch)toChip(o);shade()}","it:onChip(buildMid(T,T.D)),done:o=>{T.midJob=0;T.mid=o;for(const m of o)scene.add(m);shade()}")
_K("it:buildHouses(T,T.D,true),done:o=>{T.hiJob=0;T.hi=o;for(const m of o)scene.add(m);if(touch)toChip(o);shade()}","it:onChip(buildHouses(T,T.D,true)),done:o=>{T.hiJob=0;T.hi=o;for(const m of o)scene.add(m);shade()}")
# hedges and near leaves: a third of the memory
_K(" geo(){const g=new THREE.BufferGeometry;for(const [k,a,s] of [['position',this.p,3]"," geo(z){if(z){const g=new THREE.BufferGeometry,n=this.p.length/3,N=new Int8Array(n*3),C=new Uint8Array(n*3),U=new Uint16Array(n*2);for(let i=0;i<n*3;i++){N[i]=Math.max(-127,Math.min(127,this.n[i]*127));C[i]=Math.max(0,Math.min(255,this.c[i]*255+.5))}for(let i=0;i<n*2;i++)U[i]=Math.max(0,Math.min(65535,this.u[i]*65535));g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(this.p),3));g.setAttribute('normal',new THREE.BufferAttribute(N,3,true));g.setAttribute('uv',new THREE.BufferAttribute(U,2,true));g.setAttribute('color',new THREE.BufferAttribute(C,3,true));return g}const g=new THREE.BufferGeometry;for(const [k,a,s] of [['position',this.p,3]")
_K("new THREE.Mesh(thin(L.geo()),mLeaf)","new THREE.Mesh(thin(L.geo(1)),mLeaf)")
_K("g=new Buf(hi?60000:9000)","g=new Buf(hi?(LITE?120000:240000):9000)")
# the fine shading is switched off only when the plain programs are ready
_K("if(m>.040){if(POST.on){POST.on=false;if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}paint(true);Q.sk=6}","if(m>.040){if(POST.on){if(!Q.sw){Q.sw=1;ripe(scene).then(()=>{Q.sw=0;POST.on=false;if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}paint(true);Q.sk=30})}}")
# people appear when their programs are ready
_K("P=h.a.map(q=>{const V=q.v","const PP=h.a.map(q=>{const V=q.v")
_K("run:q.stride/q.sec>2}})}catch(e){console.warn(e)}})();","run:q.stride/q.sec>2}});await ripe(PP.map(p=>p.o),POST.on&&tier<1?(POST.k||postInit(),POST.k.rt):null,1);P=PP}catch(e){console.warn(e)}})();")
_K("PLC=m.places({THREE,scene,cam,ren,","PLC=m.places({ripe:async G=>{await ripe(G,POST.on&&tier<1&&POST.k?POST.k.rt:null,1);const L=[];G.traverse(o=>L.push(o));for(const o of L)if(o.isMesh){await aFrame();toChip([o])}},THREE,scene,cam,ren,")
# before the start button: what only appears close by is drawn once, hidden behind the title
_K("await cityLights();","""await cityLights();
if(!window.__hold)try{say('מכין את התצוגה…');try{setTime('now')}catch{}const W=new THREE.Group,A=(a,n,T=Float32Array,z=false)=>new THREE.BufferAttribute(new T(a),n,z),q=new THREE.BufferGeometry;q.setAttribute('position',A([0,0,0,.001,0,0,0,.001,0],3));q.setAttribute('normal',A([0,127,0,0,127,0,0,127,0],3,Int8Array,true));q.setAttribute('color',A(new Array(9).fill(200),3,Uint8Array,true));q.setAttribute('uv',A(6,2));q.setAttribute('tx',A(9,3,Int16Array));
 const c=document.createElement('canvas');c.width=c.height=4;const tx=new THREE.CanvasTexture(c);tx.colorSpace=THREE.SRGBColorSpace;for(const [m,s] of [[mLeaf,1],[mCity,1],[mGlass,0],[mKerb,0],[mWalk,0],[mPlain,1],[new THREE.MeshStandardMaterial({map:tx,roughness:.45,emissive:0xffffff,emissiveMap:tx}),0]]){const o=new THREE.Mesh(q,m);o.castShadow=!!s;o.receiveShadow=true;o.frustumCulled=false;W.add(o)}
 W.position.copy(cam.position);scene.add(W);if(POST.on&&!POST.k)postInit();await Promise.race([ripe(scene,POST.on?POST.k.rt:null,12),new Promise(r=>setTimeout(r,12000))]);ren.shadowMap.needsUpdate=true;draw();W.visible=false}catch(e){console.warn(e)}
""")

_K('window.__t={RLW,','window.__t={pace,PQ,RLW,')
