# 10.6 no hitches: building a house leaves no litter for the memory cleaner, and everything is compiled before the walk
_K(" tri(a,b,c,col,l,ua,ub,uc,ma=1,mb=1,mc=1){const x=b[0]-a[0]",""" T(a,b,c,q,l,a0,a1,b0,b1,c0,c1,ma,mb,mc){const A0=a[0],A1=a[1],A2=a[2],B0=b[0],B1=b[1],B2=b[2],C0=c[0],C1=c[1],C2=c[2],x=B0-A0,y=B1-A1,z=B2-A2,X=C0-A0,Y=C1-A1,Z=C2-A2;let i=y*Z-z*Y,j=z*X-x*Z,k=x*Y-y*X;const d=127/(Math.sqrt(i*i+j*j+k*k)||1);i*=d;j*=d;k*=d;if(this.n+3>this.cap)this.g(this.cap*2);const o=this.n*3,p=this.p,N=this.q,C=this.c,t=this.t,oy=this.oy,r=q[0],g=q[1],e=q[2];this.n+=3;
  p[o]=A0;p[o+1]=A1+oy;p[o+2]=A2;p[o+3]=B0;p[o+4]=B1+oy;p[o+5]=B2;p[o+6]=C0;p[o+7]=C1+oy;p[o+8]=C2;for(let s=o;s<o+9;s+=3){N[s]=i;N[s+1]=j;N[s+2]=k}
  C[o]=r*ma;C[o+1]=g*ma;C[o+2]=e*ma;C[o+3]=r*mb;C[o+4]=g*mb;C[o+5]=e*mb;C[o+6]=r*mc;C[o+7]=g*mc;C[o+8]=e*mc;t[o]=a0;t[o+1]=a1;t[o+2]=l;t[o+3]=b0;t[o+4]=b1;t[o+5]=l;t[o+6]=c0;t[o+7]=c1;t[o+8]=l}
 tri(a,b,c,col,l,ua,ub,uc,ma=1,mb=1,mc=1){this.T(a,b,c,rgb(col),l,ua[0],ua[1],ub[0],ub[1],uc[0],uc[1],ma,mb,mc)}
 tri0(a,b,c,col,l,ua,ub,uc,ma=1,mb=1,mc=1){const x=b[0]-a[0]""")
_K("{const A=[u0,v0],B=[u0+w,v0],D=[u0+w,v0+h],E=[u0,v0+h];this.tri(a,b,c,col,l,A,B,D,lo,lo,hi);this.tri(a,c,d,col,l,A,D,E,lo,hi,hi)}","{const q=rgb(col),u1=u0+w,v1=v0+h;this.T(a,b,c,q,l,u0,v0,u1,v0,u1,v1,lo,lo,hi);this.T(a,c,d,q,l,u0,v0,u1,v1,u0,v1,lo,hi,hi)}")
# the sphere of a mesh is known from its box
_K("g.computeBoundingSphere();for(const a of Object.values(g.attributes))a.data.onUpload(freeUp)","g.boundingSphere=new THREE.Sphere(new THREE.Vector3,Math.hypot(x1-x0,y1-y0,z1-z0)/2/R);for(const a of Object.values(g.attributes))a.data.onUpload(freeUp)",2)
# the work buffers stay for the next house, except where memory is short
_K("if(!jobs.length)BIN.clear();if(j.hi)","if(!jobs.length&&(IOS||LITE))BIN.clear();if(j.hi)")
# lists of cars by street and by square: the same arrays every frame
_K("GR=new Map;function traffic(dt){dt=Math.min(dt,.1);clock+=dt;const L=new Map,","GR=new Map,LKc=new Map,APc=[];let apc=0;const arr1=c=>{const a=APc[apc]??(APc[apc]=[]);apc++;a.length=0;a.push(c);return a};function traffic(dt){dt=Math.min(dt,.1);clock+=dt;apc=0;LKc.clear();const L=LKc,")
_K("L.has(k)?L.get(k).push(c):L.set(k,[c]);const g=Math.floor(c.x/16)*4096+Math.floor(c.z/16);GR.has(g)?GR.get(g).push(c):GR.set(g,[c])}","{const q=L.get(k);q?q.push(c):L.set(k,arr1(c))}const g=Math.floor(c.x/16)*4096+Math.floor(c.z/16),q=GR.get(g);q?q.push(c):GR.set(g,arr1(c))}")
_K("for(const [a,b,r,ri,m] of RBS){const X=x-a,Z=z-b;if(X<r&&X>-r&&Z<r&&Z>-r){","for(let q=0;q<RBS.length;q++){const e=RBS[q],r=e[2],X=x-e[0],Z=z-e[1];if(X<r&&X>-r&&Z<r&&Z>-r){const ri=e[3],m=e[4];")
# what used to compile on the way: signs of a new street, the moving stairs
_K("[new THREE.MeshStandardMaterial({map:tx,roughness:.45,emissive:0xffffff,emissiveMap:tx}),0]]){","[new THREE.MeshStandardMaterial({map:tx,roughness:.45,emissive:0xffffff,emissiveMap:tx}),0],[new THREE.MeshStandardMaterial({map:tx,roughness:.6}),0],[new THREE.MeshStandardMaterial({map:tx,roughness:.45,emissive:0xffffff,emissiveMap:tx,emissiveIntensity:.04,alphaTest:.42}),0],[new THREE.MeshStandardMaterial({map:tx,transparent:true,roughness:.6}),0],[new THREE.MeshLambertMaterial({color:'#5d6268',emissive:'#16181a'}),0]]){")
_K("W.position.copy(cam.position);holes();plains();scene.add(W);","{const o=new THREE.InstancedMesh(q,new THREE.MeshLambertMaterial({color:'#5d6268',emissive:'#16181a'}),1);o.frustumCulled=false;o.setMatrixAt(0,new THREE.Matrix4().makeScale(1e-4,1e-4,1e-4));W.add(o)}W.position.copy(cam.position);holes();plains();scene.add(W);")
# on a phone the rich materials start nearer: beyond their reach nobody sees the difference
_K("Math.hypot(pV.x-cam.position.x,pV.z-cam.position.z)<r+44)far=false;","Math.hypot(pV.x-cam.position.x,pV.z-cam.position.z)<r+(HERO.ln.value>0?44:SMPU.u.value.y+1))far=false;")
_K("{a=Math.min(a,L[i]);b=Math.max(b,L[i+1]);L.splice(i,2);i=-2}L.push(a,b)}","{a=Math.min(a,L[i]);b=Math.max(b,L[i+1]);const e=L.length-2;L[i]=L[e];L[i+1]=L[e+1];L.length=e;i=-2}L.push(a,b)}")
# shadows: copies and single objects each keep a program of their own, instead of swapping one back and forth
_K("const SMP={on:","const DMI=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking}),dmi=()=>{for(const o of scene.children)if(o.isInstancedMesh&&o.castShadow&&!o.customDepthMaterial&&!Array.isArray(o.material)&&!(o.material.alphaTest>0)&&!o.material.alphaMap&&!o.material.transparent)o.customDepthMaterial=DMI};const SMP={on:")
_K("function nearTrees(){nearTufts();","function nearTrees(){if(!DMI.userData.d||DMI.userData.d!==scene.children.length){DMI.userData.d=scene.children.length;dmi()}nearTufts();")
# a page that lost the graphics chip while it was in the background did not crash; and the verdicts given for that are void
_K("heavy54","heavy55",3)
# a phone pays for every leaf it draws and then hides: the nearest first, after the walls, and fewer of them
_K("for(let [x,z,k,s,j,a,gy,pk] of T.trees)if((x-st.x)**2+(z-st.z)**2<R*R&&n[k]<CAP[k]){","if((NTR.push(...T.trees.filter(t=>(t[0]-st.x)**2+(t[1]-st.z)**2<R*R)),0));NTR.sort((a,b)=>(a[0]-st.x)**2+(a[1]-st.z)**2-(b[0]-st.x)**2-(b[1]-st.z)**2);for(let [x,z,k,s,j,a,gy,pk] of NTR)if(n[k]<CAP[k]){")
_K("function nearTrees(){if(!DMI","const NTR=[];function nearTrees(){NTR.length=0;if(!DMI")
_K("touch?130:260;if(N.length>M)","touch?90:260;if(N.length>M)")
_K("LITE?42:weak?48:touch?60:80","LITE?42:weak?48:touch?52:80")
_K("o.count=0;if(!i)o.setColorAt(0,C.set('#fff'));S3.add(o)","o.count=0;if(!i){o.setColorAt(0,C.set('#fff'));o.renderOrder=.2}S3.add(o)")
_K("m.castShadow=false;m.receiveShadow=true;m.frustumCulled=false;m.count=0;scene.add(m);this.m=m","m.castShadow=false;m.receiveShadow=true;m.frustumCulled=false;m.renderOrder=.2;m.count=0;scene.add(m);this.m=m")
_K("o.receiveShadow=true;o.castShadow=false;o.frustumCulled=false;o.count=0;scene.add(o);return o});treeAt","o.receiveShadow=true;o.castShadow=false;o.frustumCulled=false;o.renderOrder=.2;o.count=0;scene.add(o);return o});treeAt")
_K("touch||weak?2200:4200","touch||weak?1500:4200")
_K("touch||weak?20:32,MX","touch||weak?17:32,MX")
_K("touch||weak?24:38;let bud","touch||weak?18:38;let bud")
_K("L.onBeforeCompile=s=>{f0(s);s.uniforms.nT","L.onBeforeCompile=s=>{f0(s);if(touch)return;s.uniforms.nT")
# the effects are weighed on the loading screen, not in the street: switching later means preparing the whole city again on the move
_K("if(FXQ.can&&FXQ.m==='fast')POST.on=false;","if(FXQ.can&&FXQ.m==='fast')POST.on=false;try{if(touch&&FXQ.m==='auto'&&+localStorage.fxoff>Date.now()-6048e5)POST.on=false}catch{}const fxNo=()=>{try{localStorage.fxoff=Date.now()}catch{}};")
_K("if(!Q.sw){Q.sw=1;ripe(scene).then(()=>{","if(!Q.sw){Q.sw=1;fxNo();ripe(scene,null,touch?1:3).then(()=>{")
_K("for(let i=0;i<3;i++){ren.shadowMap.needsUpdate=true;draw();await wait(0)}","""for(let i=0;i<3;i++){ren.shadowMap.needsUpdate=true;draw();await wait(0)}
 if(touch&&POST.on&&FXQ.m==='auto'){say('מתאים את התמונה לטלפון…');const gl=ren.getContext(),b4=new Uint8Array(4),B=()=>{const a=[];for(let i=0;i<7;i++){const t=performance.now();draw();gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,b4);a.push(performance.now()-t)}return a.sort((x,y)=>x-y)[3]};B();await wait(0);let m=B();const m0=m;if(m>21&&dpr>1.25){dpr=PQ.b=1.25;PQ.cap=1;ren.setPixelRatio(dpr);size();B();await wait(0);m=B()}if(m>21){POST.on=false;fxNo();await Promise.race([ripe(scene,null,6),wait(40000)]);if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}paint(true);draw()}window.__fxms=m0.toFixed(1)+'>'+m.toFixed(1)}""")
