# 10.2: the air. Distance turns to haze of the colour of the sky behind it, warm towards the sun; a real sunrise and sunset
# FK: horizon away from the sun, horizon under the sun, (sun x, how low, sun z), (on, thickness, unused)
_K("scene.fog=new THREE.Fog(0xffffff,200,1500);","""scene.fog=new THREE.Fog(0xffffff,200,1500);
const FK=new Float32Array(12);if(!LITE&&!/[?&]oldair/.test(location.search)){for(const l of Object.values(THREE.ShaderLib))if(l.uniforms?.fogColor)l.uniforms.fgK={value:FK};
 THREE.ShaderChunk.fog_pars_fragment+='\\n#ifdef USE_FOG\\nuniform vec3 fgK[4];\\n#endif\\n';
 THREE.ShaderChunk.fog_fragment=`#ifdef USE_FOG
 if(fgK[3].x>.5){float fx=vFogDepth/fogFar,fs=.4;
 #ifdef STANDARD
  {vec3 r=-vViewPosition*mat3(viewMatrix);fs=.5+.5*dot(r.xz,fgK[2].xz)/(length(r)+.001);}
 #endif
  vec3 fh=mix(fgK[0],fgK[1],fs*fs*sqrt(fs)),fb=mix(fh*vec3(.74,.88,1.06),fh,smoothstep(.0,.5,fx)+fs*fs*fgK[2].y*.6);
 #ifdef TONE_MAPPING
  fb=toneMapping(fb);fh=toneMapping(fh);
 #endif
  fb=linearToOutputTexel(vec4(fb,1.)).rgb;fh=linearToOutputTexel(vec4(fh,1.)).rgb;
  vec3 ft=exp(-fgK[3].y*max(0.,fx-fogNear/fogFar*.55)*vec3(.76,1.,1.34));gl_FragColor.rgb=mix(gl_FragColor.rgb*ft+fb*(1.-ft),fh,smoothstep(.42,1.,fx));
 }else gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,smoothstep(fogNear,fogFar,vFogDepth));
#endif`}""")
# ---- the sky of the hour before and after the sun meets the horizon
_K("dy:{value:0},nt:U.night}","dy:{value:0},nt:U.night,tw:{value:0},sn:{value:0},sk:{value:0},sv:{value:new V(0,1,0)},sc:{value:new THREE.Color},zt:{value:new THREE.Color},ha:{value:new THREE.Color},hs:{value:new THREE.Color}}")
_K("uniform float g,g2,k,r1,r2,cl,fg,dy,nt;","uniform float g,g2,k,r1,r2,cl,fg,dy,nt,tw,sn,sk;uniform vec3 sv,sc,zt,ha,hs;")
_K("{float pw_=length(fwidth(v));if(nt>.02){","""float sd_=.5+.5*dot(v.xz,normalize(sv.xz+1e-5))/(length(v)+.001);vec3 hz_=mix(ha,hs,sd_*sd_*sqrt(sd_));
if(tw>.001){float y=clamp(v.y,0.,1.);vec3 b=mix(hz_,zt,1.-exp(-y*mix(5.4,4.3,sd_)));b+=hs*vec3(1.,1.12,.8)*.16*exp(-abs(y-.10)*11.)*sd_*sd_;vec2 p=v.xz/(v.y+.13);float w=0.,a=.5;p=vec2(p.x*.55+p.y*.25,p.y*1.9-p.x*.6);for(int i=0;i<4;i++){w+=a*(sin(p.x*1.3+sin(p.y*.9+float(i)))*sin(p.y*1.7+sin(p.x*.8))*.5+.5);p=mat2(1.5,1.1,-1.1,1.5)*p+2.3;a*=.55;}
 vec3 c=mix(zt*1.25+ha*.34,hs*1.25+ha*.15,sd_*sqrt(sd_)*exp(-y*1.1));b=mix(b,c,smoothstep(.50,.84,w)*.66*smoothstep(.015,.2,y));q=mix(q,b,tw);}
{float pw_=length(fwidth(v));if(nt>.02){""".replace("\n",""))
_K("*.42*nt,smoothstep(.02,.5,nt));}}","*.42*sn,smoothstep(.02,.5,nt)*(1.-tw));}}")
_K("q=mix(h,q,smoothstep(-.004,.15+fg*.6,v.y)*(1.-fg*.55));gl_FragColor=vec4(q,1.);","""q=mix(sk>.0?hz_:h,q,smoothstep(-.004,.15+fg*.6,v.y)*(1.-fg*.55));
if(sk>1.){float mu=max(0.,dot(v,sv)),up=smoothstep(-.03,.01,v.y),k2=sk-1.;q+=sc*k2*up*(pow(mu,9.)*.055+pow(mu,60.)*.17+pow(mu,900.)*1.0);q+=sc*k2*14.*smoothstep(.99990,.99996,mu)*smoothstep(-.012,-.004,v.y);}gl_FragColor=vec4(q,1.);""".replace("\n",""))
# ---- the colours, by the height of the sun: zenith, horizon away from it, horizon under it
_K("let SOLEL=40;function paint(force){","""const AIRK=[[16,[.040,.145,.46],[.46,.60,.76],[.60,.66,.70]],[7,[.036,.118,.37],[.30,.38,.54],[.88,.58,.27]],[1.5,[.028,.078,.26],[.23,.21,.36],[1.02,.36,.085]],[-2,[.018,.050,.18],[.125,.118,.245],[.84,.225,.045]],[-5.5,[.010,.028,.112],[.050,.062,.150],[.36,.098,.042]],[-9,[.009,.022,.078],[.034,.050,.112],[.115,.062,.066]],[-13,[.006,.016,.058],[.022,.036,.082],[.030,.040,.078]]];
const airAt=(el,k,o)=>{let i=0;while(i<AIRK.length-2&&el<AIRK[i+1][0])i++;const a=AIRK[i],b=AIRK[i+1],t=Math.max(0,Math.min(1,(a[0]-el)/(a[0]-b[0])));return o.setRGB(mixn(a[k][0],b[k][0],t),mixn(a[k][1],b[k][1],t),mixn(a[k][2],b[k][2],t))};
let SOLEL=40;function paint(force){""")
_K("scene.fog.color.copy(cA);u.fg.value=w.fog;","""scene.fog.color.copy(cA);u.fg.value=w.fog;const el=s.el,tw=FKON?sstep(-14,-9,el)*(1-sstep(11,24,el)):0,cw=tw*(1-cl*.85)*(1-w.fog*.9);u.sn.value=1-sstep(-13,-7.5,el);
 if(FKON){u.tw.value=tw;airAt(el,1,u.zt.value);airAt(el,2,u.ha.value);airAt(el,3,u.hs.value);u.ha.value.lerp(cA,1-cw);u.hs.value.lerp(cA,1-cw);const ce=Math.cos(el*Math.PI/180);u.sv.value.set(s.x*ce,Math.sin(el*Math.PI/180),s.z*ce).normalize();u.sc.value.setRGB(1,mixn(.42,.88,sstep(-1,14,el)),mixn(.10,.66,sstep(0,20,el)));u.sk.value=1+sstep(-5,-.5,el)*(1-cl)*(1-w.fog)*mixn(1,.62,sstep(4,20,el));
  const n=Math.hypot(s.x,s.z)||1,A_=u.ha.value,S_=u.hs.value;FK.set([A_.r,A_.g,A_.b,S_.r,S_.g,S_.b,s.x/n,1-sstep(2,16,el),s.z/n,1,mixn(1.0,1.35,cw)*(1+w.fog),0]);scene.fog.color.setRGB(mixn(A_.r,S_.r,.1),mixn(A_.g,S_.g,.1),mixn(A_.b,S_.b,.1))}""")
_K("sunC.set(A.sun).lerp(cB.set(B.sun),k);","sunC.set(A.sun).lerp(cB.set(B.sun),k);if(FKON&&!moon)sunC.lerp(cB.set('#ff7e35'),.75*(1-sstep(0,9,el)));")
_K("scene.environmentIntensity=mx('env')*(1+cl*(nf>.5?0:.12))*(1-w.rain*.12);","scene.environmentIntensity=mx('env')*(1+cl*(nf>.5?0:.12))*(1-w.rain*.12)*(FKON?1-.52*(1-sstep(-4,2,s.el))*sstep(-14,-8,s.el):1);")
_K("const GREY=[.62,.66,.70],","const FKON=!LITE&&!/[?&]oldair/.test(location.search),GREY=[.62,.66,.70],")
# ---- beams: the bright sky around the sun drawn out between the buildings
_K("bl:{value:null},wt:{value:0},","bl:{value:null},sr:{value:new THREE.Vector4},wt:{value:0},")
_K("fragmentShader:`varying vec2 u;uniform sampler2D m,a,bl;","fragmentShader:`varying vec2 u;uniform vec4 sr;uniform sampler2D m,a,bl;")
_K("c+=texture2D(bl,u).rgb*.62;","c+=texture2D(bl,u).rgb*.62;if(sr.z>.01){vec3 r=vec3(0.);float j=fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))));for(int i=0;i<${touch?8:14};i++){float t=(float(i)+j)/${touch?'8.':'14.'};r+=min(texture2D(bl,mix(u,sr.xy,t*.85)).rgb,vec3(3.))*(1.-t*.7);}vec2 q=(u-sr.xy)*vec2(sr.w,1.);r=max(r/${touch?'8.':'14.'}-.10,0.);c+=r*sr.z*exp(-dot(q,q)*3.2);}")
_K("U2.vi.value.copy(cam.matrixWorld);","U2.vi.value.copy(cam.matrixWorld);{const v=SRV.copy(skyM.uniforms.sv.value).transformDirection(cam.matrixWorldInverse),R=U2.sr.value;if(FKON&&v.z<-.25){const p=cam.projectionMatrix.elements,X=p[0]*v.x/-v.z*.5+.5,Y=p[5]*v.y/-v.z*.5+.5,o=Math.max(0,Math.abs(X-.5)-.5,Math.abs(Y-.5)-.5);R.set(X,Y,Math.max(0,1-o*2.2)*(skyM.uniforms.sk.value-1)*.85,cam.aspect)}else R.z=0}")
_K("const POST={on:","const SRV=new V;const POST={on:")
