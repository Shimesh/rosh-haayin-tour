 /* ===== parks and schools: shade sails, courts, lawns, plazas, the club pool ===== */
 {let n=0;for(const [k,x,y,w,d,deg,c] of CITY.extra||[]){const f=fr(x,y,deg),P=f.R(-w/2,-d/2,w/2,d/2),[lo,Y]=span(P),oval=(a,b,m=26)=>[...Array(m)].map((_,i)=>f.at(Math.cos(i/m*6.2832)*a,Math.sin(i/m*6.2832)*b));
   const line=(a,b,W=.07)=>{const q=Math.hypot(b[0]-a[0],b[1]-a[1])||1,s=[-(b[1]-a[1])/q*W,(b[0]-a[0])/q*W];pad([[a[0]+s[0],a[1]+s[1]],[b[0]+s[0],b[1]+s[1]],[b[0]-s[0],b[1]-s[1]],[a[0]-s[0],a[1]-s[1]]],'#eef2f4',WHITE,1,.1)};
   const box=(a,b,u,v)=>{const Q=f.R(a,b,u,v);Q.forEach((p,i)=>line(p,Q[(i+1)%4]))},ring=(u,v,R,k=20)=>{for(let i=0;i<k;i++){const a=i/k*6.2832,b=(i+1)/k*6.2832;line(f.at(u+Math.cos(a)*R,v+Math.sin(a)*R),f.at(u+Math.cos(b)*R,v+Math.sin(b)*R))}};
   if(k==='shade'){ // square sails on posts, each pulled up to a point
    const nx=Math.max(1,Math.round(w/11)),ny=Math.max(1,Math.round(d/11));if(w>7&&d>7)pad(f.R(-w/2+.6,-d/2+.6,w/2-.6,d/2-.6),'#e9dcc4',SAND,3,.055);
    for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const a=-w/2+w*i/nx,b=-d/2+d*j/ny,a1=a+w/nx,b1=b+d/ny,flip=(i+j)%2,cr=[[a,b],[a1,b],[a1,b1],[a,b1]].map(([u,v],q)=>{const p=f.at(u,v);return[p[0],Y+3.1+((q%2)^flip?.9:0),p[1]]}),o=f.at((a+a1)/2,(b+b1)/2),top=[o[0],Y+5.3,o[1]],cc=nx*ny>1&&flip?'#'+new THREE.Color(c).lerp(new THREE.Color('#ffffff'),.22).getHexString():c;
     for(let q=0;q<4;q++){const A=cr[q],B=cr[(q+1)%4],m=[(A[0]+B[0])/2*.86+o[0]*.14,(A[1]+B[1])/2+.25,(A[2]+B[2])/2*.86+o[1]*.14];for(const [U,V] of [[A,m],[m,B]]){g.tri(V,U,top,cc,WHITE,[0,0],[1,0],[1,1]);g.tri(U,V,top,cc,WHITE,[0,0],[1,0],[1,1])}}
     for(const p of cr){const e=H(p[0],p[2]);g.box([p[0],p[2]-.08],[1,0],[0,1],.16,.16,e-.3,p[1],'#d8dadb')}}
    if(Math.min(w,d)>9){ // what stands under them: a tower with a slide, and swings
     const C3=['#e2543f','#f0b429','#2f7fc4','#4aa564'],p=f.at(-w*.2,0),q=f.at(w*.18,-d*.12),e=H(p[0],p[1]),h=H(q[0],q[1]),K=n%4,X=[1,0],Z=[0,1];
     for(const s of [-1,1])for(const u of [-1,1])g.box([p[0]+s*.9,p[1]+u*.9],X,Z,.13,.13,e-.2,e+2.7,C3[K]);g.box([p[0],p[1]-.95],X,Z,1.9,1.9,e+1.25,e+1.36,C3[(K+1)%4]);
     const S0=[[.95,1.3,.45],[.95,1.3,-.45],[3.6,.25,-.45],[3.6,.25,.45]].map(v=>[p[0]+v[0],e+v[1],p[1]+v[2]]);g.quad(...S0,C3[(K+2)%4]);g.quad(...S0.slice().reverse(),C3[(K+2)%4]);
     for(const s of [-1.7,1.7])for(const u of [-.9,.9])g.box([q[0]+s,q[1]+u],X,Z,.09,.09,h-.2,h+2.2,'#5b6066');g.box([q[0],q[1]-.05],X,Z,3.5,.1,h+2.12,h+2.22,'#5b6066');
     for(const s of [-.8,.8]){g.box([q[0]+s,q[1]-.15],X,Z,.5,.3,h+.45,h+.5,'#24272a');for(const u of [-.22,.22])g.box([q[0]+s+u,q[1]],X,Z,.02,.02,h+.5,h+2.12,'#8d9298')}
     bench(...f.at(0,d*.4),-deg*.01745)}
    n++}
   else if(k==='court'||k==='pitch'){const big=k==='pitch',wide=w>d,L=(a,b,u,v)=>line(f.at(a,b),f.at(u,v));pad(P,c,WHITE,2,.07);box(-w/2+1,-d/2+1,w/2-1,d/2-1);if(wide)L(0,-d/2+1,0,d/2-1);else L(-w/2+1,0,w/2-1,0);ring(0,0,big?9.15:1.8);
    for(const s of [-1,1]){const at=wide?(u,v)=>f.at(s*(w/2-1-u),v):(u,v)=>f.at(v,s*(d/2-1-u)),ln=(a,b,u,v)=>line(at(a,b),at(u,v)),q=big?[16.5,20]:[5.8,2.45];ln(0,-q[1],q[0],-q[1]);ln(q[0],-q[1],q[0],q[1]);ln(q[0],q[1],0,q[1]);
     const o=at(.2,0),e=H(o[0],o[1]),t=wide?f.n:f.t,t2=[-t[1],t[0]],m=(wide?f.t:f.n).map(v=>-v*s);
     if(big){for(const u of [-3.66,3.66])g.box([o[0]+t[0]*u,o[1]+t[1]*u],t,t2,.12,.12,e,e+2.44,'#ffffff');g.box(o,t,t2,7.4,.12,e+2.36,e+2.48,'#ffffff')}
     else{g.box(o,t,t2,.16,.16,e-.2,e+3.3,'#5d646b');const b=[o[0]+m[0]*.9,o[1]+m[1]*.9];g.box(b,t,t2,1.8,.06,e+2.9,e+3.95,'#f4f6f7');g.box([(o[0]+b[0])/2,(o[1]+b[1])/2],m,[-m[1],m[0]],1,.1,e+3.2,e+3.3,'#5d646b');cyl(b[0]+m[0]*.35,b[1]+m[1]*.35,.24,e+3.02,e+3.06,'#d9622b',WHITE,1,8)}}
    rail([...P,P[0]],null,big?3.2:2.6,'#4a5a52',3)}
   else if(k==='lawn')pad(c==='o'?oval(w/2,d/2):P,'#f3ffd8',GRASS,3.2,.05);
   else if(k==='sand')pad(oval(w/2,d/2),'#ffe9c4',SAND,3,.055);
   else if(k==='pool'){pad(f.R(-w/2-2.4,-d/2-2.4,w/2+2.4,d/2+2.4),'#fff4e0',STONE,2,.075);pad(P,'#3fb6da',WHITE,1,.1);for(let i=1;i<5;i++)line(f.at(-w/2+.6,-d/2+d*i/5),f.at(w/2-.6,-d/2+d*i/5),.09);
    for(const s of [-1,1])for(let i=0;i<5;i++){const p=f.at(-w/2+w*(i+.5)/5,s*(d/2+4)),e=H(p[0],p[1]);g.box(p,[1,0],[0,1],.07,.07,e,e+2.3,'#c9ccce');for(let q=0;q<8;q++){const a=q*.7854,b=a+.7854;g.tri([p[0]+Math.cos(b)*1.5,e+2.05,p[1]+Math.sin(b)*1.5],[p[0]+Math.cos(a)*1.5,e+2.05,p[1]+Math.sin(a)*1.5],[p[0],e+2.55,p[1]],q%2?'#f5f1e6':'#2f8fc0',WHITE,[0,0],[1,0],[1,1])}}}
   else if(k==='plaza'){pad(oval(w/2,d/2,36),'#f1ead9',STONE,2.4,.08);for(const [R,q] of [[.42,'#b9a78a'],[.3,'#dcd2bd'],[.17,'#a8957a'],[.08,'#efe7d6']])pad(oval(w*R,d*R,30),q,STONE,1.6,.085+(.42-R)*.05);
    for(let i=0;i<12;i++){const a=i/12*6.2832;line(f.at(Math.cos(a)*w*.08,Math.sin(a)*w*.08),f.at(Math.cos(a)*w*.42,Math.sin(a)*w*.42),.12)}for(let i=0;i<8;i++){const a=i/8*6.2832+.39,p=f.at(Math.cos(a)*w*.47,Math.sin(a)*w*.47);bench(p[0],p[1],a)}}
   if(g.n>60000)done()}done()}
