# 10.1: what his phone showed on the first evening of 10.0
# ---- the light of a street lamp lies on the ground: it is drawn before the cars and the people, never over their wheels and shoes
_K("mPool=new THREE.MeshBasicMaterial({map:glow,transparent:true,","mPool=new THREE.MeshBasicMaterial({map:glow,color:0xbcb5a6,transparent:false,")
_K("const b=new THREE.InstancedMesh(poolG,mPool,n),p=[],M4=new THREE.Matrix4;","const b=new THREE.InstancedMesh(poolG,mPool,n),p=[],M4=new THREE.Matrix4;b.renderOrder=.4;")
_K("pm.frustumCulled=false;pm.renderOrder=2;","pm.frustumCulled=false;pm.renderOrder=.4;")
_K("pl.frustumCulled=false;scene.add(pl);HWP=pl","pl.frustumCulled=false;pl.renderOrder=.4;scene.add(pl);HWP=pl")
_K("if(b.n)keep(b.mesh(mBand),1)}yield;","if(b.n)keep(b.mesh(mBand),.2)}yield;")
_K("const m=T.gb.mesh(mBand);m.renderOrder=1;","const m=T.gb.mesh(mBand);m.renderOrder=.2;")
_K("x.count=0;x.frustumCulled=false;x.castShadow=cast&&(!q||!!v.hi);","x.count=0;x.renderOrder=.6;x.frustumCulled=false;x.castShadow=cast&&(!q||!!v.hi);")
_K("o.userData.ped=1;o.count=0;","o.userData.ped=1;o.renderOrder=.6;o.count=0;")
# ---- parked cars: the nearest ones first, and what was decided about a car is decided once
_K("T.no=new Uint8Array((D.c||[]).length);(D.c||[]).forEach(([x,y,a],i)=>{const X=ox+x/10,Z=oz-y/10,c=Math.cos(a/100),s=-Math.sin(a/100);","const was=T.no;T.no=was||new Uint8Array((D.c||[]).length);(D.c||[]).forEach(([x,y,a],i)=>{const X=ox+x/10,Z=oz-y/10,c=Math.cos(a/100),s=-Math.sin(a/100);if(was){if(!was[i])add([4,X,Z,c,s,2.15,.88],X-2.2,Z-2.2,X+2.2,Z+2.2);return}")
_K("fleet(LITE>1?90:LITE?170:weak?260:700,true)","fleet(LITE>1?90:LITE?170:weak?420:700,true)")
i=s.index("function nearCars(){");j=s.index("\n parked.m.forEach((m,k)=>m.forEach(",i)
s=s[:i]+"""const NCL=[];function nearCars(){const R=drone?(LITE?260:weak?420:800):LITE>1?90:LITE?130:weak?170:300,n=new Array(18).fill(0),M4=new THREE.Matrix4,NR=touch?21:weak?20:34,hh=drone?st.h*st.h:0;let b=0,q=0;const put=(x,z,a,a2,k,c)=>{const d=(x-st.x)**2+(z-st.z)**2;if(d>R*R)return;const e=NCL[q]||(NCL[q]=[0,0,0,0,0,0,0]);q++;e[0]=d;e[1]=x;e[2]=z;e[3]=a;e[4]=a2;e[5]=k;e[6]=c};
 for(const c of CAR?.LEFT||[])put(c.x,c.z,c.a,c.a,c.k,c.c);
 if(st.mode!=='intro')for(const T of TILES.values())if(T.D&&T.d<R&&(OB.no(T)||!loaded))for(let ci=0,no=OB.no(T);ci<T.D.c.length;ci++){if(no&&no[ci])continue;const [x,y,a]=T.D.c[ci],h=Math.abs(x*7+y*3);put(T.i*S+x/10,-T.j*S-y/10,a/100+(h%2?Math.PI:0),a/100,TYP[h%8],paints[(h>>3)%paints.length])}
 NCL.length=q;NCL.sort((a,b)=>a[0]-b[0]);
 for(const [d2,x,z,a,a2,k,c] of NCL){const cd=Math.sqrt(d2+hh);let lo=!drone&&cd<NR&&n[k*3]<60?0:cd<CFAR?1:2;if(n[k*3+lo]>=parked.m[k][lo].instanceMatrix.count)lo=2;const m=parked.m[k][lo],i=n[k*3+lo];if(i>=m.instanceMatrix.count||b>=parked.b.instanceMatrix.count)continue;n[k*3+lo]++;lie(M4,x,z,a);m.setMatrixAt(i,M4);m.setColorAt(i,C.set(c));parked.b.setMatrixAt(b++,lie(M4,x,z,a2,vehicles[k].len*1.16,.03,2.3))}"""+s[j:]
# ---- house numbers: only on a wall that was measured for them; on a shop they sit at the end of its board
_K("geo=new THREE.PlaneGeometry(.74,.52),pool=[]","geo=new THREE.PlaneGeometry(.52,.365),pool=[]")
_K("{const w=HPN.MV.get(k);if(w){m.position.set(w[0],w[2]+(q?q[4]:0),w[1]);m.rotation.y=w[3]}}m.visible=true}","{const w=HPN.MV.get(k);if(!w){m.visible=false;continue}m.position.set(w[0],w[2]+(q?q[4]*.7:0),w[1]);m.rotation.y=w[3];const f=onBoard(w[0],w[1],Math.sin(w[3]),Math.cos(w[3]));if(f===0){m.visible=false;continue}if(f){m.position.set(f[0],f[1]+(q?q[4]*.3:0),f[2]);m.rotation.y=f[3]}}m.visible=true}")
_K("const SHZ=[];\nfunction shopFront(","""const SHZ=[],BRD=new Map;
// a number that would hang in or behind a shop window: where it goes on the board over it, 0 if there is no board, null if no shop is in the way
const onBoard=(x,z,nx,nz)=>{for(const b of BRD.values()){const dx=x-b[0],dz=z-b[1],o=dx*b[2]+dz*b[3],u=dx*b[3]-dz*b[2];if(Math.abs(o)<2.2&&Math.abs(u)<b[4]/2+.35&&b[2]*nx+b[3]*nz>.7){if(!b[7])return 0;const v=(u<0?-1:1)*(b[4]/2-.34);return[b[0]+b[3]*v+b[2]*b[6],b[5],b[1]-b[2]*v+b[3]*b[6],Math.atan2(b[2],b[3])]}}return null};
function shopFront(""")
_K("const sd=r()<.5?-1:1,du=sd*(w/2-.78)","BRD.set(name+Math.round(x)+','+Math.round(z),[x,z,n[0],n[1],w,y+(3.02+top)/2,s.k==='w'?.14:.25,!(arc&&arc[1])]);const sd=r()<.5?-1:1,du=sd*(w/2-.78)")
_K("y=H(x0+f[0],z0+f[1])+(SHZ.some(q=>{const dx=x0-q[0],dz=z0-q[1];return Math.abs(dx*q[2]+dz*q[3])<1.8&&Math.abs(dx*q[3]-dz*q[2])<q[4]/2+.4&&q[2]*f[0]+q[3]*f[1]>.7})?4.85:2.05);","y=H(x0+f[0],z0+f[1])+1.85;if(SHZ.some(q=>{const dx=x0-q[0],dz=z0-q[1];return Math.abs(dx*q[2]+dz*q[3])<1.8&&Math.abs(dx*q[3]-dz*q[2])<q[4]/2+.4&&q[2]*f[0]+q[3]*f[1]>.7}))continue;")
# ---- a shop from afar: a room is seen through its glass, drawn by the glass itself, so nothing changes when the real room opens
_K("REG=new Map,US={b:","REG=new Map,US={e:{value:1},b:")
_K("if(MB)MB.color.setScalar(1.15/e);","US.e.value=1.15/e;if(MB)MB.color.setScalar(1.15/e);")
_K("mGlass.onBeforeCompile=s=>{s.uniforms.night=U.night;","mGlass.onBeforeCompile=s=>{s.uniforms.night=U.night;if(!LITE)s.uniforms.shE=RM.US.e;")
_K("s.fragmentShader='uniform float night;varying vec3 gT,gP;\\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>\n float gCur=0.;","s.fragmentShader='uniform float night;varying vec3 gT,gP;\\n'+(LITE?'':'uniform float shE;\\n')+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>\n float gCur=0.,shK=0.;vec3 shR=vec3(0.);")
_K("gCur=cu;}}}`)","""gCur=cu;${LITE?'':`
  shK=step(.885,gT.z)*step(gT.z,.965)*step(1.45,ht);if(shK>.5){vec3 T=normalize(U),N=normalize(cross(U,V)),rd=normalize(vSh-cameraPosition);if(dot(rd,N)>0.)N=-N;float dz=max(.03,-dot(rd,N)),dx=dot(rd,T),dy=rd.y,py=gT.y*ht+(ht>2.6?.1:ht<1.7?1.02:ht>2.3?.45:.16),px=dot(gP-floor(O/18.+.5)*18.,T),t0=4.6/dz,tf=dy<-.001?-py/dy:1e6,tc=dy>.001?(max(2.95,ht+.2)-py)/dy:1e6,t=min(t0,min(tf,tc)),z=t*dz,x=px+dx*t,y=py+dy*t;vec3 c;
   if(t==tf)c=mix(vec3(.72,.69,.64),vec3(.65,.62,.57),mod(floor(x/.62)+floor(z/.62),2.));
   else if(t==tc){c=vec3(.78,.77,.74);vec2 q=abs(fract(vec2(x/2.4,z/2.3))-.5);if(q.x<.125&&q.y<.13)c=vec3(1.02);}
   else{c=vec3(.80,.77,.71);if(y<2.1){float r=floor(y/.42),yy=fract(y/.42),rn=floor(x/.52+r*.37),h=fract(sin(rn*12.9+r*78.2)*43758.5);c=vec3(.78,.77,.75);if(yy>.07&&yy<.62+.25*fract(h*7.)){c=mix(vec3(.74,.70,.64),.5+.5*cos(6.2832*(h+vec3(0.,.28,.56))),.55)*.74*(.86+.14*step(.14,fract(x/.17)));}}}
   c=mix(vec3(.60,.56,.51),c,fd);shR=c*c*(.55+.6*exp(-z*.12));diffuseColor.rgb=vec3(.012);}`}}}}`)""")
_K("(.75+.35*gCur);')};","(.75+.35*gCur);'+(LITE?'':'if(shK>.5)totalEmissiveRadiance=shR*shE;'))};")
_K("else{door(du);pane(a0,a1);if(!few){const pal=","else{if(big&&!LITE){pane(-1.25,1.25,.16,2.86);B(0,.12,2.5,.04,2.34,2.42,fr);B(0,.12,.06,.04,.16,2.34,fr);pane(-W/2,-1.3);pane(1.3,W/2)}else{door(du);pane(a0,a1)}if(!few&&LITE){const pal=")
_K("Q(g,0,W-.1,.1,2.9,.095,'#2a2724');door(du,.9);const pal=s.crates?FR:SW;if(!s.q)goods(","LITE?Q(g,0,W-.1,.1,2.9,.095,'#2a2724'):Q(gl,0,W-.1,.1,2.9,.095,glass,lit);door(du,.9);const pal=s.crates?FR:SW;if(!s.q&&LITE)goods(")
_K("door(du,.94);Q(g,(a0+a1)/2,a1-a0,1.02,2.62,.1,'#2b2521');","door(du,.94);LITE?Q(g,(a0+a1)/2,a1-a0,1.02,2.62,.1,'#2b2521'):Q(gl,(a0+a1)/2,a1-a0,1.02,2.62,.1,glass,lit);")
_K("if(!s.q)goods(a0+.1,a1-.1,.105,1.12,1.95,2,TR,.34);","if(!s.q&&LITE)goods(a0+.1,a1-.1,.105,1.12,1.95,2,TR,.34);")
# ---- the curtain over a far jump is a picture with the name of the place
_K("e.id='veil';e.innerHTML='<i></i>';document.body.append(e)}","e.id='veil';const k=document.getElementById('intro').dataset.k||'d';e.dataset.k=k;e.innerHTML=`<s style=\"background-image:url(real/opsky_${k}.webp)\"></s><img alt=\"\" src=\"real/open_${k}.webp\"><b></b><p></p><i></i>`;document.body.append(e)}e.children[3].textContent=(hoodOf(st.x,st.z)||'ראש העין').replace(/^ליד /,'');")
# ---- the low building beside Nitsba Center wore the walls of the four storeys: walls of 16 m round a roof at 4 m
_K("nit=sty===6,","nit=sty===6&&fl>2,")
_K("window.__t={RM,","window.__t={building,Buf,queue40,CAR,RM,")
# a wall that stands back from the measured place (a wing, a set-back floor): the number goes to the nearest clear piece of a wall that faces the same way
_K("const MV=new Map,ver={v:0};const fit=","const MV=new Map,MF=new Map,ver={v:0},far_=(e,F0,oc,slot)=>{if(e.l<1.3)return;for(const k of all(e.m[0],e.m[1],e.l/2+6)){if(MV.has(k)||S1.get(k)===0)continue;const x=hp[k]/10,z=-hp[k+1]/10,a=hp[k+2]/100;if(Math.sin(a)*e.n[0]+Math.cos(a)*e.n[1]<.6)continue;const X=x-e.a[0],Z=z-e.a[1],u=X*e.t[0]+Z*e.t[1],d=X*e.n[0]+Z*e.n[1];if(d<-1.5||d>6||u<-4||u>e.l+4)continue;const c=Math.max(.55,Math.min(e.l-.55,u)),s=Math.abs(d)+Math.abs(u-c),o=MF.get(k);if(o&&o[4]<=s)continue;let w=null,y=1.72;const dr=oc.door;for(const [t0,y0] of dr!==undefined?[[dr+1.2,1.72],[dr-1.2,1.72],[c,1.72],[c,2.3]]:[[c,1.72],[c,2.3]]){w=slot(t0,.84,y0-.03,y0+.55,dr!==undefined&&t0!==c?.5:1.6);if(w!==null){y=y0;break}}if(w===null)continue;const P=[e.a[0]+e.t[0]*w+e.n[0]*.07,e.a[1]+e.t[1]*w+e.n[1]*.07];let hit=0;for(const [j,q] of MF)if(j!==k&&Math.hypot(q[0]-P[0],q[1]-P[1])<.7){hit=1;break}if(hit)continue;MF.set(k,[P[0],P[1],F0+y+.26,Math.atan2(e.n[0],e.n[1]),s]);ver.v++}};const fit=")
_K("ver.v++}};\n return{all,at:k=>S1.get(k),n:S1.size,MV,ver,fit}","ver.v++}far_(e,F0,oc,slot)};\n return{all,at:k=>S1.get(k),n:S1.size,MV,MF,ver,fit}")
_K("const w=HPN.MV.get(k);if(!w){","const w=HPN.MV.get(k)||HPN.MF.get(k);if(!w){")
# a door above the ground: steps go down from its landing, not a block
_K("g.box(at(u,0),t,n,1.9,1.2,Math.min(-.05,H(q[0],q[1])-F0-.2),.13,'#d8ccb8',STONE,1.75)}","const gy=H(q[0],q[1])-F0;g.box(at(u,0),t,n,1.9,1.2,Math.min(-.05,gy-.2),.13,'#d8ccb8',STONE,1.75);const ns=Math.min(9,Math.ceil((.13-gy)/.172)-1);if(ns>0&&gy<-.1){const sh_=(.13-gy)/(ns+1);for(let j=0;j<ns;j++)g.box(at(u,1.2+j*.3),t,n,1.6,.3,gy-.5,.13-sh_*(j+1),j%2?'#d2c6b1':'#dcd0bc',STONE,1.75,false)}}")
