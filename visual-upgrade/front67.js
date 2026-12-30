 /* ===== 6.7: the way from the pavement to the shops, and the row of shops at Shabazi 185-187 ===== */
 {for(const [x,y,nx,ny,r,w] of CITY.fp||[]){const t=[-ny,nx],p=(u,v)=>[x+nx*u+t[0]*v,-(y+ny*u+t[1]*v)];plaza([p(0,-w/2),p(r,-w/2),p(r,w/2),p(0,w/2)],'#efe2cf',STONE,2)}
  for(const l of CITY.fr||[]){const P=[];for(let i=0;i<l.length;i+=2)P.push([l[i],-l[i+1]]);plaza(P,'#f3e6d2',STONE,2)}
  // one long canopy over the shops, dark sign band, glass where the map names no shop
  const S_=[0,1];for(const [x0,x1,gls] of [[428,457,[[428.6,436.6]]],[462,492,[[463,470],[470.6,477.4],[478,484.6]]]]){const e=Math.max(H(x0,1269),H(x1,1269)),c=(x0+x1)/2,w=x1-x0;g.box([c,1268],[1,0],S_,w+.6,2.3,e+3.85,e+4.1,'#eceae5',PLAST,2);g.box([c,1270.2],[1,0],S_,w+.7,.12,e+3.8,e+4.2,'#d8d5ce',PLAST,2);
   for(const [a,b] of gls){const m=(a+b)/2,k=H(m,1269);g.box([m,1268],[1,0],S_,b-a+.3,.4,k,k+3.65,'#e6e3dc',PLAST,2);op([m,1268.42],S_,b-a,2.55,k+.3,'#26323a',0,.03,gl,.5);op([m,1268.42],S_,b-a,.55,k+2.95,'#23262b',0,.03);for(let u=a;u<=b+.01;u+=(b-a)/4)g.box([u,1268.42],[1,0],S_,.07,.09,k+.2,k+3,'#1d2024')}
   for(const x of [x0+.4,c,x1-.4])g.box([x,1270],[1,0],S_,.22,.22,H(x,1270)-.3,e+3.85,'#e6e3dc')}done()}
