# 8.1 people: they walk through the city from street to street, go round what is in the way, stop, look, talk, wait for cars and step aside; nobody comes or goes in plain sight
i=s.index(" const full=(w,s,o)=>{if(s<0||s>w.e.L)return false;"); j=s.index(" BG.push((async()=>{try{const [b,t]=await Promise.all([fetch('real/peds.bin')",i)
s=s[:i]+"""
 const TAU=Math.PI*2,wrap=a=>Math.atan2(Math.sin(a),Math.cos(a)),
 wall=(x,z)=>{if(OB.hit(x,z,.24)||inside(x,z))return true;const y=H(x,z)+lift(x,z);return NAV?.at(x,z)!==undefined&&NAV.solid(x,z,y+.55,y+1.7,.26)},
 wide=e=>e.tp??=e.c===0&&e.mx>-95&&e.mx<-60&&e.mz>178&&e.mz<262?.5:1,
 may=e=>e.pd??=e.c<3&&!e.ring&&!e.nx&&!e.nb&&e.L>7&&!(CITY.rb||[]).some(([x,y,r])=>Math.hypot(e.mx-x,e.mz+y)<r+6),
 spot=(w,s,q)=>{alongW(w.e,w.d,Math.max(0,Math.min(w.e.L,s)),wq);const o=w.o*wide(w.e);q[0]=wq[0]-wq[3]*o;q[1]=wq[1]+wq[2]*o;return q},
 seen=(x,z,far)=>{const X=x-st.x,Z=z-st.z,D=Math.hypot(X,Z);if(D>far)return false;if(D<4)return true;const a=wrap(Math.atan2(-X,-Z)-st.yaw);return Math.abs(a)<1.0},
 // what else stands or moves there; the walker himself and his companion do not count
 busy=(w,x,z,r)=>{if(!drone){const d=Math.hypot(x-st.x,z-st.z);if(d<(WHO.on()&&WHO.k==='car'?2.3:.75))return true}for(const c of W)if(c!==w&&c.mate!==w&&w.mate!==c&&c.x!==undefined&&Math.abs(c.x-x)<r&&Math.abs(c.z-z)<r)return true;for(const c of DRV){if(Math.abs(c.x-x)>5||Math.abs(c.z-z)>5)continue;const X=x-c.x,Z=z-c.z,u=Math.abs(X*Math.cos(c.a)-Z*Math.sin(c.a)),v=Math.abs(X*Math.sin(c.a)+Z*Math.cos(c.a));if(u<2.7&&v<1.25)return true}return false},
 // a car on its way to where he wants to cross
 coming=(x,z)=>{for(const c of DRV){const X=x-c.x,Z=z-c.z,D=Math.hypot(X,Z);if(c.v>1&&D<7+c.v*2.2&&X*Math.cos(c.a)-Z*Math.sin(c.a)>-1)return true}return false},
 ADJ=n=>{const N=NODE[n];if(!N.adj){N.adj=[];for(const e of EDGE){if(e.a===n)N.adj.push([e,1]);if(e.b===n)N.adj.push([e,-1])}}return N.adj},
 // the next street: round the same block, or over the road and on
 onward=w=>{const n=w.d>0?w.e.b:w.e.a,l=ADJ(n).filter(([e])=>e!==w.e&&may(e));w.wait=0;if(!l.length){w.d=-w.d;w.s=1;w.x0=1;return}alongW(w.e,w.d,w.e.L,wq);const h=Math.atan2(wq[2],wq[3]),sg=Math.sign(w.o),q=[0,0,0,0];
  const o=l.map(([e,d])=>{alongW(e,d,Math.min(4,e.L/2),q);let a=wrap(Math.atan2(q[2],q[3])-h);let t=-a*sg;if(t<-2.9)t+=TAU;return{e,d,t}}).sort((a,b)=>b.t-a.t),k=o.length>1&&Math.random()<.5?o[1+(Math.random()*(o.length-1)|0)]:o[0];
  if(k!==o[0]||k.t<.35){w.wait=.01;w.wt=0}w.e=k.e;w.d=k.d;w.s=Math.min(k.e.L*.45,Math.abs(w.o)*wide(k.e)+1);w.o=sg*side(k.e)},
 side=e=>(e.c===0?3.88:e.c===1?4.18:4.6)-Math.random()*.32;
"""+s[j:]
s=s.replace("const W=[],N=weak?18:46,wq=[0,0,0,0];\n const TAU","const W=[],N=weak?18:46,wq=[0,0,0,0];\n const TAU")
i=s.index(" const put=w=>{for(let t=0;t<14;t++){"); j=s.index("run.ready=()=>!!P;",i)
s=s[:i]+""" const Q1=[0,0],Q2=[0,0];let first=true;
 // a new walker comes from round a corner or from far off, never into view
 const put=w=>{const l=near.filter(e=>may(e)&&Math.hypot(e.mx-st.x,e.mz-st.z)<130);w.x=undefined;w.e=null;if(!l.length)return w;const A=l.reduce((a,e)=>a+e.L,0);for(let t=0;t<24;t++){let u=Math.random()*A,e=l[0];for(e of l)if((u-=e.L)<0)break;Object.assign(w,{e,d:Math.random()<.5?1:-1,s:Math.random()*e.L,o:side(e)*(Math.random()<.5?1:-1)});spot(w,w.s,Q1);const D=Math.hypot(Q1[0]-st.x,Q1[1]-st.z);if(D<7||!first&&(D<14||seen(Q1[0],Q1[1],95))||D>125||wall(Q1[0],Q1[1])||busy(w,Q1[0],Q1[1],1)){w.e=null;continue}
  alongW(w.e,w.d,w.s,wq);return Object.assign(w,{x:Q1[0],z:Q1[1],h:undefined,r:Math.atan2(wq[2],wq[3]),v:0,ph:Math.random(),k:.96+Math.random()*.08,sp:.94+Math.random()*.14,stop:0,why:'',tk:8+Math.random()*50,lk:0,av:0,st0:0,wait:0,seen:0,gr:0})}return w};
 const act=(w,p,dt)=>{
  const X=st.x-w.x,Z=st.z-w.z,D=Math.hypot(X,Z),foot=!drone&&st.mode!=='tour',car=foot&&WHO.on()&&WHO.k==='car',base=p.st/p.sec*w.sp*w.k;let want=base,face=null;
  // rain: quicker steps, no standing about
  const wet=WX.rain>.25;if(wet&&!p.run)want*=1.14;
  // the player's car bearing down: out of its way, fast
  const pv=run.pv||0;
  if(car&&pv>3&&D<16){const f=(-X*-Math.sin(st.yaw)+-Z*-Math.cos(st.yaw)),q=Math.abs(-X*Math.cos(st.yaw)+Z*Math.sin(st.yaw));if(f>-1&&q<2.6){w.flee=1.1;const g=-X*Math.cos(st.yaw)+Z*Math.sin(st.yaw)>=0?1:-1;w.fa=Math.atan2(Math.cos(st.yaw)*g,-Math.sin(st.yaw)*g)}}
  if(w.flee>0){w.flee-=dt;w.stop=0;want=Math.max(base*1.9,2.6)}
  else if(w.mate){const m=w.mate,mr=m.r,q=w.sd*.74;Q1[0]=m.x+Math.cos(mr)*q+Math.sin(mr)*.5;Q1[1]=m.z-Math.sin(mr)*q+Math.cos(mr)*.5;const g=Math.hypot(Q1[0]-w.x,Q1[1]-w.z);want=m.v<.15&&g<.75?0:Math.min(base*1.5,m.v+Math.max(-.4,(g-.5)*1.3));if(want<=.05)face=m.why==='talk'?Math.atan2(m.x-w.x,m.z-w.z):m.why==='you'?Math.atan2(X,Z):mr}
  else{
   if(w.stop>0){w.stop-=dt;want=0;if(w.why==='you')face=D<7?Math.atan2(X,Z):null;else if(w.why==='talk'){const c=W.find(c=>c.mate===w);face=c&&c.x!==undefined?Math.atan2(c.x-w.x,c.z-w.z):null}else if(w.why==='look')face=w.lf;if(w.stop<=0||wet&&w.why!=='you')w.stop=0,w.why=''}
   else if(!p.run){if((w.tk-=dt)<0){w.tk=30+Math.random()*70;const pair=W.some(c=>c.mate===w);if(!wet&&!w.wait&&(pair||Math.random()<.45)){w.why=pair?'talk':'look';w.stop=pair?7+Math.random()*12:3+Math.random()*5;w.lf=w.r+(Math.random()-.5)*2}}
    // someone stands in front of him and looks: he stops for a moment and looks back
    w.gr=Math.max(0,w.gr-dt);if(foot&&!car&&D<2.7&&pv<.35&&Math.abs(wrap(Math.atan2(X,Z)-w.r))<1.1&&Math.abs(wrap(Math.atan2(X,Z)-st.yaw))<.5&&!w.gr){w.why='you';w.stop=2.2+Math.random()*2;w.gr=25}}
   if(w.wait>0&&want>0){spot(w,w.s,Q2);if((w.wt+=dt)<9&&(coming(w.x+(Q2[0]-w.x)*.5,w.z+(Q2[1]-w.z)*.5))){want=0;face=Math.atan2(Q2[0]-w.x,Q2[1]-w.z)}else{want*=1.15;if(Math.hypot(Q2[0]-w.x,Q2[1]-w.z)<1.2)w.wait=0}}
   // how far along the way he is
   spot(w,w.s,Q1);let g=Math.hypot(Q1[0]-w.x,Q1[1]-w.z),n=0;while(g<1.5&&n++<6){w.s+=.25;if(w.s>=w.e.L-Math.abs(w.o)*wide(w.e)-.6||w.s>=w.e.L){onward(w)}spot(w,w.s,Q1);g=Math.hypot(Q1[0]-w.x,Q1[1]-w.z)}}
  // where to put the feet: the free direction closest to where he is heading
  const des=w.flee>0?w.fa:Math.atan2(Q1[0]-w.x,Q1[1]-w.z);
  if((w.lk-=dt)<0){w.lk=.14+Math.random()*.08;let b=null,m=1e9;const inW=wall(w.x,w.z),L=w.v>1.8?1.5:.95;for(const a of [0,.35,-.35,.7,-.7,1.1,-1.1,1.6,-1.6,2.2,-2.2]){const t=des+a,c=Math.abs(a)+Math.abs(wrap(t-w.r))*.25+(Math.sign(a)===Math.sign(w.av)&&a?-.18:0);if(c>=m)continue;const sx=Math.sin(t),sz=Math.cos(t);if(!inW&&(wall(w.x+sx*.45,w.z+sz*.45)||wall(w.x+sx*L,w.z+sz*L)))continue;if(busy(w,w.x+sx*.5,w.z+sz*.5,.42)||busy(w,w.x+sx*L,w.z+sz*L,.46))continue;m=c;b=a}w.av=b??0;w.no=b===null}
  if(w.no&&want>0){want=0;w.st0+=dt}
  // no way through: he turns to another way after a moment, as one does
  if(want>0){w.pg=(w.pg||0)+dt;if(w.pg>4){const q=Math.hypot(w.x-(w.gx??1e9),w.z-(w.gz??1e9));if(q<1.1&&!w.mate)w.st0=9;w.gx=w.x;w.gz=w.z;w.pg=0}}
  if(w.st0>2.4&&!w.mate){w.st0=0;w.d=-w.d;w.s=Math.max(0,w.e.L-w.s);w.tr=(w.tr||0)+1;if(w.tr%2)w.o=-w.o+Math.sign(w.o)*0;else w.o=Math.sign(w.o)*side(w.e)}else if(want>0&&!w.no)w.st0=Math.max(0,w.st0-dt*.5);
  if(foot&&!car&&want>0&&D<1.6&&w.flee<=0)want*=.7;
  w.v+=(want-w.v)*Math.min(1,dt*(want>w.v?3.2:6));if(want===0&&w.v<.1)w.v=0;
  const dir=w.v>.12||want>0?des+w.av:face;if(dir!=null){const a=wrap(dir-w.r);w.r+=Math.max(-dt*4.2,Math.min(dt*4.2,a*Math.min(1,dt*6)));if(Math.abs(a)>1.2)w.v*=1-Math.min(.9,dt*3)}
  w.x+=Math.sin(w.r)*w.v*dt;w.z+=Math.cos(w.r)*w.v*dt;
  // the picture of the walk: steps at the length of the stride; standing, the feet come together
  if(w.v>.12)w.ph=(w.ph+dt*w.v/(p.st*w.k))%1;else{const t=p.best/16;let q=((t-w.ph)%1+1.5)%1-.5;w.ph=(w.ph+Math.sign(q)*Math.min(Math.abs(q),dt*.9)+1)%1}};
 let id=0;const run=dt=>{if(!P)return;const show=!drone&&st.mode!=='intro'&&near.length,want=Math.round(N*(.35+.65*dens(clockH))*(WX.rain>.3?.35:1));if(!show){if(drone)first=true;bl.count=0;for(const p of P)p.o.count=0;return}if(Math.hypot(st.x-(run.x??1e9),st.z-(run.z??1e9))>60)first=true;else run.pv=(run.pv||0)*.8+.2*Math.hypot(st.x-run.x,st.z-run.z)/Math.max(dt,.001);run.x=st.x;run.z=st.z;
  if(first)for(const w of W)if(w.x!==undefined&&Math.hypot(w.x-st.x,w.z-st.z)>130)w.x=undefined;
  let nw=0;while(W.length<want&&(first||nw<1)){nw++;const a=id++%P.length,w=put({a});if(!w.e)break;W.push(w);if(Math.random()<.34&&W.length<want){const b=id++%P.length;if(!P[a].run&&!P[b].run){const q=Math.random()<.5?1:-1;W.push({...w,a:b,sd:q,x:w.x+Math.cos(w.r)*q*.74,z:w.z-Math.sin(w.r)*q*.74,ph:Math.random(),mate:w})}}}
  while(W.length>want+2){const i=W.findIndex(w=>w.x===undefined||!seen(w.x,w.z,95));if(i<0)break;const w=W[i];W.splice(i,1);for(const c of W)if(c.mate===w)c.mate=null}first=false;
  let nb=0;const n=new Array(P.length).fill(0);for(const w of W){const p=P[w.a];if(w.mate&&(!W.includes(w.mate)||w.mate.x===undefined)){Object.assign(w,{e:w.mate.e,s:w.mate.s,d:w.mate.d,o:w.mate.o});w.mate=null}if(w.x===undefined){if((w.re=(w.re||0)-dt)<0){w.re=.4;const c=W.filter(c=>c.mate===w);for(const q of c)q.mate=null;put(w)}if(w.x===undefined)continue}
   const D=(w.x-st.x)**2+(w.z-st.z)**2;if(D>135*135||D>95*95&&!seen(w.x,w.z,140)){if(w.mate){Object.assign(w,{e:w.mate.e,s:w.mate.s,d:w.mate.d,o:w.mate.o,mate:null})}w.x=undefined;continue}
   act(w,p,dt);if(D<.16)continue;const i=n[w.a];if(i>=8)continue;n[w.a]++;const y=H(w.x,w.z)+lift(w.x,w.z);w.h=w.h===undefined?y:w.h+(y-w.h)*Math.min(1,dt*9);M4a.makeRotationY(w.r).scale(lab.set(w.k,w.k,w.k)).setPosition(w.x,w.h+.02,w.z);p.o.setMatrixAt(i,M4a);p.fr.array[i]=w.ph*16%16;if(nb<64)bl.setMatrixAt(nb++,lie(M4a,w.x,w.z,w.r,.95,.03+lift(w.x,w.z),.8))}
  bl.count=nb;bl.instanceMatrix.needsUpdate=true;
  P.forEach((p,k)=>{p.o.count=n[k];if(n[k]){p.o.instanceMatrix.needsUpdate=true;p.fr.needsUpdate=true}})};"""+s[j:]
