# 6.3: the sky stays at every height, a sharper picture, quieter lamps, few words on the screen, fences one climbs over and not through
def _K(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# sky: drawn at the very back, whatever the near plane is
_K("gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);}',\n fragmentShader:'varying vec3 d;uniform sampler2D m,m2;","vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=vec4(p.xy,p.w*.9999,p.w);}',\n fragmentShader:'varying vec3 d;uniform sampler2D m,m2;")
_K("if(h.z>.9){float w=min(pw*n*1.25,.2)","if(h.z>.93){float w=min(pw*n*.95,.13)")
_K("*(1.-smoothstep(.10,.45,l))*.55*nt","*(1.-smoothstep(.10,.45,l))*.42*nt")
_K("q=mix(h,q,smoothstep(-.002,.03+fg*.7,v.y)*(1.-fg*.55))","q=mix(h,q,smoothstep(-.004,.15+fg*.6,v.y)*(1.-fg*.55))")
# lamps: small points that do not cover what they light
_K("gl_PointSize=clamp(px*(q<1.?7.5:4.6)/max(1.,d),q<1.?2.6:1.7,20.)","gl_PointSize=clamp(px*(q<1.?4.4:2.2)/max(1.,d),px*(q<1.?.0024:.0017),px*(q<1.?.0095:.0042))")
_K("*(q<1.?1.:.55);","*(q<1.?.72:.34);")
_K("mPool.opacity=mixn(.15,1,nf)*","mPool.opacity=mixn(.1,.6,nf)*")
# sharpness: pixels are only given up where that really makes it faster; a change waits for the next frame and is made just before it is drawn (6.4)
_K("dpr=Math.min(devicePixelRatio,weak?1:touch?1.25:1.5)","dpr=Math.min(devicePixelRatio,weak?1:touch?(LITE?1.15:1.35):1.5)")
a=s.index(" if(!jobs.length)slow=slow*.95+Math.min(raw,.3)*.05;");b=s.index("\n",a)
s=s[:a]+" pace(raw);"+s[b:]
_K("function frame(t){","""const PQ={b:dpr,lo:Math.min(devicePixelRatio,weak?.75:LITE>1?.8:LITE?.9:1),hi:Math.min(devicePixelRatio,LITE>1?1.1:LITE?1.3:1.75),T:[],still:0,sk:30,d:null,want:0};
function pace(raw){if(jobs.length||st.mode==='intro'||document.hidden||HALL.on||raw>.6)return;const Q=PQ,set=v=>{Q.want=v;Q.T.length=0;Q.sk=30},c=cam,mv=Math.hypot(c.position.x-(Q.x??0),c.position.y-(Q.y??0),c.position.z-(Q.z??0))+(Math.abs(c.rotation.y-(Q.a??0))+Math.abs(c.rotation.x-(Q.e??0)))*4>.03;Q.x=c.position.x;Q.y=c.position.y;Q.z=c.position.z;Q.a=c.rotation.y;Q.e=c.rotation.x;
 Q.still=mv?0:Q.still+raw;
 if(Q.sk>0){Q.sk--;return}
 Q.T.push(raw);if(Q.T.length<50)return;const m=Q.T.sort((a,b)=>a-b)[25];Q.T.length=0;
 const less=()=>{Q.d=null;if(tier<2){tier++;if(tier>1){sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null}last.set(1e9,0,0);treeAt.set(1e9,0,0)}};
 if(m>.040){if(POST.on){POST.on=false;if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}paint(true);Q.sk=6}
  else if(Q.d&&m>Q.d.m*.92){Q.b=Q.lo=Q.d.p;less();set(Q.b)}      // fewer pixels had not helped: they come back, and the detailed range shrinks
  else if(Q.b>Q.lo+.02){Q.d={p:Q.b,m};if(Q.r)Q.cap=1;Q.b=Math.max(Q.lo,Q.b*.86);set(Q.b)}else less()}
 else{Q.d=null;if(m<.022&&!Q.cap&&Q.b<Q.hi-.02){Q.r=1;Q.b=Q.hi;set(Q.b)}}}
function frame(t){""")
# names from above: a few, near the middle of the screen, by height
_K("const lab=new V;","const lab=new V,CAPN={1:6,2:2,3:5,4:4,5:2,6:3,7:3,8:2};")
a=s.index("for(const t of foot?LIVE.tags:named?LIVE.tags.concat(TAGS):LIVE.tags){");b=s.index("\n",a)
s=s[:a]+"""const C=[],cn={},on=new Set(LB._on||[]);for(const t of foot?LIVE.tags:named?LIVE.tags.concat(TAGS):LIVE.tags){if(st.mode==='intro'&&t.r!==1)continue;const D=Math.hypot(t.x-cam.position.x,t.z-cam.position.z),r=t.r,k=on.has(t)?1.12:1;
   if(r===7?t.D>30000:r===6?D>(foot?90:300+alt*1.6)||DAY.on&&(alt>420||D>900):r===1?alt*k<150&&st.mode!=='intro'||D>4200:r===3?alt>520*k||D>220+alt*2.2:r===2?alt<60||alt>520*k||D>400+alt*1.6:r===4?alt>95*k||D>70+alt*1.5:r===5?alt>240*k||D>120+alt*1.5:alt>85*k||D>80+alt*1.4)continue;
   lab.set(t.x,t.y,t.z).project(cam);if(lab.z>1||Math.abs(lab.x)>.94||Math.abs(lab.y)>.93)continue;const e=Math.hypot(lab.x*Math.min(1,w/h),lab.y*Math.min(1,h/w));if((r===2||r===5||r===8)&&e>.5)continue;C.push([(r===7?-3:r===6?-2:r===1?-1:r===3?.1:r===4?.12:.3)+e*(on.has(t)?.7:1),t,(lab.x+1)/2*w,(1-lab.y)/2*h])}
  C.sort((a,b)=>a[0]-b[0]);for(const [,t,X,Y] of C){const r=t.r;if((cn[r]||0)>=(CAPN[r]||3)||tags.length>=pin.length)continue;if(r===3&&tags.some(q=>q.n===t.n))continue;const W=t.n.length*(r===1?11:8)+(r===1?46:34),Hh=r===1?64:r===7||r===6?28:44;if(used.some(u=>Math.abs(u[0]-X)<(u[2]+W)/2&&Math.abs(u[1]-Y)<(u[3]+Hh)/2))continue;used.push([X,Y,W,Hh]);cn[r]=(cn[r]||0)+1;tags.push(t)}
  // a name keeps its place in the row, so nothing jumps
  LB._on=tags.slice();{const row=Array(pin.length).fill(null),left=[];for(const t of tags){const i=pin.findIndex((e,j)=>e._t===t&&!row[j]&&!e.hidden);i<0?left.push(t):row[i]=t}for(const t of left)row[row.indexOf(null)]=t;tags=row}"""+s[b:]
_K("tags.forEach((t,i)=>{lab.set(t.x,t.y,t.z)","tags.forEach((t,i)=>{if(!t)return;lab.set(t.x,t.y,t.z)")
_K("if(tags.length||!LB.hidden){tags=[];LB.hidden=true}","if(tags.length||!LB.hidden){tags=[];LB._on=null;for(const e of pin){e.hidden=true;e._t=null}LB.hidden=true}")
# the ring in the middle shows for a moment while one moves; the button below lands there, the sign says where that is
_K("aimEl.hidden=!sh;","if(PQ.still<.05)aimEl._s=performance.now();aimEl.hidden=!sh;aimEl.style.opacity=performance.now()-(aimEl._s||0)<2600?.85:0;")
_K("aimEl.lastElementChild.textContent=q.h?'לרדת ליד '+q.t:'לרדת כאן';aimEl.lastElementChild.hidden=close&&Math.hypot(DST.x-aimAt()[0],DST.z-aimAt()[1])<40","aimEl.lastElementChild.hidden=true")
_K("s:h?'במרכז המסך'+(q?', '+q:''):'מלמעלה, גובה '+Math.round(st.h)+' מ׳'","s:h&&q||'גובה '+Math.round(st.h/10)*10+' מ׳'")
_K("if(LIVE.on&&LIVE.n)a.push(LIVE.n+' אוטובוסים');","")
_K("AIR.n===1?'מטוס אחד':AIR.n+' מטוסים'","AIR.n===1?'✈ מטוס אחד':'✈ '+AIR.n+' מטוסים'")
# a touch on the sign turns the eyes to the next aircraft
_K("$('airb').hidden=true;$('airb').onclick=","let airI=0;$('wx').onclick=()=>{const L=[...AIR.m.values()].filter(a=>a.tag.D<30000&&(a.hl||a.y>250)).sort((a,b)=>a.tag.D-b.tag.D);if(!L.length)return;if(WHO.on())return;lookAir(L[airI++%L.length])};$('airb').hidden=true;$('airb').onclick=")
# fences: whoever keeps pushing climbs over, and is seen to
_K("if(st.push>.45&&(any||dest)&&!soften){st.push=0;soften=.7}","if(st.push>(dest?.45:.9)&&(any||dest)&&!soften){st.push=0;soften=.8;st.hop=.8}")
_K("st.g+st.y+(st.mode==='walk'","st.g+st.y+(st.hop>0&&!drone?Math.sin((1-(st.hop=Math.max(0,st.hop-dt))/.8)*3.1416)*.95:0)+(st.mode==='walk'")
_K("HT=IC?CAR.block:(x,z)=>hit(x,z)||softAt(x,z)","HT=IC?CAR.block:(x,z)=>hit(x,z)||softAt(x,z)||ledge(x,z)")
_K("let soften=0;","// a drop or a step higher than a knee is not walked over\nconst ledge=(x,z)=>{if(drone||WHO.on()||x<-112||x>-78||z<142||z>180)return false;const a=lift(st.x,st.z),b=lift(x,z);return(a||b)&&Math.abs(H(x,z)+b-H(st.x,st.z)-a)>.55};let soften=0;")

_K("traffic(dt);walkers(dt)}draw();labels(dt);","traffic(dt);walkers(dt)}if(PQ.want){dpr=PQ.want;PQ.want=0;ren.setPixelRatio(dpr);size()}draw();labels(dt);")
_K("addEventListener('resize',size);size();","addEventListener('resize',()=>{if(window.__hold)size();else window.__rs=1});size();")
_K("if(PQ.want){dpr=PQ.want;PQ.want=0;","if(PQ.want||window.__rs){dpr=PQ.want||dpr;PQ.want=window.__rs=0;")
# 6.5: lamps with four white globes on a turquoise pole, in the old square
_K("const lampG=(()=>","""const lampC=(()=>{const g=new Buf,K='#8fc3c6';g.box([0,-.07],[1,0],[0,1],.14,.14,0,3.7,K);g.box([0,-.05],[1,0],[0,1],.95,.06,3.3,3.36,K);g.box([-.0,-.47],[1,0],[0,1],.06,.95,3.3,3.36,K);const ball=(x,y,z,r)=>{for(let i=0;i<6;i++)for(let j=0;j<10;j++){const P=(u,v)=>{const a=u/6*Math.PI,b=v/10*6.2832;return[x+Math.sin(a)*Math.cos(b)*r,y-Math.cos(a)*r,z+Math.sin(a)*Math.sin(b)*r]};g.quad(P(i,j+1),P(i,j),P(i+1,j),P(i+1,j+1),'#f7f5ee')}};for(const [x,z] of [[.47,0],[-.47,0],[0,.47],[0,-.47]])ball(x,3.6,z,.23);ball(0,3.93,0,.24);return g.geo()})();const lampG=(()=>""")
_K("const n=D.l.length,nB=D.l.reduce((s,q)=>s+(q[3]?1:0),0)","const n=D.l.length,nB=D.l.reduce((s,q)=>s+(q[3]===1?1:0),0),nC=D.l.reduce((s,q)=>s+(q[3]===2?1:0),0),aC=nC?new THREE.InstancedMesh(lampC,mPlain,nC):null;let iC=0;const")
_K("const,a=new THREE.InstancedMesh(lampG","const a=new THREE.InstancedMesh(lampG")
_K("const X=ox+x/10,Z=oz-y/10,hx=X+Math.cos(r)*1.2,hq=Z-Math.sin(r)*1.2;","const X=ox+x/10,Z=oz-y/10,gb=bl===2,hx=X+(gb?0:Math.cos(r)*1.2),hq=Z-(gb?0:Math.sin(r)*1.2);")
_K("if(bl){aB.setMatrixAt(iB++,M4);","if(gb){aC.setMatrixAt(iC++,M4);a.setMatrixAt(i,M4.makeScale(0,0,0))}else if(bl){aB.setMatrixAt(iB++,M4);")
_K("p.push(hx,H(X,Z)+6.2,hq)","p.push(hx,H(X,Z)+(gb?3.75:6.2),hq)")
_K("if(aB){aB.castShadow=true;aB.computeBoundingSphere();o.push(aB)}","for(const m of [aB,aC])if(m){m.castShadow=true;m.computeBoundingSphere();o.push(m)}")
_K("for(const [x,y,a] of D.l||[]){const X=ox+x/10,Z=oz-y/10;p.push(X,H(X,Z)+6.4,Z)","for(const [x,y,a,b] of D.l||[]){const X=ox+x/10,Z=oz-y/10;p.push(X,H(X,Z)+(b===2?3.8:6.4),Z)")
