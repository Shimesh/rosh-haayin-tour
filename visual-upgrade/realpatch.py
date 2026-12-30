# ---------- light worked out in advance, glass with rooms behind it, real people (src2/skylight.js, src2/peds.js)
R("/* ---------- photographed materials: 16 layers",open('src2/skylight.js').read()+"\n/* ---------- photographed materials: 16 layers")
i=s.index("/* people on the pavements: four frames of a stride */"); j=s.index("}))}})();\n",i)+len("}))}})();\n"); s=s[:i]+open('src2/peds.js').read()+s[j:]
R("const mShade=new THREE.MeshBasicMaterial({","const mShade=new THREE.MeshBasicMaterial({visible:false,")
R("color:new THREE.Color(1.5,1.28,1.15),map:leafT","color:new THREE.Color(1.16,1.2,.98),userData:{def:'#define LEAF\\n'},map:leafT")
R("const mImp=new THREE.MeshStandardMaterial({","const mImp=new THREE.MeshStandardMaterial({userData:{def:'#define LEAF\\n'},")
R("if(abs(L-4.)<.5){float y=","if(abs(L-2.)<.5){q.rgb=mix(av,q.rgb,.5);q.rgb=mix(vec3(dot(q.rgb,vec3(.333))),q.rgb,.62)*1.55;}if(abs(L-4.)<.5){float y=")
# glass: curtains, blinds or a dark room, each window its own
R("const mGlass=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.06,metalness:.1,envMapIntensity:1.6});","const mGlass=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.05,metalness:0,envMapIntensity:1.25,userData:{def:'#define GLASS\\n'}});")
R("s.vertexShader='attribute vec3 tx;varying float lit;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\nlit=tx.z;');s.fragmentShader='uniform float night;varying float lit;\\n'+s.fragmentShader.replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=night*lit*vec3(1.0,.56,.2);')",
"""s.vertexShader='attribute vec3 tx;varying vec3 gT;varying vec3 gP;\\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\\ngT=tx;gP=position;');s.fragmentShader='uniform float night;varying vec3 gT,gP;\\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
 float gCur=0.;{vec3 a=dFdx(gP),b=dFdy(gP);vec2 c=dFdx(gT.xy),d=dFdy(gT.xy);float e=c.x*d.y-c.y*d.x;if(abs(e)>1e-9){vec3 U=(a*d.y-b*c.y)/e,V=(b*c.x-a*d.x)/e,O=gP-U*(gT.x-.5)-V*(gT.y-.5);float wd=length(U),ht=length(V);if(abs(normalize(cross(U,V)).y)<.3&&ht>.7){vec3 k=floor(O*2.5+.5);float r1=fract(sin(dot(k,vec3(12.99,78.23,37.72)))*43758.55),r2=fract(r1*97.31),r3=fract(r1*41.17);float fd=1.-smoothstep(.02,.12,length(c)+length(d));
  float side=.12+.30*r2,x=min(gT.x,1.-gT.x);float folds=.80+.20*sin(gT.x*wd*42.+r3*6.);float cu=r1<.30?0.:r1<.72?smoothstep(side+.015,side-.015,x):1.;float bl=step(.86,r1);folds=mix(folds,.72+.28*smoothstep(.1,.35,abs(fract(gT.y*ht*22.)-.5)),bl);folds=mix(.82,folds,fd);cu*=r1<.72?1.:.86;cu*=step(ht,2.55);
  vec3 cc=mix(vec3(.62,.58,.52),mix(vec3(.55,.50,.42),vec3(.48,.53,.56),r2),r3)*folds;float in_=smoothstep(1.2,.1,gT.y)*.5+.35;diffuseColor.rgb=mix(vec3(.030,.032,.036)*(.6+in_),cc*.42,cu);gCur=cu;}}}`).replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=night*gT.z*mix(vec3(1.0,.56,.2),vec3(1.,.66,.34)*.8,gCur)*(.75+.35*gCur);')""")
R("work(st.mode==='intro'?14:jobs.length>8?11:6);alive(dt);","work(st.mode==='intro'?14:jobs.length>8?11:6);SKL.k.value&&SKL.step?.();alive(dt);")
R("async function enterHall(seat){if(HALL.on)return;HALL.on=true;","async function enterHall(seat){if(HALL.on)return;HALL.on=true;const skl=SKL.k.value;SKL.k.value=0;"); R("const out=()=>{HALL.on=false;","const out=()=>{HALL.on=false;SKL.k.value=skl;")
R("plan();fromLink();requestAnimationFrame(frame);","plan();fromLink();requestAnimationFrame(frame);skyLoad();")
R("window.__t={","window.__t={THREE,vehicles,lie,SKL,W:()=>walkers.W,")

# leaves let the sun through, and a crown is never black inside
R("mLeaf.onBeforeCompile=s=>{sway(s);s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;')};","mLeaf.onBeforeCompile=s=>{sway(s);s.uniforms.sunD=U.sunD;s.fragmentShader='uniform vec3 sunD;\\n'+s.fragmentShader.replace('#include <normal_fragment_begin>','vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;').replace('#include <color_fragment>','#include <color_fragment>\\ndiffuseColor.rgb*=vec3(.86,1.,.80);').replace('#include <lights_fragment_end>',`#include <lights_fragment_end>\n#if NUM_DIR_LIGHTS>0\n{vec3 sd=(viewMatrix*vec4(sunD,0.)).xyz;float bk=max(0.,-dot(normal,sd)*.6+.4),th=pow(max(0.,dot(normalize(vViewPosition),-sd)),3.);reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(.95,1.15,.45)*directionalLights[0].color*(bk*.10+th*.30)*.8;}\n#endif`)};")
# film-like tones: colours that fade gently toward white, with a little more bite than plain AgX
R("ren.toneMapping=THREE.ACESFilmicToneMapping;","ren.toneMapping=THREE.AgXToneMapping;{const k='color = agxDefaultContrastApprox( color );',c=THREE.ShaderChunk.tonemapping_pars_fragment;THREE.ShaderChunk.tonemapping_pars_fragment=c.replace(k,k+' color = pow(max(color,vec3(0.)),vec3(1.27)); { float l = dot(color,vec3(.2126,.7152,.0722)); color = l + 1.24*(color-l); }')}")
R("ex:.78,gnd","ex:1.72,gnd"); R("ex:1.0,gnd","ex:2.1,gnd"); R("ex:1.25,gnd","ex:1.55,gnd")

# car paint has a clear coat, car windows mirror the street
R("mat:new THREE.MeshStandardMaterial({map:t,roughness:.26,metalness:.1,envMapIntensity:1.25})","mat:new THREE.MeshStandardMaterial({map:t,roughness:.22,metalness:0,envMapIntensity:1.1,userData:{def:'#define CARP\\n'}})")
