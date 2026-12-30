 // ---- by the municipal GIS: outdoor gyms at their listed places (the equipment itself is simplified) and the official names of gardens, squares and junctions
 {for(const [n,x,y] of CITY.gy||[]){const f=fr(x,y,(x*13+y*7)%90),e=H(x,-y),G1='#2f6f57',G2='#e2b23c',K='#34383c';disc(x,-y,4.4,'#a2553f',PLAST,2,.1);
   const P=(u,v,h,c=G1,r=.055)=>{const q=f.at(u,v);cyl(q[0],q[1],r,H(...q)-.3,H(...q)+h,c,WHITE,1,8);return q},B=(u,v,w,d,a,b,c)=>f.B(u,v,w,d,e+a,e+b,c,WHITE,1);
   // bars to hang on, parallel bars, a sit-up bench, a stepper, a pair of pedals and the sign
   P(-2.9,2.2,2.4);P(-1.5,2.2,2.4);P(-.1,2.2,2.1);B(-2.2,2.2,1.4,.06,2.32,2.38,K);B(-.8,2.2,1.4,.06,2.02,2.08,K);
   for(const u of [1.4,1.95])for(const v of [1.1,2.7])P(u,v,1.25,G2);B(1.4,1.9,.06,1.7,1.2,1.26,K);B(1.95,1.9,.06,1.7,1.2,1.26,K);
   P(-2.6,-1,.55);P(-1.2,-1,.8);B(-1.9,-1,1.7,.4,.55,.62,G2);
   P(.6,-1.7,1.5,G2,.07);B(.6,-1.35,.5,.3,.3,.36,K);B(.6,-2.05,.5,.3,.42,.48,K);B(.6,-1.7,.8,.05,1.42,1.47,K);
   P(2.5,-1.2,1.5,G1,.07);B(2.5,-.8,.22,.5,.35,.42,K);B(2.5,-1.6,.22,.5,.55,.62,K);B(2.5,-1.2,.7,.05,1.45,1.5,K);
   post('מתחם כושר',...(q=>[q[0],-q[1]])(f.at(0,-3.7)),0,1.3,'#2f6f57');done();spot('מתחם כושר '+n,x,y,x+6,y-6,'מתקני כושר בחוץ',0)}
  for(const [n,x,y,s] of CITY.gn||[])spot(n,x,y,x+13,y-11,s,0)}
