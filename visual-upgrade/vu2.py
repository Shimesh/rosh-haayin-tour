# visual-upgrade, stage 2: the same picture for less work
# ---- far cars: about 142 triangles, made in Blender (visual-upgrade/vu_src/far_cars.py), taken by distance; the LITE mode keeps what it had
_K("return h.a.map(q=>({hi:geo(q.hi),lo:geo(q.lo),park:mat(0),go:mat(1),len:q.len}))})();",
"""const lo=h.a.map(q=>geo(q.lo));let far=lo;if(!LITE)try{const r=await fetch('real/cars_far.bin');if(!r.ok)throw Error('far cars');const b2=await r.arrayBuffer(),n2=new DataView(b2).getUint32(0,true),h2=JSON.parse(new TextDecoder().decode(new Uint8Array(b2,4,n2))),A2=a=>new({Int16Array,Uint16Array,Int8Array})[a[2]](b2,4+n2+a[0],a[1]);far=h.a.map((q,i)=>{const w=h2.a.find(z=>z.name===q.name)||h2.a[i],g=new THREE.BufferGeometry,p=A2(w.p);g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(p,v=>v/10000),3));g.setAttribute('normal',new THREE.BufferAttribute(A2(w.n),4,true));g.setAttribute('uv',new THREE.BufferAttribute(A2(w.u),2,true));g.setIndex(new THREE.BufferAttribute(A2(w.i),1));return g})}catch(e){console.warn(e)}
 return h.a.map((q,i)=>({hi:geo(q.hi),lo:lo[i],far:far[i],park:mat(0),go:mat(1),len:q.len}))})(),CFAR=weak?42:touch?50:75;""")
_K("[v.lo,cast?v.park:v.go]]:","[v.lo,cast?v.park:v.go],[v.far,cast?v.park:v.go]]:")
_K("const h=Math.abs(x*7+y*3),k=TYP[h%8],lo=!drone&&Math.hypot(X-st.x,Z-st.z)<NR&&n[k*2]<60?0:1,m=parked.m[k][lo],i=n[k*2+lo];","const h=Math.abs(x*7+y*3),k=TYP[h%8],cd=Math.hypot(X-st.x,Z-st.z,drone?st.h:0),lo=!drone&&cd<NR&&n[k*3]<60?0:cd<CFAR?1:2,m=parked.m[k][lo],i=n[k*3+lo];")
_K("continue;n[k*2+lo]++;lie(M4,X,Z","continue;n[k*3+lo]++;lie(M4,X,Z")
_K("n=new Array(12).fill(0),M4=new THREE.Matrix4,NR=","n=new Array(18).fill(0),M4=new THREE.Matrix4,NR=")
_K("parked.m.forEach((m,k)=>m.forEach((q,j)=>{q.count=n[k*2+j]","parked.m.forEach((m,k)=>m.forEach((q,j)=>{q.count=n[k*3+j]")
_K("carAt.x-st.x,carAt.z-st.z)>(drone?120:12)){carAt.set(st.x,0,st.z)","carAt.x-st.x,carAt.z-st.z)>(drone?st.h<CFAR+20?15:120:12)||drone&&!LITE&&Math.abs(carAt.y-st.h)>15){carAt.set(st.x,drone?st.h:0,st.z)")
_K("lo=bs||!drone&&Math.hypot(c.x-st.x,c.z-st.z)<(weak?20:34)&&n[c.k*2]<60?0:1,j=n[c.k*2+lo]","cd=Math.hypot(c.x-st.x,c.z-st.z,drone?st.h:0),lo=bs||!drone&&cd<(weak?20:34)&&n[c.k*3]<60?0:cd<CFAR?1:2,j=n[c.k*3+lo]")
_K("continue;n[c.k*2+lo]++;UPC=c.e.up","continue;n[c.k*3+lo]++;UPC=c.e.up")
_K("if(bs){n[9]=n[8];","if(bs){n[13]=n[12];")
_K("moving.m.forEach((m,k)=>m.forEach((q,j)=>{q.count=n[k*2+j]","moving.m.forEach((m,k)=>m.forEach((q,j)=>{q.count=n[k*3+j]")
_K("new Array(12).fill(0);RC.clear()","new Array(18).fill(0);RC.clear()")
# highway: near ones round, the rest light; what is smaller than a dot is not drawn
_K("const o=new THREE.InstancedMesh(v.lo,v.go,Math.max(1,N[k]));o.count=N[k];o.frustumCulled=false;o.castShadow=false;o.receiveShadow=true;for(const c of CARS)if(c.k===k)o.setColorAt(c.j,C.set(c.c));scene.add(o);im[k]=o})}",
"im[k]=[v.lo,v.far].map(g=>{const o=new THREE.InstancedMesh(g,v.go,Math.max(1,N[k]));o.count=0;o.frustumCulled=false;o.castShadow=false;o.receiveShadow=true;o.setColorAt(0,C.set('#fff'));scene.add(o);return o})});for(const c of CARS)c.c=new THREE.Color(c.c)}")
_K("im[c.k]?.setMatrixAt(c.j,Mx);c.x=x;c.z=z}for(const o of im)if(o)o.instanceMatrix.needsUpdate=true;",
"c.x=x;c.z=z;const cd=Math.hypot(x-cam.position.x,y-cam.position.y,z-cam.position.z),io=cd<(weak?2200:LITE?1e9:4000)&&im[c.k]?.[cd<CFAR?0:1];if(io){io.setMatrixAt(io.q,Mx);io.setColorAt(io.q++,c.c)}}for(const L of im)if(L)for(const o of L){o.count=o.q;o.instanceMatrix.needsUpdate=true;o.instanceColor.needsUpdate=true}")
_K("const Mx=new THREE.Matrix4,fx=new V,ux=new V,rx=new V;let acc=0;const step=dt=>{","const Mx=new THREE.Matrix4,fx=new V,ux=new V,rx=new V;let acc=0;const step=dt=>{for(const L of im)if(L)for(const o of L)o.q=0;")
# cars standing at the railway stations
_K("const o=new THREE.InstancedMesh(v.lo,v.go,l.length);l.forEach(","const o=new THREE.InstancedMesh(v.far,v.go,l.length);(FARSW.push({o,v,l}));l.forEach(")
_K("const parked=fleet(","const FARSW=[];const parked=fleet(")
_K("parked.b.count=b;parked.b.instanceMatrix.needsUpdate=true;","parked.b.count=b;parked.b.instanceMatrix.needsUpdate=true;for(const e of FARSW)e.o.geometry=e.l.some(c=>Math.hypot(c[0]-st.x,c[1]-st.z,drone?st.h:0)<CFAR+12)?e.v.lo:e.v.far;")
# ---- the average colour of every photographed material was read from the picture up to seven times for every dot on the screen; now it is worked out once
_K("function layers(bmp,srgb){","const AV=Array.from({length:16},()=>new THREE.Vector3(.5,.5,.5));function layers(bmp,srgb){")
_K("const t=new THREE.DataArrayTexture(new Uint8Array(g.getImageData(0,0,Z,Z*n).data.buffer),Z,Z,n);","const D8=new Uint8Array(g.getImageData(0,0,Z,Z*n).data.buffer);if(srgb&&!LITE){const q=new Float64Array(256).map((_,i)=>{i/=255;return i<=.04045?i/12.92:((i+.055)/1.055)**2.4});for(let l=0;l<Math.min(16,n);l++){let a=0,b=0,e=0;for(let i=l*Z*Z*4,z=i+Z*Z*4;i<z;i+=4){a+=q[D8[i]];b+=q[D8[i+1]];e+=q[D8[i+2]]}AV[l].set(a,b,e).divideScalar(Z*Z)}}const t=new THREE.DataArrayTexture(D8,Z,Z,n);")
_K("')};m.customProgramCacheKey=()=>ground?'ground':'city'","');if(!LITE){s.uniforms.aAv={value:AV};s.fragmentShader='uniform vec3 aAv[16];\\n'+s.fragmentShader.replace(/textureLod\\(aC,vec3\\(\\.5,\\.5,(\\w+)\\.?\\),9\\.\\)\\.rgb/g,(_,l)=>`aAv[${l==='L'?'int(L)':l}]`)}};m.customProgramCacheKey=()=>ground?'ground':'city'")
# ---- what stands in front is drawn first, so the ground and the sky behind it are not worked out at all
_K("const sky=new THREE.Mesh(new THREE.SphereGeometry(10,48,24),skyM);","""if(!LITE){skyM.depthTest=true;skyM.vertexShader=skyM.vertexShader.replace('p.w*.9999','p.w')
 const bk=o=>o.renderOrder===-200?3:o.renderOrder===0&&o.object.userData.front?0:1;ren.setOpaqueSort(ren.vuSort=(a,b)=>{const p=bk(a),q=bk(b);return p-q||(p===1?a.renderOrder-b.renderOrder||a.material.id-b.material.id:0)||a.z-b.z||a.id-b.id})}
const sky=new THREE.Mesh(new THREE.SphereGeometry(10,48,24),skyM);""")
_K("mk(g,mCity,hi);yield;mk(gl,mGlass,false);","mk(g,mCity,hi);if(g.n)out[out.length-1].userData.front=1;yield;mk(gl,mGlass,false);")
# ---- weak graphics chips: rough surfaces take the reflected sky from the light they already have, and shadows are read four times instead of about sixteen
_K("const scene=new THREE.Scene(), cam=","""if(weak&&!LITE){const Q=THREE.ShaderChunk,r=(k,a,b)=>{if(!Q[k].includes(a))console.warn('chunk',k);Q[k]=Q[k].replace(a,b)};r('lights_fragment_maps','radiance += getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );','if(material.roughness>.55)radiance+=iblIrradiance*RECIPROCAL_PI;else radiance+=getIBLRadiance(geometryViewDir,geometryNormal,material.roughness);');
 const s=Q.shadowmap_pars_fragment,i=s.indexOf('#elif defined( SHADOWMAP_TYPE_PCF_SOFT )'),j=s.indexOf('#elif defined( SHADOWMAP_TYPE_VSM )');if(i>0&&j>i)Q.shadowmap_pars_fragment=s.slice(0,i)+`#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
 {vec2 ts=vec2(1.)/shadowMapSize,q=shadowCoord.xy*shadowMapSize-.5,f=fract(q);q=(floor(q)+.5)*ts;f=f*f*(3.-2.*f);
 shadow=mix(mix(texture2DCompare(shadowMap,q,shadowCoord.z),texture2DCompare(shadowMap,q+vec2(ts.x,0.),shadowCoord.z),f.x),mix(texture2DCompare(shadowMap,q+vec2(0.,ts.y),shadowCoord.z),texture2DCompare(shadowMap,q+ts,shadowCoord.z),f.x),f.y);}
`+s.slice(j)}
const scene=new THREE.Scene(), cam=""")
