# 5.5: trees that stay trees, kerbs that stay still, nobody through anything, turning from above
import re
# ---- from above: the stick and one finger turn the view, two fingers move the city
R("sd=k('KeyD')-k('KeyA')+joy.x*(drone?1:LK.on?.9:.4)","sd=k('KeyD')-k('KeyA')+joy.x*(drone?LK.on?.8:0:LK.on?.9:.4)")
R("((drone||LK.on||Math.abs(joy.x)<.2?0:(joy.x-Math.sign(joy.x)*.2)*1.65)","((LK.on||Math.abs(joy.x)<.2?0:(joy.x-Math.sign(joy.x)*.2)*(drone?1.45:1.65))")
R("LK.on=!drone||rt;PAN.on=drone&&!rt;","LK.on=!drone||!rt;PAN.on=drone&&rt;")
R("if(drone&&!rt){mv+=","if(drone&&rt){mv+=")
R("mv=99;LK.on=!drone;PAN.on=drone;","mv=99;rt=false;LK.on=true;PAN.on=false;")
a=s.index("if(!tl){const up=Math.abs(m[1]-g2.s[1])");b=s.index("if(tl===2)st.pitch",a)
s=s[:a]+"if(!tl&&(Math.abs(d-g2.s[3])>8||Math.hypot(m[0]-g2.s[0],m[1]-g2.s[1])>6||Math.abs(Math.atan2(Math.sin(m[2]-g2.s[2]),Math.cos(m[2]-g2.s[2])))>.1))tl=1;"+s[b:]
R("if(tl===2)st.pitch=Math.max(-1.45,Math.min(-.12,st.pitch-(m[1]-g2[1])*.0042));else if(tl===1){","if(tl===1){")
R("let da=m[2]-g2[2];da=Math.atan2(Math.sin(da),Math.cos(da));st.yaw+=da;","let da=m[2]-g2[2];da=Math.atan2(Math.sin(da),Math.cos(da));{const w=Math.abs(Math.atan2(Math.sin(m[2]-g2.s[2]),Math.cos(m[2]-g2.s[2])));if(w>.16)tl=3}if(tl===3)st.yaw+=da;")
R("if(tl===1){const a=pull(g2[0]","if(tl){const a=pull(g2[0]")
R("two fingers: spread to come closer, twist to turn, slide both up or down to tilt; the spot between them stays put","two fingers: spread to come closer, twist to turn, slide to move the city; the spot between them stays put")
R("אצבע אחת מזיזה את העיר, שתי אצבעות לזום, לסיבוב ולהטיה","העיגול לטיסה ולפנייה, אצבע אחת מסובבת את המבט, שתי אצבעות מזיזות את העיר ומקרבות")
s=re.sub(r"גרירה מזיזה, גלגלת לזום, גרירה בכפתור ימני מסובבת","גרירה מסובבת את המבט, גלגלת לזום, גרירה בכפתור ימני מזיזה",s)

# ---- far trees: one picture each, turned to the eye, seen from the height one looks from, lit as one round crown
a=s.index("const impT=(()=>{");b=s.index("/* ---------- vehicles: a lofted body")
s=s[:a]+r"""const IMR=4,impT=(()=>{const c=LITE>1?128:LITE?176:256,rt=new THREE.WebGLRenderTarget(c*NK,c*IMR,{colorSpace:THREE.NoColorSpace}),s=new THREE.Scene,o=new THREE.OrthographicCamera(-1,1,1,-1,.1,90);s.add(new THREE.HemisphereLight(0xffffff,0xb4b4a8,15.6));const d=new THREE.DirectionalLight(0xffffff,5);d.position.set(1,3,2);s.add(d);
 const a=new THREE.Color;ren.getClearColor(a);const al=ren.getClearAlpha(),tm=ren.toneMapping;ren.toneMapping=THREE.NoToneMapping;ren.setClearColor(0x4a5a2c,0);ren.setRenderTarget(rt);ren.clear();ren.autoClear=false;rt.scissorTest=true;
 treeG.forEach((g,k)=>{const L=new THREE.Mesh(g.leaf,mLeaf),B=new THREE.Mesh(g.bark,mBark);s.add(L,B);const w=WID[k]/2,h=HGT[k];for(let v=0;v<IMR;v++){const e=v*Math.PI/6,hh=(h*Math.cos(e)+WID[k]*Math.sin(e))/2;rt.viewport.set(k*c,v*c,c,c);rt.scissor.set(k*c,v*c,c,c);Object.assign(o,{left:-w,right:w,top:hh,bottom:-hh});o.up.set(0,v===3?0:1,v===3?-1:0);o.position.set(0,h/2+Math.sin(e)*40,Math.cos(e)*40);o.lookAt(0,h/2,0);o.updateProjectionMatrix();ren.setRenderTarget(rt);ren.render(s,o)}s.remove(L,B)});
 // copy out and bleed the colour of the nearest leaves outwards, so that nothing grey or black shows at the edges
 const W=c*NK,Hh=c*IMR,b=new Uint8Array(W*Hh*4);ren.readRenderTargetPixels(rt,0,0,W,Hh,b);ren.setRenderTarget(null);ren.autoClear=true;ren.setClearColor(a,al);ren.toneMapping=tm;rt.dispose();
 for(let k=0;k<NK;k++)for(let t=0;t<IMR;t++){const at=(x,y)=>((t*c+y)*W+k*c+x)*4;let q=[0,0,0],n=0;for(let y=0;y<c;y++)for(let x=0;x<c;x++){const i=at(x,y);if(b[i+3]>200){q[0]+=b[i];q[1]+=b[i+1];q[2]+=b[i+2];n++}}q=q.map(v=>v/Math.max(1,n));
  for(const [y0,y1,dy] of [[0,c,1],[c-1,-1,-1]]){const cr=new Float32Array(c*3),cn=new Float32Array(c);for(let y=y0;y!==y1;y+=dy)for(let x=0;x<c;x++){const i=at(x,y);if(b[i+3]>200){cr.set([b[i],b[i+1],b[i+2]],x*3);cn[x]=1}else{const f=cn[x]*=.9,m=dy>0?1:.5;for(let j=0;j<3;j++){const v=cr[x*3+j]*f+q[j]*(1-f);b[i+j]=dy>0?v:b[i+j]*m+v*m}}}}
  for(let y=0;y<c;y++){b[at(0,y)+3]=b[at(c-1,y)+3]=0}for(let x=0;x<c;x++){if(t)b[at(x,0)+3]=0;b[at(x,c-1)+3]=0}}
 const t=new THREE.DataTexture(b,W,Hh);t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=true;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.anisotropy=2;t.needsUpdate=true;return t})();
const impG=(()=>{const g=new THREE.BufferGeometry;g.setAttribute('position',new THREE.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));g.setAttribute('normal',new THREE.Float32BufferAttribute([0,1,0,0,1,0,0,1,0,0,1,0],3));g.setAttribute('uv',new THREE.Float32BufferAttribute([0,0,1,0,1,1,0,1],2));g.setIndex([0,1,2,0,2,3]);return g})();
THREE.ShaderChunk.common+='\n#define IMPK .2\n';const mImp=new THREE.MeshStandardMaterial({userData:{def:'#define LEAF\n'},map:impT,alphaTest:.4,side:THREE.DoubleSide,roughness:1});
mImp.onBeforeCompile=s=>{s.uniforms.near=U.near;s.uniforms.sunD=U.sunD;s.vertexShader='uniform vec3 near,sunD;varying float vBk;varying vec2 vC;attribute float kind;\n'+s.vertexShader.replace('#include <uv_vertex>',`#include <uv_vertex>
 vec3 iO=instanceMatrix[3].xyz,iX=instanceMatrix[0].xyz,iY=instanceMatrix[1].xyz,iZ=instanceMatrix[2].xyz;float iW=length(iX),iH=length(iY);
 vec3 eY=cameraPosition-(iO+vec3(0.,iH*.5,0.)),eh=normalize(vec3(eY.x,0.,eY.z)+vec3(0.,0.,1e-4));float el=clamp(atan(eY.y,length(eY.xz)),0.,1.5708),row=floor(el/.5236+.5);
 vec3 rt3=vec3(eh.z,0.,-eh.x);float fl=fract(iO.x*.37+iO.z*.71)<.5?-1.:1.,ca=cos(row*.5236),sa=sin(row*.5236);vec3 up3=vec3(0.,ca,0.)-eh*sa;vec3 wP;
 if(row<.5)wP=rt3*position.x*iW+vec3(0.,position.y*iH,0.);else wP=vec3(0.,iH*(.5+.12*sa),0.)+rt3*position.x*iW+up3*(position.y-.5)*(iH*ca+iW*sa);
 vC=vec2(position.x*2.,position.y);vMapUv=vec2(((uv.x-.5)*fl*.985+.5+kind)/9.,(uv.y+row)/4.);`)
 .replace('#include <beginnormal_vertex>','vec3 nW=normalize(eh*.4+rt3*position.x*.9+vec3(0.,.55+position.y*.6,0.)+sunD*.42);vec3 objectNormal=nW;')
 .replace('#include <defaultnormal_vertex>','vec3 transformedNormal=(viewMatrix*vec4(nW,0.)).xyz;')
 .replace('#include <begin_vertex>','vec3 transformed=vec3(dot(iX,wP)/(iW*iW),wP.y/iH,dot(iZ,wP)/dot(iZ,iZ));')
 .replace('#include <project_vertex>','#include <project_vertex>\nvBk=mix(.85,1.,smoothstep(-.9,.7,dot(normalize(eY),sunD)));if(distance(iO.xz,near.xy)<near.z)gl_Position=vec4(2.,2.,2.,0.);');
 s.fragmentShader='varying float vBk;varying vec2 vC;\n'+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb*=vBk;').replace('#include <map_fragment>','vec4 q=texture2D(map,vMapUv);{float gy=dot(q.rgb,vec3(.3,.6,.1));q.rgb=mix(vec3(gy)*vec3(1.02,1.,.86),q.rgb,IMSAT)*IMTINT;}diffuseColor*=vec4(q.rgb*IMPK,q.a);').replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;').replace('IMSAT','1.').replace('IMTINT','vec3(.78,.91,.76)')};

"""+s[b:]

# ---- the fences keep one look from far and from near, and are known to whoever walks or drives
a=s.index("for(const l of list){const z=q(),z2=q(),z3=q(),gt=GTAL");b=s.index("lay=hedge?HEDGE:mz?STONE",a)
s=s[:a]+"for(const l of list){const F0=fsty(l,kind,ox,oz),{q,z,z2,z3,gt,mz,grn,hedge,wood,rub,w,h,fen}=F0,"+s[b:]
R("function* fences(g,L,T,D,hi){const ox=T.i*S,oz=-T.j*S,q=rng(99);","function* fences(g,L,T,D,hi){const ox=T.i*S,oz=-T.j*S;")
R("/* parked cars nearby */",open('src2/fix55.js').read()+"/* parked cars nearby */")
R("for(const [x,y,a] of T.D.c){const X=T.i*S+x/10,Z=-T.j*S-y/10;","for(let ci=0,no=OB.no(T);ci<T.D.c.length;ci++){if(no&&no[ci])continue;const [x,y,a]=T.D.c[ci],X=T.i*S+x/10,Z=-T.j*S-y/10;")

# ---- on foot and at the wheel
R("const X=st.x+dx,Z=st.z+dz;if(drone||!hit(X,Z)){st.x=X;st.z=Z}else if(!hit(X,st.z))st.x=X;else if(!hit(st.x,Z))st.z=Z;","const X=st.x+dx,Z=st.z+dz;if(drone||!hit(X,Z)){st.x=X;st.z=Z}else if(!hit(X,st.z))st.x=X;else if(!hit(st.x,Z))st.z=Z;".replace("hit(","HT("))
R("if(!hit(st.x+a,st.z+b)){st.x+=a;st.z+=b;ok=1;break}}if(!ok)break}}","if(!HT(st.x+a,st.z+b)){st.x+=a;st.z+=b;ok=1;break}}if(!ok)break}}")
R("let dx=st.vx*dt,dz=st.vz*dt;const n=drone?1:","const IC=WHO.on()&&WHO.k==='car',HT=IC?CAR.block:(x,z)=>hit(x,z)||softAt(x,z);let dx=st.vx*dt,dz=st.vz*dt;if(!drone&&!IC){soften=Math.max(0,soften-dt)}const n=drone?1:")
R("if(WHO.on()&&WHO.k==='car')CAR.after(","if(!drone&&!IC){const w=Math.hypot(st.vx,st.vz)*dt,m=Math.hypot(st.x-x0,st.z-z0);st.push=w>.01&&(any||dest)&&m<w*.45?(st.push||0)+dt:Math.max(0,(st.push||0)-dt*2);if(st.push>.45&&(any||dest)&&!soften){st.push=0;soften=.7}}if(IC)CAR.after(")
car=s.index("CAR=(()=>{const D=")
R("function after(moved,dt){","""// the whole body has to fit: nose, tail and sides
 const PT=[];for(const u of [-2.15,-1.1,0,1.1,2.15])for(const v of [-.86,.86])PT.push([u,v]);PT.push([2.2,0],[-2.2,0]);const cnt=(x,z,h)=>{const fx=-Math.sin(h),fz=-Math.cos(h),fl=Math.abs((st.g??H(x,z))-H(x,z))<1.4;let n=0;for(const [u,v] of PT){const X=x+fx*u-fz*v,Z=z+fz*u+fx*v;if(fl&&OB.hit(X,Z,.03,7)||hitP(X,Z))n++}return n},hitP=(x,z)=>inside(x,z)&&Math.abs((st.g??0)-H(x,z))<3||!!FUL?.hit(x,z)||!!HWY?.hit(x,z,st.g??H(x,z)),
 block=(x,z)=>{const n=cnt(x,z,D.h);return n>0&&n>=cnt(st.x,st.z,D.h)&&(n>cnt(st.x,st.z,D.h)||cnt(x+(x-st.x)*3,z+(z-st.z)*3,D.h)>=n)};
 function after(moved,dt){""")
R("return{D,drive,after,route,start,model,","return{D,block,cnt,drive,after,route,start,model,")
R("D.h-=D.v*Math.tan(lock*D.st)/2.65*dt;","{const h=D.h-D.v*Math.tan(lock*D.st)/2.65*dt,a=cnt(st.x,st.z,D.h);if(cnt(st.x,st.z,h)<=a)D.h=h}")
R("D.wait=D.lim<.6?","for(const w of walkers.W){if(w.x===undefined)continue;const X=w.x-st.x,Z=w.z-st.z,f=X*fx+Z*fz,o=Math.abs(-X*fz+Z*fx);if(f>0&&f<5+Math.abs(D.v)*.8&&o<1.35)D.lim=Math.min(D.lim,Math.max(0,(f-3.4)*1.7))}D.wait=D.lim<.6?")
# the eye behind the car or the bicycle: nearer when a house is in the way, higher when it is a fence
R("if(insideAt(X,Z,Y-.1)){d=Math.max(.45,t-.3);break}}W.d+=","if(insideAt(X,Z,Y-.1)){d=Math.max(.45,t-.3);break}}let up=0;if(!W.fly()){for(let t=.8;t<=d+.3;t+=.3){const X=st.x+dx*t,Z=st.z+dz*t,e=OB.hit(X,Z,.12,5);if(e){const top=H(X,Z)+(e[0]===1?e[6]:1.65)+.3,need=(top-py)/t*d-dy*d;if(need>up)up=need}}if(W.k==='car'&&d<3.4)up=Math.max(up,(3.4-d)*.75);up=Math.min(up,5)}W.up=(W.up||0)+(up-(W.up||0))*Math.min(1,dt*(up>(W.up||0)?7:1.6));W.d+=")
R("cam.position.y=Math.max(py+dy*W.d,W.floor(cam.position.x,cam.position.z,py)+.16);cam.rotation.set(st.pitch,","cam.position.y=Math.max(py+dy*W.d+(W.up||0),W.floor(cam.position.x,cam.position.z,py)+.16);cam.rotation.set(st.pitch-Math.min(.75,Math.atan2((W.up||0)*.8,Math.max(1.5,W.d))),")
R("const n=he>14?1:.12;if(cam.near!==n)","const n=he>14?1:W.k==='car'?.4:.15;if(cam.near!==n)")

# ---- depth: the nearest thing drawn as far off as can be, or distant kerbs and pavements fight each other
R("cam.rotation.set(st.pitch+st.lean,st.yaw,0);WHO.step(dt,g)}","cam.rotation.set(st.pitch+st.lean,st.yaw,0);if(!WHO.on()||drone){let n=.2;if(drone)n=ORB||FOL?3:lim((st.h-170)*.5,3,160);else if(!EXP?.in&&!PLC?.inside()&&!UPT){if((st.nt=(st.nt||0)-dt)<0){st.nt=.2;st.nr=[[0,0],[.9,0],[-.9,0],[0,.9],[0,-.9]].some(([a,b])=>inside(st.x+a,st.z+b))||hit(st.x,st.z)||!!OB.hit(st.x,st.z,.8)}n=st.nr?.2:.5}if(Math.abs(cam.near-n)>n*.02){cam.near=n;cam.updateProjectionMatrix()}}WHO.step(dt,g)}")
R("const mCity=photo({}),","const mKerb=photo({polygonOffset:true,polygonOffsetFactor:0,polygonOffsetUnits:-40}),mCity=photo({}),")
R("if(hi)for(const [ty,...l] of D.k||[]){let run=0;","const kb=T.kb=hi?new Buf(9000):null;if(hi)for(const [ty,...l] of D.k||[]){let run=0;")
a=s.index("const kb=T.kb=hi");b=s.index("yield}\n",a) if "yield}\n" in s[a:a+3000] else a+2500
seg=s[a:b]
seg=seg.replace("if(ty===2){g.wall(x,y,X,Y,.17,-.1,.022,'#b3afa4',PLAST,2);continue}","const W=(h,c)=>{const n=Math.ceil(len/3);for(let i=0;i<n;i++)kb.wall(x+(X-x)*i/n,y+(Y-y)*i/n,x+(X-x)*(i+1)/n,y+(Y-y)*(i+1)/n,.17,-.1,h,c,PLAST,2)};if(ty===2){W(.022,'#b3afa4');continue}").replace("g.wall(x,y,X,Y,.17,-.1,.142,'#c9c5ba',PLAST,2)","W(.145,'#c9c5ba')").replace("g.wall(x,y,X,Y,.17,-.1,.142,'#a9574a',PLAST,2)","W(.145,'#a9574a')").replace("g.wall(","kb.wall(")
assert 'g.wall' not in seg, seg
s=s[:a]+seg+s[b:]
R("if(hi)yield* fences(g,L,T,D,true);","if(hi){yield* fences(g,L,T,D,true);if(T.kb.n){const m=T.kb.mesh(mKerb);m.receiveShadow=true;m.userData.own=1;out.push(m)}T.kb=null}")
R("window.__t={","window.__t={OB,softAt,fsty,offAt,")
R("offAt=(e,d,s)=>{if(!e.o)return OFF[e.c][d>0?0:1];","offAt=(e,d,s)=>{if(!e.o){const o=OFF[e.c][0];if(!e.ps)return o;const f=Math.min(1,Math.max(0,(Math.min(s,e.L-s)-3)/9));return o+((d===e.ps?e.pf:e.c?2.05:1.8)-o)*f}")
# on the way in, the car is put where it fits
R("st.g=undefined;last.set(1e9,0,0)}if(DST)route()};","st.g=undefined;last.set(1e9,0,0)}{const x=st.x,z=st.z,fx=-Math.sin(D.h),fz=-Math.cos(D.h);let b=1e9,B=[0,0];for(const a of [0,4,-4,8,-8,13,-13])for(const o of [0,-.6,-1.2,.5]){const c=cnt(x+fx*a-fz*o,z+fz*a+fx*o,D.h)*100+Math.abs(a)+Math.abs(o);if(c<b){b=c;B=[a,o]}}st.x=x+fx*B[0]-fz*B[1];st.z=z+fz*B[0]+fx*B[1]}if(DST)route()};")
R("function roster(){","function roster(){OB.lanes();")
# ---- the people on the pavements walk round what stands there, and cars wait for whoever is crossing
R("const W=[],N=weak?18:46;","""const W=[],N=weak?18:46,wq=[0,0,0,0];
 const full=(w,s,o)=>{if(s<0||s>w.e.L)return false;along(w.e,w.d,s,wq);const x=wq[0]-wq[3]*o,z=wq[1]+wq[2]*o;if(OB.hit(x,z,.26)||inside(x,z))return true;if(Math.hypot(x-st.x,z-st.z)<(WHO.on()&&WHO.k==='car'?2:.6)&&!drone)return true;for(const c of W)if(c!==w&&c.mate!==w&&c.x!==undefined&&Math.abs(c.x-x)<.5&&Math.abs(c.z-z)<.5)return true;return false},
 // where to pass: straight on if one can, else a step to the side, else back
 steer=(w,dt)=>{w.sh??=0;w.go??=0;if((w.lk=(w.lk||0)-dt)<0){w.lk=.18+Math.random()*.08;const B=w.o,sg=Math.sign(B),clear=q=>!full(w,w.s+.55,B+q)&&!full(w,w.s+1.1,B+q)&&!full(w,w.s+1.8,B+q);let b=null,m=1e9;for(let i=-3;i<=5;i++){const q=i*.3*sg;if(Math.abs(B+q)<3.2)continue;const c=Math.abs(q-w.sh)+Math.abs(q)*.4;if(c<m&&clear(q)){m=c;b=q}}if(b===null){w.no=(w.no||0)+1;if(w.no>6){w.no=0;w.d=-w.d;w.s=w.e.L-w.s;w.o=-w.o;w.sh=-w.sh;w.go=-w.go;return 1}return 0}w.no=0;w.go=b}
  const d=w.go-w.sh;w.sh+=Math.sign(d)*Math.min(Math.abs(d),dt*1.1);return Math.abs(d)>.25&&full(w,w.s+.5,w.o+w.sh)?.25:w.no?0:1};""")
R("w.v=p.st/p.sec*w.sp*w.k;w.s+=w.v*dt;","w.v=p.st/p.sec*w.sp*w.k*(w.vf=(w.vf??1)+(steer(w,dt)-(w.vf??1))*Math.min(1,dt*6));w.s+=w.v*dt;")
R("w.d=-w.d;w.s=0;w.o=-w.o}}","w.d=-w.d;w.s=0;w.o=-w.o;w.sh=-(w.sh||0);w.go=-(w.go||0)}}")
R("<.5?1:-1),ph:Math.random(),k:","<.5?1:-1),sh:0,go:0,no:0,ph:Math.random(),k:")
R("?.5:1),x=tq[0]-tq[3]*wo,z=tq[1]+tq[2]*wo,D=(x-st.x)**2+(z-st.z)**2;","?.5:1)+(w.mate?w.mate.sh||0:w.sh||0),x=tq[0]-tq[3]*wo,z=tq[1]+tq[2]*wo,D=(x-st.x)**2+(z-st.z)**2;w.x=x;w.z=z;")
R("// whatever else is right in front, from any direction","""if(!drone&&Math.hypot(c.x-st.x,c.z-st.z)<160)for(const w of walkers.W){if(w.x===undefined)continue;const X=w.x-c.x,Z=w.z-c.z,f=X*tq[2]+Z*tq[3];if(f>0&&f<lc/2+12&&Math.abs(X*tq[3]-Z*tq[2])<1.1)want=Math.min(want,Math.sqrt(Math.max(0,f-lc/2-1.3)*5))}
  // whatever else is right in front, from any direction""")
R("return w.e=null,w;","return w.e=null,w.x=undefined,w;")
# a junction that is really empty is not waited at for a minute
R("n[3],c.wt_>40)","n[3],c.wt_>14)")
R("lv>2.5||c.wt_>30)||c.wt_>75)","lv>2.5||c.wt_>14)||c.wt_>32)")
# a little help at the wheel: the car edges past a parked one by itself, and says so when there is no way but back
R("// the eye follows the car, unless one looks round","""if(D.v>.4){const fx=-Math.sin(D.h),fz=-Math.cos(D.h),P=(d,l)=>cnt(st.x+fx*d-fz*l,st.z+fz*d+fx*l,D.h),c0=P(0,0),L=Math.min(3.5,1+D.v*.5);if(P(L,0)>c0||P(.7,0)>c0){for(const l of [.3,-.3,.6,-.6,.9,-.9,1.2,-1.2])if(P(L,l)<=c0&&P(L/2,l)<=c0&&P(0,l)<=c0){const q=Math.sign(l)*Math.min(Math.abs(l),dt*(1+D.v*.16));if(P(0,q)<=c0){st.x-=fz*q;st.z+=fx*q}break}}}
  D.jam=fw>.3&&vv<.6&&!(D.lim<1)?(D.jam||0)+dt:0;if(D.jam>1.6){D.jam=-6;hint(touch?'חסום. למשוך את העיגול למטה לרוורס':'חסום. חץ למטה לרוורס')}
  // the eye follows the car, unless one looks round""")
R("if(Math.abs(D.v)>1.5&&moved<Math.abs(D.v)*dt*.35)D.v*=.25;","if(Math.abs(D.v)>1.5&&moved<Math.abs(D.v)*dt*.35)D.v*=.25;const by=Math.hypot(st.x-(D.px??1e9),st.z-(D.pz??1e9));if((D.pt=(D.pt||0)+dt)>1){const g=Math.abs(joy.y)>.3||keys.has('KeyW')||keys.has('ArrowUp')||keys.has('KeyS')||keys.has('ArrowDown');D.bad=g&&by<.35&&!(D.lim<1)?(D.bad||0)+1:0;D.pt=0;D.px=st.x;D.pz=st.z;if(D.bad>3){D.bad=0;st.yaw=D.h;start();hint('הרכב חזר לכביש')}}")
