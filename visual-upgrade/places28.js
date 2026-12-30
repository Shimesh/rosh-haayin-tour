 /* ===== schools found in the second search of 25 Dec 2026 ===== */
 // the national flag: two stripes and the star of David, drawn once and shared by every flag
 const flagTex={},flagIL=(p,t,w,h,sag=-.12,kind='il')=>{if(!flagTex[kind]){const c=document.createElement('canvas');c.width=660;c.height=480;const x=c.getContext('2d');x.fillStyle='#fbfbfd';x.fillRect(0,0,660,480);if(kind==='il'){x.fillStyle=x.strokeStyle='#0038b8';x.fillRect(0,45,660,75);x.fillRect(0,360,660,75);x.lineWidth=17;x.lineJoin='miter';for(const s of [1,-1]){x.beginPath();for(let i=0;i<3;i++){const a=-s*1.5708+i*2.0944;x[i?'lineTo':'moveTo'](330+Math.cos(a)*92,240+Math.sin(a)*92)}x.closePath();x.stroke()}}else{x.fillStyle='#2456a8';x.font='bold 120px sans-serif';x.textAlign='center';x.fillText('ראש העין',330,280)}const q=new THREE.CanvasTexture(c);q.colorSpace=THREE.SRGBColorSpace;q.anisotropy=4;flagTex[kind]=new THREE.MeshStandardMaterial({map:q,roughness:.85,side:THREE.DoubleSide})}
  const G=new THREE.PlaneGeometry(w,h,14,1),P=G.attributes.position,L=Math.hypot(...t),n=[-t[1]/L,t[0]/L];for(let i=0;i<P.count;i++){const u=P.getX(i)+w/2,v=P.getY(i)-h/2,k=Math.sin(u*5.2)*.07*u;P.setXYZ(i,p[0]+t[0]/L*u+n[0]*k,p[1]+v+sag*u,p[2]+t[1]/L*u+n[1]*k)}G.computeVertexNormals();const m=new THREE.Mesh(G,flagTex[kind]);m.castShadow=true;scene.add(m)};
 {// Shia: name over the door, silver railing on the pavement, the yard with its sail, picnic huts and running track
  const n=[.845,.535],t=side(n),d=[1475.6,1530.1],e=[1461.1,1553],m=(k,o=0)=>[d[0]+(e[0]-d[0])*k+n[0]*o,d[1]+(e[1]-d[1])*k+n[1]*o],[lo,Y]=span([m(0),m(1)]);
  board('שיא   בית חינוך ע"ש אורה הרצוג',m(.87,2.12),n,Y+3.8,6.4,{bg:'#d3d2cd',fg:'#17191b'});
  for(let i=0;i<9;i++){const a=m(-.05+i*.13,8.4),b=m(-.05+i*.13+.115,8.4);rail([a,b],null,1.1,'#8d959b',1.6)}
  const w=[-.845,-.535],c=(k,o)=>[1440.6+(1453.1-1440.6)*k+w[0]*o,1531+(1511.1-1531)*k+w[1]*o],P=(k,o,h)=>{const q=c(k,o);return[q[0],H(...q)+h,q[1]]};
  pad([c(-.1,1.5),c(1.05,1.5),c(1.05,7),c(-.1,7)],'#cfe89a',GRASS,3,.06);
  const s=[P(.55,2,4.6),P(1,2,3.4),P(1,8,4.8),P(.55,8,3.2)];for(const q of s)cyl(q[0],q[2],.13,q[1]-5.2,q[1]+.3,'#7b838a',WHITE,1,8);g.quad(s[0],s[1],s[2],s[3],'#d9a95e',WHITE);g.quad(s[3],s[2],s[1],s[0],'#c4954c',WHITE);
  for(const k of [.1,-.25]){const q=c(k,10.5),h=H(...q);for(const x of [-1.4,1.4])for(const z of [-1.1,1.1])g.box([q[0]+x,q[1]+z],[1,0],[0,1],.14,.14,h-.1,h+2.5,'#b8895a',SLAT,1);g.box(q,[1,0],[0,1],3.6,3,h+2.5,h+2.62,'#a87b50',SLAT,1);table(q[0],q[1],0)}
  spot('בית ספר שיא',1468,-1542,1493,-1556,'בית ספר',0);done()}
 {// Afek: name on the concrete band, white columns and canopy of the right wing, blue sign, globe, flag and rocks
  const n=[.215,-.977],t=side(n),a=[-273.2,-500.3],b=[-258.6,-497],m=[(a[0]+b[0])/2,(a[1]+b[1])/2],n2=[.977,.215],c=(k,o)=>[-273.2+3.9*k+n2[0]*o,-500.3-17.6*k+n2[1]*o],Y=Math.max(H(-273,-500),H(-259,-497),H(-300,-490),H(-283,-520));
  board('אפק - בית ספר ניסויי לקיימות',m,n,Y+4.15,7.6,{bg:'#cdbf9d',fg:'#2f6fb6',out:.8});
  for(let i=0;i<6;i++){const q=c(.12+i*.15,1.5);g.box(q,n2,[-n2[1],n2[0]],.42,.42,H(...q)-.4,Y+4.6,'#f4f2ec',PLAST,3)}g.box(c(.5,.9),[-n2[1],n2[0]],n2,16.5,1.9,Y+4.5,Y+5,'#f4f2ec',PLAST,3);
  {const q=c(.83,3);g.box(q,[-n2[1],n2[0]],n2,4.6,3.4,Y+2.75,Y+3.65,'#dccba6',PLAST,3);const p=c(.93,4.3);cyl(p[0],p[1],.21,H(...p)-.3,Y+2.75,'#f4f2ec',WHITE,1,14)}
  {const q=[c(.06,3.4)[0],c(.06,3.4)[1]],h=H(...q);cyl(q[0],q[1],.5,h,h+.3,'#dccba6',PLAST,2,10);const cv=document.createElement('canvas');cv.width=512;cv.height=256;const x=cv.getContext('2d'),r=rng(28);x.fillStyle='#2b7fb0';x.fillRect(0,0,512,256);for(const [a,b,w2,k] of [[90,80,60,'#6f9c4a'],[140,165,34,'#5f8f45'],[270,120,48,'#d2b26a'],[300,60,70,'#86a653'],[390,75,60,'#c5a765'],[430,185,30,'#c98f55']]){x.fillStyle=k;for(let i=0;i<16;i++){x.beginPath();x.ellipse(a+(r()-.5)*w2*1.3,b+(r()-.5)*w2,w2*(.18+r()*.25),w2*(.14+r()*.2),r()*3,0,7);x.fill()}}x.fillStyle='#eef3f5';x.fillRect(0,0,512,14);x.fillRect(0,240,512,16);const tx=new THREE.CanvasTexture(cv);tx.colorSpace=THREE.SRGBColorSpace;const M=new THREE.Mesh(new THREE.SphereGeometry(1.15,28,18),new THREE.MeshStandardMaterial({map:tx,roughness:.6}));M.position.set(q[0],h+1.4,q[1]);M.rotation.y=3.9;M.castShadow=true;scene.add(M)}
  {const q=c(1.12,8),h=H(...q),v=[.5,-.866],s=side(v);g.box(q,s,v,2.1,.22,h-.1,h+3.6,'#3d86f0',WHITE);board('אפק',q,v,h+2.8,2,{bg:'#3d86f0',fg:'#f2c62e'});for(let i=0;i<5;i++){const r=c(1.18+i*.035,9.5+i*1.1),z=H(...r);dome(r[0],r[1],z-.15,.75-i*.06,.7,'#d8cdb4',STONE)}
   const f=c(.75,9.5),z=H(...f);cyl(f[0],f[1],.05,z,z+5.4,'#9aa0a5',WHITE,1,8);flagIL([f[0],z+5.3,f[1]],[.8,.6],1.65,1.15)}
  pad(W(-272.6,500.6,-258.4,497.5,-255,513,-269,517.6),'#c4b0a2',BRICKS,1.6,.06);
  spot('בית ספר אפק',-266,500,-259,516,'בית ספר',0);done()}
 {// City hall on Shilo street: sign over the door, two flags, the round white planter and the palms beside it
  const Y=Math.max(H(-561,306),H(-541,305),H(-541,321),H(-560,325)),n=[0,1];board('עיריית ראש העין',[-550.6,320.8],n,Y+4.1,4.4,{bg:'#f4f6f6',fg:'#1d3f86',out:.3});
  for(const [x,k] of [[-547.2,1],[-546.4,0]]){const h=Y+3.2,z=323.2;cyl(x,z,.035,H(x,z),h+1.9,'#c9ccce',WHITE,1,7);if(k)flagIL([x,h+1.8,z],[.38,.925],1.45,1.02,-.3);else flagIL([x,h+1.8,z],[.38,.925],1.45,1.02,-.3,'city')}
  pad(W(-552.9,-321,-548,-321,-546.5,-334,-552.9,-334),'#d9bd98',PLAST,2,.07);for(let i=0;i<9;i++){const a=.2+i*.17,x=-543.6-Math.cos(a)*3.2,z=321.6+Math.sin(a)*4.6;g.box([x,z],[Math.sin(a),Math.cos(a)],[-Math.cos(a),Math.sin(a)],.95,.22,H(x,z)-.2,H(x,z)+.85,'#f0ede4',PLAST,2)}
  spot('עיריית ראש העין',-547,-318,-546,-336,'מוסדות',0);done()}
 {// Haim Guri school: the concrete gate with the greeting, the guard's booth and the bars
  const t=[.906,.423],n=[-.423,.906],o=[1841,1193.5],p=(u,d=0)=>[o[0]+t[0]*u+n[0]*d,o[1]+t[1]*u+n[1]*d],Y=Math.max(H(...p(-8)),H(...p(8)),H(...p(0))),B=(u,d,w,dp,y0,y1,c,l=PLAST)=>g.box(p(u,d),t,n,w,dp,y0,y1,c,l,3);
  B(-1,0,16.5,1.1,Y+2.75,Y+3.75,'#c3c0ae');B(-9,0,.5,1.1,Y-1.5,Y+2.75,'#c3c0ae');B(9.2,-.6,4.4,3.4,Y-1.5,Y+3.75,'#c3c0ae');B(10.1,2.82,1.3,.06,Y+1.1,Y+2.8,'#8fa3ad',WHITE);B(7.9,2.82,1.4,.06,Y+1.1,Y+2.7,'#22292d',WHITE);
  for(let u=-8.6;u<6.9;u+=.17){const q=p(u);g.box(q,t,n,.035,.035,Y+.08,Y+2.3,'#8b9096',WHITE)}for(const y of [.15,1.2,2.25])B(-.9,0,15.6,.05,Y+y,Y+y+.06,'#8b9096',WHITE);for(const u of [-5,-1,3])B(u,0,.12,.12,Y-.3,Y+2.6,'#777d83',WHITE);
  board('ברוכים הבאים לבית חינוך פסגות ע"ש חיים גורי',p(-1,1.12),n,Y+3.25,9.4,{bg:'#c3c0ae',fg:'#2f6f9f'});rail([p(-9.2),p(-22)],null,2,'#7d848a',2);rail([p(11.5),p(24)],null,2,'#7d848a',2);
  pad([p(-9,-9),p(11,-9),p(11,4),p(-9,4)],'#d9c6ae',BRICKS,1.6,.06);spot('בית ספר חיים גורי, השער',1841,-1193,1835,-1207,'בית ספר',0);done()}
