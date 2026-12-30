# 5.4: what an iPhone is asked to draw and to hold
a=s.index("const L=localStorage,o=JSON.parse(L.heavy||'null');");b=s.index("const up=()=>",a)
s=s[:a]+"""const L=localStorage,o=JSON.parse(L.heavy54||'null');if(o&&Date.now()-o.t<3*864e5)n=o.n;const on=+L.alive||0;if(on&&Date.now()-on<36e5){n=Math.min(3,Math.max(n,1)+1);L.heavy54=JSON.stringify({t:Date.now(),n});L.fell=L.where||'בזמן הטעינה';window.__fell=L.fell;L.removeItem('where')}window.__lv=n;"""+s[b:]
R("L.alive=Date.now()}catch{}};up();","L.alive=Date.now()}catch{}};window.__heavy=()=>{try{L.heavy54=JSON.stringify({t:Date.now(),n:Math.min(3,Math.max(window.__lv,1)+1)});L.where='כרטיס המסך, '+(L.where||'טעינה')}catch{}};up();setInterval(()=>{try{if(!document.hidden&&window.__t){L.alive=Date.now();L.where=({intro:'פתיחה',walk:'הליכה',tour:'סיור'}[st.mode]||st.mode)+(drone?' מלמעלה':'')+', '+Math.round(performance.now()/1000)+' שניות'}}catch{}},3000);")
R("antialias:true,powerPreference","antialias:LITE<2,powerPreference")
R("c.width=2048;c.height=1024;const g=c.getContext('2d',{willReadFrequently:true}),o=Math.round((t.to-t.from)*2048);for(const k of [-2048,0,2048])g.drawImage(t.b,o+k,0,2048,512);","c.width=2048;c.height=1024;const g=c.getContext('2d',{willReadFrequently:true}),o=Math.round((t.to-t.from)*2048);for(const k of [-2048,0,2048])g.drawImage(t.b,o+k,0,2048,512);t.b.close?.();")
R("t.tex=new THREE.CanvasTexture(c);t.tex.colorSpace","{const d=document.createElement('canvas');d.width=LITE?1024:2048;d.height=d.width/2;d.getContext('2d').drawImage(c,0,0,d.width,d.height);t.tex=bye(new THREE.CanvasTexture(d))}t.tex.colorSpace")
R("t.envm=pm.fromEquirectangular(q).texture;q.dispose()}","t.envm=pm.fromEquirectangular(q).texture;q.dispose();c.width=c.height=1;e.width=1}")
# the relief of the materials at half size
R("function layers(bmp,srgb){const n=bmp.height/512,c=document.createElement('canvas');c.width=512;c.height=512*n;","function layers(bmp,srgb){const n=bmp.height/512,Z=LITE&&!srgb?256:512,c=document.createElement('canvas');c.width=Z;c.height=Z*n;")
R("g.drawImage(bmp,0,0);const t=new THREE.DataArrayTexture(new Uint8Array(g.getImageData(0,0,512,512*n).data.buffer),512,512,n)","g.drawImage(bmp,0,0,Z,Z*n);const t=new THREE.DataArrayTexture(new Uint8Array(g.getImageData(0,0,Z,Z*n).data.buffer),Z,Z,n)")
# how far: streets and houses in detail, houses at all, trees with every leaf
R("LITE>1?240:weak||tier||LITE?340:480,RH=high?0:tier>1||LITE>1?60:weak||tier||LITE?95:175;","LITE>2?130:LITE>1?200:LITE?280:weak||tier?340:480,RH=high||LITE>2?0:LITE>1?45:tier>1?60:LITE?75:weak||tier?95:175,FAR=!LITE?1e9:high?(LITE>2?1500:LITE>1?2600:4200):LITE>2?600:LITE>1?900:1500;")
R("for(const T of TILES.values()){T.d=dist(T);if(T.imp)T.imp.count=","for(const T of TILES.values()){T.d=dist(T);T.away=T.d>FAR;if(T.imp)T.imp.visible=!T.away;if(T.imp)T.imp.count=")
R("(T.d<1200||!weak?1:.6)+(T.nt-T.nb)*(T.d<300?1:T.d<700?(weak?.4:.7):T.d<1300&&!weak?.3:0)","(T.d<1200||!weak&&!LITE?1:.6)+(T.nt-T.nb)*(T.d<300?1:T.d<700?(weak||LITE?.4:.7):T.d<1300&&!weak&&!LITE?.3:0)")
R("for(const m of T.low||[])m.visible=!T.hi;","for(const m of T.low||[])m.visible=!T.hi&&!T.away;")
R("NEAR=weak||LITE?48:touch?60:80","NEAR=LITE>1?30:LITE?42:weak?48:touch?60:80")
R("const M=weak?70:touch?130:260;","const M=LITE>1?34:weak||LITE?70:touch?130:260;")
R("scene.fog.far=(hi?7500:weak||tier?2600:4200)","scene.fog.far=(hi?7500:LITE>2?760:LITE>1?1100:LITE?1900:weak||tier?2600:4200)")
R("window.__t={","if(LITE)document.documentElement.classList.add('lite');if(window.__fell){const e=$('inow');e.after(Object.assign(document.createElement('small'),{id:'ifell',textContent:'בפעם הקודמת הדף נסגר ('+window.__fell+'). הפעם הוא עולה קל יותר.'}))}\nwindow.__t={")
# parked and moving cars, each of 1,400 triangles, by the hundred: fewer of them on a phone
s=s.replace("parked=fleet(weak?260:700,true)","parked=fleet(LITE>1?90:LITE?170:weak?260:700,true)").replace("drone?(weak?420:800):weak?170:300","drone?(LITE?260:weak?420:800):LITE>1?90:LITE?130:weak?170:300").replace("moving=fleet(weak?110:300,false)","moving=fleet(LITE?90:weak?110:300,false)")
R("drone?(weak?900:1500):weak?260:430","drone?(weak||LITE?900:1500):weak||LITE?260:430") if s.count("drone?(weak?900:1500):weak?260:430")==1 else None
# what is spread over the whole city is drawn by the piece, only what is in view
R("function toChip(L){","""const PIECES=[];
function pieces(){for(const m of [...scene.children]){const g=m.geometry,x=g?.index;if(!m.isMesh||m.isInstancedMesh||!x?.array||x.count<24000||m.renderOrder===-97||g.boundingSphere?.radius*m.scale.x<450||!g.attributes.position.isInterleavedBufferAttribute)continue;
 const C=new Map,I=x.array,p=g.attributes.position,sx=m.scale.x;for(let i=0;i<x.count;i+=3){const a=I[i],k=Math.floor((p.getX(a)*sx+m.position.x)/400)+'_'+Math.floor((p.getZ(a)*sx+m.position.z)/400);let l=C.get(k);l||C.set(k,l=[]);l.push(I[i],I[i+1],I[i+2])}
 if(C.size<3)continue;const v=new THREE.Vector3;let first=true;for(const l of C.values()){const q=new THREE.BufferGeometry;for(const k in g.attributes)q.setAttribute(k,g.attributes[k]);const ix=new THREE.BufferAttribute(new I.constructor(l),1);let lo=new THREE.Vector3(9,9,9),hi=new THREE.Vector3(-9,-9,-9);for(const i of l){v.fromBufferAttribute(p,i);lo.min(v);hi.max(v)}q.boundingSphere=new THREE.Sphere(lo.clone().add(hi).multiplyScalar(.5),lo.distanceTo(hi)/2);ix.onUpload(freeUp);q.setIndex(ix);
  const c=q.boundingSphere.center,e={x:c.x*sx+m.position.x,z:c.z*sx+m.position.z,r:q.boundingSphere.radius*sx};if(first){m.geometry=q;m.frustumCulled=true;first=false;continue}const o=new THREE.Mesh(q,m.material);o.castShadow=m.castShadow;o.receiveShadow=m.receiveShadow;o.renderOrder=m.renderOrder;o.matrixAutoUpdate=false;m.add(o);e.o=o;PIECES.push(e)}}}
function toChip(L){""")
R("BIN.clear();toChip([scene]);let done=0;","pieces();BIN.clear();toChip([scene]);let done=0;")
R("jobs.sort((a,b)=>(a.T.d+(a.hi?90:0))-(b.T.d+(b.hi?90:0)))}","jobs.sort((a,b)=>(a.T.d+(a.hi?90:0))-(b.T.d+(b.hi?90:0)));if(LITE)for(const e of PIECES)e.o.visible=Math.hypot(e.x-st.x,e.z-st.z)-e.r<FAR}")
R("dens=weak?170:95;","dens=LITE?300:weak?170:95;")
R("170:tier>1?45:78;","170:tier>1||LITE>1?45:LITE?55:78;")

R("ren.shadowMap.enabled=true","ren.shadowMap.enabled=LITE<3")
# the trees of a tile as plain numbers, not a list of lists
