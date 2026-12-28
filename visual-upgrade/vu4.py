# visual-upgrade, stage 3b: 60 metres of Tapuach street at full quality: new surfaces, and light that comes back from walls and paving (hero_tex.py, hero_hedge.py, hero_volume.py)
_K("const TRY={x0:-150,","""const HERO={on:!LITE&&!/[?&]hero=0/.test(location.search),x:-115,z:190,s:60,c:{value:null},n:{value:null},v:{value:null},w:{value:0},t:{value:1},k:{value:0}};
if(HERO.on){for(const k of ['c','n']){const t=new THREE.DataArrayTexture(new Uint8Array([200,200,200,255]),1,1,1);t.needsUpdate=true;HERO[k].value=t}const t=new THREE.Data3DTexture(new Uint8Array([255,255,255,255]),1,1,1);t.needsUpdate=true;HERO.v.value=t;
THREE.ShaderChunk.aomap_pars_fragment+=`
#ifdef HERO
precision highp sampler3D;uniform sampler3D hV;uniform float hK,hT;
float heroW(vec2 p){vec2 t=(p-vec2(${HERO.x}.,${HERO.z}.))/${HERO.s}.;vec2 e=smoothstep(vec2(0.),vec2(.07),t)*smoothstep(vec2(0.),vec2(.07),1.-t);return e.x*e.y*hK;}
vec3 heroV(vec3 t,float l){vec3 c=textureLod(hV,vec3(t.x,(l*16.+clamp(t.y*16.,.5,15.5))/80.,t.z),0.).rgb;return c*c;}
#endif
`}
const TRY={x0:-150,""")
_K("float sa=skyAt(wp,wn,","float sa=skyAt(wp,wn,")
_K(""" #endif
 );
 // what the sky does not reach""",""" #endif
 );
 #ifdef HERO
 float hw=heroW(wp.xz);vec3 hBn=vec3(0.);if(hw>0.){float hy=wp.y+wn.y*.25-texture2D(skH,(vec2(wp.x,-wp.z)-skHB.xy)/skHB.zw).r-64.;hw*=1.-smoothstep(7.8,9.4,hy);if(hw>0.){vec3 t=vec3((wp.x+wn.x*.32-(${HERO.x}.))/${HERO.s}.,(hy+.05)/9.6,(wp.z+wn.z*.32-${HERO.z}.)/${HERO.s}.);vec3 A=heroV(t,0.),B=heroV(t,1.),q=wn*wn;float a=q.x*(wn.x>0.?A.r:A.g)+q.y*(wn.y>0.?A.b:B.r)+q.z*(wn.z>0.?B.g:B.b);
  a=min(1.15,a/(.5+.5*wn.y+(.5-.5*wn.y)*.20));if(wn.y>.7&&hy<.8)a=min(a*1.25,max(a,sa));
  #ifdef LEAF
  a=mix(a,1.,.25);
  #endif
  sa=mix(sa,a,hw);float s=clamp(hT,0.,1.999),f=floor(s);hBn=mix(heroV(t,2.+f),heroV(t,3.+f),s-f)*.625*hw;}}
 #endif
 // what the sky does not reach""")
_K("reflectedLight.indirectSpecular*=mix(.12,1.,sa*sa);","""reflectedLight.indirectSpecular*=mix(.12,1.,sa*sa);
 #if defined(HERO) && NUM_DIR_LIGHTS>0
 reflectedLight.indirectDiffuse+=diffuseColor.rgb*directionalLights[0].color*hBn*RECIPROCAL_PI*1.35;
 #endif""")
_K("s.uniforms.skT=TRY.map;","s.uniforms.skT=TRY.map;if(HERO.on){s.uniforms.hV=HERO.v;s.uniforms.hK=HERO.w;s.uniforms.hT=HERO.t}")
_K("(TRY.on?'#define TAPS\\n':'')","(TRY.on?'#define TAPS\\n':'')+(HERO.on?'#define HERO\\n':'')")
# surfaces
_K("s.uniforms.snow=U.snow;\n s.vertexShader='attribute vec3 tx;","s.uniforms.snow=U.snow;if(HERO.on){s.uniforms.hC=HERO.c;s.uniforms.hN=HERO.n}\n s.vertexShader='attribute vec3 tx;varying vec3 vHw;")
_K("vY=(modelMatrix*vec4(position,1.)).y;');","vHw=(modelMatrix*vec4(position,1.)).xyz;vY=vHw.y;');")
_K("s.fragmentShader='precision highp sampler2DArray;uniform float wet,snow;","s.fragmentShader='precision highp sampler2DArray;'+(HERO.on?'uniform sampler2DArray hC,hN;varying vec3 vHw;vec3 hNw;float hWt,hRo;':'')+'uniform float wet,snow;")
_K("diffuseColor.rgb*=q.rgb;${ground?","""${HERO.on?`hWt=heroW(vHw.xz);hRo=.9;if(hWt>0.){int hl=abs(L-2.)<.5||abs(L-1.)<.5?0:abs(L-7.)<.5||abs(L-8.)<.5?1:abs(L-6.)<.5?${extra.polygonOffsetUnits===-40?5:ground?5:2}:abs(L-5.)<.5||abs(L-4.)<.5?3:abs(L-11.)<.5?4:-1;if(hl<0)hWt=0.;else{
   vec3 O=vHw-vec3(-85.,80.,220.),P=dFdx(vHw),Q=dFdy(vHw),N=normalize((vec4(vNormal,0.)*viewMatrix).xyz),T,B,Tu,Bu;if(abs(N.y)>.55){Tu=vec3(.966,0.,.259);Bu=vec3(.259,0.,-.966);T=normalize(Tu-N*dot(Tu,N));B=normalize(Bu-N*dot(Bu,N));}else{T=normalize(vec3(N.z,0.,-N.x));T=normalize(floor(T*64.+.5));B=vec3(0.,1.,0.);Tu=T;Bu=B;}
   float s=hl==0?.625:hl==1?.4167:hl==3?.625:hl==4?.8333:.5,dp=hl==0?.007:hl==1?.055:hl==3?.02:hl==4?.075:0.;vec2 uv=vec2(dot(O,Tu),dot(O,Bu)),dx=vec2(dot(P,Tu),dot(P,Bu))*s,dy=vec2(dot(Q,Tu),dot(Q,Bu))*s;float l=float(hl);
   ${weak&&!touch?'':`if(dp>0.&&length(dx)+length(dy)<.03){vec3 V=normalize(cameraPosition-vHw);vec2 v=vec2(dot(V,T),dot(V,B))/max(.28,abs(dot(V,N)));for(int i=0;i<3;i++)uv-=v*((1.-textureGrad(hN,vec3(uv*s,l),dx,dy).r)*dp-float(i)*0.)*(i==0?.5:i==1?.3:.2);}`}
   vec3 c=textureGrad(hC,vec3(uv*s,l),dx,dy).rgb,m=textureGrad(hN,vec3(uv*s,l),dx,dy).rgb;m.gb=m.gb*2.-1.;float big=textureGrad(hC,vec3(uv*.071+.3,5.),dx*.14,dy*.14).g/.34;c*=mix(1.,big,hl==2?.35:.6);
   if(hl==1)c*=vec3(.93,.865,.76);else if(hl==4)c*=vec3(.80,.80,.72);else if(hl==0)c*=vec3(.90,.89,.87);if(hl==2){c*=vColor*1.04;float gh=vHw.y-texture2D(skH,(vec2(vHw.x,-vHw.z)-skHB.xy)/skHB.zw).r-64.;float g=smoothstep(.55,.0,gh+(big-1.)*.6)*.5;c=mix(c,c*vec3(.62,.53,.42),g);}else if(hl==5)c*=mix(vec3(1.),vColor*1.5,.5);
   q.rgb=mix(q.rgb,c/max(vColor.rgb,vec3(.04)),hWt);float z=sqrt(max(.05,1.-dot(m.gb,m.gb)));hNw=normalize(T*m.g+B*m.b*(hl>=0?1.:1.)+N*z);hRo=hl==0?.78:hl==4?.62:.93;}}
  `:''}diffuseColor.rgb*=q.rgb;${ground?""")
_K("float roughnessFactor=R[int(L)];`)","float roughnessFactor=R[int(L)];${HERO.on?'if(hWt>0.)roughnessFactor=mix(roughnessFactor,hRo,hWt);':''}`)")
_K("normal=normalize(T*k*m.x+B*k*m.y+N*m.z);}","normal=normalize(T*k*m.x+B*k*m.y+N*m.z);}${HERO.on?'if(hWt>0.){vec3 hv=normalize((viewMatrix*vec4(hNw,0.)).xyz);normal=normalize(mix(normal,hv,hWt));}':''}")
# files, and the hour of the day
_K("const T2={};if(TRY.on)","""if(HERO.on)(async()=>{const im=f=>fetch('real/'+f).then(r=>{if(!r.ok)throw Error(f);return r.blob()}).then(b=>createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'})),px=(b,x,y,w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(b,x,y,w,h,0,0,w,h);const d=new Uint8Array(g.getImageData(0,0,w,h).data.buffer);c.width=c.height=1;return d},[c,n,v]=await Promise.all(['hero_c.webp','hero_n.webp','hero_v.webp'].map(im));
 for(const [k,b] of [['c',c],['n',n]]){const N=1024,q=b.height/N,D=new Uint8Array(N*N*4*q);for(let i=0;i<q;i++){D.set(px(b,0,i*N,N,N),i*N*N*4);await aFrame()}const t=new THREE.DataArrayTexture(D,N,N,q);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=weak?2:touch?4:8;if(k==='c')t.colorSpace=THREE.SRGBColorSpace;t.needsUpdate=true;t.onUpdate=()=>{t.image.data=null;t.onUpdate=null};ren.initTexture(t);HERO[k].value=t;b.close();await aFrame()}
 {const w=1200,d=px(v,0,0,w,960),D=new Uint8Array(120*80*120*4);for(let z=0;z<120;z++)for(let y=0;y<80;y++){const s=(((y/10|0)*120+z)*w+(y%10)*120)*4;D.set(d.subarray(s,s+480),(z*80+y)*480)}const t=new THREE.Data3DTexture(D,120,80,120);t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;ren.initTexture(t);HERO.v.value=t;v.close()}HERO.w.value=1})().catch(e=>console.warn('hero',e));
const T2={};if(TRY.on)""")
_K("OCC?.step();draw();labels(dt);","if(HERO.on)HERO.t.value=clockH<11.7?Math.max(0,(clockH-8.6)/3.1):Math.min(2,1+(clockH-11.7)/3.3);OCC?.step();draw();labels(dt);")
_K("window.__t={TRY,","window.__t={HERO,TRY,")
_K("const S2=new THREE.Group;let j=NK;","""if(HERO.on)fetch('real/hero_h.bin').then(r=>r.arrayBuffer()).then(async b=>{const n=new DataView(b).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),A=a=>new({Int16Array,Uint16Array,Int8Array,Uint8Array,Uint32Array})[a[2]](b,4+n+a[0],a[1]),g=new THREE.BufferGeometry,c=A(h.c),u=A(h.u),C3=new Uint8Array(c.length*3);for(let i=0;i<c.length;i++)C3[i*3]=C3[i*3+1]=C3[i*3+2]=c[i];g.setAttribute('position',new THREE.BufferAttribute(Float32Array.from(A(h.p),v=>v/900),3));g.setAttribute('normal',new THREE.BufferAttribute(A(h.n),4,true));g.setAttribute('uv',new THREE.BufferAttribute(u,2,true));g.setAttribute('color',new THREE.BufferAttribute(C3,3,true));g.setIndex(new THREE.BufferAttribute(A(h.i),1));const m=new THREE.Mesh(g,L);m.position.set(...h.o);m.updateMatrix();m.matrixAutoUpdate=false;m.receiveShadow=true;m.castShadow=!weak;HERO.sprigs=m;const G=new THREE.Group;G.add(m);if(loaded&&st.mode!=='intro')await ripe(G,null,1);scene.add(m)}).catch(e=>console.warn(e));
 const S2=new THREE.Group;let j=NK;""")
_K("L.color.setRGB(.88,.80,.50)","L.color.setRGB(.84,.76,.52)")
# cars: shut lines, glass and lamps have depth, and the paint mirrors a street and not an empty plain
_K("m.customProgramCacheKey=()=>'carq'+on;return m};","""if(HERO.on){const f=m.onBeforeCompile.f||m.onBeforeCompile;HERO.car??=(()=>{const t=new THREE.TextureLoader().load('real/cars_h.webp');t.flipY=false;t.colorSpace=THREE.NoColorSpace;t.anisotropy=weak?1:4;return{value:t}})();m.onBeforeCompile=s=>{f(s);s.uniforms.hH=HERO.car;s.vertexShader='varying float vHe;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nvHe=0.;\\n#ifdef USE_INSTANCING\\n{vec2 q=instanceMatrix[3].xz-vec2('+TRY.x0+'.,'+TRY.z0+'.);if(q.x>0.&&q.y>0.&&q.x<'+TRY.s+'.&&q.y<'+TRY.s+'.)vHe=1.;}\\n#endif');s.fragmentShader='uniform sampler2D hH;varying float vHe;\\n'+s.fragmentShader.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
if(vHe>.5){vec2 a=dFdx(vMapUv),b=dFdy(vMapUv);float h0=texture2D(hH,vMapUv).r,hx=texture2D(hH,vMapUv+a).r-h0,hy=texture2D(hH,vMapUv+b).r-h0;vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),r1=cross(Y,normal),r2=cross(normal,X);float D=dot(X,r1);if(abs(D)>1e-9){vec3 g=sign(D)*(hx*r1+hy*r2)*.011;normal=normalize(abs(D)*normal-g);}}`).replace('#include <aomap_fragment>',`if(vHe>.5){vec3 rd=(vec4(reflect(-normalize(vViewPosition),normal),0.)*viewMatrix).xyz;float az=atan(rd.z,rd.x),top=.16+.10*sin(az*3.+1.)+.07*sin(az*7.+vHe)+.03*sin(az*23.);float sky=smoothstep(top-.05,top+.06,rd.y);vec3 near=mix(vec3(.20,.17,.14),vec3(.16,.19,.11),step(0.,sin(az*5.+2.)))*mix(.7,1.5,smoothstep(-.6,0.,rd.y));radiance=mix(radiance*near*1.4,radiance*1.25,sky)*mix(1.,2.4,kP);
 #ifdef USE_INSTANCING_COLOR
 #endif
}
#include <aomap_fragment>`).replace('mix(mix(mix(.62,.16,kP),.05,kG),.10,kL)','mix(mix(mix(.62,vHe>.5?.09:.16,kP),.03,kG),.06,kL)')}}m.customProgramCacheKey=()=>'carq'+on;return m};""")

# a page that is open but not painted must still finish loading
_K("aFrame=()=>new Promise(r=>document.hidden||window.__hold?setTimeout(r,8):requestAnimationFrame(r))","aFrame=()=>new Promise(r=>document.hidden||window.__hold?setTimeout(r,8):(requestAnimationFrame(r),setTimeout(r,120)))")
