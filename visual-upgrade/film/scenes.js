const T=__t,wait=ms=>new Promise(r=>setTimeout(r,ms)),dt=1/30;
{const s=document.createElement('style');s.textContent='body>*:not(#gl){display:none!important}#gl{filter:saturate(1.06) contrast(1.06)!important}';document.head.append(s)}
const SK=T.scene.children.find(o=>o.renderOrder===-200),c=T.cam;await T.placesLoad();
const smooth=x=>x*x*(3-2*x),lerp=(a,b,k)=>a+(b-a)*k;
// keys: [seconds, east, north, height over the ground at the first key, look east, look north, look height, fov], joined by a smooth curve
const path=(K,t)=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const k=Math.max(0,Math.min(1,(t-K[i][0])/(K[i+1][0]-K[i][0]))),P=j=>K[Math.max(0,Math.min(K.length-1,j))],o=[];for(let e=1;e<K[0].length;e++){const a=P(i-1)[e],b=P(i)[e],d=P(i+1)[e],f=P(i+2)[e];o.push(.5*((2*b)+(d-a)*k+(2*a-5*b+4*d-f)*k*k+(3*b-a-3*d+f)*k*k*k))}return o};
const load=async(x,y,n=1500)=>{T.st.x=x;T.st.z=-y;for(let i=0;i<n;i++){T.plan();T.work(200);if(!T.busy())break;await wait(4)}};
const look=(p,near)=>{c.fov=p[6];c.near=near;c.updateProjectionMatrix();c.position.set(p[0],p[2],-p[1]);c.lookAt(p[3],p[5],-p[4]);c.updateMatrixWorld(true);SK.position.copy(c.position)};
const dry=()=>{T.U.wet.value=0;Object.assign(T.WT_,{rain:0,snow:0,fog:0,cloud:.35,wind:3})};
const G=(x,y)=>T.H(x,-y);
const air=(o)=>({d:o.d,async init(){T.begin('walk');T.setDrone(true);T.setTime(o.h0);dry();T.st.h=T.st.y=o.H||110;await load(...o.at);T.roster?.();for(let i=0;i<40;i++){T.traffic(dt)}},
 fr(t){if(o.h1!==undefined)T.setTime(lerp(o.h0,o.h1,o.ease?smooth(t/o.d):t/o.d));dry();T.st.x=o.at[0];T.st.z=-o.at[1];T.st.h=T.st.y=o.H||110;T.st.mode='walk';T.step(dt);T.traffic(dt);const p=path(o.K,t);T.nearTrees();T.nearCars();look(p,1);T.ren.shadowMap.needsUpdate=true;T.draw()}});
const foot=(o)=>({d:o.d,async init(){T.begin('walk');T.setDrone(false);T.WHO.set(o.who||'me');T.setTime(o.h0);dry();const p=path(o.K,0);await load(p[0],p[1]);o.pre&&await o.pre();T.nearTrees();T.nearCars();for(let i=0;i<150;i++){T.traffic(dt);T.walkers(dt)}},
 fr(t){dry();const p=path(o.K,t);T.st.x=p[0];T.st.z=-p[1];T.st.yaw=Math.atan2(p[0]-p[3],-(p[1]-p[4]));T.st.pitch=0;T.st.g=undefined;T.step(dt);T.st.x=p[0];T.st.z=-p[1];T.traffic(dt);T.walkers(dt);T.OCC?.step();T.nearTrees();T.nearCars();const q=p.slice();q[2]+=G(p[0],p[1]);q[5]+=G(p[3],p[4]);look(q,.1);T.ren.shadowMap.needsUpdate=true;T.draw()}});
// a guided tour of the app, as it runs
const tour=(o)=>({d:o.d,async init(){T.setTime(o.h0);dry();const i=T.TOURS.findIndex(q=>q.mk===o.mk),R=T.TOURS[i];R.s=o.s;T.setTour(i);T.begin('tour');T.setTime(o.h0);dry();const p=R.p[Math.floor(o.s)];await load(p[0],-p[1]);T.nearTrees();T.nearCars();o.pre&&await o.pre();for(let k=0;k<(o.warm||60);k++){R.s=o.s;T.step(dt);T.walkers(dt)}R.s=o.s},
 fr(t){dry();T.setTime(o.h0);const R=T.TOURS.find(q=>q.mk===o.mk),s=o.s+t*o.v;R.s=s;const P=R.p,n=Math.floor(s),k=s-n,a=P[n],b=P[Math.min(P.length-1,n+1)],m=P[Math.min(P.length-1,n+(o.ah||9))],x=lerp(a[0],b[0],k),z=lerp(a[1],b[1],k);T.st.x=x;T.st.z=z;T.step(dt);T.traffic(dt);T.walkers(dt);R.s=s;const tx=o.to?o.to[0]:m[0],tz=o.to?-o.to[1]:m[1],p=[x,-z,T.H(x,z)+(o.eye||1.7)+(o.rise||0)*smooth(t/o.d),tx,-tz,T.H(tx,tz)+(o.th??1.9),o.fov||62];look(p,.1);T.nearTrees();T.nearCars();T.OCC?.step();T.ren.shadowMap.needsUpdate=true;T.draw()}});
const street=(o)=>({d:o.d,pt(s){const e=this.e,q=[0,0,0,0];T.AL(e,1,Math.max(0,Math.min(e.L,this.s0+this.sd*s)),q);const X=q[2]*this.sd,Z=q[3]*this.sd;return[q[0]-Z*o.off,q[1]+X*o.off]},
 async init(){T.begin('walk');T.setDrone(false);T.setTime(o.h0);dry();let b=1e9;for(const e of T.EDGE){if(e.nb||e.up||e.L<o.v*o.d+o.ah)continue;for(const p of e.q){const d=Math.hypot(p[0]-o.near[0],-p[1]-o.near[1]);if(d<b){b=d;this.e=e}}}this.sd=o.sd||1;this.s0=this.sd>0?(o.s0||0):this.e.L-(o.s0||0);const p=this.pt(0);await load(p[0],-p[1]);T.nearTrees();T.nearCars();for(let i=0;i<200;i++){T.st.x=p[0];T.st.z=p[1];T.traffic(dt);T.walkers(dt)}},
 fr(t){dry();const p=this.pt(t*o.v),q=this.pt(t*o.v+o.ah);T.st.x=p[0];T.st.z=p[1];T.st.yaw=Math.atan2(p[0]-q[0],p[1]-q[1]);T.st.pitch=0;T.st.g=undefined;T.step(dt);T.st.x=p[0];T.st.z=p[1];T.traffic(dt);T.walkers(dt);const bob=o.car?0:Math.sin(t*11)*.018;look([p[0],-p[1],T.H(p[0],p[1])+o.eye+(o.car?0:.146)+bob,q[0],-q[1],T.H(q[0],q[1])+o.th,o.fov],.1);T.nearTrees();T.nearCars();T.OCC?.step();T.ren.shadowMap.needsUpdate=true;T.draw()}});
const g0=G(1845,-1300);
const SC={
 // out of the opening picture and over the towers
 towers:air({d:4.4,h0:16.72,at:[1300,-1420],K:[[0,1845,-1300,g0+40,1000,-1492,152,42],[2.2,1590,-1395,g0+78,900,-1440,150,46],[4.4,1270,-1425,g0+132,640,-1130,118,50]]}),
 fort:air({d:2.2,h0:15.9,at:[-460,-1700],H:60,K:[[0,-590,-1800,150,-470,-1700,131,48],[1.1,-535,-1832,147,-468,-1702,131,48],[2.2,-465,-1840,146,-460,-1704,131,48]]}),
 day:air({d:4.4,h0:14.5,h1:19.6,ease:1,at:[-1500,-60],K:[[0,-1905,-330,118,-1450,60,40,50],[4.4,-1790,-420,128,-1420,60,38,50]]}),
 // along a street, on its paving or in its lane, by the road network of the city
 walk:street({d:2.2,h0:10.2,near:[-100,-215],off:.9,v:5,eye:1.7,ah:14,th:2.4,fov:66}),
 drive:street({d:2.2,h0:16.45,near:[-1640,-90],off:1.6,v:19,eye:1.9,ah:40,th:3.5,fov:66,car:1}),
 market:tour({d:2.2,mk:1,h0:9.2,s:60,v:5.5,th:1.7}),
 trucks:tour({d:2.2,mk:2,h0:19.2,s:60,v:3.4,th:1.9}),
 fountain:{d:2.2,async init(){T.begin('walk');T.setDrone(false);T.setTime(18.3);dry();T.FNT.held=true;await load(-1406,180);for(let i=0;i<300;i++){this.at(0);T.step(dt);T.walkers(dt)}},at(t){const a=-1.62+t*.1,r=10.4-t*.8;T.st.x=-1406+Math.cos(a)*r;T.st.z=-207-Math.sin(a)*r;T.st.yaw=Math.atan2(T.st.x+1406,T.st.z+207);T.st.g=undefined},
  fr(t){dry();T.setTime(18.3);this.at(t);const x=T.st.x,z=T.st.z;T.step(dt);T.st.x=x;T.st.z=z;T.walkers(dt);look([x,-z,T.H(x,z)+1.6+t*.25,-1406,207,T.H(-1406,-207)+4,74],.1);T.nearTrees();T.nearCars();T.OCC?.step();T.ren.shadowMap.needsUpdate=true;T.draw()}},
 lake:{d:4.4,async init(){T.begin('walk');T.setDrone(false);await load(148,449);await T.show('lake');dry();const S=T.SHW();for(let i=0;i<400;i++){T.step(dt);T.walkers(dt)}},
  fr(t){dry();T.setTime(20.75);const S=T.SHW(),a=S.wor(4-t*1,29-t*2.6),b=S.wor(1.5,-4);T.st.x=a[0];T.st.z=a[1];T.st.yaw=Math.atan2(a[0]-b[0],a[1]-b[1]);T.st.g=undefined;T.step(dt);T.walkers(dt);look([a[0],-a[1],T.H(a[0],a[1])+2.6+t*.8,b[0],-b[1],T.H(b[0],b[1])+4.2,62],.1);T.nearTrees();T.nearCars();T.ren.shadowMap.needsUpdate=true;T.draw()}},
};
window.FILM={T,SC,cur:null,async setup(n){this.cur=SC[n];await this.cur.init();this.i=0;return this.cur.d},frame(i){this.cur.fr(i/30)},skip(){}};
