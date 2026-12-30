 /* ===== 6.9: Rosh HaAyin North station (opened 2003): red brick with grey courses, a glass hall under a curved metal roof, three platforms; after photographs of 2005 and 2020 and the aerial picture of 2026 ===== */
 {const f=fr(-2587.5,2722,0),Y=H(-2580,-2722),BR='#c77a5e',GR='#b9b3aa',MT='#cfd4d8',brick=(a,b,c,d,h,y=Y)=>{const P=f.R(a,b,c,d);solidP(P);prism(P,y-1,y+h,BR,BRICKS,1.5,{rc:'#bfc0bd',rl:PLAST,rs:3,lo:.9});for(let q=1.15;q<h-.2;q+=1.15)prism(grow(P,.03),y+q,y+q+.13,GR,PLAST,2,{roof:false,lo:1});prism(grow(P,.1),y+h-.02,y+h+.16,'#d7d4cd',PLAST,2)};
  brick(-14,-37.5,14,-18.2,4.8);brick(-13.6,18,14,30,4.8);
  // the hall
  brick(-13.6,-8.5,10.4,18,3.1);const up=f.R(-13.4,-8.3,10.2,17.8);prism(up,Y+3.1,Y+8.7,'#59666f',WHITE,2,{roof:false,lo:1});brick(8,-2.2,12,1.9,5.3);brick(8,13.6,12,18,5.3);
  const gls=(u,v0,v1,y0,y1,nv,nh,e=[1,0])=>{const n=e[0]?[e[0],0]:[0,e[1]],w=(v1-v0)/nv,h=(y1-y0)/nh;for(let i=0;i<nv;i++)for(let j=0;j<nh;j++){const p=e[0]?f.at(u,v0+w*(i+.5)):f.at(v0+w*(i+.5),u);op(p,e[0]?[n[0],0]:[0,-n[1]],w-.09,h-.09,Y+y0+h*j+.04,'#5f7480',0,.07,gl,.9)}};
  gls(10.4,1.9,13.6,.15,8.5,8,6);gls(10.2,-8.3,-2.2,3.3,8.4,4,2);gls(-13.6,-8.3,17.8,.4,8.3,14,4,[-1,0]);gls(-8.5,-13,10,.4,3,10,1,[0,-1]);
  for(const [v,w] of [[5.4,2.4],[10.2,2.4]])op(f.at(10.4,v),[1,0],w,2.5,Y+.05,'#26343d',0,.12);for(const v of [-.2,15.8])op(f.at(12,v),[1,0],1.5,1.9,Y+2.2,'#5f7480',0,.08,gl,.9);
  // the roof: a shallow vault, open to the south on slender columns, that reaches over the platform
  const ry=u=>{const t=(u+2.5)/17;return Y+10.3-1.55*t*t},A=-19.5,B=14.6,N=14,V0=-18.4,V1=18.9,q3=(u,v,d=0)=>{const p=f.at(u,v);return[p[0],ry(u)+d,p[1]]};
  for(let i=0;i<N;i++){const a=A+(B-A)*i/N,b=A+(B-A)*(i+1)/N,l=(b-a)/2.4,L=(V1-V0)/2.4;g.quad(q3(a,V0),q3(b,V0),q3(b,V1),q3(a,V1),MT,WHITE,l,L);g.quad(q3(b,V0,-.42),q3(a,V0,-.42),q3(a,V1,-.42),q3(b,V1,-.42),'#e9ebec',WHITE);g.quad(q3(a,V0,-.42),q3(b,V0,-.42),q3(b,V0),q3(a,V0),'#aeb5ba',WHITE);g.quad(q3(b,V1,-.42),q3(a,V1,-.42),q3(a,V1),q3(b,V1),'#aeb5ba',WHITE)}
  g.quad(q3(B,V0,-.42),q3(B,V1,-.42),q3(B,V1),q3(B,V0),'#aeb5ba',WHITE);g.quad(q3(A,V1,-.42),q3(A,V0,-.42),q3(A,V0),q3(A,V1),'#aeb5ba',WHITE);
  for(const v of [-17,-11])for(const u of [-12,-1,11.5]){const p=f.at(u,v);cyl(...p,.2,Y-.6,ry(u)-.4,'#8d969c',WHITE,1,10)}for(const v of [-14,-5,4,13]){const p=f.at(-18.3,v);cyl(...p,.16,Y-.6,ry(-18.3)-.4,'#8d969c',WHITE,1,10)}
  board('ראש העין צפון',f.at(14,23.4),[1,0],Y+3.4,6.2,{bg:'#24417e'});board('ראש העין צפון',f.at(10.4,7.8),[1,0],Y+3.05,5.4,{bg:'#24417e',out:.2});
  // flags beside the entrance, bollards along the kerb
  for(const v of [21.4,22.7,24]){const p=f.at(17.4,v);cyl(...p,.05,Y-.3,Y+7.2,'#c9ced2',WHITE,1,6)}for(let v=-16;v<20;v+=2.4){const p=f.at(20.6,v);if(Math.abs(v-7)>3)cyl(...p,.16,Y-.2,Y+.78,'#d8d4c8',PLAST,1,8)}for(const v of [-15,-12.4])bench(...f.at(13,v),Math.PI/2);
  /* platforms */
  const PF=[W(-2603.8,2602.5,-2602.1,2684.5,-2600.9,2752.1,-2600,2827.2,-2606.3,2827.3,-2607.6,2752,-2608.7,2690,-2610,2602.6),W(-2621.6,2537.1,-2630.5,2537.1,-2625.2,2716,-2622.7,2827.6,-2621,2855.4,-2622.6,2913.6,-2617.6,2913.9,-2616.4,2854.3,-2615.4,2827.5,-2617.7,2698.3),W(-2639.7,2535.8,-2646.4,2536.6,-2641.4,2690,-2636.3,2844.9,-2638.9,2929.9,-2634.4,2930.7,-2631.4,2845.8,-2633.3,2716.3,-2634,2698.1)],yp=Y+.24;
  PLTF={P:PF,y:yp};for(const P of PF){prism(P,yp-2,yp,'#b9b5ac',PLAST,2.4,{rc:'#d8d3c9',rl:PAVE,rs:1.8})}
  const along2=(L,st,fn)=>{let c=0;for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),t=[(b[0]-a[0])/l,(b[1]-a[1])/l];for(;c<l;c+=st)fn(a[0]+t[0]*c,a[1]+t[1]*c,t);c-=l}};
  const edgeL=(L,o)=>{for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),t=[(b[0]-a[0])/l,(b[1]-a[1])/l],n=[-t[1]*o,t[0]*o],P=(p,k)=>[p[0]+n[0]*k,yp+.012,p[1]+n[1]*k],v=[P(a,.62),P(b,.62),P(b,.92),P(a,.92)];g.quad(...(o>0?v.reverse():v),'#e2b93c',WHITE)}};
  edgeL(W(-2610,2602.6,-2608.7,2690,-2607.6,2752,-2606.3,2827.3),1);edgeL(W(-2621.6,2537.1,-2617.7,2698.3,-2615.4,2827.5,-2616.4,2854.3,-2617.6,2913.9),-1);edgeL(W(-2630.5,2537.1,-2625.2,2716,-2622.7,2827.6,-2621,2855.4,-2622.6,2913.6),1);edgeL(W(-2639.7,2535.8,-2634,2698.1,-2633.3,2716.3,-2631.4,2845.8,-2634.4,2930.7),-1);
  const canopy=(L,w)=>{for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),t=[(b[0]-a[0])/l,(b[1]-a[1])/l],n=[-t[1],t[0]];g.box([(a[0]+b[0])/2-n[0]*w/2,(a[1]+b[1])/2-n[1]*w/2],t,n,l,w,yp+3.5,yp+3.72,'#c5cbd0',WHITE,1)}along2(L,11,(x,z)=>{cyl(x,z,.13,yp,yp+3.5,'#7f8a92',WHITE,1,8)});along2(L,33,(x,z,t)=>{bench(x-t[1]*.7,z+t[0]*.7,Math.atan2(t[1],t[0]))});along2(L,52,(x,z,t)=>{const n=[-t[1],t[0]];for(const s of [-1,1])board('ראש העין צפון',[x+t[0]*5.5,z+t[1]*5.5],[n[0]*s,n[1]*s],yp+2.6,2.9,{bg:'#24417e',out:.08})})};
  g.oy=0;canopy(W(-2623.6,2600,-2620.8,2725,-2619.3,2822),5.2);canopy(W(-2640.6,2600,-2637.2,2705,-2634.6,2822),4);canopy(W(-2606,2612,-2605.6,2676),3.4);canopy(W(-2603.4,2760,-2603,2816),3.4);
  // the heads of the stairs that go under the rails
  for(const [X,Z] of [[-2621.3,2690],[-2637.2,2690]])g.box([X-.0,-Z+4],[1,0],[0,-1],2.5,9,yp,yp+2.7,'#aeb9c0',WHITE,2);
  spot('תחנת הרכבת ראש העין צפון',-2573,2722,-2561,2712,'קווים לתל אביב, השרון והמסילה המזרחית');
  /* the old station by Tel Afek: closed, its low stone house still there */
  {const o=W(-2599.6,932,-2588.6,932,-2586.6,955.6,-2598.2,955.6),e=span(o)[0];solidP(o);for(let i=0;i<4;i++)ruin([o[i],o[(i+1)%4]],s=>2.5+.6*Math.sin(s*9+i),.55,'#e3d9c3',691+i,e);rubble(-2593,-944,4,26,69);pad(W(-2585.4,771,-2583.2,771,-2572.6,956,-2574.8,956),'#cfc8b8',PLAST,2,.5)}
  spot('תחנת הרכבת ראש העין דרום',-2593,944,-2600.5,938,'תחנה היסטורית, סגורה לנוסעים');done()}
