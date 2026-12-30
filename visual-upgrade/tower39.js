 for(const [x,y,n,deg] of CITY.towers||[]){const f=fr(x,y,deg||0),P=f.R(-1.45,-1.45,1.45,1.45),[lo,e]=span(P),C='#d9cfae',D='#b9b4a6',K='#3a2f28',B=(u,v,w,d,a,b,c,l,s)=>f.B(u,v,w,d,e+a,e+b,c,l,s);
  // four piers of silicate brick, concrete floors, open sides
  for(const u of [-1,1])for(const v of [-1,1]){B(u*1.12,v*1.12,.66,.66,-1.2,9.2,C,BRICKS,.42);solidP(f.R(u*1.12-.33,v*1.12-.33,u*1.12+.33,v*1.12+.33))}
  for(const h of [3,6.1])B(0,0,2.96,2.96,h,h+.3,D,PLAST,3);B(0,0,2.9,2.9,8.75,9.45,D,PLAST,3);
  // the watch post: a parapet with a gap to the camp, and the bare frame of its tin roof
  B(0,-1.34,2.9,.22,9.45,10.65,C,BRICKS,.42);for(const u of [-1,1]){B(u*1.34,0,.22,2.46,9.45,10.65,C,BRICKS,.42);B(u*.95,1.34,1,.22,9.45,10.65,C,BRICKS,.42)}
  for(const u of [-1,1]){for(const v of [-1,1])B(u*1.3,v*1.3,.045,.045,10.65,11.75,K);B(u*1.3,0,.06,2.66,11.7,11.76,K)}for(const v of [-1,1])B(0,v*1.3,2.66,.06,11.7,11.76,K);
  // flat balconies on the second and third floors, with iron rails
  for(const h of [6.1,9.2]){B(0,1.95,1.9,1,h,h+.16,D,PLAST,3);for(const u of [-.9,.9]){B(u,2.38,.05,.05,h+.16,h+1.1,K);B(u,1.95,.04,.9,h+1.05,h+1.1,K)}for(const k of [.6,1.05])B(0,2.4,1.85,.04,h+k,h+k+.05,K)}
  for(const h of [3.3,6.4])for(const k of [.55,1.05])B(-1.3,0,.04,1.6,h+k,h+k+.05,K);
  // the ladder inside
  for(const u of [-.22,.22])B(u,-.72,.05,.05,0,9.5,K);for(let h=.35;h<9.4;h+=.34)B(0,-.72,.44,.04,h,h+.04,K);
  done();const o=f.at(0,5);TWR.push({n,x,z:-y,y:e+9.5,dx:o[0],dz:o[1],yaw:Math.atan2(-f.n[0],-f.n[1])});const q=f.at(6,11);spot('מגדל שמירה בריטי, רחוב '+n,x,y,q[0],-q[1],'אתר מורשת. אפשר לטפס למעלה',0)}
