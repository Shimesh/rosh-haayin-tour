/* ---------- light worked out in advance: how much open sky every spot in the city sees, at three heights (made by skyx.py and sky.c) ---------- */
const SKL={w:{value:null},c:{value:null},h:{value:null},b:{value:new THREE.Vector4(0,0,1,1)},hb:{value:new THREE.Vector4(0,0,1,1)},v:{value:new THREE.Vector4(0,0,640,0)},k:{value:0}};
THREE.ShaderChunk.aomap_pars_fragment+=`
#ifdef SKYL
uniform sampler2D skW,skC,skH;uniform vec4 skB,skHB,skV;uniform float skK;
float skyAt(vec3 p,vec3 N,float leaf){vec2 q=vec2(p.x+N.x*.6,-p.z-N.z*.6);float h=p.y-texture2D(skH,(vec2(p.x,-p.z)-skHB.xy)/skHB.zw).r-64.;vec2 d=abs(q-skV.xy);vec3 s=mix(texture2D(skC,(q-skB.xy)/skB.zw).rgb,texture2D(skW,q/1280.).rgb,skV.w*(1.-smoothstep(skV.z-70.,skV.z-8.,max(d.x,d.y))));
 float v=h<2.8?mix(s.r,s.g,clamp(h/2.8,0.,1.)):mix(s.g,s.b,clamp((h-2.8)/4.7,0.,1.));v=mix(v,1.,smoothstep(8.,20.,h));float up=clamp(N.y,0.,1.);float a=mix(min(1.,v*1.7),v*1.04,up);a=mix(a,1.,up*smoothstep(2.3,3.4,h));a*=1.-.45*clamp(-N.y,0.,1.);return mix(1.,clamp(a,0.,1.),skK*(1.-.55*leaf));}
#endif
`;
THREE.ShaderChunk.aomap_fragment+=`
#ifdef SKYL
{vec3 wp=cameraPosition-vViewPosition*mat3(viewMatrix),wn=normalize(normal*mat3(viewMatrix));
 float sa=skyAt(wp,wn,
 #ifdef LEAF
 1.
 #else
 0.
 #endif
 );
 // what the sky does not reach is lit by the walls and paving around it
 reflectedLight.indirectDiffuse*=mix(vec3(.26,.235,.21),vec3(1.),sa);reflectedLight.indirectSpecular*=mix(.12,1.,sa*sa);
 #ifdef CARQ
 {float fr=pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),4.);reflectedLight.indirectSpecular+=radiance*(kP*(.012+fr*.24)+kG*(.11+fr*.6)+kL*(.06+fr*.4))*mix(.35,1.,sa);}
 #endif
 #ifdef CARP
 {float dk=1.-smoothstep(.02,.10,dot(diffuseColor.rgb,vec3(.333))),fr=pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),4.);reflectedLight.indirectSpecular+=radiance*(mix(.012,.12,dk)+fr*mix(.22,.55,dk))*mix(.35,1.,sa);}
 #endif
 #ifdef GLASS
 reflectedLight.indirectSpecular+=radiance*(.10+.55*pow(1.-clamp(dot(normalize(vViewPosition),normal),0.,1.),3.))*mix(.35,1.,sa);
 #endif
}
#endif
`;
{const user=new WeakMap;Object.defineProperty(THREE.MeshStandardMaterial.prototype,'onBeforeCompile',{configurable:true,set(f){user.set(this,f)},get(){const f=user.get(this),m=this,w=function(s,r){s.uniforms.skW=SKL.w;s.uniforms.skC=SKL.c;s.uniforms.skH=SKL.h;s.uniforms.skB=SKL.b;s.uniforms.skHB=SKL.hb;s.uniforms.skV=SKL.v;s.uniforms.skK=SKL.k;f&&f.call(m,s,r);s.fragmentShader='#define SKYL\n'+(m.userData.def||'')+s.fragmentShader};w.toString=()=>'skyl'+(m.userData.def||'')+(f?f.toString():'');return w}})}
{const n=HW*HH,a=new Uint16Array(n);for(let i=0;i<n;i++)a[i]=THREE.DataUtils.toHalfFloat(hz[i]-64);const t=new THREE.DataTexture(a,HW,HH,THREE.RedFormat,THREE.HalfFloatType);t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;SKL.h.value=t;SKL.hb.value.set(HT.x0-HG/2,HT.y0-HG/2,HW*HG,HH*HG)}
{const e=new THREE.DataTexture(new Uint8Array([255,255,255,255]),1,1);e.needsUpdate=true;SKL.w.value=SKL.c.value=e}
const skyLoad=async()=>{try{const r=await fetch('real/sky.bin');if(!r.ok)return;const b=await r.arrayBuffer(),n=new DataView(b).getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,n))),tex=async k=>{const [o,l]=h.ix[k],i=await createImageBitmap(new Blob([new Uint8Array(b,4+n+o,l)],{type:'image/webp'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'}),t=new THREE.Texture(i);t.flipY=false;t.generateMipmaps=false;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t};
 SKL.c.value=await tex('all');SKL.b.value.set(h.x0,h.y0,h.w,h.h);SKL.k.value=1;
 const N=weak&&touch?1024:2048,q=N/4,win=new THREE.DataTexture(new Uint8Array(N*N*4).fill(255),N,N);win.wrapS=win.wrapT=THREE.RepeatWrapping;win.minFilter=win.magFilter=THREE.LinearFilter;win.needsUpdate=true;SKL.w.value=win;ren.initTexture(win);
 const slot=SKL.slot=new Map,mod=v=>((v%4)+4)%4,white=(()=>{const c=document.createElement('canvas');c.width=c.height=q;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,q,q);return c})();let busy=0,at='';
 SKL.step=()=>{const a=Math.round(st.x/320)-2,c=Math.round(-st.z/320)-2,k=a+'_'+c;if(k===at&&!SKL.todo||busy)return;at=k;const L=[];for(let i=a;i<a+4;i++)for(let j=c;j<c+4;j++)if(slot.get(mod(i)+'_'+mod(j))!==i+'_'+j)L.push([i,j]);SKL.v.value.x=(a+2)*320;SKL.v.value.y=(c+2)*320;SKL.todo=L.length>0;SKL.v.value.w=L.some(q=>Math.hypot(q[0]*320+160-st.x,q[1]*320+160+st.z)<390)?0:1;if(!L.length)return;busy=1;
  L.sort((p,r)=>Math.hypot(p[0]*320+160-st.x,p[1]*320+160+st.z)-Math.hypot(r[0]*320+160-st.x,r[1]*320+160+st.z));(async()=>{for(const [i,j] of L.slice(0,4)){const key=i+'_'+j;let t;if(h.ix[key]){t=await tex(key);if(q!==512){const c=document.createElement('canvas');c.width=c.height=q;c.getContext('2d').drawImage(t.image,0,0,q,q);t.image=c;t.needsUpdate=true}}else{t=new THREE.Texture(white);t.flipY=false;t.needsUpdate=true}ren.copyTextureToTexture(t,win,null,new THREE.Vector2(mod(i)*q,mod(j)*q));t.image.close?.();t.dispose();slot.set(mod(i)+'_'+mod(j),key)}})().catch(e=>console.warn(e)).finally(()=>busy=0);SKL.busy=()=>busy};
 }catch(e){console.warn(e)}};
