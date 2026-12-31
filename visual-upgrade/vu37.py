# 9.5: what he marked on the photographs of 31 December
_LT=open('src2/lots95.json').read()
# --- car parks: asphalt, bays and cars where the map has a car park; courts with lines and hoops where it has a court
_K("const GL={court:","const LTS="+_LT+";\nconst GL={court:")
_K("if(T.D)for(const [x,y,s] of NVT)","if(T.D)lotTile(T,ox,oy);if(T.D)for(const [x,y,s] of NVT)")
s+="""
function inLot(P,x,y,k=1){let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]/k>y)!==(b[1]/k>y)&&x<(b[0]-a[0])/k*(y-a[1]/k)/((b[1]-a[1])/k)+a[0]/k)c=!c}return c}
function lotTile(T,ox,oy){const D=T.D,L=LTS.l.filter(P=>P.some(p=>p[0]/10>ox-60&&p[0]/10<ox+S+60&&p[1]/10>oy-60&&p[1]/10<oy+S+60)),CT=[...LTS.c,...(CITY.extra||[]).filter(e=>e[0]==="court")].map(([,x,y,w,d,a])=>{a*=Math.PI/180;return[x,y,w/2+.3,d/2+.3,Math.cos(a),Math.sin(a)]}),onC=(x,y)=>CT.some(([X,Y,w,d,c,s])=>{const u=x-X,v=y-Y;return Math.abs(u*c+v*s)<w&&Math.abs(v*c-u*s)<d}),onL=(x,y)=>L.some(P=>inLot(P,x,y,10));
 D.t=(D.t||[]).filter(q=>{const x=ox+q[0]/10,y=oy+q[1]/10;return!onC(x,y)&&!onL(x,y)&&!CITY.bs.some(b=>b[7]&&Math.hypot(b[0]-x,b[1]-y)<3.2)});
 D.c=(D.c||[]).filter(q=>!onL(ox+q[0]/10,oy+q[1]/10)&&!onC(ox+q[0]/10,oy+q[1]/10));
 for(const [x,y,a,n] of LTS.r){const A=a/1000,dx=-Math.sin(A)*25,dy=Math.cos(A)*25;for(let i=0;i<n;i++){const X=x+dx*i,Y=y+dy*i;if(X<ox*10||X>=(ox+S)*10||Y<oy*10||Y>=(oy+S)*10)continue;const h=Math.abs(Math.sin(X*.37+Y*.91)*43758)%1;if(h<(Math.hypot(X/10-2528,Y/10+2198)<45?.9:.62))D.c.push([Math.round(X-ox*10+Math.cos(A)*(h*6-2)),Math.round(Y-oy*10+Math.sin(A)*(h*6-2)),Math.round(A*100+(h*17%1-.5)*6)])}}
 for(const [k,f,g] of LTS.x[T.i+'_'+T.j]||[]){const i=D[k].findIndex(q=>q[0]===f[0]&&q[1]===f[1]&&q[2]===f[2]&&q[3]===f[3]);if(i>=0)D[k].splice(i,1,...g)}
 for(const q of [...D.g])if(q[0]==='pitch'){const V=q[1],I=q[2],a=[],b=[];for(let i=0;i<I.length;i+=3){const x=ox+(V[I[i]*2]+V[I[i+1]*2]+V[I[i+2]*2])/30,y=oy+(V[I[i]*2+1]+V[I[i+1]*2+1]+V[I[i+2]*2+1])/30;(LTS.h.some(h=>Math.hypot(h[0]-x,h[1]-y)<h[2])?b:a).push(I[i],I[i+1],I[i+2])}if(b.length){q[2]=a;D.g.push(['court',V,b])}}}
"""
_K("u=l*i/k;pad([c(u-.05,-2.4),c(u+.05,-2.4),c(u+.05,2.4),c(u-.05,2.4)],'#f2f2ee',WHITE,1,.066)}}\n","""u=l*i/k;pad([c(u-.05,-2.4),c(u+.05,-2.4),c(u+.05,2.4),c(u-.05,2.4)],'#f2f2ee',WHITE,1,.066)}}
 for(const P of LTS.l)pad(P.map(p=>[p[0]/10,-p[1]/10]),'#c4c0ba',ROAD,2.6,.05,8);
 for(const [x,y,a,n] of LTS.r){const A=a/1000,c=(i,v)=>[x/10-Math.sin(A)*i*2.5+Math.cos(A)*v,-(y/10+Math.cos(A)*i*2.5+Math.sin(A)*v)];for(let i=0;i<=n;i++){const k=i-.5;pad([c(k-.022,-2.45),c(k+.022,-2.45),c(k+.022,2.45),c(k-.022,2.45)],'#eeeeea',WHITE,1,.068,16)}}
""")
_K("for(const [k,x,y,w,d,deg,c] of CITY.extra||[])","for(const [k,x,y,w,d,deg,c,nf] of [...(CITY.extra||[]),...LTS.c])")
_K("rail([...P,P[0]],null,big?3.2:2.6,'#4a5a52',3)","if(!nf)rail([...P,P[0]],null,big?3.2:2.6,'#4a5a52',3)")
# --- climbing holds sit on the rock itself
_K("for(let i=0;i<9;i++){const t=i*2.4,x=mx[0]+Math.cos(t)*(.3+i*.09),y=mx[1]+Math.sin(t)*(.25+i*.07);for(const s of [-1,1]){const p=F.Q(x,v+s*d*.8,y);","for(let i=0;i<9;i++){const a=pts[i%n],b=pts[(i+1)%n],m=.22+(i*.37%1)*.4,q=.25+(i*.61%1)*.5,x=mx[0]*m+(a[0]*q+b[0]*(1-q))*(1-m),y=mx[1]*m+(a[1]*q+b[1]*(1-q))*(1-m);if(y<.3)continue;for(const s of [-1,1]){const p=F.Q(x,v+s*d*(.5+.45*m),y-.05);")
# --- bus stops: the name in front of the board, a timetable on the pole, no bush inside
_K("x:x+f[0]*(sh?.92:.06),z:z+f[1]*(sh?.92:.06)","x:x+f[0]*(sh?.955:.06),z:z+f[1]*(sh?.955:.06)")
_K("B(0,.05,.34,.03,1.25,1.8,'#e9ecee')});","B(0,.05,.34,.03,1.25,1.8,'#e9ecee');B(0,.058,.3,.02,1.7,1.77,'#1f5fa8');for(let i=0;i<6;i++){B(-.115,.058,.05,.02,1.625-i*.06,1.66-i*.06,i%3?'#2f7d4f':'#c8402f');B(.035,.058,.21-(i*7%4)*.025,.02,1.635-i*.06,1.65-i*.06,'#5b646c')}});")
# --- the trucks: tables are in the way of people, who walk between them and stop to eat or talk
_K("if(offY(u,v)<1.6||Math.hypot(u,v)>13.2)return;const p=F.at(u,v);","if(offY(u,v)<1.6||Math.hypot(u,v)>13.2)return;const p=F.at(u,v);M.tb.push([p[0],p[1],1.32]);")
_K("M.col=[];M.stand=[];","M.col=[];M.tb=[];M.stand=[];")
_K("'#33363a':'#8d9196'","'#33363a':'#a9743f'")
_K("o.position.set(Bx,e0+.11,Bz)","o.position.set(Bx,e0+.007,Bz)")
_K("if(Math.abs(p[0])<4.2&&Math.abs(p[1])<4.2)return true;","if(Math.abs(p[0])<4.35&&Math.abs(p[1])<4.35||M.tb.some(q=>Math.hypot(q[0]-wx,q[1]-wz)<q[2]))return true;")
_K("const n2=[],e2=[];for(let i=0;i<12;i++){const a=i*.5236+.2,r=i%2?7.9:11.6,p=C0.at(Math.cos(a)*r,Math.sin(a)*r);n2.push([p[0]-X,p[1]-Z,0]);e2.push([i,(i+1)%12])}","const n2=[],e2=[];")
_K("rad(q[1]+X,q[2]+Z)<24;P.join(o);","""rad(q[1]+X,q[2]+Z)<24;{const ok=(x,z)=>![[0,0],[.34,0],[-.34,0],[0,.34],[0,-.34]].some(([a,b])=>solid(x+a,z+b));M.yard=()=>{if(n2.length)return;const G=[];for(let u=-14;u<=14;u+=1.4)for(let v=-14;v<=14;v+=1.4){const p=C0.at(u,v),w=uv(p[0],p[1]);if(Math.hypot(u,v)<14.4&&offY(u,v)>.5&&w[1]<-1&&ok(p[0]-X,p[1]-Z))G.push([p[0]-X,p[1]-Z,0])}const E=[];for(let i=0;i<G.length;i++)for(let j=0;j<i;j++){const a=G[i],b=G[j],d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d<2.1&&[.2,.4,.5,.6,.8].every(k=>ok(a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)))E.push([i,j])}
   const id=G.map((_,i)=>i),r=i=>id[i]===i?i:id[i]=r(id[i]);for(const [a,b] of E)id[r(a)]=r(b);const c={};G.forEach((_,i)=>c[r(i)]=(c[r(i)]||0)+1);const m=Object.keys(c).sort((a,b)=>c[b]-c[a])[0],mp=G.map((g,i)=>String(r(i))===m?n2.push(g)-1:-1);for(const [a,b] of E)if(mp[a]>=0&&mp[b]>=0)e2.push([mp[a],mp[b]])}}P.join(o);""")
_K("mk(n2,e2,weak||touch?8:14,900);","M.yard();{const a=o.npc.length;mk(n2,e2,weak||touch?9:15,900);for(const q of o.npc.slice(a)){q.nar=1;q.off*=.2;q.x=q.N[q.at][0];q.z=q.N[q.at][1]}}")
# --- seen from high up: no glow and no sparks from the sun on glass; the drone keeps above the roofs
_K("if(HERO.on&&drone&&(st.h||0)>30){k.flat??=","if(HERO.on&&drone&&((st.h||0)>30||FOL?.hex)){k.flat??=")
_K("uniforms:{m:{value:null}},vertexShader:k.out.vertexShader,fragmentShader:'varying vec2 u;uniform sampler2D m;void main(){vec3 c=texture2D(m,u).rgb;","uniforms:{m:{value:null},e:{value:new THREE.Vector2}},vertexShader:k.out.vertexShader,fragmentShader:'varying vec2 u;uniform sampler2D m;uniform vec2 e;float L(vec2 o){return dot(min(texture2D(m,u+o*e).rgb,vec3(9.)),vec3(.3,.6,.1));}void main(){vec3 c=min(texture2D(m,u).rgb,vec3(9.));float l=dot(c,vec3(.3,.6,.1));if(l>.9){float a=(L(vec2(2.,.5))+L(vec2(-2.,-.5))+L(vec2(.5,-2.))+L(vec2(-.5,2.)))*.25,t=max(.9,min(a*1.5,2.4));c*=min(1.,t/l);}")
_K("k.flat.uniforms.m.value=k.rt.texture;","k.flat.uniforms.m.value=k.rt.texture;k.flat.uniforms.e.value.set(1/z.x,1/z.y);")
s+="""
function roofUp(x,z){let m=-1e9;for(const P of solids.get(Math.floor(x/SG)+','+Math.floor(z/SG))||[]){const t=P.top??H(x,z)+12;if(t>m&&inPoly(P,x,z))m=t}return m}
function overRoofs(dt){if(ORB||FOL&&FOL.hex){return}const y=cam.position.y;if(y>H(st.x,st.z)+130){st.ov=0;return}let m=-1e9;const vx=(st.vx||0),vz=(st.vz||0);for(const k of [0,.45,.9])for(const [a,b] of k?[[0,0],[5,5],[-5,-5]]:[[0,0],[7,0],[-7,0],[0,7],[0,-7],[5,5],[-5,5],[5,-5],[-5,-5]])m=Math.max(m,roofUp(st.x+vx*k+a,st.z+vz*k+b));const need=Math.max(0,m+6-y);st.ov=(st.ov||0)+(need-(st.ov||0))*Math.min(1,dt*(need>(st.ov||0)?6:1.4));const now=roofUp(st.x,st.z);if(now>y+st.ov-4)st.ov=now+4-y;cam.position.y+=st.ov}
"""
_K("cam.rotation.set(st.pitch+st.lean,st.yaw,0);if(!WHO.on()||drone){","if(drone)overRoofs(dt);cam.rotation.set(st.pitch+st.lean,st.yaw,0);if(!WHO.on()||drone){")
# --- the menu of tours fits the width of the phone
_K("#acts{position:fixed;","body:has(#drone[aria-pressed=true]) #acts{display:none!important}#acts{position:fixed;")
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read()
    if '/*r95*/' not in h:
        i=h.rindex('</style>');h=h[:i]+'/*r95*/#routes{grid-template-columns:repeat(2,minmax(0,1fr))}#routes button{grid-template-columns:36px minmax(0,1fr);min-width:0;width:100%;overflow:hidden}#routes button>svg{width:36px;height:36px}#routes b,#routes small{min-width:0;white-space:normal!important;overflow-wrap:anywhere}#routes small{line-height:1.25;letter-spacing:0}.pg{min-width:0;overflow:hidden}\n'+h[i:];open(_f,'w').write(h)
_K("B(0,.93,3.9,.06,2.28,2.62,'#1f5fa8')","B(0,.93,3.9,.06,2.13,2.75,'#1f5fa8')")
_K("polygonOffsetFactor:-3,polygonOffsetUnits:-6,fog:false});const o=M.fl=","polygonOffsetFactor:0,polygonOffsetUnits:-2,fog:false});const o=M.fl=")
_K("const high=drone&&(st.h||0)>30,cx=","const high=drone&&((st.h||0)>30||!!FOL?.hex),cx=")
_K("const hi=drone&&(st.h||0)>30;if((pt-=dt)<0","const hi=drone&&((st.h||0)>30||!!FOL?.hex);if((pt-=dt)<0")
