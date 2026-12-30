 /* ===== 6.5: the square of the veteran shopping centre: paving, a round fountain with a mound of stones, low white walls, pergolas, the tiled arcade ===== */
 {const FX=-1710.6,FY=35.6,R=6.6,x=FX,z=-FY,WHT='#efece4',BR='#f3dfcd',at=(a,r)=>[FX+Math.cos(a*Math.PI/180)*r,-(FY+Math.sin(a*Math.PI/180)*r)],arc=(a,b,r,k=5)=>{const n=Math.ceil(Math.abs(b-a)/k),o=[];for(let i=0;i<=n;i++)o.push(at(a+(b-a)*i/n,r));return o};
  const e=Math.max(...arc(0,340,R,20).map(p=>H(...p)));
  plaza(W(-1735,31.5,-1722,13.5,-1716,7.5,-1706,11,-1689,19.5,-1682,28,-1684,37.5,-1697,56.5,-1712,80,-1716.5,78.5,-1698.8,54.5,-1704,51.5,-1714,52,-1722,46,-1727,36),BR,PAVE,2);g.oy=.13;
  const lawn=(...l)=>pad(W(...l),'#f4f0c8',GRASS,3.2,.19);
  lawn(-1750.5,55,-1735,32.5,-1725.4,31.5,-1724.6,36,-1722.8,42.5,-1719.5,47.5,-1716.6,50.4,-1716.5,56.5,-1722,58.5,-1733,51,-1741,62.5,-1746,63.5);
  lawn(-1716.6,50.6,-1704,50.6,-1699,56,-1713.5,78,-1718.5,77.5,-1711.4,66,-1716.5,57);
  lawn(-1697,38.6,-1694.4,39.6,-1691.5,34,-1690.3,30,-1691,27.4,-1696,22.5,-1699.6,26);lawn(-1690.3,41.6,-1688.6,42.4,-1683.4,36.6,-1683,31.6,-1686,31);
  lawn(-1718.5,26,-1710.4,25.4,-1709.3,17,-1713.5,12.6,-1719,18.4);lawn(-1706.4,24.2,-1699.4,24.4,-1697.4,20.4,-1702.8,14.8,-1706.6,17);
  // bands of a lighter stone that run out from the fountain
  for(const a of [215,262,308,35,90,145]){const p=at(a,R+.3),q=at(a,12.6);path([p,q],.5,'#cfc6b4',STONE,1,.15)}path(arc(207,246,13.4),.32,WHT,PLAST,2,.155);
  // the basin: brick outside, a white rim, shallow water
  cyl(x,z,R,e-1.2,e+.42,'#b98a78',PAVE,1.2,40);cyl(x,z,R-.42,e,e+.45,'#a9cfca',WHITE,1,40);for(let i=0;i<40;i++){const a=(i+.5)*9*Math.PI/180;g.box([x+Math.cos(a)*(R-.2),z+Math.sin(a)*(R-.2)],[-Math.sin(a),Math.cos(a)],[Math.cos(a),Math.sin(a)],1.06,.44,e+.36,e+.6,WHT,PLAST,2)}
  {const P=[];for(let i=0;i<20;i++){const p=at(i*18,R);P.push(p)}solidP(P)}
  cyl(x,z,2.9,e+.4,e+1.35,'#dcd6c8',PLAST,1.1,22,1.35);cyl(x,z,1.35,e+1.3,e+1.42,'#e2dccd',PLAST,1,22);{const r=rng(65);for(let i=0;i<120;i++){const u=r(),a=r()*6.2832,q=2.9-(2.9-1.35)*u,y=e+.4+.95*u,w=.1+r()*.12;g.box([x+Math.cos(a)*q,z+Math.sin(a)*q],[-Math.sin(a),Math.cos(a)],[Math.cos(a),Math.sin(a)],w,w,y-.06,y+w*.7,['#f7f4ec','#e8e3d6','#d8d2c4'][i%3],WHITE,1)}for(let i=0;i<14;i++){const a=i/14*6.2832;g.box([x+Math.cos(a)*1.25,z+Math.sin(a)*1.25],[-Math.sin(a),Math.cos(a)],[Math.cos(a),Math.sin(a)],.34,.2,e+1.3,e+1.62,'#f1ede2',WHITE,1)}}
  // low walls around the square
  const low=(L,h=.5)=>{for(let i=1;i<L.length;i++){const a=L[i-1],b=L[i],l=Math.hypot(b[0]-a[0],b[1]-a[1])||1,n=[-(b[1]-a[1])/l*.19,(b[0]-a[0])/l*.19];g.wall(...a,...b,.36,-.4,h,WHT,PLAST,2);solidP([[a[0]+n[0],a[1]+n[1]],[b[0]+n[0],b[1]+n[1]],[b[0]-n[0],b[1]-n[1]],[a[0]-n[0],a[1]-n[1]]])}};
  low(arc(207,150,13.4));low(arc(140,118,14.6));low(arc(68,58,15.6));low(arc(12,-34,13.7));
  // dark steel pergolas with a grey cover, benches under them
  for(const [X,Y,a,w,d] of [[-1711,49.1,.02,8,2.6],[-1722.4,40.8,1.28,4.2,2.2],[-1698.6,33.4,1.75,6,2.4]]){const q=-a,t=[Math.cos(q),Math.sin(q)],n=[-t[1],t[0]],k=H(X,-Y);pergola(X,-Y,q,w,d,2.6,'#2d2e30');g.box([X-n[0]*d/2,-Y-n[1]*d/2],t,n,w+.1,d,k+2.82,k+2.86,'#8f9aa3',WHITE,1);for(const u of w>5?[-w*.27,w*.27]:[0])bench(X+t[0]*u,-Y+t[1]*u,Math.hypot(X+n[0]-FX,-Y+n[1]-z)<Math.hypot(X-n[0]-FX,-Y-n[1]-z)?q:q+Math.PI,'#7b7f82')}
  // the round-fronted kiosk by the street, seen from the air in 2026
  {const X=-1722.2,Y=22.9,a=-.42,t=[Math.cos(a),Math.sin(a)],n=[-t[1],t[0]],k=H(X,-Y),P=[],Q=[];for(let i=0;i<=14;i++){const b=i/14*Math.PI,c=Math.cos(b),s=-Math.sin(b);P.push([X+t[0]*c*2+n[0]*(s*1.7+.9),-Y+t[1]*c*2+n[1]*(s*1.7+.9)]);Q.push([X+t[0]*c*2.6+n[0]*(s*2.3+1.2),-Y+t[1]*c*2.6+n[1]*(s*2.3+1.2)])}prism(P,k-.4,k+2.5,'#e3e5e4',PLAST,2);prism(Q,k+2.5,k+2.72,'#6f87a0',WHITE,1,{under:true});solidP(P);op([X+n[0]*.9,-Y+n[1]*.9],n,2.5,1.15,k+1.05,'#26333b',0,.03);g.box([X+n[0]*.9,-Y+n[1]*.9],t,n,2.8,.4,k+.98,k+1.04,'#c9ccca')}
  // the arcade: a long eave of red tiles on posts in front of the shops
  {const A=[-1712.1,-83.2],B=[-1682.2,-39.7],l=Math.hypot(B[0]-A[0],B[1]-A[1]),t=[(B[0]-A[0])/l,(B[1]-A[1])/l],n=[-t[1],t[0]],D=2.7,V=(u,d,y)=>[A[0]+t[0]*u+n[0]*d,y,A[1]+t[1]*u+n[1]*d],pt=(u,d)=>[A[0]+t[0]*u+n[0]*d,A[1]+t[1]*u+n[1]*d],Y0=Math.max(...[0,.25,.5,.75,1].map(k=>H(...pt(l*k,1.4)))),k=12;
   for(let i=0;i<k;i++){const a=l*i/k,b=l*(i+1)/k,s=(b-a)/2.4;g.quad(V(a,D+.3,Y0+3.25),V(b,D+.3,Y0+3.25),V(b,-.1,Y0+4.55),V(a,-.1,Y0+4.55),'#c4714f',ROOF,s,1.3);g.quad(V(b,D+.3,Y0+3.24),V(a,D+.3,Y0+3.24),V(a,-.1,Y0+3.3),V(b,-.1,Y0+3.3),'#d8d2c5',PLAST,3,1)}
   g.box(pt(l/2,D+.1),t,n,l,.16,Y0+2.98,Y0+3.27,'#cfcabf',PLAST,2);for(const u of [0,l])for(const s of [1,-1]){const q=[V(u,D+.3,Y0+3.25),V(u,-.1,Y0+4.55),V(u,-.1,Y0+3.25)];s>0?g.tri(...q,'#e4dfd3',PLAST,[0,0],[1,0],[1,1]):g.tri(q[1],q[0],q[2],'#e4dfd3',PLAST,[0,0],[1,0],[1,1])}
   for(const [T_,X,Y] of [['עטרת ראשך',-1693.4,56],['D.S.B Fashion',-1685.8,45]])board(T_,pt((X-A[0])*t[0]+(-Y-A[1])*t[1],D+.2),n,Y0+3.12,3.4,{bg:'#2f3a46',fg:'#fff',out:.12});
   for(let i=0;i<=11;i++){const p=pt(.3+(l-.6)*i/11,D);g.box(p,t,n,.28,.28,H(...p)-.3,Y0+3,'#e9e5da',PLAST,2);solidP([[p[0]-.16,p[1]-.16],[p[0]+.16,p[1]-.16],[p[0]+.16,p[1]+.16],[p[0]-.16,p[1]+.16]])}}
  // around no. 26: brick to the street, the car park of the supermarket on the Ha'atzmaut side
  g.oy=0;plaza(W(-1793.3,72.5,-1786,77.6,-1760.5,41.6,-1822,4.6,-1821.8,8.9,-1772.7,43.1),BR,PAVE,2);pad(W(-1842.4,38.3,-1793.3,72.5,-1791,78.6,-1800,81,-1850.5,52.4,-1847,43),'#8f8e8c',ROAD,2.6,.05);
  for(let i=0;i<=14;i++){const k=.06+i*.05,X=-1842.4+49.1*k,Y=38.3+34.2*k;path([[X-1.1,-Y-1.6],[X-3.7,-Y-5.4]],.12,'#f2f1ec',WHITE,1,.075)}
  // hedges and roses
  g.oy=.13;for(const [a,r] of [[132,15.6],[126,15.8],[64,16.5],[5,15],[-8,15.2],[-22,15]]){const p=at(a,r),k=H(...p);g.box(p,[1,0],[0,1],1.3,1,k,k+.75,'#c8d89a',HEDGE,.8)}
  g.oy=0;done();spot('הכיכר ההיסטורית במרכז',-1734,56,-1716,24,'כיכר עירונית')}
