 /* ===== 7.4: the main entrance on road 444 (the white arch and its garden, the corner building), the fire station on Shlomo HaMelech, Shabazi's median and grey pavement. After Street View (2012), the aerial picture of 2026 and the city map ===== */
 {const r=rng(740),DK='#26323a',up=f=>{const k=gr;gr=g;f();gr=k},tri2=(a,b,c,cl,l=WHITE)=>{g.tri(a,b,c,cl,l,[0,0],[1,0],[0,1]);g.tri(a,c,b,cl,l,[0,0],[0,1],[1,0])},q2=(a,b,c,d,cl,l=WHITE,w=1,h=1)=>{g.quad(a,b,c,d,cl,l,w,h);g.quad(b,a,d,c,cl,l,w,h)};
  const lattice=(X,Y,h,a=.6)=>{const x=X,z=-Y,e=H(x,z),t=[Math.cos(a),Math.sin(a)],n=[-t[1],t[0]],c='#8d9498',p=(u,v,y)=>{const w=.42-.24*(y/h);return[x+t[0]*u*w+n[0]*v*w,e+y,z+t[1]*u*w+n[1]*v*w]};for(const [u,v] of [[-1,-1],[1,-1],[1,1],[-1,1]])for(let y=0;y<h;y+=h/4){const A=p(u,v,y),B=p(u,v,y+h/4);g.box([(A[0]+B[0])/2,(A[2]+B[2])/2],t,n,.08,.08,A[1],B[1],c)}
   const bar=(A,B)=>{const d=[0,.05,0];q2(A,B,B.map((v,i)=>v+d[i]),A.map((v,i)=>v+d[i]),c)},N=Math.round(h/.95);for(let i=0;i<N;i++){const y0=h*i/N,y1=h*(i+1)/N;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([u,v],k,L)=>{const [U,V]=L[(k+1)%4];bar(i%2?p(u,v,y0):p(U,V,y0),i%2?p(U,V,y1):p(u,v,y1))})}
   for(const y of [h-.5,h-1.6]){g.box([x,z],n,t,2.4,.12,e+y,e+y+.12,c);for(const s of [-1.05,0,1.05]){const q=[x+n[0]*s,z+n[1]*s];cyl(q[0],q[1],.06,e+y+.12,e+y+.4,'#7a4a3a',WHITE,1,6)}}solidP([[x-.5,z-.5],[x+.5,z-.5],[x+.5,z+.5],[x-.5,z+.5]])};

  const bush=(x,z,e,h,q,c='#a9bd78')=>{cyl(x,z,q*.7,e-.05,e+h*.45,c,HEDGE,.8,8,q);cyl(x,z,q,e+h*.45,e+h*.85,c,HEDGE,.8,8,q*.72);cyl(x,z,q*.72,e+h*.85,e+h,c,HEDGE,.8,8,q*.2)};

  /* ---- the white arch ---- */
  {const F=[-2037.5,320.8],E=[-2054.6,305.1],L=Math.hypot(E[0]-F[0],E[1]-F[1]),t=[(E[0]-F[0])/L,(E[1]-F[1])/L],n=[-t[1],t[0]],e0=Math.min(H(...F),H(...E)),WH='#f2f0ea',lerp=(T,s)=>{for(let i=1;i<T.length;i++)if(s<=T[i][0]){const a=T[i-1],b=T[i],k=(s-a[0])/(b[0]-a[0]),q=k*k*(3-2*k)*.35+k*.65;return a[1]+(b[1]-a[1])*q}return T[T.length-1][1]},
    TP=[[0,.25],[.1,1.6],[.2,2.95],[.3,4.1],[.45,5.4],[.61,6],[.76,5.35],[.9,4.3],[1,3.2],[1.1,1.9],[1.2,.1]],BT=[[0,-.4],[.29,-.4],[.36,2],[.45,3.9],[.53,5],[.61,5.5],[.76,4.8],[.9,3.6],[1,2.45],[1.1,1.05],[1.17,-.4],[1.2,-.5]],N=48,hw=s=>.5+.55*Math.max(0,1-s/.32),P=(s,v,y)=>[F[0]+t[0]*s*L+n[0]*v,e0+y,F[1]+t[1]*s*L+n[1]*v];
    for(let i=0;i<N;i++){const a=1.2*i/N,b=1.2*(i+1)/N,ya=lerp(TP,a),yb=lerp(TP,b),za=lerp(BT,a),zb=lerp(BT,b),wa=hw(a),wb=hw(b);g.quad(P(a,wa,za),P(b,wb,zb),P(b,wb,yb),P(a,wa,ya),WH,PLAST,.4,1);g.quad(P(b,-wb,zb),P(a,-wa,za),P(a,-wa,ya),P(b,-wb,yb),'#e9e6de',PLAST,.4,1);g.quad(P(a,wa,ya),P(b,wb,yb),P(b,-wb,yb),P(a,-wa,ya),'#fbfaf6',PLAST,.4,1);if(zb>-.3)g.quad(P(a,-wa,za),P(b,-wb,zb),P(b,wb,zb),P(a,wa,za),'#c9c6be',PLAST,.4,1)}
    for(const s of [1,-1]){const v=hw(.2)*s*1.02,w=.013;const q=[P(.2-w,v,1.05),P(.2+w,v,1.05),P(.2+w,v,1.55),P(.2-w,v,1.55)];s>0?g.quad(...q,'#3a3a38'):g.quad(q[1],q[0],q[3],q[2],'#3a3a38')}
    solidP([P(0,1.05,0),P(.33,.6,0),P(.33,-.6,0),P(0,-1.05,0)].map(p=>[p[0],p[2]]));
    // the ring at its foot, opening into the low wall that runs along the walk
    const c=[-2040,318.9],R=4.3,arc=(a,b,q=R)=>[...Array(25)].map((_,i)=>{const A=(a+(b-a)*i/24)*Math.PI/180;return[c[0]+Math.cos(A)*q,c[1]-Math.sin(A)*q]}),low=(Q,h,w=.34)=>{for(let i=1;i<Q.length;i++){const a=Q[i-1],b=Q[i];g.wall(...a,...b,w,-.4,h,WH,PLAST,2);const l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,m=[-(b[1]-a[1])/l*w/2,(b[0]-a[0])/l*w/2];solidP([[a[0]+m[0],a[1]+m[1]],[b[0]+m[0],b[1]+m[1]],[b[0]-m[0],b[1]-m[1]],[a[0]-m[0],a[1]-m[1]]])}};
    pad(arc(0,346).slice(),'#d9d2c4',PLAST,1.4,.1);low(arc(175,395),.85);
    low([[-2040.2,314.2],[-2039.3,311.2],[-2040.6,308.6],[-2044.2,307.4]],.55);
    // the rubble wall with its white coping
    const S_=[...Array(13)].map((_,i)=>{const k=i/12;return[-2065.8+27.1*k,305.7+1.3*k+Math.sin(k*Math.PI)*1.5]});for(let i=1;i<S_.length;i++){const a=S_[i-1],b=S_[i];g.wall(...a,...b,.6,-.6,1.95,'#e8d3ab',ROCK,1.5);g.wall(...a,...b,.74,1.95,2.12,'#efece4',PLAST,2);const l=Math.hypot(b[0]-a[0],b[1]-a[1]),m=[-(b[1]-a[1])/l*.35,(b[0]-a[0])/l*.35];solidP([[a[0]+m[0],a[1]+m[1]],[b[0]+m[0],b[1]+m[1]],[b[0]-m[0],b[1]-m[1]],[a[0]-m[0],a[1]-m[1]]])}
    // the garden: lawn, the stepped walk, beds of flowers by the pavement
    const G=W(-2072,-306.6,-2066,-303,-2037,-303,-2030,-309,-2028,-317.5,-2031.5,-324,-2041,-325.8,-2054,-324.2,-2064,-317.6);pad(G,'#f2f6c4',GRASS,3.2,.06);
    path(curve(W(-2069,-317.4,-2063.6,-321.6,-2054.5,-327,-2041,-328.4,-2030,-326.6,-2021.5,-321),6),4.2,'#ffffff',PAVE,1.7,.052);
    const wk=curve(W(-2066,-308.4,-2058,-309.6,-2050,-311.4,-2046.6,-314.6,-2044.4,-318.6),6);path(wk,2.3,'#e6cdbb',PAVE,1.7,.085);for(let i=2;i<wk.length;i+=3){const a=wk[i-1],b=wk[i],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,m=[-(b[1]-a[1])/l*1.15,(b[0]-a[0])/l*1.15];path([[b[0]+m[0],b[1]+m[1]],[b[0]-m[0],b[1]-m[1]]],.3,'#efe9dc',PLAST,1,.1)}
    const bed=curve(W(-2068.6,-311.2,-2063.4,-316.6,-2054,-323,-2041,-324.6,-2032.4,-323),8);path(bed,1.5,'#a98a6a',DRY,2,.075);for(let i=0;i<420;i++){const k=r()*(bed.length-1),j=Math.floor(k),a=bed[j],b=bed[Math.min(bed.length-1,j+1)],x=a[0]+(b[0]-a[0])*(k-j)+(r()-.5)*.6,z=a[1]+(b[1]-a[1])*(k-j)+(r()-.5)*1.1,e=H(x,z);cyl(x,z,.09,e-.02,e+.16,'#5f8a3c',HEDGE,.6,5);cyl(x,z,.05,e+.14,e+.24,['#e2b52c','#d9483b','#f2efe6','#e2b52c','#c65a9a'][Math.floor(r()*5)],WHITE,.6,5,.075)}
    for(let i=0;i<9;i++){const k=.12+i*.095,x=-2065.8+27.1*k,z=307.4+1.3*k+Math.sin(k*Math.PI)*1.5,e=H(x,z);bush(x,z,e,.62,.42,'#c3b06a')}
    lattice(-2022.5,-319.6,9.5,.5);spot('הקשת בכניסה הראשית',-2046,-313,-2047.5,-329.5,'הכניסה לעיר מכביש 444')}

  /* ---- the corner of Shlomo HaMelech and Etzel: glass below, three floors of stone, a set-back fourth ---- */
  {const f=fr(-1972,-328,41),Y=H(...f.at(14,-6)),lo=Y-2,ST='#d9c8a4',CP='#eee7d6',box=(u0,v0,u1,v1,a,b,c,l=STONE,s=2,o={})=>prism(f.R(u0,v0,u1,v1),Y+a,Y+b,c,l,s,{rc:'#d6d1c5',rl:PLAST,rs:3,lo:1,...o});
   solidP(f.R(0,-15.2,30.4,0));box(2.6,-14.8,20.4,-.6,-2,3.6,'#cdbb95');box(2.6,-14.8,20.4,-.6,3.6,10.1,ST);box(9.5,-13.6,20.4,-2.2,10.1,13.4,ST);box(14.8,-10.4,19.2,-4.4,13.4,15,ST);
   for(const y of [3.55,6.85,10.05])box(2.2,-15.2,20.8,-.2,y,y+.24,CP,PLAST);box(9.1,-14,20.8,-1.8,13.3,13.55,CP,PLAST);
   box(20.4,-14.8,30.2,-1.2,-2,3.4,'#cdbb95');box(20.2,-15,30.4,-1,3.4,3.62,CP,PLAST);
   const gls=(u,v,n,w,h,y,lit)=>{op(f.at(u,v),n,w+.14,h+.14,Y+y-.07,'#d9dcdc',0,.04);op(f.at(u,v),n,w,h,Y+y,'#3f5c70',0,.07,gl,lit)};
   const row=(a,b,v,n,y,h,k,lit)=>{const w=(b-a)/k;for(let i=0;i<k;i++)gls(a+w*(i+.5),v,n,w-.5,h,y,lit??(r()<.4?.8:.1))};
   row(3,20.2,-.6,f.n,.35,2.85,6,.93);row(20.6,30,-1.2,f.n,.35,2.7,4,.93);row(3,20.2,-.6,f.n,4.6,1.7,5);row(3,20.2,-.6,f.n,7.6,1.75,5);row(9.9,20,-2.2,f.n,11,1.6,3);
   for(const [u,n] of [[2.6,f.w],[20.4,f.t]])for(const y of [4.6,7.6])for(const v of [-3.6,-7.6,-11.6])gls(u,v,n,2.4,1.7,y,r()<.4?.8:.1);for(const y of [.6,4.6,7.6])row(3.2,20,-14.8,f.m,y,1.6,5);for(const v of [-4,-8,-12])gls(30.2,v,f.t,2.6,2.2,.6,.3);
   // the pergola over the terrace, tables of a cafe without a name
   for(let i=0;i<12;i++)g.box(f.at(21+i*.82,1.3),f.n,f.t,5,.1,Y+3.02,Y+3.2,'#efece4',WHITE);for(const u of [21,25.4,30])g.box(f.at(u,3.6),f.t,f.n,.14,.14,H(...f.at(u,3.6))-.2,Y+3.02,'#efece4',WHITE);
   for(const [u,v] of [[22.6,1.8],[25.6,1.4],[28.4,2]]){const p=f.at(u,v),e=H(...p);cyl(...p,.05,e,e+.72,'#4a4f54',WHITE,1,8);cyl(...p,.42,e+.72,e+.76,'#c9b08a',WHITE,1,14);for(const a of [.4,3.5]){const q=[p[0]+Math.cos(a)*.75,p[1]+Math.sin(a)*.75];g.box(q,[Math.cos(a),Math.sin(a)],[-Math.sin(a),Math.cos(a)],.42,.42,e+.02,e+.46,'#7a5f45',SLAT,.5)}}
   for(const [u,v] of [[5,-7],[7.4,-9],[12,-12.8]]){const p=f.at(u,v);roofAC(...p,Y+(u>9.5?13.6:10.3),.9)}pad(f.R(-.5,-.4,30.8,5.4),'#d9c7b6',PAVE,1.7,.06)}

  /* ---- the car park across the boulevard ---- */
  {pad(W(-1932.6,-301,-1878.6,-265.4,-1872.8,-272.6,-1880.4,-285,-1898.4,-300.6,-1920,-320),'#b3b2b0',ROAD,2.6,.05);const a=[-1931,-303.2],d=[.832,.555],n=[.555,-.832],pt=(u,v)=>[a[0]+d[0]*u+n[0]*v,-(a[1]+d[1]*u+n[1]*v)];for(let i=0;i<=20;i++){const u=1+i*2.9;path([pt(u,.2),pt(u+1.6,5)],.11,'#eceae2',WHITE,1,.075)}for(const i of [0,1,2])pad([pt(1.15+i*2.9,.3),pt(3.75+i*2.9,.3),pt(5.3+i*2.9,4.9),pt(2.7+i*2.9,4.9)],'#3f78ad',WHITE,2,.068)}

  /* ---- the fire station ---- */
  {const f=fr(-1943,-236.5,33.7),LOT=[[-9,9.6],[44.4,10.6],[62.6,-5.8],[65.3,-29.4],[-9.1,-28]],Y=Math.max(...[[0,0],[40,0],[40,-16.5],[0,-16]].map(q=>H(...f.at(...q))))+.05,WL='#ece8df',RD='#c5262b',GY='#8f9599',X=(u,v,y)=>{const p=f.at(u,v);return[p[0],Y+y,p[1]]};
   pad(LOT.map(q=>f.at(...q)),'#c6c5c3',ROAD,2.6,.06);pad(f.R(-1,-28,56,-17),'#dedbd4',PLAST,3,.075);
   // the hall: offices at the west end, bays to the east (the bays are an assumption, the outline is measured)
   const box=(u0,v0,u1,v1,a,b,c,l=PLAST,s=2.4,o={})=>prism(f.R(u0,v0,u1,v1),Y+a,Y+b,c,l,s,{rc:'#cfccc4',rl:PLAST,rs:3,lo:1,...o}),B=f.R(0,-16.2,40.2,0);B.top=Y+6.9;solidP(B);box(0,-16.2,40.2,0,-2,6.3,WL);
   for(const [u,v,w,d] of [[20.1,-16.1,40.6,.36],[20.1,-.1,40.6,.36]])g.box(f.at(u,v),f.t,f.n,w,d,Y+6.2,Y+6.95,'#d9d5cb',PLAST,2);for(const u of [.1,40.1])g.box(f.at(u,-8.1),f.n,f.t,16.4,.36,Y+6.2,Y+6.95,'#d9d5cb',PLAST,2);
   g.box(f.at(20.1,-16.24),f.t,f.n,40.3,.1,Y+5.5,Y+5.95,RD,WHITE);g.box(f.at(40.24,-8.1),f.n,f.t,16.3,.1,Y+5.5,Y+5.95,RD,WHITE);
   const win=(u,v,n,w,h,y)=>{op(f.at(u,v),n,w+.16,h+.16,Y+y-.08,'#c9ced2',0,.04);op(f.at(u,v),n,w,h,Y+y,DK,0,.07,gl,r()<.6?.8:.1)};
   for(let i=0;i<4;i++){const u=16.6+i*6;op(f.at(u,-16.2),f.m,4.9,4.75,Y-.1,GY,0,.03);for(let k=0;k<7;k++){const y=.02+k*.64;k===3?(op(f.at(u,-16.2),f.m,4.5,.6,Y+y,'#7b1b1f',0,.06),[-1.65,-.55,.55,1.65].forEach(s=>op(f.at(u+s,-16.2),f.m,.94,.46,Y+y+.07,DK,0,.08,gl,.8))):op(f.at(u,-16.2),f.m,4.5,.6,Y+y,k%2?'#bf242a':'#c92a30',0,.06)}const p=f.at(u,-16.4);g.box(p,f.t,f.n,.6,.3,Y+5.02,Y+5.16,'#f4efe2')}
   for(const u of [1.6,11.4])for(const y of [.95,4])win(u,-16.2,f.m,1.7,1.35,y);win(5.9,-16.2,f.m,4,1.35,4);for(const v of [-3.2,-6.6,-10,-13.4])for(const y of [.95,4])win(0,v,f.w,1.7,1.35,y);for(let i=0;i<11;i++){win(2.4+i*3.55,0,f.n,1.7,1.2,4.1);i%4!==2&&win(2.4+i*3.55,0,f.n,1.7,1.2,1)}for(const v of [-4,-8,-12])win(40.2,v,f.t,1.8,1.2,4.1);
   for(let i=0;i<5;i++)box(1.2,-14.4+i*2.6,2.4,-13+i*2.6,6.3,7.5,'#f1efe9');for(let i=0;i<5;i++){const p=f.at(13+i*5.2,-6-(i%2)*4);roofAC(...p,Y+6.3,.6)}
   // the entrance: a porch under two round-backed metal roofs
   for(const [u0,u1,v0,v1,h] of [[4.2,7.6,-21.6,-10,3.5],[7.9,10.6,-20.4,-14,3.1]]){const K=10;for(let i=0;i<K;i++){const a=Math.PI*i/K,b=Math.PI*(i+1)/K,m=(u0+u1)/2,w=(u1-u0)/2,A=[m-Math.cos(a)*w,h+Math.sin(a)*.75],E=[m-Math.cos(b)*w,h+Math.sin(b)*.75],vb=Math.min(v1,-16.1);g.quad(X(A[0],v0,A[1]),X(E[0],v0,E[1]),X(E[0],vb,E[1]),X(A[0],vb,A[1]),'#a4abb0',WHITE);g.quad(X(E[0],v0,E[1]-.03),X(A[0],v0,A[1]-.03),X(A[0],vb,A[1]-.03),X(E[0],vb,E[1]-.03),'#d5d8da',WHITE)}for(const u of [u0+.1,u1-.1]){const p=f.at(u,v0+.2);cyl(...p,.09,H(...p)-.2,Y+h+.05,'#a4abb0',WHITE,1,10)}}
   op(f.at(6,-16.2),f.m,2.6,2.55,Y-.02,'#d5d8da',0,.05);for(const s of [-.62,.62])op(f.at(6+s,-16.2),f.m,1.14,2.35,Y+.04,DK,0,.08,gl,.9);
   board('כבאות והצלה ראש העין',f.at(28,-16.2),f.m,Y+6.58,5.4,{bg:'#d9d5cb',fg:'#b01f24',out:.24});
   // the low east wing
   {const Q=f.R(43,-17.2,49.4,0);solidP(Q);box(43,-17.2,49.4,0,-2,3.5,'#f1eee7');box(40.2,-3.4,43,-.6,-2,3,'#b9bdbf',WHITE);for(const v of [-3,-7,-11,-14.8])win(49.4,v,f.t,1.5,1.1,1.1);for(const u of [44.8,47.6])win(u,-17.2,f.m,1.3,1.1,1.1);g.box(f.at(46.2,-17.24),f.t,f.n,6.4,.08,Y+3.1,Y+3.4,RD,WHITE)}
   // walls: whitewashed brick with white bars and red posts to the street, plain behind, two sliding gates
   const wl=(a,b,front)=>{const p=f.at(...a),q=f.at(...b),l=Math.hypot(q[0]-p[0],q[1]-p[1]),t=[(q[0]-p[0])/l,(q[1]-p[1])/l],n=[-t[1],t[0]];if(!front){g.wall(...p,...q,.25,-.5,2.1,'#d9d2c4',PLAST,2.4)}else{g.wall(...p,...q,.28,-.5,.8,'#f4f2ec',PLAST,2);const k=Math.max(1,Math.round(l/2.6));for(let i=0;i<=k;i++){const x=p[0]+t[0]*l*i/k,z=p[1]+t[1]*l*i/k,e=H(x,z);g.box([x,z],t,n,.12,.12,e+.7,e+1.95,RD)}for(let u=.2;u<l;u+=.24){const x=p[0]+t[0]*u,z=p[1]+t[1]*u,e=H(x,z);g.box([x,z],t,n,.035,.035,e+.8,e+1.8,'#f2f1ed',WHITE,1,false)}g.wall(...p,...q,.05,1.76,1.82,'#f2f1ed');g.wall(...p,...q,.05,.9,.95,'#f2f1ed')}
    solidP([[p[0]+n[0]*.18,p[1]+n[1]*.18],[q[0]+n[0]*.18,q[1]+n[1]*.18],[q[0]-n[0]*.18,q[1]-n[1]*.18],[p[0]-n[0]*.18,p[1]-n[1]*.18]])};
   wl([-9.1,-28],[-9,9.6]);wl([-9,9.6],[44.4,10.6]);wl([44.4,10.6],[62.6,-5.8]);wl([62.6,-5.8],[65.2,-29.2]);wl([-9.1,-28],[17.4,-28.7],1);wl([31.6,-29.2],[55.4,-29.3],1);
   // the gate stands open: its leaf is drawn back along the wall
   for(const [u0,u1,v] of [[17.8,24.6,-28.35],[48.4,55.2,-28.95]]){const p=f.at((u0+u1)/2,v),e=Math.max(H(...f.at(u0,v)),H(...f.at(u1,v)));for(let i=0;i<5;i++){const w=(u1-u0)/5;g.box(f.at(u0+w*(i+.5),v),f.t,f.n,w-.04,.06,e+.12,e+1.75,i%2?'#f2f0ea':RD)}g.box(p,f.t,f.n,u1-u0,.1,e+1.75,e+1.85,'#8f9599');g.box(p,f.t,f.n,u1-u0,.1,e+.05,e+.13,'#8f9599')}
   for(const u of [17.6,31.4,55.6,62.2]){const p=f.at(u,-29),e=H(...p);g.box(p,f.t,f.n,.4,.4,e-.3,e+2.25,'#efece5',PLAST,2);g.box(p,f.t,f.n,.5,.5,e+2.25,e+2.34,RD)}
   for(const [a,b] of [[18,31.2],[55.9,62]])pad([f.at(a,-28.6),f.at(b,-28.6),f.at(b,-33.6),f.at(a,-33.6)],'#c9c7c4',ROAD,2.6,.165);
   // three engines of no particular make: red, white roof, steel shutters, blue lamps
   const eng=(u,v,a,L=7.6)=>{const c=f.at(u,v),q=fr(c[0],-c[1],33.7+a),e=H(...c)+.08,bx=(x,y,w,d,y0,y1,cl,l=WHITE)=>q.B(x,y+d/2,w,d,e+y0,e+y1,cl,l),R_=[-L/2,-1.24,L/2,1.24];solidP(q.R(...R_));
    bx(-L/2+(L-2.3)/2,0,L-2.3,2.46,.62,3,'#c81f26');bx(-L/2+(L-2.3)/2,0,L-2.2,2.5,2.98,3.1,'#eceae5');bx(L/2-1.12,0,2.24,2.44,.55,2.75,'#c81f26');bx(L/2-1.2,0,2,2.4,2.72,2.86,'#eceae5');bx(0,0,L-.1,2.2,.4,.66,'#26282a');bx(L/2,0,.2,2.44,.42,.86,'#e8e6e0');
    for(const s of [1,-1]){const n=s>0?q.n:q.m,m=1.23*s;for(let i=0;i<3;i++){const w=(L-2.8)/3,x=-L/2+.25+w*(i+.5);op(q.at(x,m),n,w-.12,1.45,e+1.02,'#b9bec2',0,.02);for(let k=1;k<7;k++)op(q.at(x,m),n,w-.12,.025,e+1.02+k*.2,'#8f969b',0,.03)}op(q.at(L/2-1.05,m*.995),n,1.5,.95,e+1.55,'#1f2a31',0,.03,gl);op(q.at(-L/2+(L-2.3)/2,m),n,L-2.35,.2,e+.74,'#f3e14a',0,.025);op(q.at(L/2-1.1,m*.995),n,2.1,.2,e+.74,'#f3e14a',0,.025);
     for(const x of [L/2-1.3,-L/2+1.6]){const o=q.at(x,1.2*s),D=(rr,cl,k)=>{for(let i=0;i<14;i++){const a=i/14*6.2832,b=(i+1)/14*6.2832,P=A=>[o[0]+q.t[0]*Math.cos(A)*rr+n[0]*k,e+.46+Math.sin(A)*rr,o[1]+q.t[1]*Math.cos(A)*rr+n[1]*k];g.tri([o[0]+n[0]*k,e+.46,o[1]+n[1]*k],P(a),P(b),cl,WHITE,[0,0],[1,0],[0,1]);g.tri([o[0]+n[0]*k,e+.46,o[1]+n[1]*k],P(b),P(a),cl,WHITE,[0,0],[1,0],[0,1])}};D(.5,'#17181a',.06);D(.26,'#c9cdd0',.075)}}
    op(q.at(L/2,0),q.t,2.1,1,e+1.55,'#1f2a31',0,.03,gl);for(const s of [-.85,.85])op(q.at(L/2,s),q.t,.36,.2,e+.98,'#f4f2e6',0,.13);op(q.at(-L/2,0),q.w,1.9,1.7,e+.95,'#b9bec2',0,.02);
    for(const s of [-.75,.75])bx(L/2-1.2,s,.3,.6,2.86,3.04,'#2f63c9');for(let k=0;k<9;k++)bx(-L/2+.7+k*.5,-.55,.05,.5,3.16,3.2,'#c9cdd0');for(const s of [-.8,-.3])bx(-L/2+2.7,s,4.6,.05,3.14,3.22,'#c9cdd0')};
   eng(22.6,-22.4,-90,7.6);eng(9,5.6,0,8);eng(21,5.8,0,6.6);
   // cars of the crew, bins, a bench
   for(const [u,v] of [[-5,6],[-5,3]]);bench(...f.at(12.6,-17.4),0);{const p=f.at(39,-20.6),e=H(...p);cyl(...p,.16,e,e+.62,RD,WHITE,1,10);cyl(...p,.2,e+.62,e+.7,RD,WHITE,1,10);for(const s of [-.2,.2]){const q=f.at(39+s,-20.6);cyl(...q,.08,e+.34,e+.5,'#d9b23a',WHITE,1,8)}}
   spot('תחנת כבאות והצלה ראש העין',-1922,-236,-1914.5,-256.5,'שדרות שלמה המלך',1)}

  // the empty lot beside it: broken floor, a patch of red paving, a wall
  {pad(W(-1980,-251.6,-1957.2,-234.4,-1936.4,-265.2,-1938.4,-268,-1951.4,-274.4,-1960.6,-275.4),'#d8c6a6',SAND,3.4,.05);pad(W(-1962,-256,-1953,-249.4,-1945.5,-259.5,-1953.5,-266),'#dccabb',PAVE,2,.075);for(let i=0;i<110;i++){const u=r(),v=r(),x=-1974+u*30-v*6,z=256-u*8+v*13,e=H(x,z),w=.1+r()*.3,a=r()*3;g.box([x,z],[Math.cos(a),Math.sin(a)],[-Math.sin(a),Math.cos(a)],w*1.6,w,e-.05,e+w*.5,['#cfc7b6','#b9ad98','#a99c88'][i%3],PLAST,1)}
   const Q=W(-1980,-251.6,-1961,-275.6,-1951.4,-274.8,-1938.2,-268.2);for(let i=1;i<Q.length;i++){g.wall(...Q[i-1],...Q[i],.24,-.5,1.6,'#d3cabb',PLAST,2.4);const a=Q[i-1],b=Q[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),m=[-(b[1]-a[1])/l*.15,(b[0]-a[0])/l*.15];solidP([[a[0]+m[0],a[1]+m[1]],[b[0]+m[0],b[1]+m[1]],[b[0]-m[0],b[1]-m[1]],[a[0]-m[0],a[1]-m[1]]])}}

  /* ---- medians: grass and cycads on the boulevard, a narrow one with palms on Shabazi ---- */
  const cyc=(x,z,k=1)=>{const e=H(x,z)+.15;cyl(x,z,.13*k,e,e+.3*k,'#6d5a42',ROCK,.6,8);for(let i=0;i<13;i++){const a=i/13*6.2832+(i%2)*.2,c=Math.cos(a),s=Math.sin(a),n=[-s,c],m=.62*k,o=1.15*k,h=e+(.72+(i%3)*.12)*k,y=e+(.42+(i%3)*.16)*k,b=[x+c*.08,e+.3*k,z+s*.08],M=q=>[x+c*m+n[0]*q,h,z+s*m+n[1]*q],T=[x+c*o,y,z+s*o],cl=i%2?'#3f6b34':'#4c7a3c';tri2(b,M(-.12*k),M(.12*k),cl);tri2(M(-.12*k),T,M(.12*k),cl)}};
  {const M=P=>up(()=>pad(P,'#eef2c0',GRASS,3.2,.185));M(W(-2030.5,-344.6,-2031.5,-352.6,-1961.6,-300.4,-1964.2,-296.6));M(W(-1940.8,-281.3,-1939.2,-283.9,-1855,-229.1,-1856.6,-226.6));
   const row=(a,b,n)=>{for(let i=0;i<n;i++){const k=(i+.5)/n;cyc(a[0]+(b[0]-a[0])*k,-(a[1]+(b[1]-a[1])*k),.85+r()*.3)}};row([-2030,-350.6],[-1964,-301.2],11);row([-2028,-344.6],[-1966,-298],9);row([-1937.4,-281.1],[-1858.4,-229.4],15);
   for(const [x0,y0,x1,y1] of CITY.md74||[]){const l=Math.hypot(x1-x0,y1-y0),t=[(x1-x0)/l,-(y1-y0)/l],n=[-t[1],t[0]],N=Math.ceil(l/2),w=.55,P=(k,s)=>[x0+t[0]*l*k+n[0]*s,-y0+t[1]*l*k+n[1]*s];for(let i=0;i<N;i++)for(const s of [-1,1]){const a=P(i/N,s*w),b=P((i+1)/N,s*w);g.wall(...a,...b,.16,-.1,.17,i%2?'#ece9e0':'#c23a33',PLAST,2)}for(const s of [0,1]){const a=P(s,-w),b=P(s,w);g.wall(...a,...b,.16,-.1,.17,'#ece9e0',PLAST,2)}up(()=>pad([P(0,-w),P(1,-w),P(1,w),P(0,w)],'#e6ecb8',GRASS,3,.15));
    for(let u=1.4;u<l-1;u+=2.6){const p=P(u/l,(r()-.5)*.3),e=H(...p)+.12;if(r()<.75)bush(...p,e,.4+r()*.3,.4)}}}
  for(const [x,y,a] of CITY.sd||[]){const c=Math.cos(a),s=Math.sin(a),p=(u,v)=>[x+c*u-s*v,-(y+s*u+c*v)];up(()=>pad([p(-.95,0),p(0,-.68),p(.95,0),p(0,.68)],'#c9776a',BRICKS,2,.168,40))}
  lattice(-1759,32.1,11,.6);lattice(-1408.1,-473.3,11,.56);
  done()}
