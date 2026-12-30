 /* ===== 3.3: five shopping centres, traced from the aerial photo and Street View ===== */
 // every wall of an outline: a -> q, its length, direction and outward normal
 const sides=P=>{P=cwP(P);return P.map((a,i)=>{const q=P[(i+1)%P.length],l=Math.hypot(q[0]-a[0],q[1]-a[1])||.01,t=[(q[0]-a[0])/l,(q[1]-a[1])/l];return{a,q,l,t,n:[-t[1],t[0]].map((v,k,A)=>v),at:(u,o=0)=>[a[0]+t[0]*u-t[1]*0+(-t[1])*o,a[1]+t[1]*u+t[0]*o]}})};
 const outw=(e,P)=>{const c=[P.reduce((s,p)=>s+p[0],0)/P.length,P.reduce((s,p)=>s+p[1],0)/P.length],m=e.at(e.l/2,.3);return inPoly(P,m[0],m[1])?-1:1};
 const walls=P=>sides(P).map(e=>{const s=outw(e,P);return{...e,n:[-e.t[1]*s,e.t[0]*s],at:(u,o=0)=>[e.a[0]+e.t[0]*u-e.t[1]*o*s,e.a[1]+e.t[1]*u+e.t[0]*o*s]}});
 const roofAC=(x,z,y,a=0)=>{const t=[Math.cos(a),Math.sin(a)],n=[-t[1],t[0]];g.box([x,z],t,n,1.5,.9,y+.12,y+1.15,'#dcdedd',WHITE);cyl(x+n[0]*.45,z+n[1]*.45,.36,y+1.15,y+1.2,'#53585c',WHITE,1,10)};
 const parap=(P,y,h,c,l=PLAST,s=3)=>{for(const e of walls(P))g.box(e.at(e.l/2,-.25),e.t,e.n,e.l,.25,y-.05,y+h,c,l,s)};
 const boiler=(x,z,y,a)=>{const t=[Math.cos(a),Math.sin(a)],n=[-t[1],t[0]];cyl(x,z,.29,y+.35,y+1.6,'#f1f1ee',WHITE,1,10);gl.quad([x+n[0]*.5-t[0]*.6,y+.25,z+n[1]*.5-t[1]*.6],[x+n[0]*.5+t[0]*.6,y+.25,z+n[1]*.5+t[1]*.6],[x+n[0]*1.9+t[0]*.6,y+.15,z+n[1]*1.9+t[1]*.6],[x+n[0]*1.9-t[0]*.6,y+.15,z+n[1]*1.9-t[1]*.6],'#101a2a',0);gl.quad([x+n[0]*.5+t[0]*.6,y+1,z+n[1]*.5+t[1]*.6],[x+n[0]*.5-t[0]*.6,y+1,z+n[1]*.5-t[1]*.6],[x+n[0]*1.9-t[0]*.6,y+.2,z+n[1]*1.9-t[1]*.6],[x+n[0]*1.9+t[0]*.6,y+.2,z+n[1]*1.9+t[1]*.6],'#101a2a',0)};

 /* --- Shilo: a horseshoe of flats over an arcade on pink columns, around a small square --- */
 {const IN=W(-286.3,-850.4,-294.3,-859.2,-304.9,-851.4,-319.2,-853.1,-329.8,-865,-328.9,-876.9,-321.2,-885.9),OUT=W(-300.2,-840.2,-322.3,-841.5,-341.2,-860.6,-343.3,-880.4,-332.8,-895.7),P=IN.concat(W(-332.8,-895.7,-343.3,-880.4,-341.2,-860.6,-322.3,-841.5,-300.2,-840.2)),[lo,hi]=span(P),Y=hi-.1,PL='#ecdcc0',PK='#d49c98',TE='#5f9f99',WD='#7a4030',F1=3.7,FH=3,TOP=F1+3*FH;
  prism(P,lo-1,Y+TOP,PL,PLAST,3.4,{rc:'#d3cdc0',rl:PLAST,rs:4});parap(P,Y+TOP,.85,PL);P.top=Y+TOP;solidP(P);
  const r=rng(33),isIn=e=>IN.some(p=>Math.hypot(p[0]-e.a[0],p[1]-e.a[1])<.1)&&IN.some(p=>Math.hypot(p[0]-e.q[0],p[1]-e.q[1])<.1);
  const rl=(e,u,w,o,y)=>{g.box(e.at(u,o-.05),e.t,e.n,w,.05,y+.98,y+1.05,TE);g.box(e.at(u,o-.05),e.t,e.n,w,.04,y+.2,y+.25,TE);const k=Math.round(w/.16);for(let i=0;i<=k;i++)g.box(e.at(u-w/2+w*i/k,o-.05),e.t,e.n,.02,.02,y+.2,y+1,TE,WHITE,1,false)};
  for(const e of walls(P)){const k=Math.max(1,Math.round(e.l/3.5)),st=e.l/k;if(isIn(e)){
    // the arcade: shop windows, the deck above them, columns, and the terrace rail
    for(let i=0;i<k;i++){const u=(i+.5)*st;op(e.at(u),e.n,st*.82,2.75,Y+.15,'#22303a',0,.05,gl,.5);op(e.at(u),e.n,st*.86,.62,Y+2.9,['#e9e6df','#dfe6ea','#efe3c8','#dcd6e2'][i%4],0,.08)}
    g.box(e.at(e.l/2,0),e.t,e.n,e.l+1.2,2.7,Y+F1-.15,Y+F1+.75,'#e9cdbd',PLAST,3);for(let i=0;i<=k;i++){const p=e.at(Math.min(e.l-.1,Math.max(.1,i*st)),2.35);cyl(p[0],p[1],.27,lo-.6,Y+F1-.15,PK,PLAST,2,12);if(i%3===1)cyl(p[0],p[1],.2,Y+F1+.75,Y+F1+3,PK,PLAST,2,10)}
    rl(e,e.l/2,e.l,2.6,Y+F1+.55);
    // brown timber over part of the terrace, balconies with teal rails, small windows
    if(e.l>7)for(const c of [.27,.76]){const u=e.l*c,w=Math.min(4.6,e.l*.34);g.box(e.at(u,0),e.t,e.n,w,2.5,Y+F1+2.72,Y+F1+2.84,WD,SLAT,1.2);for(const q of [-1,1])g.box(e.at(u+q*w*.46,2.3),e.t,e.n,.12,.12,Y+F1+.6,Y+F1+2.75,WD)}
    for(let s=1;s<4;s++)for(let i=0;i<k;i++){const u=(i+.5)*st,y=Y+F1+(s-1)*FH,z=r();if(s===1){op(e.at(u),e.n,1.7,2.1,y+.15,'#27333c',0,.05,gl,z<.4?1:0);continue}if(z<.36){g.box(e.at(u,0),e.t,e.n,2.9,1.35,y-.1,y+.42,PL,PLAST,3);rl(e,u,2.9,1.35,y+.25);op(e.at(u),e.n,1.6,2.1,y+.1,'#27333c',0,.05,gl,z<.15?1:0)}else{op(e.at(u),e.n,1.25,1.25,y+.85,'#f4f1ea',0,.04);op(e.at(u),e.n,1.05,1.05,y+.95,'#2a353d',0,.07,gl,z>.8?1:0);if(z>.55)g.box(e.at(u+1.15,0),e.t,e.n,.8,.32,y+.5,y+1.1,'#e6e6e2')}}}
   else for(let s=0;s<4;s++)for(let i=0;i<k;i++){const u=(i+.5)*st,y=Y+(s?F1+(s-1)*FH:.4),z=r();if(e.l<4&&i)continue;op(e.at(u),e.n,1.3,1.2,y+.9,'#f4f1ea',0,.04);op(e.at(u),e.n,1.1,1,y+1,'#2a353d',0,.07,gl,z<.35?1:0);if(z>.7)g.box(e.at(u,0),e.t,e.n,.8,.32,y+.15,y+.75,'#e6e6e2')}}
  // the two ends carry a covered roof terrace; boilers stand along the edge
  for(const [i,j] of [[0,1],[6,5]]){const p=[(IN[i][0]*2+IN[j][0])/3,(IN[i][1]*2+IN[j][1])/3],q=i?OUT[4]:OUT[0],m=[p[0]*.62+q[0]*.38,p[1]*.62+q[1]*.38],t=[(IN[j][0]-IN[i][0]),(IN[j][1]-IN[i][1])],l=Math.hypot(...t);t[0]/=l;t[1]/=l;const n=[-t[1],t[0]];g.box([m[0]-n[0]*2.6,m[1]-n[1]*2.6],t,n,5.6,5.2,Y+TOP+2.5,Y+TOP+2.68,WD,SLAT,1.3);for(const a of [-2.6,2.6])for(const b of [-2.4,2.4])g.box([m[0]+t[0]*a+n[0]*b,m[1]+t[1]*a+n[1]*b],t,n,.13,.13,Y+TOP,Y+TOP+2.5,WD)}
  for(let i=1;i<6;i++){const a=IN[i],b=[...OUT.slice(1,4),OUT[3],OUT[2]][Math.min(4,i-1)];for(const k of [.45,.62])boiler(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,Y+TOP,i*.7)}
  // the square: steps, planters, clipped bushes and the tall lamp
  pad(IN.concat([]),'#e3c0ab',BRICKS,2,.06);const c=[-307,872];for(let i=0;i<9;i++){const a=.15+i*.17,p=[c[0]+Math.cos(a)*8.5,c[1]+Math.sin(a)*8.5],e=H(...p),t=[-Math.sin(a),Math.cos(a)];g.box(p,t,[Math.cos(a),Math.sin(a)],1.5,.8,e-.3,e+.55,'#e2cfb2',STONE,1.6)}{const p=[-302,873.6],e=H(...p);cyl(p[0],p[1],.1,e-.2,e+9,'#9a9fa3',WHITE,1,10,.07);g.box([p[0],p[1]-.3],[1,0],[0,1],.3,.9,e+8.9,e+9.1,'#d5d7d8')}
  done();spot('המרכז המסחרי שילה',-318,-862,-303,-879,'חנויות סביב כיכר קטנה',1)}

 /* --- the veteran centre on Shabazi: a blind podium, white tiles with rows of small windows, a stone tower front and a blue glass drum --- */
 {const A=W(-1842.4,38.3,-1793.3,72.5,-1772.7,43.1,-1821.8,8.9),[lo,Y]=span(A),mx=(p,q,k)=>[p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k],ST='#ddd2c0',WT='#eef0ef',POD=8.4,FH=3.3,H1=POD+3*FH+.6,H2=POD+4*FH+1;
  prism(A,lo-1,Y+3.9,ST,STONE,1.7,{roof:false});prism(A,Y+3.9,Y+POD,WT,WHITE,1,{rc:'#cfcac0',rl:PLAST,rs:4});for(const e of walls(A)){g.box(e.at(e.l/2,0),e.t,e.n,e.l,.06,Y+3.85,Y+3.95,'#b9b2a4');for(let y=5;y<POD;y+=1.1)g.box(e.at(e.l/2,0),e.t,e.n,e.l,.012,Y+y,Y+y+.03,'#c9cccb',WHITE,1,false);for(let u=1.1;u<e.l;u+=1.1)g.box(e.at(u,0),e.t,e.n,.03,.012,Y+3.95,Y+POD,'#c9cccb',WHITE,1,false)}parap(A,Y+POD,.5,WT,WHITE,1);A.top=Y+POD;solidP(A);
  // long office block, set back from the west end, and the tower at the street
  const k0=.12,B=[mx(A[0],A[1],k0),mx(A[0],A[1],.80),mx(A[3],A[2],.80),mx(A[3],A[2],k0)],sh=(p,q,d)=>{const l=Math.hypot(q[0]-p[0],q[1]-p[1]);return[p[0]+(q[0]-p[0])*d/l,p[1]+(q[1]-p[1])*d/l]},B2=[sh(B[0],B[3],1.2),sh(B[1],B[2],1.2),sh(B[2],B[1],1.2),sh(B[3],B[0],1.2)],T0=[mx(A[0],A[1],.78),A[1],A[2],mx(A[3],A[2],.78)];
  prism(B2,Y+POD-.1,Y+H1,WT,WHITE,1,{rc:'#d0cbc1',rl:PLAST,rs:4});parap(B2,Y+H1,.8,WT,WHITE,1);
  for(const e of walls(B2)){const n=Math.floor(e.l/(e.l>25?3:4));for(let y=POD+1.1;y<H1;y+=1.1)g.box(e.at(e.l/2,0),e.t,e.n,e.l,.012,Y+y,Y+y+.03,'#c9cccb',WHITE,1,false);if(e.l>25)for(let s=0;s<3;s++)for(let i=0;i<n;i++){const u=(i+.5)*e.l/n,y=Y+POD+s*FH+.95;op(e.at(u),e.n,1.35,1.4,y-.06,'#c8a487',0,.03);op(e.at(u),e.n,1.15,1.2,y,'#2b4154',0,.06,gl,(i*7+s*3)%5?0:1);g.box(e.at(u,.06),e.t,e.n,1.15,.03,y+.72,y+.77,'#e6e2da')}}
  prism(T0,Y+3.9,Y+H2,ST,WHITE,1,{rc:'#cfc9bd',rl:PLAST,rs:4});parap(T0,Y+H2,1,ST,WHITE,1);
  for(const e of walls(T0)){const fr_=Math.abs(e.l-Math.hypot(A[1][0]-A[2][0],A[1][1]-A[2][1]))<.6&&e.n[0]>.3;for(let y=4.6;y<H2;y+=.72)g.box(e.at(e.l/2,0),e.t,e.n,e.l,.01,Y+y,Y+y+.025,'#b7ad9b',WHITE,1,false);
   if(fr_)for(const c of [.22,.56]){const u=e.l*c,w=e.l*.27;for(let s=0;s<4;s++){const y=Y+POD+s*FH-.6;op(e.at(u),e.n,w,1.5,y+.5,'#26425c',0,.05,gl,(s+c*10|0)%3?0:.7);op(e.at(u),e.n,w,.5,y+2,'#b9b0a2',0,.05)}op(e.at(u),e.n,w,3.1,Y+4.7,'#d9dbd8',0,.05);op(e.at(u),e.n,w*.86,2.5+w*.43,Y+.1,'#2a2320',.34,.1);op(e.at(u),e.n,w*.6,2.3,Y+.15,'#33424c',0,.13,gl,.6);op(e.at(u),e.n,w,.9,Y+3.75,'#3a3431',0,.12)}
   else if(e.l>8)for(let s=0;s<4;s++)for(let i=0;i<3;i++){const u=e.l*(i+.5)/3;op(e.at(u),e.n,1.6,1.5,Y+POD+s*FH,'#26425c',0,.05,gl,(s+i)%4?0:1)}}
  // the blue drum at the north corner, standing on a dark ring over the entrance
  {const p=mx(A[1],A[2],.10),R=4.7,n=30;for(let i=0;i<n;i++){const a=i/n*6.2832,b=(i+1)/n*6.2832,V=(t,y)=>[p[0]+Math.cos(t)*R,y,p[1]+Math.sin(t)*R];for(let s=0;s<5;s++){const y0=Y+4.6+s*FH,y1=y0+FH-.12;gl.quad(V(b,y0),V(a,y0),V(a,y1),V(b,y1),'#2f5f96',(i*3+s*5)%11?0:.8);g.quad(V(b,y1),V(a,y1),V(a,y1+.12),V(b,y1+.12),'#8fa3b5')}g.tri(V(a,Y+4.6),V(b,Y+4.6),[p[0],Y+4.6,p[1]],'#24282c',WHITE,[0,0],[1,0],[0,1])}cyl(p[0],p[1],R+.25,Y+4.2,Y+4.6,'#2d3236',WHITE,1,30);cyl(p[0],p[1],R,Y+4.6+5*FH-.12,Y+4.6+5*FH+.7,'#c9ccce',WHITE,1,30);cyl(p[0],p[1],2.1,Y-.3,Y+4.3,'#d7ccb9',STONE,1.6,20)}
  // the bakery: its name over the two arches; the clinic's on the floor above
  {const e=walls(A).find(e=>e.n[0]>.7);board('מאפיית הכפר',e.at(e.l*.22),e.n,Y+4.2,6.4,{bg:'#3a3431',fg:'#e2604f',out:.2});board('בית קפה קונדיטוריה',e.at(e.l*.56),e.n,Y+4.2,7,{bg:'#3a3431',fg:'#e2604f',out:.2});board('לאומית',e.at(e.l*.22),e.n,Y+11.1,4.6,{bg:'#ddd2c0',fg:'#4a5aa0',out:.12})}
  // cafe pavilion of glass on the pavement
  {const e=walls(A).find(e=>e.n[0]>.7),u=e.l*.52,o=e.at(u,.15),b=H(...e.at(u,2));for(const [w,d,y0,y1,c,L] of [[9.6,4.2,3,3.25,'#a9adb0',WHITE],[9.6,4.2,-.4,.75,'#8f9598',WHITE]])g.box(o,e.t,e.n,w,d,b+y0,b+y1,c,L);for(let i=0;i<=5;i++)g.box(e.at(u-4.7+i*1.88,4.2),e.t,e.n,.1,.1,b+.7,b+3,'#a9adb0');op(e.at(u,4.25),e.n,9.4,2.25,b+.75,'#33424c',0,.02,gl,.4)}
  for(let i=0;i<7;i++){const p=mx(mx(B2[0],B2[1],.12+i*.12),mx(B2[3],B2[2],.12+i*.12),i%2?.35:.65);roofAC(p[0],p[1],Y+H1,.6)}
  done()}

 /* --- HaSela mall: pink ends, a pale curved flank, a rounded bay, and a long metal vault along the roof --- */
 {const A=W(-141.8,630.3,-129.2,615,-176.5,576.5,-189.1,591.8),[lo,Y]=span(A),mx=(p,q,k)=>[p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k],PI='#dba999',PA='#e8e6e3',Hh=7.8;
  prism(A,lo-1,Y+Hh,PA,PLAST,3.4,{rc:'#cbc8c1',rl:PLAST,rs:4});parap(A,Y+Hh,.9,PA);A.top=Y+Hh;solidP(A);
  for(const e of walls(A)){if(e.l<25){const sw=e.n[0]<0;if(sw){op(e.at(e.l/2),e.n,e.l,Hh-2.6,Y+3.5,PI,0,.04,g,PLAST);const p=e.at(e.l*.5,.3),R=1.75;cyl(p[0],p[1],R,Y+3.2,Y+7.3,'#efece6',PLAST,2,18);for(let i=0;i<7;i++){const a=Math.atan2(e.n[1],e.n[0])-1.2+i*.34,b=a+.34,V=(t,y)=>[p[0]+Math.cos(t)*(R+.03),y,p[1]+Math.sin(t)*(R+.03)];gl.quad(V(b,Y+4.4),V(a,Y+4.4),V(a,Y+6.5),V(b,Y+6.5),'#55697a',0)}for(const u of [.2,.82])op(e.at(e.l*u),e.n,.6,1.9,Y+4.9,'#e9e4dc',0,.07)}
     else{for(const [u,y,w,h] of [[.2,4.6,1.4,1.1],[.42,4.6,1.4,1.1]])op(e.at(e.l*u),e.n,w,h,Y+y,'#33424c',0,.06,gl);for(const u of [.3,.36,.5])g.box(e.at(e.l*u,0),e.t,e.n,.09,.09,Y+.3,Y+6.4,'#b98a7c');op(e.at(e.l*.78),e.n,e.l*.36,1.7,Y+5.6,'#d9d3c8',0,.08)}}
   else{const pinkW=e.l*.10;op(e.at(pinkW/2),e.n,pinkW,Hh-.2,Y+.2,PI,0,.03,g,PLAST);op(e.at(e.l-pinkW/2),e.n,pinkW,Hh-.2,Y+.2,PI,0,.03,g,PLAST);const n=Math.round(e.l*.8/4.4);for(let i=0;i<n;i++){const u=e.l*.1+(i+.5)*e.l*.8/n;op(e.at(u),e.n,3.3,2.5,Y+.15,'#26323a',0,.05,gl,i%3?0:.6);op(e.at(u),e.n,3.5,.55,Y+2.85,['#dfe4e8','#e9dcc8','#d5dde0'][i%3],0,.08);op(e.at(u),e.n,1.3,1.5,Y+4.7,'#f2f0ec',0,.04);op(e.at(u),e.n,1.05,1.25,Y+4.82,'#3a4a56',0,.07,gl,i%4?0:1);if(i%2)g.box(e.at(u+1.5,0),e.t,e.n,.85,.34,Y+3.9,Y+4.5,'#e3e3df')}g.box(e.at(e.l/2,0),e.t,e.n,e.l*.8,1.5,Y+3.45,Y+3.58,'#c6c9ca',WHITE)}}
  // the vault: light sheets between ribs, with a round lantern at the avenue
  {const a=mx(mx(A[3],A[2],.42),mx(A[0],A[1],.42),.10),b=mx(mx(A[3],A[2],.42),mx(A[0],A[1],.42),.84),L=Math.hypot(b[0]-a[0],b[1]-a[1]),t=[(b[0]-a[0])/L,(b[1]-a[1])/L],n=[-t[1],t[0]],k=8,R=3.1,N=Math.round(L/4);const V=(s,i)=>{const q=Math.PI*i/k;return[a[0]+t[0]*s+n[0]*Math.cos(q)*R,Y+Hh+.3+Math.sin(q)*1.9,a[1]+t[1]*s+n[1]*Math.cos(q)*R]};for(let j=0;j<N;j++)for(let i=0;i<k;i++){const s=L*j/N,e=L*(j+1)/N-.18;const c=j%5===2?'#8fa0ab':'#e3e6e8';g.quad(V(s,i),V(s,i+1),V(e,i+1),V(e,i),c,WHITE);g.quad(V(s,i+1),V(s,i),V(e,i),V(e,i+1),c,WHITE)}for(const [s,d] of [[0,1],[L-.18,0]])for(let i=0;i<k;i++){const O=[a[0]+t[0]*s,Y+Hh+.3,a[1]+t[1]*s];g.tri(O,V(s,i),V(s,i+1),'#d5d8da',WHITE,[0,0],[1,0],[0,1]);g.tri(O,V(s,i+1),V(s,i),'#d5d8da',WHITE,[0,0],[1,0],[0,1])}}
  {const p=mx(mx(A[0],A[1],.3),mx(A[3],A[2],.3),.10);cyl(p[0],p[1],4.2,Y+Hh,Y+Hh+1.6,'#d6d2ca',PLAST,3,26);dome(p[0],p[1],Y+Hh+1.6,3.9,.8,'#bfc3c4',WHITE)}
  for(let i=0;i<9;i++){const p=mx(mx(A[0],A[3],.14+i*.09),mx(A[1],A[2],.14+i*.09),.82);roofAC(p[0],p[1],Y+Hh,.68)}
  {const p=mx(A[0],A[1],.75);board('קניון הסלע',[p[0],p[1]],walls(A).find(e=>e.l<25&&e.n[0]>0).n,Y+6.45,6,{bg:'#e9e4da',fg:'#3a4a78',out:.16})}
  done()}


 /* --- roof of Lev Tal: the ring of the atrium, the glass spine, the two brighter halls --- */
 {const px=(X,Z)=>[375+(X-755)*.159,352+(Z-391)*.159],P=W(386.9,-432.6,362.9,-433.7,360.7,-383.5,366.6,-370.7,365.6,-320.8,382.5,-320.4,382.8,-336.3,397,-342.9,399.1,-390.9,402,-410.6,392.6,-411),Y=P.reduce((m,p)=>Math.max(m,H(p[0],p[1])),-1e9)+4.63,c=px(812,343);
  for(let i=0;i<28;i++){const a=i/28*6.2832,b=(i+1)/28*6.2832,Q=(t,r,y)=>[c[0]+Math.cos(t)*r,Y+y,c[1]+Math.sin(t)*r];g.quad(Q(b,6.4,0),Q(a,6.4,0),Q(a,6.4,2.2),Q(b,6.4,2.2),'#ece7dc',PLAST,.6,.8);g.quad(Q(a,4.9,.1),Q(b,4.9,.1),Q(b,4.9,2.2),Q(a,4.9,2.2),'#ddd7ca',PLAST,.6,.8);g.quad(Q(b,6.4,2.2),Q(a,6.4,2.2),Q(a,4.9,2.2),Q(b,4.9,2.2),'#f3efe6',PLAST,.6,.4);gl.tri(Q(b,4.9,.9),Q(a,4.9,.9),Q(0,0,2.3),'#7f8f98',0,[0,0],[1,0],[0,1])}
  {const a=px(819,398),b=px(819,600),k=9;for(let i=0;i<k;i++){const z0=a[1]+(b[1]-a[1])*i/k,z1=a[1]+(b[1]-a[1])*(i+1)/k-.2,V=(u,y,z)=>[a[0]+u,Y+y,z];gl.quad(V(-2.9,.1,z0),V(-2.9,.1,z1),V(0,1.7,z1),V(0,1.7,z0),i%3?'#8fa0ab':'#6e8290',0);gl.quad(V(2.9,.1,z1),V(2.9,.1,z0),V(0,1.7,z0),V(0,1.7,z1),i%3?'#8fa0ab':'#6e8290',0);g.box([a[0],z1],[1,0],[0,1],5.9,.2,Y,Y+.35,'#d6d8d8')}}
  for(const [x0,z0,x1,z1,cl] of [[822,648,928,770,'#eceeee'],[672,668,820,780,'#cfcbc3'],[838,240,892,330,'#a9b2b7']]){const Q=[px(x0,z0),px(x1,z0),px(x1,z1),px(x0,z1)];cap(cwP(Q),Y+.12,cl,PLAST,3)}
  for(const [x0,z0,x1,z1] of [[716,196,822,196],[726,470,800,470],[840,460,905,460],[670,660,925,650]]){const p=px(x0,z0),q=px(x1,z1),l=Math.hypot(q[0]-p[0],q[1]-p[1]),t=[(q[0]-p[0])/l,(q[1]-p[1])/l];g.box([(p[0]+q[0])/2,(p[1]+q[1])/2],t,[-t[1],t[0]],l,.25,Y-.1,Y+.55,'#ece7dc',PLAST,3)}
  for(const [x,z] of [[745,240],[770,250],[745,290],[790,300],[760,430],[770,520],[760,590],[870,420],[875,500],[868,560],[700,710],[730,720],[770,740],[880,700]]){const p=px(x,z);roofAC(p[0],p[1],Y,0)}
  done()}

 /* --- the car parks beside them: asphalt and painted bays; the parked cars come with the tiles --- */
 for(const [x0,y0,x1,y1] of CITY.pk||[]){const a=[x0,-y0],b=[x1,-y1],l=Math.hypot(b[0]-a[0],b[1]-a[1]),t=[(b[0]-a[0])/l,(b[1]-a[1])/l],n=[-t[1],t[0]],c=(u,v)=>[a[0]+t[0]*u+n[0]*v,a[1]+t[1]*u+n[1]*v];pad([c(-2,-8),c(l+2,-8),c(l+2,8),c(-2,8)],'#e2ddd2',ROAD,2.6,.05);const k=Math.round(l/2.55);for(let i=0;i<=k;i++){const u=l*i/k;pad([c(u-.05,-2.4),c(u+.05,-2.4),c(u+.05,2.4),c(u-.05,2.4)],'#f2f2ee',WHITE,1,.066)}}
 done();
