 /* ===== 7.5: the other entrances: the walled hall inside the loop of the east interchange, guard rails, the football ground and sand court of the north entrance, the car park of Migdal Tzedek. Outlines from the pictures of 2026, faces from Street View 2022 ===== */
 {const r=rng(750),up=f=>{const k=gr;gr=g;f();gr=k},DK='#26323a',sq=(px,py)=>[3.8+(px-300)*.2523,-(1131.3-(py-450)*.2523)];
  // W-beam rails
  for(const l of CITY.gr75||[]){let k=0;for(let i=2;i<l.length;i+=2){const a=[l[i-2]/10,-l[i-1]/10],b=[l[i]/10,-l[i+1]/10],L=Math.hypot(b[0]-a[0],b[1]-a[1]);if(L<.5||L>6)continue;const t=[(b[0]-a[0])/L,(b[1]-a[1])/L],n=[-t[1],t[0]],e=H(...a);g.box(a,t,n,.1,.14,e-.3,e+.74,'#8e9498');g.wall(...a,...b,.07,.46,.6,'#b9bfc2');g.wall(...a,...b,.11,.6,.66,'#a4abaf');g.wall(...a,...b,.07,.66,.78,'#b9bfc2');solidP([[a[0]+n[0]*.12,a[1]+n[1]*.12],[b[0]+n[0]*.12,b[1]+n[1]*.12],[b[0]-n[0]*.12,b[1]-n[1]*.12],[a[0]-n[0]*.12,a[1]-n[1]*.12]])}}

  /* ---- the hall in the loop: a grey sheet flank, a beige brick end with a bowed top, a white metal roof on its low side ---- */
  {const f=fr(-26.5,1130,48),LN_=49,W_=33,G0=Math.min(...[[0,0],[LN_,0],[LN_,-W_],[0,-W_]].map(q=>H(...f.at(...q)))),rd=H(-49.8,-1115.4),TOP=Math.max(rd+4.7,G0+6.6),X=(u,v,y)=>{const p=f.at(u,v);return[p[0],y,p[1]]},ht=v=>{const k=-v/W_;return TOP+1.1*Math.sin(Math.min(1,k*1.35)*Math.PI*.62)-2.4*Math.max(0,k-.3)**1.3},N=16;
   const B=f.R(0,-W_,LN_,0);B.top=TOP;solidP(B);
   const wl=[[272,274],[328,280],[388,326],[430,384],[428,426],[392,486],[346,548],[306,580],[266,580],[214,550],[162,494],[114,416],[102,364],[130,294],[206,270]].map(q=>sq(...q));pad(wl,'#d8cfbf',PLAST,3.4,.05);
   for(let i=0;i<N;i++){const a=-W_*i/N,b=-W_*(i+1)/N,wh=i/N>.62;g.quad(X(0,b,ht(b)+.05),X(LN_,b,ht(b)+.05),X(LN_,a,ht(a)+.05),X(0,a,ht(a)+.05),wh?(i%2?'#f2f3f3':'#e6e9ea'):'#c9c1b2',wh?WHITE:PLAST,LN_/4,.6);
    g.quad(X(0,a,G0-1),X(0,b,G0-1),X(0,b,ht(b)+.35),X(0,a,ht(a)+.35),'#efe6d2',STONE,(a-b)/1.3,(ht(a)-G0+1)/1.3);g.quad(X(LN_,b,G0-1),X(LN_,a,G0-1),X(LN_,a,ht(a)+.35),X(LN_,b,ht(b)+.35),'#eae0ca',STONE,(a-b)/1.3,(ht(a)-G0+1)/1.3);
    g.quad(X(.3,b,ht(b)+.35),X(.3,a,ht(a)+.35),X(0,a,ht(a)+.35),X(0,b,ht(b)+.35),'#efe0c2',PLAST);g.quad(X(.3,a,ht(a)),X(.3,b,ht(b)),X(.3,b,ht(b)+.35),X(.3,a,ht(a)+.35),'#dcbd8e',PLAST)}
   // the long flank to the junction: orange brick below, blue-grey sheet above with a band of windows
   const y1=G0+2.2,M=14;for(let i=0;i<M;i++){const a=LN_*i/M,b=LN_*(i+1)/M;g.quad(X(b,0,G0-1),X(a,0,G0-1),X(a,0,y1),X(b,0,y1),'#c98a62',STONE,(b-a)/1.2,2.6);g.quad(X(b,0,y1),X(a,0,y1),X(a,0,TOP+.3),X(b,0,TOP+.3),i%2?'#a9b1bf':'#a3abb9',WHITE);const p=f.at((a+b)/2,0);op(p,f.n,2.5,.7,y1+(TOP-y1)*.5,DK,0,.06,gl,.2)}
   g.quad(X(0,-W_,G0-1),X(LN_,-W_,G0-1),X(LN_,-W_,ht(-W_)+.05),X(0,-W_,ht(-W_)+.05),'#cfd3d6',WHITE);for(let i=0;i<9;i++)op(f.at(3+i*5.3,-W_),f.m,2.2,.8,Math.max(G0+1.6,ht(-W_)-1.6),DK,0,.05,gl,.2);
   for(const [v,w,y,h] of [[-20,2.4,2.6,1.9]]){op(f.at(0,v),f.w,w+.3,h+.3,G0+y-.15,'#f0e4cb',0,.05);op(f.at(0,v),f.w,w,h,G0+y,DK,0,.09,gl,.3)}
   {const p=f.at(-1,-9);op(f.at(0,-9),f.w,3.2,2.5,G0,'#6e777e',0,.05);for(let i=0;i<6;i++){const a=i/6,b=(i+1)/6,y=k=>G0+3.1+Math.sin(k*Math.PI)*.5;g.quad(X(-2.2,-6.6-a*5,y(a)),X(-2.2,-6.6-b*5,y(b)),X(0,-6.6-b*5,y(b)),X(0,-6.6-a*5,y(a)),'#b8bec3',WHITE);g.quad(X(-2.2,-6.6-b*5,y(b)-.04),X(-2.2,-6.6-a*5,y(a)-.04),X(0,-6.6-a*5,y(a)-.04),X(0,-6.6-b*5,y(b)-.04),'#99a1a7',WHITE)}}
   for(const [u,v] of [[14,-7],[20,-11],[33,-6],[41,-12]]){const p=f.at(u,v);roofAC(...p,ht(v)+.05,.8)}
   // the wall round the yard, a mesh fence on it, the gate to the south
   for(let i=0;i<wl.length;i++){const a=wl[i],b=wl[(i+1)%wl.length];if(i===8)continue;g.wall(...a,...b,.3,-.6,1.1,'#cdbf9f',PLAST,2.2);const l=Math.hypot(b[0]-a[0],b[1]-a[1]),t=[(b[0]-a[0])/l,(b[1]-a[1])/l],n=[-t[1],t[0]];for(let u=0;u<l;u+=2.5){const x=a[0]+t[0]*u,z=a[1]+t[1]*u,e=H(x,z);g.box([x,z],t,n,.06,.06,e+1,e+2.3,'#77807f')}for(const y of [1.45,1.85,2.25])g.wall(...a,...b,.03,y,y+.03,'#8b9392');solidP([[a[0]+n[0]*.18,a[1]+n[1]*.18],[b[0]+n[0]*.18,b[1]+n[1]*.18],[b[0]-n[0]*.18,b[1]-n[1]*.18],[a[0]-n[0]*.18,a[1]-n[1]*.18]])}}

  /* ---- the football ground: pitch, lines, goals, the covered stand ---- */
  {const A=[-2025.7,1479.1],ang=Math.atan2(1517.2-1479.1,-1968.9+2025.7)*180/Math.PI,f=fr(...A,ang),Wd=68.3,Ln=105.5,P=(u,v)=>f.at(u,-v);pad([P(0,0),P(Wd,0),P(Wd,Ln),P(0,Ln)],'#2c4a36',WHITE,2,.09);
   for(let i=0;i<10;i+=2)pad([P(3.5,3+i*9.95),P(Wd-3.5,3+i*9.95),P(Wd-3.5,3+(i+1)*9.95),P(3.5,3+(i+1)*9.95)],'#315340',WHITE,2,.095);
   const ln=(L,w=.12)=>path(L.map(q=>P(...q)),w,'#e8ece8',WHITE,1,.11),x0=3.5,x1=Wd-3.5,y0=3,y1=Ln-3,m=Wd/2,c=(y0+y1)/2;ln([[x0,y0],[x1,y0],[x1,y1],[x0,y1],[x0,y0]]);ln([[x0,c],[x1,c]]);ln([...Array(33)].map((_,i)=>[m+Math.cos(i/16*Math.PI)*9.15,c+Math.sin(i/16*Math.PI)*9.15]));
   for(const [y,s] of [[y0,1],[y1,-1]]){ln([[m-20.1,y],[m-20.1,y+16.5*s],[m+20.1,y+16.5*s],[m+20.1,y]]);ln([[m-9.2,y],[m-9.2,y+5.5*s],[m+9.2,y+5.5*s],[m+9.2,y]]);ln([...Array(13)].map((_,i)=>{const a=(37+106*i/12)*Math.PI/180;return[m+Math.cos(a)*9.15,y+s*(11+Math.sin(a)*9.15)]}));
    const e=H(...P(m,y));for(const u of [-3.66,3.66]){const p=P(m+u,y);g.box(p,f.t,f.n,.12,.12,e,e+2.44,'#f4f5f4');g.box(P(m+u,y-1*s),f.n,f.t,2,.05,e+.02,e+.07,'#f4f5f4')}g.box(P(m,y),f.t,f.n,7.44,.12,e+2.38,e+2.5,'#f4f5f4');g.box(P(m,y-2*s),f.t,f.n,7.3,.05,e+.02,e+.07,'#f4f5f4')}
   // the stand on the west side: five steps under a pale roof
   const s=fr(-2014,1449.5,-58.5),e=Math.max(H(...s.at(0,0)),H(...s.at(31,0)));for(let k=0;k<5;k++)prism(s.R(.5,1.3+k*.9,31,2.2+k*.9),e-1,e+.35+(k)*.4,k%2?'#c9ccce':'#bfc3c6',PLAST,2);for(let k=0;k<5;k++)for(let i=0;i<30;i++){const p=s.at(1.4+i*1,1.85+k*.9);g.box(p,s.t,s.n,.46,.4,e+.35+k*.4,e+.72+k*.4,i%10<5?'#2f6aa8':'#e9ecee',WHITE)}
   for(let i=0;i<5;i++){const a=.4+i*6.2,b=a+6;prism(s.R(a,.2,b,7),e+4.3,e+4.42,['#cfd9e4','#c3cfdc'][i%2],WHITE,2,{under:true})}for(let i=0;i<=5;i++)for(const v of [6.6]){const p=s.at(.5+i*6.1,v);cyl(...p,.09,e-.5,e+4.3,'#8f979d',WHITE,1,8)}solidP(s.R(.5,1.3,31,6.8));
   for(const [u,v] of [[Wd+2.2,18],[Wd+2.2,60],[Wd+2.2,72]]){const p=P(u,v),h=H(...p);g.box(p,f.n,f.t,8,.08,h,h+2,'#dfe4e6',WHITE);g.box(P(u-.8,v),f.n,f.t,8,1.7,h+2,h+2.08,'#dfe4e6',WHITE);g.box(P(u-.5,v),f.n,f.t,7.6,.4,h+.4,h+.48,'#2f6aa8',WHITE)}
   for(const [u,v] of [[-2,12],[-2,92],[Wd+3.6,8],[Wd+3.6,97]]){const p=P(u,v),h=H(...p);cyl(...p,.2,h-.5,h+16,'#9aa1a6',WHITE,1,10,.12);g.box(p,f.n,f.t,2.6,.2,h+15.4,h+16.6,'#c6cbce',WHITE);solidP([[p[0]-.25,p[1]-.25],[p[0]+.25,p[1]-.25],[p[0]+.25,p[1]+.25],[p[0]-.25,p[1]+.25]])}
   spot('מגרש הכדורגל בכניסה הצפונית',-1975,1450,-2030,1486,'דרך אריאל שרון')}
  // the sand court with its shaded side
  {pad(W(-2101.5,1532,-2087,1531,-2087.5,1512,-2101.5,1512),'#e6cfa4',SAND,3,.07);const e=H(-2094,-1509);prism(W(-2102,1512,-2086,1512,-2086,1506,-2102,1506),e+2.8,e+2.9,'#4d5a63',WHITE,2,{under:true});for(const x of [-2101.6,-2094,-2086.4])for(const y of [1511.6,1506.4])cyl(x,-y,.07,e-.4,e+2.8,'#7d868b',WHITE,1,8);bench(-2097,-1509,0);bench(-2091,-1509,0)}

  /* ---- the car park of Migdal Tzedek: asphalt, bays ---- */
  {const p=(px,py)=>[-940+px*.22,1430+py*.22];pad([[278,38],[598,105],[585,180],[560,176],[545,245],[525,300],[488,352],[530,395],[470,472],[366,574],[262,648],[130,652],[78,692],[186,95],[262,108]].map(q=>p(...q)),'#bcb8b4',ROAD,2.6,.05,6);for(const l of CITY.bl||[])path([[l[0]/10,-l[1]/10],[l[2]/10,-l[3]/10]],.11,'#eceae2',WHITE,1,.075)}
  done()}
