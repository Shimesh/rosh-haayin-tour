# ---------- 3.2: light, wear and clutter
def R32(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# a lower, warmer key light against less fill
R32("sun:'#ffe9c4',si:4.7,env:1.55,gain:1.2,ex:1.72","sun:'#ffe1b4',si:6.1,env:1.12,gain:1.12,ex:1.66")
R32("sun:'#ffa860',si:3.2,env:1.35","sun:'#ff9f55',si:4.1,env:1.12")
# leaves: olive and dusty, not lime
R32("diffuseColor.rgb*=vec3(.86,1.,.80);","{float gy=dot(diffuseColor.rgb,vec3(.3,.6,.1));diffuseColor.rgb=mix(vec3(gy)*vec3(1.02,1.,.86),diffuseColor.rgb,.74)*vec3(.62,.74,.62);}")
R32("diffuseColor*=vec4(q.rgb*.8,q.a);","{float gy=dot(q.rgb,vec3(.3,.6,.1));q.rgb=mix(vec3(gy)*vec3(1.02,1.,.86),q.rgb,.86)*vec3(.74,.97,.80);}diffuseColor*=vec4(q.rgb*.68,q.a);")
# asphalt with a history: repairs, sealed seams, cracks, oil; worn paint
R32("  if(L<6.5){q.rgb=mix(q.rgb*mix(1.,mac,L<.5?.3:.5),av,","""  ${ground?`float px=length(fwidth(vT.xy));if(L<.5){vec2 P=vT.xy*2.6;float da=dot(textureLod(aC,vec3(.5,.5,4.),9.).rgb,vec3(.333));float b1=dot(texture(aC,vec3(P*.021,4.)).rgb,vec3(.333))/da,b2=dot(texture(aC,vec3(P*.083+.4,4.)).rgb,vec3(.333))/da;
   q.rgb*=vec3(.86,.85,.825)*(.80+.16*b1+.10*b2);if(px<.30){float nr=1.-smoothstep(.10,.30,px);vec2 c=floor(P/9.),f=P-c*9.-4.5;vec3 h=fract(sin(vec3(dot(c,vec2(127.1,311.7)),dot(c,vec2(269.5,183.3)),dot(c,vec2(419.2,371.9))))*43758.5453);
   if(h.x>.58){float a=h.y*3.14159;vec2 r=mat2(cos(a),-sin(a),sin(a),cos(a))*(f-(h.yz-.5)*2.6);vec2 d=abs(r)-vec2(.5+h.z*1.1,.35+h.y*.6);float e=max(d.x,d.y)+(b2-1.)*.05;q.rgb*=mix(1.,h.z>.35?.84:1.08,(1.-smoothstep(-.02,.03,e))*nr);q.rgb*=1.-.26*nr*(1.-smoothstep(.01,.05+px,abs(e)));}
   float wm=smoothstep(.95,1.25,b1);if(wm>.01&&px<.16){vec2 w=P*.62+vec2(b2,b1)*.55,i0=floor(w),f0=w-i0;float d1=9.,d2=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),o=fract(sin(vec2(dot(i0+g,vec2(127.1,311.7)),dot(i0+g,vec2(269.5,183.3))))*43758.5453);float D=length(g+o-f0);if(D<d1){d2=d1;d1=D;}else if(D<d2)d2=D;}q.rgb*=1.-.55*wm*(1.-smoothstep(.07,.16,px))*(1.-smoothstep(.006,.022+px*.8,d2-d1));}
   float oi=length((fract(P/vec2(5.3,6.1)+h.xy*0.)-.5)*vec2(5.3,6.1)+(b2-1.)*1.2);q.rgb*=1.-.16*nr*(1.-smoothstep(.1,.85,oi));}}
  if(L>13.5&&L<14.5&&min(vColor.r,min(vColor.g,vColor.b))>.6){float da=dot(textureLod(aC,vec3(.5,.5,4.),9.).rgb,vec3(.333));float w1=dot(texture(aC,vec3(vT.xy*.9,4.)).rgb,vec3(.333))/da,w2=dot(texture(aC,vec3(vT.xy*.21,4.)).rgb,vec3(.333))/da;q.rgb*=mix(vec3(.88,.86,.81),vec3(.42,.41,.39),smoothstep(1.05,1.45,w1*.6+w2*.5)*.8);}`:''}
  if(abs(L-11.)<.5){float gy=dot(q.rgb,vec3(.3,.6,.1));q.rgb=mix(vec3(gy)*vec3(1.,1.02,.82),q.rgb,.62)*vec3(.66,.74,.66);}
  if(L<6.5){q.rgb=mix(q.rgb*mix(1.,mac,L<.5?.3:.5),av,""")
# render: deeper streaks, tide marks, and squares that were patched with a slightly different mix
R32("clamp(dt,0.,.5));q.rgb*=.965+.07*a2*.5;","clamp(dt*1.05,0.,.5));q.rgb*=.965+.07*a2*.5;{vec2 c=floor(vT.xy*vec2(1.15,1.35)),f=fract(vT.xy*vec2(1.15,1.35))-.5;vec3 h=fract(sin(vec3(dot(c,vec2(12.7,31.7)),dot(c,vec2(26.9,18.3)),dot(c,vec2(41.9,37.1))))*4375.85);if(h.x>.86){vec2 d=abs(f-(h.yz-.5)*.3)-vec2(.12+h.y*.2,.10+h.z*.2);q.rgb*=mix(1.,h.z>.5?1.07:.90,(1.-smoothstep(-.02,.05,max(d.x,d.y)+(a3-1.)*.05))*nr);}q.rgb*=mix(vec3(1.),vec3(.90,.865,.80),smoothstep(.9,1.35,a2)*.55);}")

# ---------- things people hang, bolt and grow on a wall. A separate dice, so that no building changes shape
R32("  if(hi&&!pub)for(let s=0;s<fl;s++)if(r()<.28){","""  if(hi&&!pub&&!shed)clutter(g,gl,e,e===front,fl,fh,HB,k,st,apt,house,wn);
  if(hi&&!pub)for(let s=0;s<fl;s++)if(r()<.28){""")
R32("function skol(","""const CLOTH=['#e9e6df','#3d5f8f','#b8443c','#e2c15a','#55606b','#8fb0c9','#f2f1ec','#7a4f6d','#4c7a5c','#d98f6a'],POT=['#a85a3a','#8d4a30','#d8d3c8','#5b6166'];
function clutter(g,gl,e,isF,fl,fh,HB,k,st,apt,house,wn){const {a,l,t,n}=e,q=rng((Math.abs(a[0]*91.7+a[1]*57.3+l*13)|0)+7);for(let i=0;i<3;i++)q();const at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],B=(u,o,w,d,y0,y1,c,L=WHITE,sc=1)=>g.box(at(u,o),t,n,w,d,y0,y1,c,L,sc,false),N=Math.min(fl,7);
 // the grey conduit of the air conditioners and the cables stapled beside it
 for(let i=0;i<k;i++)if(q()<(apt?.3:.16)){const u=(i+.98)*st;if(u<l-.2){const y=(1+(q()*N|0))*fh-.3;B(u,0,.10,.07,.25,y,'#dcdad3');if(q()<.5)B(u+.13,0,.03,.03,.25,Math.min(HB-.3,y+fh),'#54575a')}}
 for(let s=0;s<N;s++)for(let i=0;i<k;i++){const u=(i+.5)*st,y=s*fh,z=q(),w=q(),ww=wn.get(s*100+i);if(!ww)continue;
  // laundry on two lines under a window, at the side and the back
  if(apt&&!isF&&s>0&&z<.13){for(const o of [.34,.56])B(u,o,2,.012,y+.8,y+.812,'#c9c9c6');for(const c of [-1,1])B(u+c,0,.03,.6,y+.78,y+.83,'#8d9296');let p=-.85;while(p<.8){const W=.18+q()*.34,h=.3+q()*.45,o=q()<.5?.34:.56;if(q()<.8)B(u+p+W/2,o,W,.015,y+.8-h,y+.8,CLOTH[q()*CLOTH.length|0]);p+=W+.05}}
  // iron bars on the ground floor
  else if(s===0&&z<(apt?.34:.2)&&!(isF&&i===(k>>1))){const W=ww+.1;for(const h of [1.0,1.62,2.26])B(u,.13,W,.022,h,h+.022,'#5a5d60');for(let j=0;j<=9;j++)B(u-W/2+W*j/9,.13,.018,.018,.98,2.3,'#5a5d60');}
  // a planter on the sill
  else if(z>.93&&!(isF&&s===0)){B(u,.16,.8,.2,y+.98,y+1.14,POT[w*4|0]);for(let j=0;j<5;j++){const x=u-.32+j*.16;B(x,.17,.17,.18,y+1.12,y+1.24+q()*.2,['#5d6f3c','#6b7c45','#4c5f36','#a8486a','#c06a4e'][q()*(w<.4?5:3)|0],HEDGE,1.2)}}
  // a fabric awning, faded by the sun
  else if(z>.90&&s<4){const c=['#c98f5c','#8a9a78','#b9b2a0','#9c5b4a'][w*4|0],p=(v,o,h)=>{const m=at(u+v,o);return[m[0],y+h,m[1]]};const K=[p(-.95,.95,1.9),p(.95,.95,1.9),p(.95,.06,2.46),p(-.95,.06,2.46)];g.quad(...K,c,PLAST,1,.5);g.quad(K[1],K[0],K[3],K[2],c,PLAST,1,.5,.6,.6)}}
 // gas pipes and meters by the corner of a block, letter boxes by the door
 if(apt&&!isF&&l>7&&q()<.6){const u=.7;for(const o of [0,.09])B(u+o,.02,.035,.035,.4,HB-1,'#c8b98a');B(u,.02,1.1,.26,.35,1.35,'#8f9498',SLAT,.6)}
 if(apt&&isF){const u=(((k>>1)+.5)*st)+1.15;B(u,.02,.7,.12,1.05,1.75,'#8a9095');for(let i=0;i<3;i++)B(u,.14,.66,.01,1.09+i*.22,1.27+i*.22,'#b9bec2')}}
// what stands on a flat roof: air-conditioning units, dishes, vents, a mast with an aerial
function roofStuff(g,P,cx,cz,HB,apt){let A=0;P.forEach((a,i)=>{const c=P[(i+1)%P.length];A+=a[0]*c[1]-c[0]*a[1]});A=Math.abs(A)/2;if(A<50)return;const q=rng((Math.abs(cx*37.7+cz*91.3)|0)+11);for(let i=0;i<3;i++)q();const inP=(x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>z)!==(P[j][1]>z)&&x<(P[j][0]-P[i][0])*(z-P[i][1])/(P[j][1]-P[i][1])+P[i][0])c=!c;return c},e=[P[1][0]-P[0][0],P[1][1]-P[0][1]],L=Math.hypot(...e)||1,t=[e[0]/L,e[1]/L],n=[-t[1],t[0]],
 n0=Math.min(apt?9:3,1+A/45|0);let made=0;for(let i=0;i<40&&made<n0;i++){const p=P[q()*P.length|0],f=.62+q()*.2,x=cx+(p[0]-cx)*f+(q()-.5)*2,z=cz+(p[1]-cz)*f+(q()-.5)*2;if(![[1,1],[-1,1],[1,-1],[-1,-1]].every(([a,b])=>inP(x+a,z+b)))continue;made++;const k=q(),B=(u,v,w,d,y0,y1,c,l=WHITE,s=1)=>g.box([x+t[0]*u+n[0]*v,z+t[1]*u+n[1]*v],t,n,w,d,HB+y0,HB+y1,c,l,s);
  if(k<.5){B(0,0,.9,.36,.12,.78,'#dedfdc');B(.0,.36,.5,.012,.2,.7,'#5e6265',SLAT,.7);B(-.35,.05,.06,.3,-.02,.12,'#7d8286');B(.35,.05,.06,.3,-.02,.12,'#7d8286')}
  else if(k<.72){B(0,0,.05,.05,-.02,.85,'#8b8f92');const R=.42,c=[x,HB+1.05,z],d=[.42,.52,.74],u=[.87,0,-.49],v=[-.26,.85,-.45],pt=(a,k)=>c.map((m,i)=>m+(u[i]*Math.cos(a)+v[i]*Math.sin(a))*R*k-d[i]*(1-k)*.14);for(let j=0;j<12;j++){const a=j/12*6.283,b=(j+1)/12*6.283;g.tri(pt(0,0),pt(a,1),pt(b,1),'#d9d8d2',WHITE,[0,0],[1,0],[1,1]);g.tri(pt(0,0),pt(b,1),pt(a,1),'#bdbcb6',WHITE,[0,0],[1,0],[1,1])}}
  else if(k<.88){B(0,0,.34,.34,-.02,.75,'#cfcabd',PLAST,2);B(0,-.05,.44,.44,.75,.82,'#b9b4a8')}
  else{B(0,0,.045,.045,-.02,3.1,'#8f9396');for(let j=0;j<5;j++)B(0,-.02,.95-j*.13,.025,2.1+j*.2,2.125+j*.2,'#a4a8ab')}}
 // pipes run across the tar to the boilers
 for(let i=0;i<(apt?3:1);i++){const p=P[i%P.length],a=[cx+(p[0]-cx)*.7,cz+(p[1]-cz)*.7],b=[cx+(q()-.5)*2,cz+(q()-.5)*2],l=Math.hypot(b[0]-a[0],b[1]-a[1]);if(l<2)continue;const T=[(b[0]-a[0])/l,(b[1]-a[1])/l];g.box([(a[0]+b[0])/2,(a[1]+b[1])/2],T,[-T[1],T[0]],l,.05,HB+.02,HB+.07,'#c9c4b6',WHITE,1,false)}}
function skol(""")
R32("  // panels in rows, tilted to the south\n","  if(hi&&!tiled&&!rr&&(house||apt)&&P.length>3)roofStuff(g,P,cx,cz,HB,apt);\n  // panels in rows, tilted to the south\n")

# ---------- computers with a real graphics card: contact shadows in corners, a photographic finish
R32("function frame(t){","""const POST={on:!weak&&!touch&&!/[?&]plain/.test(location.search),k:null};
function postInit(){const vs='varying vec2 u;void main(){u=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}',q=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),sc=new THREE.Scene,oc=new THREE.Camera;q.frustumCulled=false;sc.add(q);
 const rt=new THREE.WebGLRenderTarget(4,4,{type:THREE.HalfFloatType,samples:4,depthTexture:new THREE.DepthTexture(4,4,THREE.UnsignedIntType)}),ar=new THREE.WebGLRenderTarget(4,4,{depthBuffer:false}),
 ao=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{d:{value:rt.depthTexture},ip:{value:new THREE.Matrix4},p:{value:new THREE.Matrix4},s:{value:new THREE.Vector2}},vertexShader:vs,fragmentShader:`varying vec2 u;uniform highp sampler2D d;uniform mat4 ip,p;uniform vec2 s;
  vec3 P(vec2 c){vec4 v=ip*vec4(vec3(c,textureLod(d,c,0.).r)*2.-1.,1.);return v.xyz/v.w;}
  void main(){float z0=textureLod(d,u,0.).r;if(z0>=.9999999){gl_FragColor=vec4(1.);return;}vec3 c=P(u);float far=-c.z;if(far>95.){gl_FragColor=vec4(1.);return;}vec2 e=1./s;vec3 r=P(u+vec2(e.x,0.))-c,l=c-P(u-vec2(e.x,0.)),t=P(u+vec2(0.,e.y))-c,b=c-P(u-vec2(0.,e.y));vec3 n=normalize(cross(abs(r.z)<abs(l.z)?r:l,abs(t.z)<abs(b.z)?t:b));
   float R=mix(.55,1.5,smoothstep(3.,40.,far)),px=min(.09,R*p[1][1]*.5/far),as=s.x/s.y,o=0.,a=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.2832;
   for(int i=0;i<12;i++){float k=(float(i)+.5)/12.,q=a+float(i)*2.39996;vec3 v=P(u+vec2(cos(q)/as,sin(q))*px*sqrt(k))-c;float D=dot(v,v);o+=max(0.,dot(v,n)-.012*far*.12-.01)/(sqrt(D)+.02)*smoothstep(R*R*2.2,0.,D);}
   gl_FragColor=vec4(vec3(clamp(1.-o/12.*2.1,0.,1.)),1.);}`}),
 out=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{m:{value:rt.texture},a:{value:ar.texture},d:{value:rt.depthTexture},s:{value:new THREE.Vector2},nf:{value:new THREE.Vector2},nt:U.night},vertexShader:vs,fragmentShader:`varying vec2 u;uniform sampler2D m,a;uniform highp sampler2D d;uniform vec2 s,nf;uniform float nt;float Z(vec2 c){float v=textureLod(d,c,0.).r;return nf.x*nf.y/(nf.y-v*(nf.y-nf.x));}
  void main(){vec3 c=texture2D(m,u).rgb;float z=Z(u),w=0.,o=0.;for(int y=-2;y<2;y++)for(int x=-2;x<2;x++){vec2 q=u+(vec2(x,y)+.5)/s;float k=exp(-abs(Z(q)-z)*8./(1.+z*.15));o+=texture2D(a,q).r*k;w+=k;}o=w>1e-4?o/w:1.;
   o=mix(o,1.,smoothstep(55.,92.,z));float l=dot(c,vec3(.2126,.7152,.0722));c*=mix(vec3(1.),pow(vec3(o),vec3(1.,1.08,1.16)),mix(.95,.55,smoothstep(.1,1.2,l)));
   vec2 v=(u-.5)*vec2(1.,.85);c*=1.-dot(v,v)*.42;gl_FragColor=vec4(c,1.);
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }`});POST.k={q,sc,oc,rt,ar,ao,out,z:new THREE.Vector2}}
function draw(){if(!POST.on||tier>0||HALL.on)return ren.render(scene,cam);if(!POST.k)postInit();const k=POST.k,z=ren.getDrawingBufferSize(k.z);if(k.rt.width!==z.x||k.rt.height!==z.y){k.rt.setSize(z.x,z.y);const w=Math.ceil(z.x/2),h=Math.ceil(z.y/2);k.ar.setSize(w,h);k.ao.uniforms.s.value.set(w,h);k.out.uniforms.s.value.set(w,h)}
 ren.setRenderTarget(k.rt);ren.render(scene,cam);const i=ren.info.render,n=i.triangles,c=i.calls;k.ao.uniforms.ip.value.copy(cam.projectionMatrixInverse);k.ao.uniforms.p.value.copy(cam.projectionMatrix);k.out.uniforms.nf.value.set(cam.near,cam.far);k.q.material=k.ao;ren.setRenderTarget(k.ar);ren.render(k.sc,k.oc);k.q.material=k.out;ren.setRenderTarget(null);ren.render(k.sc,k.oc);POST.n=[c,n]}
function frame(t){""")
R32("walkers(dt)}ren.render(scene,cam);","walkers(dt)}draw();")
R32("tick=1;slow=.02;if(dpr>.75)","tick=1;slow=.02;if(POST.on){POST.on=false;if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}}else if(dpr>.75)")
R32("window.__t={","window.__t={draw,POST,")
# a clean Mediterranean sky: deep blue overhead, dusty haze at the rim, only a trace of the photographed cloud
R32("if(cl>.01){float w=0.","{float y=clamp(v.y,0.,1.),dn=dot(q,vec3(.33));vec3 b=mix(vec3(.56,.68,.79),vec3(.045,.155,.47),pow(y,.50));vec2 p=v.xz/(v.y+.12);float w=0.,a=.5;p=vec2(p.x*.55+p.y*.25,p.y*1.9-p.x*.6);for(int i=0;i<4;i++){w+=a*(sin(p.x*1.3+sin(p.y*.9+float(i)))*sin(p.y*1.7+sin(p.x*.8))*.5+.5);p=mat2(1.5,1.1,-1.1,1.5)*p+2.3;a*=.55;}b=mix(b,vec3(.80,.84,.88),smoothstep(.56,.86,w)*.42*smoothstep(.03,.3,y));q=mix(q,b*1.02,(k>.001?k:0.)*.86*dy);}if(cl>.01){float w=0.")
R32("uniform float g,g2,k,r1,r2,cl,fg;","uniform float g,g2,k,r1,r2,cl,fg,dy;")
R32("g:{value:1},g2:{value:1}}","g:{value:1},g2:{value:1},dy:{value:0}}")
R32("u.g.value=A.gain;","u.dy.value=B===TIMES.day?1:0;u.g.value=A.gain;")
R32("sun:'#ff9f55',si:4.1,env:1.12","sun:'#ffb274',si:3.7,env:1.16")
# light through a leaf keeps the leaf's own green, also under a red sun
R32("*directionalLights[0].color*(bk*.09+th*.13)","*mix(vec3(dot(directionalLights[0].color,vec3(.3,.59,.11))),directionalLights[0].color,.25)*(bk*.09+th*.13)")
R32("#if NUM_DIR_LIGHTS>0\n{vec3 sd=","#if NUM_DIR_LIGHTS>0\n{float dl=dot(reflectedLight.directDiffuse,vec3(.3,.59,.11));vec3 lc=directionalLights[0].color;reflectedLight.directDiffuse=reflectedLight.directDiffuse*mix(vec3(1.),vec3(dot(lc,vec3(.3,.59,.11)))/max(lc,vec3(.02)),.6);}\n{vec3 sd=")
# lamps are added in linear light when the photographic finish is on
R32("mPool.opacity=mixn(.15,1,nf);","mPool.opacity=mixn(.15,1,nf)*(POST.on&&tier<1?.30:1);")
R32("*(DAY.on?.5:1);U.wet","*(DAY.on?.5:1)*(POST.on&&tier<1?.55:1);U.wet")
R32("if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}}","if(POST.k){POST.k.rt.dispose();POST.k.ar.dispose()}paint(true)}")
R32("vBk=mix(.5,1.,","vBk=mix(.66,1.,")

R32("  for(let s=0;s<fl;s++)for(let i=0;i<k;i++){const u=(i+.5)*st,y=s*fh,mid=e===front&&i===(k>>1),z=r(),z2=r(),z3=r();","  const wn=new Map;for(let s=0;s<fl;s++)for(let i=0;i<k;i++){const u=(i+.5)*st,y=s*fh,mid=e===front&&i===(k>>1),z=r(),z2=r(),z3=r();")
R32("lit=z3<.4?1:0,shut=pub?0:z2>.62?[.28,.5,1][z3*3|0]:0;","lit=z3<.4?1:0,shut=pub?0:z2>.62?[.28,.5,1][z3*3|0]:0;if(!big&&!balc)wn.set(s*100+i,w);")
# ---------- 3.3, Givat Tal after Street View: rubble walls with hedges and climbers over them, hardly any metal sheet
R32("function* fences(g,L,T,D,hi){","const GTAL=(CITY.hoods||[]).find(h=>h[0]==='גבעת טל')?.[3];\nfunction* fences(g,L,T,D,hi){")
R32("for(const l of list){const z=q(),z2=q(),z3=q(),hedge=kind?z<.52:z<.2,wood=kind&&z>.8,rub=!kind&&!hedge&&z<.86,","for(const l of list){const z=q(),z2=q(),z3=q(),gt=GTAL&&inP(GTAL,ox+l[0]/10,-(oz-l[1]/10)),grn=gt&&!kind&&z>=.2&&z3>.12,hedge=kind?z<(gt?.8:.52):z<.2,wood=kind&&z>.8,rub=!kind&&!hedge&&z<(gt?.95:.86),")
R32("fen=rub&&z3<.55,","fen=rub&&z3<(gt?.12:.55),")
R32("   if(hi&&!hedge&&!wood&&!rub)g.wall(x,y,X,Y,w+.1,h,h+.07,'#efe6d4',STONE,1.75);","""   if(hi&&!hedge&&!wood&&!rub)g.wall(x,y,X,Y,w+.1,h,h+.07,'#efe6d4',STONE,1.75);
   if(grn){const up=.55+z2*.8;g.wall(x,y,X,Y,.62,h-.25,h+up,z2<.5?'#f4e2cc':'#e6e6c4',HEDGE,1.5);if(hi)for(let u=0;u<len;u+=weak?.7:.42){const e=q(),sd=q()<.5?-1:1,px=x+t[0]*u+n[0]*sd*.33,pz=y+t[1]*u+n[1]*sd*.33,a=q()*3,k=.3+q()*.2;L.card([px,H(px,pz)+h+up-.05-e*e*(up+.7),pz],[t[0]*Math.cos(a)*k,Math.sin(a)*k,t[1]*Math.cos(a)*k],[-t[0]*Math.sin(a)*k+n[0]*sd*.12,Math.cos(a)*k,-t[1]*Math.sin(a)*k+n[1]*sd*.12],[n[0]*sd*.6,.75,n[1]*sd*.6],1,1.05)}}""")
# the lattice poles and their wires along the streets where the photographs show them
R32("{const l=CITY.sp||[];let pv=null;","for(const l of [CITY.sp||[],...(CITY.sq||[])]){let pv=null;")

# brown ribbed brick with gables
R32("wallL=opt.pent?PLAST:twr","wallL=opt.pent?PLAST:sty===41?SLAT:twr")
R32("baseL=opt.pent?PLAST:lev||twr","baseL=opt.pent?PLAST:sty===41?SLAT:lev||twr")
R32("wc=opt.pent?opt.pent:twr","wc=opt.pent?opt.pent:sty===41?['#a07c63','#967259','#a9866c'][R*3|0]:twr")
R32("bc=baseL===wallL?wc:'#ffffff',sc=l=>l===PLAST?3.4:","bc=baseL===wallL?wc:'#ffffff',sc=l=>l===SLAT?.8:l===PLAST?3.4:")
R32("clayC=pick(['#ffffff','#f3e6dc','#ffeee2','#e8d8cc','#ffe2d0']);","clayC=(q=>sty===41?'#b0604f':q)(pick(['#ffffff','#f3e6dc','#ffeee2','#e8d8cc','#ffe2d0'])),gb=sty===41;")
R32("k=Math.min(.5,(sh/2+over)/L),p=[r0[0]","k=gb?0:Math.min(.5,(sh/2+over)/L),p=[r0[0]")
R32("g.tri(v(b1),v(d),q,c,rl,[0,0],[s2*2,0],[s2,w]);g.tri(v(e),v(a),p,c,rl,[0,0],[s2*2,0],[s2,w]);","g.tri(v(b1),v(d),q,gb?wc:c,gb?wallL:rl,[0,0],[gb?sh/.8:s2*2,0],[gb?sh/1.6:s2,gb?rh/.8:w]);g.tri(v(e),v(a),p,gb?wc:c,gb?wallL:rl,[0,0],[gb?sh/.8:s2*2,0],[gb?sh/1.6:s2,gb?rh/.8:w]);")
R32("rh=sh*(shed?.18:.28)","rh=sh*(shed?.18:gb?.42:.28)")
# the old wire poles: half of them concrete, half thin steel ladders
R32("g.oy=h;g.box([x,z-.11],[1,0],[0,1],.22,.22,-.3,7.6,'#7a6650',PLAST,2);","g.oy=h;if(i%4){for(const o of [-.15,.15])g.box([x+o,z-.05],[1,0],[0,1],.07,.1,-.3,7.6,'#a3a8a9');for(let y=.5;y<7.4;y+=.55)g.box([x,z-.02],[1,0],[0,1],.3,.04,y,y+.05,'#a3a8a9',WHITE,1,false)}else g.box([x,z-.1],[1,0],[0,1],.2,.2,-.3,7.6,'#aaa69c',PLAST,2);")
R32("1.5,.1,7.1,7.22,'#6c5a47')","1.5,.1,7.1,7.2,'#8f9496')")
# Mitzpe Afek: walls of pale cut stone with a green iron rail
R32("grn=gt&&!kind","mz=MITZ&&!kind&&inP(MITZ,ox+l[0]/10,-(oz-l[1]/10)),grn=gt&&!kind")
R32("const GTAL=","const MITZ=(CITY.hoods||[]).find(h=>h[0]==='מצפה אפק')?.[3];const GTAL=")
R32("lay=hedge?HEDGE:rub?ROCK:wood?SLAT:PLAST,","lay=hedge?HEDGE:mz?STONE:rub?ROCK:wood?SLAT:PLAST,")
R32(":wood?['#8a5a36','#7a4e30','#f1efe9'][z2*3|0]:'#efe7d8',s=hedge?1.5:",":wood?['#8a5a36','#7a4e30','#f1efe9'][z2*3|0]:mz?'#fffaf0':'#efe7d8',s=hedge?1.5:mz?1.2:")
R32("   if(grn){const up=","   if(mz&&!hedge){g.wall(x,y,X,Y,.05,h+.12,h+.17,'#2f6b57');g.wall(x,y,X,Y,.05,h+.82,h+.87,'#2f6b57');if(hi)for(let u=.07;u<len;u+=.14){const px=x+t[0]*u,pz=y+t[1]*u;g.box([px,pz],t,n,.025,.025,H(px,pz)+h,H(px,pz)+h+.98,'#2f6b57',WHITE,1,false)}}\n   if(grn){const up=")
R32("   if(fen)g.wall(","   if(fen&&!mz)g.wall(")
# blue curtain-wall glass keeps its blue
R32("<.3&&ht>.7){vec3 k=","<.3&&ht>.7&&!(vColor.b>.2&&vColor.b>vColor.r*2.)){vec3 k=")
