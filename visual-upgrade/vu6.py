# visual-upgrade, stage 4: solid things are solid. One picture of what stands where, made from the very shapes that are drawn: floors, walls, hedges, steps, yards one above the other
_K("o.userData.bb=[x0,y0,z0,x1,y1,z1];return o}}","o.userData.bb=[x0,y0,z0,x1,y1,z1];if(!LITE&&(m===mCity||m===mPlain||m===mGlass||m===mGround||m===mLand||m===mWalk||m===mKerb))o.userData.nv={P,ix:g.index.array,f:m===mGround||m===mLand||m===mWalk};return o}}")
_K("const mk=(b,m,cast)=>{if(!b.n)return;const x=b.mesh(m);x.castShadow=cast;","const mk=(b,m,cast)=>{if(!b.n)return;const x=b.mesh(m);if(!hi)delete x.userData.nv;x.castShadow=cast;")
_K("x.userData={own:1,front:1,cell:1,big,","x.userData={own:1,front:1,cell:1,big,nv:o.userData.nv&&{P:o.userData.nv.P,ix,f:false},")
_K("let dirty=true;const shade=()=>dirty=true;","""const NAV=(()=>{if(LITE)return null;const C=.2,N=64,W=C*N,K=new Map,STEP=.48,BODY=1.62;let src=[],sT=0,ver=0;
 const holed=(x,z)=>{for(let i=0;i<9;i++){const b=HOL.b[i],e=HOL.s[i];if(e.x===e.z)continue;const dx=x-b.x,dz=z-b.y,qx=dx*b.z-dz*b.w,qz=dx*b.w+dz*b.z;if(qx>e.x&&qx<e.z&&qz>e.y&&qz<e.w)return true}return false};
 const clip=(A,n,ax,v,s,O)=>{let m=0;for(let i=0,j=n-1;i<n;j=i++){const a=(A[j*3+ax]-v)*s,b=(A[i*3+ax]-v)*s;if((a>=0)!==(b>=0)){const t=a/(a-b);for(let e=0;e<3;e++)O[m*3+e]=A[j*3+e]+(A[i*3+e]-A[j*3+e])*t;m++}if(b>=0){for(let e=0;e<3;e++)O[m*3+e]=A[i*3+e];m++}}return m};
 const T0=new Float64Array(30),T1=new Float64Array(30),T2=new Float64Array(30),T3=new Float64Array(30),T4=new Float64Array(30);
 const put=(c,k,a,b)=>{let L=c[k];if(!L){c[k]=[a,b];return}for(let i=0;i<L.length;i+=2)if(a<=L[i+1]+.04&&b>=L[i]-.04){a=Math.min(a,L[i]);b=Math.max(b,L[i+1]);L.splice(i,2);i=-2}L.push(a,b)};
 let tick=0,cur=null;function* build(ci,cj){const c=new Array(N*N),x0=ci*W,z0=cj*W,x1=x0+W,z1=z0+W,gy=H(x0+W/2,z0+W/2);
  for(const o of src){const b=o.userData.bb;if(!o.parent||b[0]>x1||b[3]<x0||b[2]>z1||b[5]<z0)continue;const {P,ix}=o.userData.nv,R=o.scale.x/32767,px=o.position.x,py=o.position.y,pz=o.position.z;for(let i=0;i<ix.length;i+=3){if(!(++tick&1023))yield;let ax=1e9,bx=-1e9,az=1e9,bz=-1e9,ay=1e9;for(let e=0;e<3;e++){const v=ix[i+e]*4,X=px+P[v]*R,Y=py+P[v+1]*R,Z=pz+P[v+2]*R;T0[e*3]=X;T0[e*3+1]=Y;T0[e*3+2]=Z;if(X<ax)ax=X;if(X>bx)bx=X;if(Z<az)az=Z;if(Z>bz)bz=Z;if(Y<ay)ay=Y}if(ax>x1||bx<x0||az>z1||bz<z0||ay>gy+16)continue;
    const j0=Math.max(0,Math.floor((az-z0)/C)),j1=Math.min(N-1,Math.floor((bz-z0)/C));for(let j=j0;j<=j1;j++){let n=clip(T0,3,2,z0+j*C,1,T1);n=clip(T1,n,2,z0+(j+1)*C,-1,T2);if(n<2)continue;let l=1e9,r=-1e9;for(let e=0;e<n;e++){const X=T2[e*3];if(X<l)l=X;if(X>r)r=X}const i0=Math.max(0,Math.floor((l-x0)/C)),i1=Math.min(N-1,Math.floor((r-x0)/C));for(let q=i0;q<=i1;q++){let m=clip(T2,n,0,x0+q*C,1,T3);m=clip(T3,m,0,x0+(q+1)*C,-1,T4);if(m<1)continue;let a=1e9,d=-1e9;for(let e=0;e<m;e++){const Y=T4[e*3+1];if(Y<a)a=Y;if(Y>d)d=Y}put(c,j*N+q,a,d)}}}}
  // bushes are soft to look at and still in the way
  const Tv=new Set;for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++){const T=TILES.get(Math.floor((x0+W/2+a*W)/S)+'_'+Math.floor(-(z0+W/2+b*W)/S));if(!T||Tv.has(T))continue;Tv.add(T);for(const [x,z,k,s,j,,y] of T.trees||[]){if(k<5||k>7)continue;const r=WID[k]*s*.30;if(x+r<x0||x-r>x1||z+r<z0||z-r>z1)continue;for(let v=Math.max(0,Math.floor((z-r-z0)/C));v<=Math.min(N-1,Math.floor((z+r-z0)/C));v++)for(let u=Math.max(0,Math.floor((x-r-x0)/C));u<=Math.min(N-1,Math.floor((x+r-x0)/C));u++)if(Math.hypot(x0+(u+.5)*C-x,z0+(v+.5)*C-z)<r)put(c,v*N+u,y-.2,y+HGT[k]*s*j*.8)}}
  return c}
 const at=(x,z)=>{const i=Math.floor(x/W),j=Math.floor(z/W),c=K.get(i+'_'+j);return c?c[Math.floor((z-j*W)/C)*N+Math.floor((x-i*W)/C)]||0:undefined};
 const base=(x,z)=>holed(x,z)?-1e9:H(x,z);
 // the floor under somebody whose feet are at y: the highest thing a step can reach; otherwise what lies below
 const floor=(x,z,y,st_=STEP)=>{const L=at(x,z);let up=-1e9,dn=-1e9;const t=v=>{if(v<=y+st_){if(v>up)up=v}};t(base(x,z));const l=lift(x,z);if(l&&Math.abs(H(x,z)+l-y)<.6)t(H(x,z)+l);if(L)for(let i=0;i<L.length;i+=2)t(L[i+1]);
  // feet that are below everything (a jump to higher ground) come up to the ground; nobody falls out of the city
  if(up<-1e8){up=base(x,z);if(up<-1e8){up=1e9;if(L)for(let i=0;i<L.length;i+=2)up=Math.min(up,L[i+1]);if(up>1e8)up=H(x,z)}}return up};
 const solid=(x,z,a,b,r=0)=>{if(!r){const L=at(x,z);if(L)for(let i=0;i<L.length;i+=2)if(L[i]<b&&L[i+1]>a)return L[i+1];return 0}for(let u=-1;u<=1;u++)for(let v=-1;v<=1;v++){const k=u&&v?.72:1,q=solid(x+u*r*k,z+v*r*k,a,b);if(q)return q}return 0};
 const free=(x,z,y,st_=STEP,r=.24)=>{if(at(x,z)===undefined)return null;const f=floor(x,z,y,st_);if(f<y-1.15)return false;if(base(x,z)>y+.9)return false;return !solid(x,z,f+.5,f+BODY,r)};
 const ready=(x,z)=>K.has(Math.floor(x/W)+'_'+Math.floor(z/W));
 const step=(x,z)=>{const n=performance.now();if(n>sT){sT=n+700;const s=scene.children.filter(o=>o.userData.nv&&o.visible);if(s.length!==src.length||s.some((o,i)=>o!==src[i])){const old=new Set(src),nw=new Set(s),ch=[...s.filter(o=>!old.has(o)),...src.filter(o=>!nw.has(o))];src=s;ver++;for(const k of [...K.keys()]){const [i,j]=k.split('_').map(Number);if(ch.some(o=>{const b=o.userData.bb;return b[0]<(i+1)*W&&b[3]>i*W&&b[2]<(j+1)*W&&b[5]>j*W}))K.delete(k)}}}
  const i=Math.floor(x/W),j=Math.floor(z/W);// a few thousandths of a second in every picture, so walking never halts for it
  if(cur&&(cur.v!==ver||Math.abs(cur.i-i)>2||Math.abs(cur.j-j)>2))cur=null;const lim_=ready(x,z)?3:7;while(performance.now()-n<lim_){if(!cur){for(const [a,b] of RING){const k=(i+a)+'_'+(j+b);if(!K.has(k)){cur={k,i:i+a,j:j+b,v:ver,g:build(i+a,j+b)};break}}if(!cur)break}const q=cur.g.next();if(q.done){K.set(cur.k,q.value);cur=null}}if(K.size>90)for(const k of K.keys()){const [a,b]=k.split('_');if(Math.abs(a-i)>5||Math.abs(b-j)>5)K.delete(k)}};
 const RING=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)RING.push([a,b]);RING.sort((p,q)=>Math.hypot(...p)-Math.hypot(...q));
 // the nearest place where one can stand
 const nearest=(x,z,y,m=9)=>{for(let r=.2;r<m;r+=.25)for(let a=0;a<6.28;a+=.45/Math.max(.45,r)){const X=x+Math.cos(a)*r,Z=z+Math.sin(a)*r;if(!inside(X,Z)&&free(X,Z,y,.9))return[X,Z]}return null};
 // rooms with rules of their own keep them
 const own=()=>!!(UPT||EXP?.in||(PLC&&PLC.ground(st.x,st.z,st.g)!=null)||SHW?.on||HALL.on);
 return{K,at,floor,solid,free,step,nearest,own,ready,get src(){return src}}})();
let dirty=true;const shade=()=>dirty=true;""")
# ---- walking uses it
_K("HT=IC?CAR.block:(x,z)=>hit(x,z)||softAt(x,z)||ledge(x,z);","""NV=!IC&&!drone&&NAV&&!(WHO.on()&&WHO.fly())&&!NAV.own()&&NAV.ready(st.x,st.z);if(!drone&&NAV&&!NAV.own())NAV.step(st.x,st.z);if(NV){if(st.fy===undefined||Math.abs(st.fy-(st.g??st.fy))>3){const h=H(st.x,st.z)+lift(st.x,st.z);st.fy=NAV.floor(st.x,st.z,(st.g!==undefined&&Math.abs(st.g-h)<4?st.g:h)+.3)}if(NAV.free(st.x,st.z,st.fy,.9)===false){st.jam=(st.jam||0)+dt;if(st.jam>.25){st.jam=0;const q=NAV.nearest(st.x,st.z,st.fy);if(q){st.x=q[0];st.z=q[1];st.fy=NAV.floor(q[0],q[1],st.fy,.9)}}}else st.jam=0}else st.fy=undefined;
   const sup=st.vault>0?1.2:.48,HT=IC?CAR.block:NV?(x,z)=>{if(PLC){const r=PLC.hit(x,z,st.fy);if(r!==null)return r;if(PLC.ground(x,z,st.fy)!=null)return false}const f=NAV.free(x,z,st.fy,sup);if(f===false)return true;if(f===null)return hit(x,z);const e=OB.hit(x,z,.22,14);if(e&&!OB.hit(st.x,st.z,.2,14))return true;if(FUL?.hit(x,z)||EXP?.LT.hit(x,z)||SHW&&SHW.hit(x,z)||deckAt(x,z)===null&&WATP.some(P=>inPoly(P,x,z)))return true;return !!HWY?.hit(x,z,st.fy)}:(x,z)=>hit(x,z)||softAt(x,z)||ledge(x,z);""")
_K("if(drone||!HT(X,Z)){st.x=X;st.z=Z}else if(!HT(X,st.z))st.x=X;else if(!HT(st.x,Z))st.z=Z;else{let ok=0;","if(NV)st.fy=NAV.floor(st.x,st.z,st.fy,sup);if(drone||!HT(X,Z)){st.x=X;st.z=Z}else if(Math.abs(dx)>1e-5&&!HT(X,st.z))st.x=X;else if(Math.abs(dz)>1e-5&&!HT(st.x,Z))st.z=Z;else{let ok=0;")
_K("if(!drone&&!IC){const w=Math.hypot(st.vx,st.vz)*dt,m=Math.hypot(st.x-x0,st.z-z0);","""if(NV){st.vault=Math.max(0,(st.vault||0)-dt);st.fy=NAV.floor(st.x,st.z,st.fy,sup);const w=Math.hypot(st.vx,st.vz),m=Math.hypot(st.x-x0,st.z-z0);
    // a low wall can be climbed on purpose: keep walking into it
    st.push=w>1&&(any||dest)&&m<w*dt*.3?(st.push||0)+dt:0;if(st.push>.45){const a=st.vx/w,b=st.vz/w,X=st.x+a*.5,Z=st.z+b*.5,f=NAV.floor(X,Z,st.fy,1.2);if(f>st.fy+.4&&NAV.free(X,Z,st.fy,1.2)){st.vault=.7;st.hop=.5}st.push=0}st.vx=(st.x-x0)/Math.max(dt,1e-3)*.5+st.vx*.5;st.vz=(st.z-z0)/Math.max(dt,1e-3)*.5+st.vz*.5}
   else if(!drone&&!IC){const w=Math.hypot(st.vx,st.vz)*dt,m=Math.hypot(st.x-x0,st.z-z0);""")
_K("g=pg??H(st.x,st.z)+(drone?0:lift(st.x,st.z));","g=pg??(st.fy!==undefined&&!drone&&st.mode!=='tour'&&!(WHO.on()&&(WHO.fly()||WHO.k==='car'))?st.fy:H(st.x,st.z)+(drone?0:lift(st.x,st.z)));")
_K("function goTo(x,z,yaw){UPT=null;","function goTo(x,z,yaw){st.fy=undefined;UPT=null;")
# the near edge of the picture comes closer only beside a wall, so nothing is seen through it
_K("n=st.nr?.2:.5}","n=st.nr?.2:.5;if(NAV&&st.fy!==undefined)n=NAV.solid(st.x,st.z,st.fy+.9,st.fy+2,.62)?.1:.3}")
# the camera behind a figure stays on this side of walls
_K("let d=D;for(let t=.3;t<=D;t+=.15){","let d=D;const NC=NAV&&!W.fly()&&W.k!=='car'&&NAV.ready(st.x,st.z);if(NC){for(let t=.25;t<=D;t+=.12){const X=st.x+dx*t,Z=st.z+dz*t,Y=py+dy*t;if(NAV.solid(X,Z,Y-.12,Y+.14,.1)||Y<NAV.floor(X,Z,Y+.1,0)+.1){d=Math.max(.35,t-.22);break}}}else for(let t=.3;t<=D;t+=.15){")
_K("let up=0;if(!W.fly()){for(","let up=0;if(!W.fly()&&!NC){for(")
_K("W.floor(cam.position.x,cam.position.z,py)+.16);","NC?-1e9:W.floor(cam.position.x,cam.position.z,py)+.16);")
# ---- people keep to where there is room
_K("if(OB.hit(x,z,.26)||inside(x,z))return true;","if(OB.hit(x,z,.26)||inside(x,z))return true;if(NAV?.at(x,z)!==undefined&&NAV.solid(x,z,H(x,z)+lift(x,z)+.55,H(x,z)+lift(x,z)+1.7,.3))return true;")
_K("if(D<.7)continue;const i=n[w.a];","if(D<.7)continue;if(D<3600&&NAV?.at(x,z)!==undefined&&NAV.solid(x,z,H(x,z)+lift(x,z)+.6,H(x,z)+lift(x,z)+1.6,.12)){w.in=(w.in||0)+dt;if(w.in>.6&&!w.mate){w.in=0;put(w)}continue}w.in=0;const i=n[w.a];")
# ---- control: the left thumb walks in every direction, the right one looks; the stick turns the view only gently
_K("sd=k('KeyD')-k('KeyA')+joy.x*(drone?LK.on?.8:0:LK.on?.9:.4);","sd=k('KeyD')-k('KeyA')+joy.x*(drone?LK.on?.8:0:NAV?.92:LK.on?.9:.4);")
_K("(joy.x-Math.sign(joy.x)*.2)*(drone?1.45:1.65))","(joy.x-Math.sign(joy.x)*.2)*(drone?1.45:NAV?(joy.y<-.25?.75:0):1.65))")
_K("e=Math.min(1,dt*(any||dest?7:11));","e=Math.min(1,dt*(any||dest?NAV&&!drone?11:7:NAV&&!drone?16:11));")
_K("const m=1-Math.exp(-dt*20),X=LK.x*m","const m=1-Math.exp(-dt*(NAV?30:20)),X=LK.x*m")
_K("const k=(e.pointerType==='touch'?.0047:.0032)","const k=(e.pointerType==='touch'?NAV&&!drone?.0056:.0047:.0032)")
_K("dy=(e.clientY-y)*k*.62,","dy=(e.clientY-y)*k*(NAV&&!drone?.8:.62),")
_K("performance.now()-(LK.rel||0)>1400&&","performance.now()-(LK.rel||0)>(NAV?4500:1400)&&")
_K("(PB()-(WHO.on()?.2:0)-st.pitch)*Math.min(1,dt*.9)","(PB()-(WHO.on()?.2:0)-st.pitch)*Math.min(1,dt*(NAV?.5:.9))")
# ---- street name plates: on top of their pole and not cut by it
_K("put(n,x+Math.sin(r+e)*.03,gy+2.55,z+Math.cos(r+e)*.03,r+e,1.5);po.box([x,z-.03],[1,0],[0,1],.06,.06,0,2.75,'#8b9298')","put(n,x+Math.sin(r+e)*.022,gy+2.62,z+Math.cos(r+e)*.022,r+e,1.36);po.box([x,z-.03],[1,0],[0,1],.06,.06,0,2.495,'#8b9298');po.box([x-Math.sin(r)*.018,z-Math.cos(r)*.018],[Math.cos(r),-Math.sin(r)],[Math.sin(r),Math.cos(r)],1.36,.036,2.49,2.75,'#c9ced2')")
_K("let f=58;do{","let f=74;do{")
# ---- the whole of the trial street gets the new surfaces; outside it the red earth is only brown
_K("float heroW(vec2 p){","float heroS(vec2 p){vec2 t=(p-vec2(-150.,140.))/140.,e=smoothstep(vec2(0.),vec2(.03),t)*smoothstep(vec2(0.),vec2(.03),1.-t);return e.x*e.y*hK;}\nfloat heroW(vec2 p){")
_K("hWt=heroW(vHw.xz);","hWt=heroS(vHw.xz);")
_K("if(abs(L-11.)<.5){float gy=","${HERO.on?'if(abs(L-5.)<.5&&vColor.r>vColor.b*1.45){float ly=dot(q.rgb*vColor.rgb,vec3(.3,.6,.1));q.rgb=mix(q.rgb*vColor.rgb,vec3(1.28,.98,.74)*ly*1.15+.012,.8)/max(vColor.rgb,vec3(.05));}':''}if(abs(L-11.)<.5){float gy=")
# ---- one can get into a parked car, drive it, and leave it where one stops
_K("CAR=(()=>{const D={v:0,h:0,st:0,road:true,t:0};","CAR=(()=>{const D={v:0,h:0,st:0,road:true,t:0};let TAKE=null,CUR=null;const LEFT=[];")
_K("let b=0;if(st.mode!=='intro')for(const T of TILES.values())if(T.D&&T.d<R)","""let b=0;for(const c of CAR?.LEFT||[]){const cd=Math.hypot(c.x-st.x,c.z-st.z,drone?st.h:0);if(cd>R)continue;const k=c.k,lo=!drone&&cd<NR&&n[k*3]<60?0:cd<CFAR?1:2,m=parked.m[k][lo],i=n[k*3+lo];if(i>=m.instanceMatrix.count||b>=parked.b.instanceMatrix.count)continue;n[k*3+lo]++;lie(M4,c.x,c.z,c.a);m.setMatrixAt(i,M4);m.setColorAt(i,C.set(c.c));parked.b.setMatrixAt(b++,lie(M4,c.x,c.z,c.a,vehicles[k].len*1.16,.03,2.3))}if(st.mode!=='intro')for(const T of TILES.values())if(T.D&&T.d<R)""")
_K("ZOH?.load().then(z=>{if(!z||body!==g)return;","if(CUR){m.geometry=vehicles[CUR.k].hi;m.setColorAt(0,C.set(CUR.c));m.instanceColor.needsUpdate=true}else ZOH?.load().then(z=>{if(!z||body!==g||CUR)return;")
_K("const start=()=>{D.h=st.yaw;D.v=0;D.st=0;","""const dress=()=>{if(!body)return;for(const c of [...body.children])body.remove(c);if(CUR){const v=vehicles[CUR.k],m=new THREE.InstancedMesh(v.hi,v.go,1);m.setMatrixAt(0,new THREE.Matrix4);m.setColorAt(0,C.set(CUR.c));m.castShadow=true;m.frustumCulled=false;body.add(m)}else ZOH?.load().then(z=>{if(z&&!CUR&&body){z.position.set(0,0,0);z.rotation.set(0,0,0);body.add(z);shade()}});shade()};
 // the parked car beside one
 const beside=()=>{let b=null,m=2.9;const see=(x,z,o)=>{const d=Math.hypot(x-st.x,z-st.z);if(d<m){m=d;b=o()}};for(const c of LEFT)see(c.x,c.z,()=>({c}));if(ZOH?.G.parent===scene)see(ZOH.G.position.x,ZOH.G.position.z,()=>({z:1}));const T=TILES.get(Math.floor(st.x/S)+'_'+Math.floor(-st.z/S));const nb=T?.D?OB.no(T):null;if(T?.D)for(let i=0;i<T.D.c.length;i++){if(!nb||nb[i])continue;const [x,y,a]=T.D.c[i],X=T.i*S+x/10,Z=-T.j*S-y/10;see(X,Z,()=>{const h=Math.abs(x*7+y*3);return{T,i,x:X,z:Z,k:TYP[h%8],c:paints[(h>>3)%paints.length],a:a/100+(h%2?Math.PI:0)}})}return b};
 const enter=o=>{if(!o)return;if(o.z===1){const p=ZOH.G.position,a=ZOH.G.rotation.y;TAKE={x:p.x,z:p.z,h:Math.atan2(-Math.cos(a),Math.sin(a))};CUR=null;ZOH.away()}else{const c=o.c&&o.c.k!==undefined?o.c:o;if(o.T){o.T.no[o.i]=1;OB.drop(o.x,o.z)}else LEFT.splice(LEFT.indexOf(c),1);TAKE={x:c.x,z:c.z,h:Math.atan2(-Math.cos(c.a),Math.sin(c.a))};CUR={k:c.k,c:c.c}}carAt.set(1e9,0,0);WHO.set('car',true);dress();hint(touch?'אגודל למעלה גז, למטה בלם ורוורס, לצדדים היגוי':'חצים או WASD לנהיגה, רווח לצפצוף')};
 const leave=()=>{const h=D.h,x=st.x,z=st.z,a=Math.atan2(Math.cos(h),-Math.sin(h));WHO.set('me',true);if(CUR)LEFT.push({x,z,a,k:CUR.k,c:CUR.c});else if(ZOH)ZOH.stand(x,z,a);CUR=null;carAt.set(1e9,0,0);
  for(const s of [-1,1,0]){const X=x+(s?Math.cos(h)*1.55*s:Math.sin(h)*3.1),Z=z+(s?-Math.sin(h)*1.55*s:Math.cos(h)*3.1);if(!NAV||NAV.free(X,Z,st.g??H(X,Z),.9)!==false){st.x=X;st.z=Z;break}}st.vx=st.vz=0;st.yaw=h;st.fy=undefined};
 const PB2=document.createElement('button');PB2.id='getin';PB2.hidden=true;{const s=document.createElement('style');s.textContent='#getin{position:fixed;z-index:3;inset-inline:0;margin:auto;bottom:calc(126px + var(--b,0px));width:max-content;min-height:48px;padding:0 20px;border:0;border-radius:24px;background:#4db4ff;color:#08131f;font:600 16px Rubik,Arial,sans-serif;box-shadow:0 5px 20px #0008}#getin[hidden]{display:none}.menu #getin,.fol #getin{opacity:0;pointer-events:none}';document.head.append(s)}document.body.append(PB2);let near_=null,bt=0;PB2.onclick=()=>{if(WHO.k==='car')leave();else if(near_)enter(near_);PB2.hidden=true;bt=.4;$('gl').focus()};
 const offer=dt=>{if((bt-=dt)>0)return;bt=.25;const inC=WHO.k==='car'&&WHO.on(),ok=st.mode==='walk'&&!drone&&!NAV?.own()&&!HALL.on;near_=ok&&!inC&&WHO.k==='me'?beside():null;const t=ok&&inC?(Math.abs(D.v)<1.2?'לצאת מהרכב':''):near_?near_.z===1?'לנהוג בזוהר':'להיכנס לרכב':'';if(PB2.hidden!==!t)PB2.hidden=!t;if(t&&PB2.textContent!==t)PB2.textContent=t};
 const start=()=>{if(TAKE){st.x=TAKE.x;st.z=TAKE.z;D.h=st.yaw=TAKE.h;D.v=0;D.st=0;TAKE=null;st.g=undefined;last.set(1e9,0,0);if(DST)route();return}CUR=null;D.h=st.yaw;D.v=0;D.st=0;""")
_K("return{D,block,cnt,drive,","return{LEFT,enter,leave,beside,offer,D,block,cnt,drive,")
_K("return{lanes:()=>{if(!ready&&loaded)lanes()},","return{drop:(x,z)=>{for(const e of M.get(Math.floor(x/C)*65536+Math.floor(z/C))||[])if(e[0]===4&&Math.hypot(e[1]-x,e[2]-z)<.4)e[0]=0},lanes:()=>{if(!ready&&loaded)lanes()},")
_K("HWY?.step(Math.min(dt,.1));CAR?.ui(dt);","HWY?.step(Math.min(dt,.1));CAR?.ui(dt);CAR?.offer(dt);")
# somebody who left a car stands in its way like in that of any other
_K("const e=OB.hit(x,z,.22,14);if(e&&","for(const c of CAR?.LEFT||[]){const X=x-c.x,Z=z-c.z;if(Math.hypot(X,Z)<3){const u=Math.abs(X*Math.cos(c.a)-Z*Math.sin(c.a)),v=Math.abs(X*Math.sin(c.a)+Z*Math.cos(c.a));if(u<2.35&&v<1.12)return true}}const e=OB.hit(x,z,.22,14);if(e&&")
# ---- beside an aircraft: level with it, with sky, horizon and the land below
_K("st.yaw=o.h-Math.PI/2+.55;st.pitch=-.2}","st.yaw=o.h-Math.PI/2+.55;st.pitch=NAV?-.09:-.2;setZoom(1)}")
_K("window.__t={ZOH,","window.__t={NAV,ZOH,")

# ---- only paving and asphalt mirror when wet; lawns, earth and roofs do not
_K("float F=mix(.03,.09,pd)+.91*pow(1.-max(0.,dot(-v,rn)),4.);","float F=mix(.03,.09,pd)+.91*pow(1.-max(0.,dot(-v,rn)),4.);{float hi=max(c.r,max(c.g,c.b)),lo=min(c.r,min(c.g,c.b)),gr=(c.g-max(c.r,c.b))/max(hi,.004),br=(c.r-c.b)/max(hi,.004);F*=(1.-smoothstep(.04,.16,gr))*(1.-smoothstep(.42,.62,br));}")
_K("document.head.append(s)}document.body.append(PB2);","s.textContent+='.fol #zoom{display:none}';document.head.append(s)}document.body.append(PB2);")
# the haze round an aircraft is set for its height at once, and closes before the picture of the land ends
_K("if(SKYG.up&&FOL?.hex){const k=1-WX.fog*.8;scene.fog.near=9000*k;scene.fog.far=46000*k;return}","if(SKYG.up&&FOL?.hex){const k=1-WX.fog*.8,f=Math.max(15000,Math.min(46000,(39500-Math.max(Math.abs(cam.position.x),Math.abs(cam.position.z)))*.9));scene.fog.near=f*.2*k;scene.fog.far=f*k;return}")
_K("on(v){vis=v;if(m)m.visible=v}","on(v){const c=vis!==v;vis=v;if(m)m.visible=v;if(c||v)fogRange()}")
# ---- signs are lit by the hour that it is, not by the hour when they were made
_K("emissiveIntensity:now==='night'?.35:.05}));m.userData={own:1,tex:tx};","emissiveIntensity:.04}));m.onBeforeRender=function(){this.material.emissiveIntensity=.03+.24*U.night.value};m.userData={own:1,tex:tx};")
# ---- people go round a corner; they used to leap two metres across it
_K("function along(e,d,s,o){","const AW1=[0,0,0,0],AW2=[0,0,0,0];function alongW(e,d,s,o){along(e,d,s,o);along(e,d,Math.max(0,s-3),AW1);along(e,d,Math.min(e.L,s+3),AW2);const X=AW2[0]-AW1[0],Z=AW2[1]-AW1[1],l=Math.hypot(X,Z);if(l>.5){o[2]=X/l;o[3]=Z/l}return o}\nfunction along(e,d,s,o){")
_K("along(w.e,w.d,s,wq)","alongW(w.e,w.d,s,wq)")
_K("if(!w.e)continue;along(w.e,w.d,w.s,tq);","if(!w.e)continue;alongW(w.e,w.d,w.s,tq);")

_K("const S2=P.map(v=>[v.x,v.y]),","const S2=P.map(v=>[v.x,v.y]);WATP.push(S2);const ")
_K("let PLTF=null,","const WATP=[];let PLTF=null,")
# a post in the way is walked round, not into
_K("let dx=st.vx*dt,dz=st.vz*dt;","let dx=st.vx*dt,dz=st.vz*dt;if(NV&&(any||dest)){const w=Math.hypot(st.vx,st.vz),a=w>.2?st.vx/w:0,b=w>.2?st.vz/w:0;if(!st.side&&st.push>.1&&st.push<.4&&(a||b)){const L=Math.hypot(st.wx||a,st.wz||b)||1,A=(st.wx||a)/L,B=(st.wz||b)/L;for(let o=.2;o<1.15&&!st.side;o+=.15)for(const s of [1,-1])if(!HT(st.x-B*o*s,st.z+A*o*s)&&!HT(st.x-B*o*s+A*.55,st.z+A*o*s+B*.55)){st.side={x:-B*s,z:A*s,l:o+.08};break}}if(st.side){const v=Math.min(st.side.l,3.2*dt);dx=st.side.x*v;dz=st.side.z*v;st.side.l-=v;if(st.side.l<.01)st.side=null}}else st.side=null;if(NV&&!st.side&&st.push<.03){st.wx=st.vx;st.wz=st.vz}")
# ---- the picture itself says what is paving: earth, grass and walls never mirror
_K("ln:{value:0}};\nif(HERO.on)","ln:{value:0},am:{value:0}};\nif(HERO.on)")
_K("vec3 hNw;float hWt,hRo;'+PUD:'')","uniform float sM;vec3 hNw;float hWt,hRo;'+PUD:'')")
_K(" s.fragmentShader='precision highp sampler2DArray;'+(HERO.on?"," s.uniforms.sM=HERO.am;s.fragmentShader='precision highp sampler2DArray;'+(HERO.on?")
_K(" .replace('#include <map_fragment>',`float L=floor(vT.z+.5);"," .replace('#include <opaque_fragment>',HERO.on?`#include <opaque_fragment>\\n#ifdef OPAQUE\\nif(sM>.5&&L>2.5)gl_FragColor.a=.4;\\n#endif`:'#include <opaque_fragment>').replace('#include <map_fragment>',`float L=floor(vT.z+.5);")
_K("ren.setRenderTarget(k.rt);ren.render(scene,cam);","ren.setRenderTarget(k.rt);HERO.am.value=1;ren.render(scene,cam);HERO.am.value=0;")
_K("if(wt>.02&&z<75.){","if(wt>.02&&z<75.&&texture2D(m,u).a>.85){")
# the wet evening belongs to its scene: another hour, and the ground dries
_K("HERO.wet=k==='zohar'?1:0;","HERO.wet=k==='zohar'?1:0;HERO.h0=null;")
_K("const step=dt=>{const n=U.night.value,on=n>.03;","const step=dt=>{if(HERO.wet){HERO.h0??=clockH;if(Math.abs(clockH-HERO.h0)>.8)HERO.wet=0}const n=U.night.value,on=n>.03;")
_K("{scn=k;if(ZOH&&","{if(k==='zohar'&&!ZOH){hint('הסצנה הזאת לא זמינה במכשיר הזה');return}scn=k;if(ZOH&&")
