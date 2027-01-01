import os as _o0,shutil as _s0
for _a,_b in (('pages/app/index.html','app'),('site5/index.html','art')):
    if _o0.path.exists(f'src2/base81_{_b}.html'): _s0.copy(f'src2/base81_{_b}.html',_a)
p='pages/app/app.js'; s=open('app_prev.js').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
# ---------- building styles
R("mall:4.4,pub:3.8,office:3.7}","mall:4.4,pub:3.8,office:3.7,gan:3.25,syn:4.3},GANC=['#f4cf7a','#f0b08e','#9fcbe2','#b6d9a4','#f3dfae','#e9b9c4'],GAND=['#d9542b','#1f7fb8','#3f9a4c','#e0a11b','#8a4fa0']")
R("pub=ty==='school'||ty==='mall'||ty==='pub',","gan=ty==='gan',syn=ty==='syn',pub=ty==='school'||ty==='mall'||ty==='pub'||gan||syn,")
R("col=pick(plasters),R=r(),wallL=apt&&R<.45||house&&R<.07?STONE:PLAST","col=pick(gan?GANC:plasters),R=r(),gd=pick(GAND),wallL=syn||apt&&R<.45||house&&R<.07?STONE:PLAST")
R("  else if(baseL!==wallL){W(0,fh,bc,baseL,.8,1)","  else if(gan){W(0,HB,wc,wallL,.8,1)}else if(baseL!==wallL){W(0,fh,bc,baseL,.8,1)")
R("  if(shed||l<2.2)continue;","  if(gan)g.box([e.m[0],e.m[1]],t,n,l+.05,.05,0,.62,gd,PLAST,3,false);\n  if(shed||l<2.2)continue;\n  if((gan||syn)&&e===front){const c=[e.m[0]+t[0]*l*.32,e.m[1]+t[1]*l*.32],w=syn?1.9:1.25;g.box(c,t,n,w+.3,.12,0,2.5,'#f2eee4');g.box([c[0]+n[0]*.1,c[1]+n[1]*.1],t,n,w,.06,.03,2.32,syn?'#5b3a22':gd);g.box(c,t,n,w+1.6,1.7,2.62,2.76,gan?gd:'#efe6d4',PLAST,3)}")
# ---------- play equipment and shelters, visible with the street
R("yield;const w=new Buf(12000);yield* fences(w,null,T,D,false);","yield;const w=new Buf(12000);for(const [X,Y,a,k] of D.p||[])playset(w,ox+X/10,oz-Y/10,a/100,k);yield* fences(w,null,T,D,false);")
R("function* fences(g,L,T,D,hi){",'''const SAIL=['#e4572e','#2e86c1','#f2b134','#3a9d5d'];
function playset(g,x,z,a,k){const c=Math.cos(a),s=Math.sin(a),t=[c,s],n=[-s,c],at=(u,v)=>[x+t[0]*u+n[0]*v,z+t[1]*u+n[1]*v],B=(u,v,w,d,y0,y1,col,l=WHITE,sc=1)=>g.box(at(u,v-d/2),t,n,w,d,y0,y1,col,l,sc);g.oy=H(x,z);const q=Math.floor(Math.abs(x*7+z*3))%4;
 if(k===2){B(0,0,7.4,4.6,-.5,2.7,'#d6d1c4',PLAST,3);B(0,0,7.8,5,2.7,2.92,'#bdb8aa',PLAST,3);B(2,2.36,1.2,.1,0,2.1,'#3f6f8f');B(-1.4,2.36,2.2,.06,1.3,2.1,'#f1c21b');g.oy=0;return}
 if(k===3){B(0,0,2.7,4.6,-.5,2.3,'#d6d1c4',PLAST,3);B(0,2.34,1.2,.1,0,2.05,'#3f6f8f');g.oy=0;return}
 const S=k===1?.72:1,m=SAIL[q],m2=SAIL[(q+1)%4];
 for(const [u,v] of [[-.8,-.8],[.8,-.8],[-.8,.8],[.8,.8]])B(u*S-1.2*S,v*S,.12,.12,-.1,2.6*S,'#5a6470');B(-1.2*S,0,1.9*S,1.9*S,1.25*S,1.33*S,'#c9a26b');                       // the tower
 {const y=2.6*S,h=.8*S,o=at(-1.2*S,0),e=1.1*S,K=[[-e,-e],[e,-e],[e,e],[-e,e]].map(([u,v])=>{const p=at(u-1.2*S,v);return[p[0],y,p[1]]});for(let i=0;i<4;i++){g.tri(K[(i+1)%4],K[i],[o[0],y+h,o[1]],m,WHITE,[0,0],[1,0],[.5,1]);g.tri(K[i],K[(i+1)%4],[o[0],y+h,o[1]],m,WHITE,[0,0],[1,0],[.5,1])}}
 {const p=(u,v,y)=>{const q=at(u,v);return[q[0],y,q[1]]},w=.32*S,A=[p(-.25*S,-w,1.3*S),p(-.25*S,w,1.3*S),p(2.1*S,w,.22),p(2.1*S,-w,.22)];g.quad(...A,m2);g.quad(A[3],A[2],A[1],A[0],m2);for(const v of [-w,w]){const E=[p(-.25*S,v,1.3*S),p(2.1*S,v,.22),p(2.1*S,v,.5),p(-.25*S,v,1.62*S)];g.quad(...E,m2);g.quad(E[3],E[2],E[1],E[0],m2)}}                                       // the slide
 B(3.6*S,-1.5*S,.1,.1,-.1,2.3*S,m);B(3.6*S,1.5*S,.1,.1,-.1,2.3*S,m);B(3.6*S,0,.1,3.1*S,2.2*S,2.3*S,m);for(const v of [-.7,.7]){B(3.6*S,v*S-.2,.02,.02,.55,2.2*S,'#444');B(3.6*S,v*S+.2,.02,.02,.55,2.2*S,'#444');B(3.6*S,v*S,.24,.44,.5,.56,'#22262b')}
 {const h=k===1?3.1:4.3,e=k===1?3.4:4.8,K=[[-e,-e*.8,h],[e,-e*.8,h-.7],[e,e*.8,h],[-e,e*.8,h-.7]].map(([u,v,y])=>{B(u+.6,v,.13,.13,-.1,y,'#8b9298');const p=at(u+.6,v);return[p[0],y,p[1]]}),M=[(K[0][0]+K[2][0])/2,h-.75,(K[0][2]+K[2][2])/2];for(let i=0;i<4;i++){g.tri(K[(i+1)%4],K[i],M,SAIL[(q+2)%4],PLAST,[0,0],[1,0],[.5,1]);g.tri(K[i],K[(i+1)%4],M,SAIL[(q+2)%4],PLAST,[0,0],[1,0],[.5,1])}}                              // the shade sail
 g.oy=0}
// house numbers: digits from one small texture, white on blue like the municipality's plates
const mNum=(()=>{const c=document.createElement('canvas');c.width=1280;c.height=160;const x=c.getContext('2d');x.fillStyle='#12489c';x.fillRect(0,0,1280,160);x.fillStyle='#fff';x.font='700 134px Rubik,Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';for(let i=0;i<10;i++)x.fillText(i,i*128+64,88);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return new THREE.MeshStandardMaterial({map:t,roughness:.5,emissive:0xffffff,emissiveMap:t,emissiveIntensity:.12})})();
function plates(g,T,D){const p=[],u=[],nn=[],ix=[];for(const [X,Y,a,n] of D.h||[]){const x0=T.i*S+X/10,z0=-T.j*S-Y/10,f=[Math.cos(a/100),-Math.sin(a/100)],r=[f[1],-f[0]],s=String(n),w=.27,h=.42,W=w*s.length,x=x0+f[0]*.17,z=z0+f[1]*.17,y=H(x0+f[0],z0+f[1])+2.05;g.oy=y;g.box([x0,z0],[-r[0],-r[1]],f,W+.1,.15,-.05,h+.05,'#f7f7f4',WHITE,1,false);g.oy=0;
  for(let i=0;i<s.length;i++){const d=+s[i],k=p.length/3;for(const [q,v] of [[0,0],[1,0],[1,1],[0,1]]){const o=-W/2+(i+q)*w;p.push(x+r[0]*o,y+v*h,z+r[1]*o);nn.push(f[0],0,f[1]);u.push((d+(q?.96:.04))/10,v)}ix.push(k,k+1,k+2,k,k+2,k+3)}}
 if(!p.length)return null;const G=new THREE.BufferGeometry;G.setAttribute('position',new THREE.Float32BufferAttribute(p,3));G.setAttribute('normal',new THREE.Float32BufferAttribute(nn,3));G.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));G.setIndex(ix);const m=new THREE.Mesh(G,mNum);m.userData.own=1;return m}
function* fences(g,L,T,D,hi){''')
R(" const L=hi?new TB:null;\n"," const L=hi?new TB:null;if(hi){const m=plates(g,T,D);if(m)out.push(m)}\n")
# ---------- where am I: the real neighbourhood borders, and the nearest house number
R("const hood=()=>","const inP=(P,x,y)=>{let c=false;for(let i=0,j=P.length-2;i<P.length;j=i,i+=2)if((P[i+1]>y)!==(P[j+1]>y)&&x<(P[j]-P[i])*(y-P[i+1])/(P[j+1]-P[i+1])+P[i])c=!c;return c};\nconst HNS=CITY.hn||[],houseNo=(n,x,z,R=24)=>{let b=null,m=R*R;for(const h of HNS){const d=(h[2]-x)**2+(h[3]+z)**2;if(d<m&&CITY.streets[h[0]][0]===n){m=d;b=h}}return b};\nconst hood=()=>{for(const h of CITY.hoods||[])if(inP(h[3],st.x,-st.z))return[0,h[0],1];return hoodNear()},hoodNear=()=>")
R("$('st').textContent=r?r[0]:'ראש העין';","const no=r&&!drone&&houseNo(r[0],st.x,st.z);$('st').textContent=r?r[0]+(no?' '+no[1]:''):'ראש העין';")
R("(h&&h[0]<420?'ליד '+h[1]:'ראש העין')","(h&&h[2]?h[1]:h&&h[0]<420?'ליד '+h[1]:'ראש העין')")
R("for(const t of TAGS)t.y=H(t.x,t.z)+(t.r===3?1.5:t.r===2?16:26);","for(const h of HNS)TAGS.push({n:String(h[1]),x:h[2],z:-h[3],r:4});for(const [n,x,y,k] of CITY.more||[])if(k==='school'||k==='gan'||k==='syn'||k==='history')TAGS.push({n,x,z:-y,r:5});\nfor(const t of TAGS)t.y=H(t.x,t.z)+(t.r===3?1.5:t.r===2?16:t.r===4?4:t.r===5?9:26);")
R("if(D>(t.r===1?5200:t.r===2?900+alt*2:320+alt*2.6))continue;","if(t.r===4?alt>190||D>90+alt*1.5:t.r===5?alt>420||D>140+alt*1.7:D>(t.r===1?5200:t.r===2?900+alt*2:320+alt*2.6))continue;")
s=s.replace("const HNS=CITY.hn||[]","const HNS_=0",1); R("const TAGS=[];","const HNS=CITY.hn||[],TAGS=[];")
R("const HNS_=0,houseNo=","const houseNo=")
# ---------- search
i=s.index("const spots=new Map;"); j=s.index("const sheet=v=>{")
s=s[:i]+r'''const nav=(x,z,yaw,label)=>{goTo(x,z,yaw);if(yaw===undefined&&!drone){const r=nearestRoad(260);if(r){const X=r[3]-r[1],Z=r[4]-r[2],t=Math.max(.02,Math.min(.98,((x-r[1])*X+(z-r[2])*Z)/(X*X+Z*Z||1))),a=r[1]+X*t,b=r[2]+Z*t;goTo(a,b,Math.atan2(a-x,b-z))}}closeList();$('gl').focus();hint(label)};
/* people write the same place in many ways: quotes, abbreviations, final letters and small slips all lead to one key */
const FINAL={ך:'כ',ם:'מ',ן:'נ',ף:'פ',ץ:'צ'},SAME=[[/(בית|בתי) (ה)?ספר|ביס|ביהס|בהס|בתיס/,'ביתספר'],[/(בית|בתי) (ה)?כנסת|ביכנ|ביהכנ|ביהכנס/,'ביתכנסת'],[/קופת (ה)?חולים|קופח/,'קופתחולים'],[/(בית|בתי) (ה)?מרקחת|פארם/,'ביתמרקחת'],[/מרכז (ה)?קהילתי|מתנס/,'מתנס'],[/(גן|גני|גינת) (ה)?(שעשועים|משחקים)|מתקני שעשועים/,'גנשעשועים'],[/(גן|גני) (ה)?ילדים|גנון|מעון/,'גנילדים'],[/סופרמרקט|מרכול|סופר/,'סופר'],[/חדר (ה)?כושר|מכון כושר/,'חדרכושר'],[/תחנת (ה)?(דלק|תדלוק)/,'תחנתדלק'],[/חטיבת (ה)?ביניים|חטב/,'חטיבתביניים']].map(([r,w])=>[new RegExp('(^| )(?:'+r.source+')(?= |$)','g'),' '+w]),
 STOP=new Set(['רחוב','רח','שד','שדרות','של','ליד','דר','הרב','פרופ','את','סמטת']);
const key=t=>{t=String(t).toLowerCase().replace(/["'`’‘”“׳״]/g,'').replace(/[-–־.,/()|:]+/g,' ').replace(/\s+/g,' ').trim();for(const [r,w] of SAME)t=t.replace(r,w);return t.trim().split(' ').filter(Boolean).map(w=>w.replace(/[ךםןףץ]/g,c=>FINAL[c]))};
const near1=(a,b)=>{if(Math.abs(a.length-b.length)>1)return false;let i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(e++)return false;if(a.length>b.length)i++;else if(a.length<b.length)j++;else{if(a[i+1]===b[j]&&a[i]===b[j+1]){i+=2;j+=2;continue}i++;j++}}return e+(a.length-i)+(b.length-j)<=1},bare=w=>w.length>3&&/^[הבלומ]/.test(w)?w.slice(1):w,
 fit=(q,w)=>q===w?6:bare(q)===bare(w)?5:w.startsWith(q)||bare(w).startsWith(q)?3.5+q.length/w.length:q.length>2&&w.includes(q)?2:q.length>3&&(near1(q,w)||near1(bare(q),bare(w)))?1.8:0;
const KINDS={hood:['שכונה',''],street:['רחוב',''],place:['מקום',''],school:['בית ספר','ביתספר'],gan:['גן ילדים','גן גנילדים'],syn:['בית כנסת','ביתכנסת'],play:['גן שעשועים','גנשעשועים פארק'],shelter:['מקלט ציבורי','מקלט ממד מוגן'],food:['אוכל ובתי קפה','מסעדה קפה אוכל'],health:['בריאות','מרפאה בריאות'],money:['בנק ודואר','בנק דואר'],sport:['ספורט','ספורט'],history:['אתר היסטורי','היסטוריה אתר'],shop:['עסק','חנות']};
const ITEMS=[];{const MK=/שופרסל|רמי לוי|ויקטורי|יוחננוף|טיב טעם|סופר(?!.?פארם)|מינימרקט|מכולת|אושר עד|מרקט/,put=(n,x,z,k,sub,yaw,extra='')=>{const kk=key(n).filter(w=>!STOP.has(w)).sort().join(' ');if(MK.test(n)&&k!=='shelter')extra+=' סופר מכולת';if(/כללית|מכבי|מאוחדת|לאומית/.test(n)&&(k==='health'||/קופת/.test(n)))extra+=' קופתחולים';const old=ITEMS.find(o=>o.kk===kk&&o.k===k&&Math.hypot(o.x-x,o.z-z)<220);if(old){if(/\d/.test(sub||'')&&!/\d/.test(old.sub||'')){old.sub=sub;old.n=n}return}ITEMS.push({n,x,z,k,sub,yaw,kk,w:key(n),e:key(KINDS[k][1]+' '+extra+' '+(sub||''))})},seen=new Set;
 for(const [n,x,y,t] of CITY.places){seen.add(n);const kk=/בית.?ספר|ביה"?ס|תיכון|חטיב/.test(n)?'school':/בית.?כנסת|ביהכ/.test(n)?'syn':/^גן ילדים|^גני/.test(n)?'gan':t?'place':'hood';put(n,x,-y,kk,t?KINDS[kk][0]:'שכונה')}
 CITY.streets.forEach(([n,...ls],i)=>{const l=ls.slice().sort((a,b)=>b.length-a.length)[0],m=Math.max(0,Math.floor(l.length/4-1)*2),x=l[m]/10,z=-l[m+1]/10;ITEMS.push({n,x,z,k:'street',i,sub:'רחוב',yaw:Math.atan2(x-l[m+2]/10,z+l[m+3]/10),w:key(n),e:[]})});
 for(const [n,x,y,k,a] of CITY.more||[])put(n,x,-y,KINDS[k]?k:'place',a||KINDS[k]?.[0]||'')}
const BYST={};for(const h of HNS)(BYST[h[0]]??=[]).push(h);for(const l of Object.values(BYST))l.sort((a,b)=>a[1]-b[1]);
function house(s,n){const l=BYST[s.i]||[],e=l.find(h=>h[1]===n);if(e)return{n:s.n+' '+n,x:e[2],z:-e[3],k:'street',sub:e[4]?'כתובת, לפי סדר הבתים':'כתובת'};
 const p=l.filter(h=>h[1]%2===n%2),a=p.filter(h=>h[1]<n).pop(),b=p.find(h=>h[1]>n);if(a&&b&&b[1]-a[1]<=24){const t=(n-a[1])/(b[1]-a[1]);return{n:s.n+' '+n,x:a[2]+(b[2]-a[2])*t,z:-(a[3]+(b[3]-a[3])*t),k:'street',sub:`בערך, בין ${a[1]} ל-${b[1]}`}}
 const c=l.slice().sort((u,v)=>Math.abs(u[1]-n)-Math.abs(v[1]-n))[0];return c&&Math.abs(c[1]-n)<=6?{n:s.n+' '+c[1],x:c[2],z:-c[3],k:'street',sub:`הכתובת הקרובה ביותר ל-${n} במאגר`}:{...s,sub:`מספר ${n} לא נמצא במאגר, מעבר לרחוב`}}
function find(q){const num=q.match(/(?:^|\s)(\d{1,3})\s*[א-ד]?\s*$/),t=key(num?q.slice(0,num.index):q),T=t.filter(w=>!STOP.has(w)),Q=T.length?T:t,out=[];if(!Q.length)return out;
 for(const o of ITEMS){let s=0,ok=true,used=0;for(const w of Q){let b=0;for(const v of o.w){const f=fit(w,v);if(f>b)b=f}if(b)used++;else for(const v of o.e){const f=fit(w,v)*.62;if(f>b)b=f}if(!b){ok=false;break}s+=b}if(!ok)continue;s/=Q.length;s-=Math.max(0,o.w.filter(w=>!STOP.has(w)).length-used)*.28;s+=o.k==='hood'?.5:o.k==='street'?(num?2:.4):o.k==='shop'?-.5:0;out.push([s-Math.min(1,Math.hypot(o.x-st.x,o.z-st.z)/9000),o])}
 out.sort((a,b)=>b[0]-a[0]);const top=out.length?out[0][0]:0;let r=out.filter(([s])=>s>top-3.4).slice(0,70).map(v=>v[1]);if(num){const n=+num[1],S2=r.filter(o=>o.k==='street').slice(0,4).map(o=>house(o,n));r=[...S2,...r.filter(o=>o.k!=='street')]}return r}
const CHIPS=['בית ספר','גן ילדים','גן שעשועים','בית כנסת','מקלט','מסעדה','בית מרקחת'];
function row(L,o){const b=document.createElement('button'),s=document.createElement('small');b.textContent=o.n;s.textContent=o.sub||KINDS[o.k][0];b.append(s);b.onclick=()=>nav(o.x,o.z,o.yaw,o.n);L.append(b)}
function fill(q=''){const L=$('list');L.textContent='';L.scrollTop=0;if(!q.trim()){const c=document.createElement('div');c.className='chips';for(const w of CHIPS){const b=document.createElement('button');b.textContent=w;b.onclick=()=>{$('find').value=w;fill(w)};c.append(b)}L.append(c);const he=(a,b)=>a.n.localeCompare(b.n,'he');for(const [t,k] of [['שכונות','hood'],['רחובות','street']]){const l=ITEMS.filter(o=>o.k===k).sort(he),h=document.createElement('h3');h.textContent=`${t} (${l.length})`;L.append(h);for(const o of l)row(L,o)}return}
 const r=find(q);for(const o of r)row(L,o);if(!r.length){const p=document.createElement('p');p.textContent='לא מצאתי. נסו מילה אחת מהשם, או רחוב ומספר בית';L.append(p)}}
'''+s[j:]
R("$('find').oninput=e=>fill(e.target.value.trim().replace(/^רחוב /,''));","$('find').oninput=e=>fill(e.target.value);")
R("const b=$('list').querySelector('button');if(b)b.click()","const b=$('list').querySelector(':scope>button');if(b)b.click()")
# ---------- walking
i=s.index("{let id=null,x,y,pz=0;const P=new Map"); j=s.index("/* ---------- topographic map ---------- */")
s=s[:i]+r'''let dest=null;                                                // where a tap sent us
{const c=$('gl'),sk=$('stick'),kn=sk.firstElementChild,P=new Map;let id=null,x,y,pz=0,sid=null,ox=0,oy=0,t0=0,mv=0;const RAD=58;
 const pair=()=>[...P.entries()].filter(([k])=>k!==sid).map(v=>v[1]),sp=()=>{const [a,b]=pair();return Math.hypot(a[0]-b[0],a[1]-b[1])};
 const push=e=>{let X=(e.clientX-ox)/RAD,Y=(e.clientY-oy)/RAD;const l=Math.hypot(X,Y);if(l>1.6){ox=e.clientX-X/l*1.6*RAD;oy=e.clientY-Y/l*1.6*RAD;sk.style.left=ox-52+'px';sk.style.top=oy-52+'px'}if(l>1){X/=l;Y/=l}joy.x=X;joy.y=Y;kn.style.transform=`translate(${X*36}px,${Y*36}px)`},
 free=()=>{sid=null;joy.x=joy.y=0;kn.style.transform='';sk.style.left=sk.style.top=sk.style.bottom=''};
 // the left thumb can start anywhere on the lower left; the circle comes to it
 const grab=e=>{sid=e.pointerId;ox=e.clientX;oy=e.clientY;sk.style.bottom='auto';sk.style.left=ox-52+'px';sk.style.top=oy-52+'px';dest=null;if(st.mode==='tour')mode('walk')};
 c.onpointerdown=e=>{P.set(e.pointerId,[e.clientX,e.clientY]);c.setPointerCapture(e.pointerId);if(e.pointerType==='touch'&&sid===null&&st.mode==='walk'&&e.clientX<innerWidth*.46&&e.clientY>innerHeight*.5){grab(e);t0=e.timeStamp;mv=0;return}if(pair().length===2){pz=sp();id=null;return}id=e.pointerId;x=e.clientX;y=e.clientY;t0=e.timeStamp;mv=0};
 c.onpointermove=e=>{if(P.has(e.pointerId))P.set(e.pointerId,[e.clientX,e.clientY]);if(e.pointerId===sid){mv+=Math.abs(e.movementX||0)+Math.abs(e.movementY||0)||1;push(e);return}if(pair().length===2){const d=sp();if(drone&&pz)st.h=Math.max(25,Math.min(1400,st.h*pz/Math.max(20,d)));pz=d;return}if(e.pointerId!==id)return;const k=touch?.0068:.0036,dx=(e.clientX-x)*k;mv+=Math.abs(e.clientX-x)+Math.abs(e.clientY-y);x=e.clientX;if(st.mode==='tour')look+=dx;else st.yaw+=dx;if(mv>12)dest=null;st.pitch=Math.max(-1.35,Math.min(1.2,st.pitch+(e.clientY-y)*k*.8));y=e.clientY};
 c.onpointerup=c.onpointercancel=e=>{const tap=e.type==='pointerup'&&e.timeStamp-t0<280&&mv<9&&(e.pointerId===id||e.pointerId===sid);P.delete(e.pointerId);if(e.pointerId===sid)free();if(e.pointerId===id)id=null;if(tap&&st.mode==='walk'&&!drone)walkTo(e.clientX,e.clientY)};
 sk.onpointerdown=e=>{sk.setPointerCapture(e.pointerId);const r=sk.getBoundingClientRect();grab(e);ox=r.left+52;oy=r.top+52;sk.style.left=r.left+'px';sk.style.top=r.top+'px';push(e)};sk.onpointermove=e=>{if(e.pointerId===sid)push(e)};sk.onpointerup=sk.onpointercancel=e=>{if(e.pointerId===sid)free()};
 c.addEventListener('wheel',e=>{if(drone)st.h=Math.max(25,Math.min(1400,st.h*(1+e.deltaY*.001)));e.preventDefault()},{passive:false})}
// a tap on the street walks there
function walkTo(X,Y){const d=new V(X/innerWidth*2-1,1-Y/innerHeight*2,.5).unproject(cam).sub(cam.position).normalize();for(let t=2;t<170;t+=t<30?.6:2){const x=cam.position.x+d.x*t,z=cam.position.z+d.z*t;if(cam.position.y+d.y*t<=H(x,z)+.05){if(t>3&&!hit(x,z)){dest={x,z,s:0};ring.position.set(x,H(x,z)+.06,z);ring.visible=true}return}if(t>4&&inside(x,z)&&cam.position.y+d.y*t<H(x,z)+6)return}}
const ring=new THREE.Mesh(new THREE.RingGeometry(.42,.62,28).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.8,depthTest:false}));ring.visible=false;ring.renderOrder=20;scene.add(ring);

'''+s[j:]
i=s.index("  else{const k=c=>keys.has(c)?1:0,fw="); j=s.index("  const g=H(st.x,st.z);if(st.g===undefined")
s=s[:i]+r'''  else{const k=c=>keys.has(c)?1:0,run=k('ShiftLeft')||k('ShiftRight'),jl=Math.hypot(joy.x,joy.y);let fw=k('KeyW')+k('ArrowUp')-k('KeyS')-k('ArrowDown')-joy.y,sd=k('KeyD')-k('KeyA')+joy.x*(drone?.8:.45);const any=Math.abs(fw)+Math.abs(sd)>.05;
   // the stick also steers, so one thumb is enough; holding it all the way breaks into a run
   st.yaw+=(k('ArrowLeft')+k('KeyQ')-k('ArrowRight')-k('KeyE'))*dt*2.1-(Math.abs(joy.x)>.18?joy.x*Math.abs(joy.x)*dt*(drone?1:1.75):0);if(any)dest=null;
   st.hold=(jl>.92||k('KeyW')||k('ArrowUp'))&&any?Math.min(1,(st.hold||0)+dt*.55):0;let top=drone?st.h*.75:run?17:7+6*st.hold;
   if(dest&&!drone){const X=dest.x-st.x,Z=dest.z-st.z,l=Math.hypot(X,Z);let a=Math.atan2(-X,-Z)-st.yaw;a=Math.atan2(Math.sin(a),Math.cos(a));st.yaw+=a*Math.min(1,dt*4);if(l<1.1)dest=null;else{fw=Math.cos(a);sd=-Math.sin(a);top=Math.min(13,3+l*1.1)}}
   ring.visible=!!dest;const L=Math.max(1,Math.hypot(fw,sd)),g=jl>.05?Math.min(1,.25+jl*.75):1,tx=(-Math.sin(st.yaw)*fw+Math.cos(st.yaw)*sd)/L*top*g,tz=(-Math.cos(st.yaw)*fw-Math.sin(st.yaw)*sd)/L*top*g,e=Math.min(1,dt*(any||dest?7:11));st.vx=(st.vx||0)+(tx-(st.vx||0))*e;st.vz=(st.vz||0)+(tz-(st.vz||0))*e;
   let dx=st.vx*dt,dz=st.vz*dt;const n=drone?1:Math.max(1,Math.ceil(Math.hypot(dx,dz)/.4)),x0=st.x,z0=st.z;dx/=n;dz/=n;for(let i=0;i<n;i++){const X=st.x+dx,Z=st.z+dz;if(drone||!hit(X,Z)){st.x=X;st.z=Z}else if(!hit(X,st.z))st.x=X;else if(!hit(st.x,Z))st.z=Z;else{let ok=0;for(const r of [.6,-.6,1.1,-1.1]){const c=Math.cos(r),s=Math.sin(r),a=dx*c-dz*s,b=dx*s+dz*c;if(!hit(st.x+a,st.z+b)){st.x+=a;st.z+=b;ok=1;break}}if(!ok)break}}
   if(dest){dest.s=Math.hypot(st.x-x0,st.z-z0)<dt?dest.s+dt:0;if(dest.s>.7)dest=null}
   st.x=Math.max(X0,Math.min(X1,st.x));st.z=Math.max(-Y1,Math.min(-Y0,st.z));st.bob=(st.bob||0)+Math.min(.5,Math.hypot(st.x-x0,st.z-z0))*1.5}
'''+s[j:]
R("function goTo(x,z,yaw){","function goTo(x,z,yaw){dest=null;st.g=undefined;st.vx=st.vz=0;")
R("touch?'העיגול הלבן להליכה, גרירה כדי להביט סביב':'חצים להליכה, גרירה כדי להביט סביב, Shift לריצה'","touch?'אגודל שמאל להליכה, ימין להביט, נגיעה ברחוב הולכת לשם':'חצים להליכה, גרירה להביט, לחיצה על הרחוב הולכת לשם, Shift לריצה'")
R("setTime('day');view(false);","setTime('now');view(false);")
R("window.__t={","window.__t={find,walkTo,nav,joy,keys,ITEMS,dest:()=>dest,")

# ---------- water, the lake park and the notes roundabout
R("/* ---------- moving about ---------- */",'''/* ---------- water: the lake, the ponds and the winter streams ---------- */
const mWater=(()=>{const n=128,b=new Uint8Array(n*n*4),h=(x,y)=>{const a=x/n*6.2832,c=y/n*6.2832;return Math.sin(a*2+Math.sin(c*3)*.8)*.5+Math.sin(c*4+Math.sin(a*3)*1.1)*.4+Math.sin(a*7+c*5)*.2+Math.sin(a*9-c*8+1)*.16+Math.sin(c*13+a*3)*.1};for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=(y*n+x)*4,X=(h(x+1,y)-h(x-1,y))*1.5,Y=(h(x,y+1)-h(x,y-1))*1.5,l=Math.hypot(X,Y,1);b[i]=127-X/l*127;b[i+1]=127-Y/l*127;b[i+2]=127+127/l;b[i+3]=255}
 const t=new THREE.DataTexture(b,n,n);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return new THREE.MeshStandardMaterial({vertexColors:true,roughness:.09,metalness:0,envMapIntensity:.85,normalMap:t,normalScale:new THREE.Vector2(.22,.22),polygonOffset:true,polygonOffsetFactor:-.3,polygonOffsetUnits:-6})})();
if(CITY.water){const W=CITY.water,p=[],c=[],u=[],g=new Buf(6000),tri=(a,b,d,q)=>{if((b[0]-a[0])*(d[2]-a[2])-(b[2]-a[2])*(d[0]-a[0])>0)[b,d]=[d,b];for(const v of [a,b,d]){p.push(...v);c.push(...q);u.push(v[0]/9,v[2]/9)}};
 W.lake.forEach(([L,...l],i)=>{const P=[];for(let k=0;k<l.length;k+=2)P.push(new THREE.Vector2(l[k],-l[k+1]));const q=i?[.055,.075,.05]:[.016,.05,.046];for(const f of THREE.ShapeUtils.triangulateShape(P,[]))tri(...f.map(k=>[P[k].x,L+.05,P[k].y]),q);
  if(P.length>2){const S2=P.map(v=>[v.x,v.y]),b=S2.reduce((b,v)=>[Math.min(b[0],v[0]),Math.min(b[1],v[1]),Math.max(b[2],v[0]),Math.max(b[3],v[1])],[1e9,1e9,-1e9,-1e9]);for(let x=Math.floor(b[0]/SG);x<=Math.floor(b[2]/SG);x++)for(let z=Math.floor(b[1]/SG);z<=Math.floor(b[3]/SG);z++){const k=x+','+z;solids.has(k)||solids.set(k,new Set);solids.get(k).add(S2)}}
  // boulders along the edge
  const r=rng(77+i);P.forEach((a,k)=>{const b=P[(k+1)%P.length],l=a.distanceTo(b);for(let s=r()*.6;s<l;s+=.8+r()*1.3){const x=a.x+(b.x-a.x)*s/l+(r()-.5)*.8,z=a.y+(b.y-a.y)*s/l+(r()-.5)*.8;if(!i&&W.shore.some((v,j)=>!(j%2)&&Math.hypot(v-x,W.shore[j+1]+z)<1.6))continue;stone(g,x,L,z,.28+r()*.45,r)}})});
 function stone(g,x,y,z,s,r){const n=6,R=[],o=r()*6,col=pickS(r);for(let k=0;k<n;k++){const a=o+k/n*6.283,q=s*(.75+r()*.5);R.push([x+Math.cos(a)*q,y-.12,z+Math.sin(a)*q,x+Math.cos(a)*q*.62,y+s*(.42+r()*.3),z+Math.sin(a)*q*.62])}const T=[x,y+s*.72,z];for(let k=0;k<n;k++){const a=R[k],b=R[(k+1)%n];g.quad([b[0],b[1],b[2]],[a[0],a[1],a[2]],[a[3],a[4],a[5]],[b[3],b[4],b[5]],col,ROCK,s,.4);g.tri([b[3],b[4],b[5]],[a[3],a[4],a[5]],T,col,ROCK,[0,0],[s,0],[s/2,s/2])}}
 function pickS(r){return['#e9e1d0','#d8cfbd','#c9c1b1','#efe8da'][r()*4|0]}
 for(const [w,...l] of W.st){const n=l.length/2,q=w>2?[.05,.062,.04]:[.075,.075,.05],row=[];for(let k=0;k<n;k++){const a=Math.max(0,k-1)*2,b=Math.min(n-1,k+1)*2,dx=l[b]-l[a],dy=l[b+1]-l[a+1],m=Math.hypot(dx,dy)||1,e=k&&k<n-1?1:.55,h=w/2*e*(.82+.3*Math.sin(k*1.7)),x=l[k*2],z=-l[k*2+1],nx=-dy/m*h,nz=-dx/m*h,y=H(x,z)+.03;row.push([[x+nx,Math.max(y,H(x+nx,z+nz)+.03),z+nz],[x-nx,Math.max(y,H(x-nx,z-nz)+.03),z-nz]])}
  for(let k=1;k<n;k++){tri(row[k-1][0],row[k][0],row[k][1],q);tri(row[k-1][0],row[k][1],row[k-1][1],q)}
  if(w>2){const r=rng(n*13+7);for(const e of row)for(const v of e)for(let k=0;k<2;k++)if(r()<.75)stone(g,v[0]+(r()-.5)*2,H(v[0],v[2]),v[2]+(r()-.5)*2,.16+r()*.34,r)}}
 {const r=rng(903);for(let i=0;i<(W.rk||[]).length;i+=2)stone(g,W.rk[i],H(W.rk[i],-W.rk[i+1])-.05,-W.rk[i+1],.3+r()*r()*1.1,r)}
 // islands
 const L0=W.lake[0][0];for(const [x,y,R0] of W.isl){const n=22,r=rng(R0*100|0),e=[...Array(n)].map((_,k)=>{const a=k/n*6.283,q=R0*(.88+.2*Math.sin(a*3+R0)+.08*r());return[x+Math.cos(a)*q,L0-.1,-y+Math.sin(a)*q]});for(let k=0;k<n;k++){const a=e[k],b=e[(k+1)%n],s=(v,f,h)=>[x+(v[0]-x)*f,L0+h,-y+(v[2]+y)*f];g.quad(b,a,s(a,.86,.3),s(b,.86,.3),'#d9c7a2',SAND,1.5,.8);g.tri(s(b,.86,.3),s(a,.86,.3),[x,L0+.55,-y],'#cfd6b0',GRASS,[0,0],[1,0],[.5,1.6]);if(k%2)stone(g,a[0],L0,a[2],.35+r()*.4,r)}}
 // the timber deck, the pier with its shelter, and the rail along the plaza
 {const [fx,fy,rx,ry,vx,vy]=W.ax,t=[rx,-ry],n=[vx,-vy],at=(u,v)=>[fx+rx*u+vx*v,-(fy+ry*u+vy*v)],WD='#a5663a',WR='#b8602b',B=(u,v,w,d,y0,y1,q=WR,l=SLAT)=>g.box(at(u,v-d/2),t,n,w,d,y0,y1,q,l,1.2);g.oy=L0;
  B(24,3,14,7,.1,.82,WR);B(24,3,14.2,7.2,.82,.92,WD);
  const post=(a,b,y)=>{const l=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.max(1,Math.round(l/2)),q=[(b[0]-a[0])/l,(b[1]-a[1])/l],m=[-q[1],q[0]];for(let i=0;i<=k;i++)g.box([a[0]+(b[0]-a[0])*i/k-m[0]*.05,a[1]+(b[1]-a[1])*i/k-m[1]*.05],q,m,.1,.1,y,y+1.1,WR);const c=[(a[0]+b[0])/2,(a[1]+b[1])/2];for(const h of [.35,.65,1])g.box([c[0]-m[0]*.03,c[1]-m[1]*.03],q,m,l,.06,y+h,y+h+.09,WR)};
  post(at(17,-.4),at(17,6.5),.92);post(at(17,6.5),at(31,6.5),.92);post(at(31,6.5),at(31,-.4),.92);
  for(let i=0;i+3<W.shore.length;i+=2){const a=[W.shore[i],-W.shore[i+1]],b=[W.shore[i+2],-W.shore[i+3]],u=((a[0]-fx)*rx+(-a[1]-fy)*ry);if(u>16.4&&u<31||Math.hypot(b[0]-a[0],b[1]-a[1])>6)continue;const o=[n[0]*-.7,n[1]*-.7];post([a[0]+o[0],a[1]+o[1]],[b[0]+o[0],b[1]+o[1]],0)}
  const K=[...Array(9)].map((_,i)=>{const q=i/8;return[1+q*14,2.5+Math.sin(q*1.4)*13]});for(let i=0;i<8;i++){const a=at(...K[i]),b=at(...K[i+1]),l=Math.hypot(b[0]-a[0],b[1]-a[1]),q=[(b[0]-a[0])/l,(b[1]-a[1])/l],m=[-q[1],q[0]],c=[(a[0]+b[0])/2,(a[1]+b[1])/2];g.box([c[0]-m[0]*.9,c[1]-m[1]*.9],q,m,l+.1,1.8,.55,.68,WD,SLAT,1.2);for(const s of [-.85,.85]){post([a[0]+m[0]*s,a[1]+m[1]*s],[b[0]+m[0]*s,b[1]+m[1]*s],.68);g.box([a[0]+m[0]*s,a[1]+m[1]*s],q,m,.16,.16,-.3,.6,'#5d4530')}}
  const [gu,gv]=[K[8][0]+1.6,K[8][1]+.3];B(gu,gv,3.4,3.4,.55,.68,WD);for(const a of [-1.5,1.5])for(const b of [-1.5,1.5])B(gu+a,gv+b,.14,.14,-.3,3,'#6b4a30');{const e=2.1,Q=[[-e,-e],[e,-e],[e,e],[-e,e]].map(([a,b])=>{const q=at(gu+a,gv+b);return[q[0],3,q[1]]}),o=at(gu,gv);for(let i=0;i<4;i++){g.tri(Q[(i+1)%4],Q[i],[o[0],4.1,o[1]],'#8d8375',SLAT,[0,0],[3,0],[1.5,2]);g.tri(Q[i],Q[(i+1)%4],[o[0],4.1,o[1]],'#5b5349',SLAT,[0,0],[3,0],[1.5,2])}}g.oy=0}
 // the notes roundabout: a ring of flowers, seven leaning lamp masts and four staves with notes
 {const [cx,cy,R0]=W.ring,x0=cx,z0=-cy,y0=H(x0,z0)+.12,r=rng(41);g.oy=y0;const P=(a,q,y=0)=>[x0+Math.cos(a)*q,y,z0+Math.sin(a)*q],n=64;for(let k=0;k<n;k++){const a=k/n*6.283,b=(k+1)/n*6.283;g.quad(P(b,R0),P(a,R0),P(a,R0-1.1),P(b,R0-1.1),'#d9a08c',BRICKS,.9,1);g.quad(P(b,R0-1.1,.05),P(a,R0-1.1,.05),P(a,R0-2.1,.3),P(b,R0-2.1,.3),'#4f8a3c',HEDGE,.9,1);g.quad(P(b,R0-2.1,.06),P(a,R0-2.1,.06),P(a,2.4,.1),P(b,2.4,.1),'#fff6d0',GRASS,.9,2.4);g.tri(P(b,2.4,.11),P(a,2.4,.11),[x0,.14,z0],'#6d625a',SAND,[0,0],[.3,0],[.1,1]);g.quad(P(a,R0+.16,-.12),P(b,R0+.16,-.12),P(b,R0+.16,.16),P(a,R0+.16,.16),k%2?'#f1f1ec':'#22252a');g.quad(P(b,R0+.16,.16),P(a,R0+.16,.16),P(a,R0,.16),P(b,R0,.16),k%2?'#f1f1ec':'#22252a')}
  for(let k=0;k<2600;k++){const a=r()*6.283,q=R0-1.15-r()*.95,s=.03+r()*.035,h=.12+(R0-1.1-q)*.25+r()*.1,b=r()*6,c=['#e0246c','#f04a92','#c8163f','#f7b7d2','#ffffff'][r()*r()*5|0],o=P(a,q,h);g.tri([o[0]+Math.cos(b)*s,h,o[2]+Math.sin(b)*s],[o[0]+Math.cos(b+4.2)*s,h,o[2]+Math.sin(b+4.2)*s],[o[0]+Math.cos(b+2.1)*s,h+.05,o[2]+Math.sin(b+2.1)*s],c,WHITE,[0,0],[1,0],[0,1])}
  for(let k=0;k<7;k++){const a=k/7*6.283+.2,pts=[...Array(11)].map((_,i)=>{const t=i/10;return[.9+t*t*(R0-1.1),t*9.2-t*t*1.1]});for(let i=0;i<10;i++){const [q,y]=pts[i],[Q2,Y]=pts[i+1],w=.09-i*.005,d=[-Math.sin(a)*w,Math.cos(a)*w],A=P(a,q,y),E=P(a,Q2,Y),e=(o,sx,up)=>[o[0]+d[0]*sx,o[1]+up*w,o[2]+d[1]*sx];for(const [s1,u1,s2,u2] of [[1,-1,1,1],[1,1,-1,1],[-1,1,-1,-1],[-1,-1,1,-1]]){g.quad(e(A,s1,u1),e(E,s1,u1),e(E,s2,u2),e(A,s2,u2),'#8f979d');}}const e=P(a,pts[10][0]+.25,0);g.box([e[0],e[2]],[-Math.sin(a),Math.cos(a)],[Math.cos(a),Math.sin(a)],.34,.6,pts[10][1]-.12,pts[10][1]+.06,'#5f686e')}
  for(let k=0;k<4;k++){const a=k*1.5708+.75,c=P(a,4.6),t=[-Math.sin(a),Math.cos(a)],m=[Math.cos(a),Math.sin(a)],w=u=>Math.sin(u*1.5)*.22;for(let i=0;i<5;i++)for(let j=0;j<8;j++){const u=-2.1+j*.6;g.box([c[0]+t[0]*u,c[2]+t[1]*u],t,m,.62,.04,.75+i*.24+w(u),.79+i*.24+w(u),'#1d1f22')}for(const u of [-2,0,2])g.box([c[0]+t[0]*u,c[2]+t[1]*u],t,m,.06,.05,0,1.6+w(u),'#1d1f22');for(let j=0;j<4;j++){const u=-1.5+j*1.05,h=.75+((j*3+k)%4)*.24+w(u);g.box([c[0]+t[0]*u,c[2]+t[1]*u],t,m,.26,.08,h-.05,h+.14,'#131416');g.box([c[0]+t[0]*(u+.12),c[2]+t[1]*(u+.12)],t,m,.05,.06,h,h+.75,'#131416');if(j%2)g.box([c[0]+t[0]*(u-.35),c[2]+t[1]*(u-.35)],t,m,.98,.06,h+.66,h+.78,'#131416')}}g.oy=0}
 const G=new THREE.BufferGeometry;G.setAttribute('position',new THREE.Float32BufferAttribute(p,3));G.setAttribute('color',new THREE.Float32BufferAttribute(c,3));G.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));G.setAttribute('normal',new THREE.Float32BufferAttribute(p.map((_,i)=>i%3===1?1:0),3));const m=new THREE.Mesh(G,mWater);m.receiveShadow=true;m.renderOrder=-60;m.frustumCulled=false;scene.add(m);const s=new THREE.Mesh(g.geo(),mCity);s.castShadow=s.receiveShadow=true;scene.add(s)}

/* ---------- moving about ---------- */''')
R("function step(dt){U.time.value+=calm?0:dt;","function step(dt){U.time.value+=calm?0:dt;mWater.normalMap.offset.set(U.time.value*.018%1,U.time.value*.011%1);")

# ---------- open photographs of the city, shown from Wikimedia Commons with their credit
R("window.__back=()=>{","""const PHOTOS=[["שכונת גבעת הסלעים",-225,197,"https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a7/93659_givat_haselaim_neighborhood_PikiWiki_Israel.jpg/960px-93659_givat_haselaim_neighborhood_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2022",128261362],["דרך מנחם בגין",-368,290,"https://thumb.wikimedia.org/wikipedia/commons/thumb/0/08/93661_through_menachem_begin_PikiWiki_Israel.jpg/960px-93661_through_menachem_begin_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2022",128261365],["ראש העין וכפר קאסם",-381,428,"https://thumb.wikimedia.org/wikipedia/commons/thumb/3/36/93660_rosh_haamp39ain_and_kfar_qasim_PikiWiki_Israel.jpg/960px-93660_rosh_haamp39ain_and_kfar_qasim_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2022",130787893],["גבעת טל",204,-163,"https://thumb.wikimedia.org/wikipedia/commons/thumb/4/40/91154_givat_tal_PikiWiki_Israel.jpg/960px-91154_givat_tal_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2021",124459578],["פנורמה של גבעת טל",196,-107,"https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f4/92245_panorama_givat_tal_PikiWiki_Israel.jpg/960px-92245_panorama_givat_tal_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2021",126068761],["גבעת טל בלילה",277,-118,"https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6b/91155_givat_tal_at_night_PikiWiki_Israel.jpg/960px-91155_givat_tal_at_night_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2021",124459581],["בניין בראש העין בלילה",-429,-1117,"https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5f/95780_a_building_in_rosh_haamp39ain_at_night_PikiWiki_Israel.jpg/960px-95780_a_building_in_rosh_haamp39ain_at_night_PikiWiki_Israel.jpg","דוידי ורדי","CC BY 2.5","2023",132124182],["אגם הצלילים",102,409,"https://thumb.wikimedia.org/wikipedia/commons/thumb/b/ba/RoshHaAyinDec052022_01.jpg/960px-RoshHaAyinDec052022_01.jpg","חגי אגמון-שניר","CC BY-SA 4.0","2022",126364406],["כיכר התווים",136,354,"https://upload.wikimedia.org/wikipedia/commons/0/07/RoshHaAyinDec052022_06.jpg","חגי אגמון-שניר","CC BY-SA 4.0","2022",126364433],["הגשר הבריטי",-649,545,"https://thumb.wikimedia.org/wikipedia/commons/thumb/4/49/%D7%94%D7%92%D7%A9%D7%A8_%D7%94%D7%91%D7%A8%D7%99%D7%98%D7%99_%D7%91%D7%A8%D7%90%D7%A9_%D7%94%D7%A2%D7%99%D7%9F.jpg/960px-%D7%94%D7%92%D7%A9%D7%A8_%D7%94%D7%91%D7%A8%D7%99%D7%98%D7%99_%D7%91%D7%A8%D7%90%D7%A9_%D7%94%D7%A2%D7%99%D7%9F.jpg","Giladtop","CC BY-SA 4.0","2019",94651736],["בית מורשת יהדות תימן",-1566,-133,"https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1b/%D7%91%D7%99%D7%AA_%D7%9E%D7%95%D7%A8%D7%A9%D7%AA_%D7%99%D7%94%D7%93%D7%95%D7%AA_%D7%AA%D7%99%D7%9E%D7%9F_-_OVEDC_-_47.jpg/960px-%D7%91%D7%99%D7%AA_%D7%9E%D7%95%D7%A8%D7%A9%D7%AA_%D7%99%D7%94%D7%93%D7%95%D7%AA_%D7%AA%D7%99%D7%9E%D7%9F_-_OVEDC_-_47.jpg","Ovedc","CC BY-SA 4.0","2018",73416868],["נחל רבה",56,405,"https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/%D7%A0%D7%97%D7%9C_%D7%A8%D7%91%D7%94.jpg/960px-%D7%A0%D7%97%D7%9C_%D7%A8%D7%91%D7%94.jpg","עיר להאיר","CC BY-SA 4.0","2022",128062199]];
function photos(){openList();$('find').value='';const L=$('list');L.textContent='';L.scrollTop=0;const h=document.createElement('h3');h.textContent='צילומים אמיתיים מהעיר';L.append(h);for(const p of PHOTOS){const b=document.createElement('button'),s=document.createElement('small');b.textContent=p[0];s.textContent='צילום: '+p[4]+', '+p[6];b.append(s);b.onclick=()=>{if(st.mode==='intro')begin('walk');closeList();goTo(p[1],-p[2],-.75);setDrone(true);st.h=70;shot(p)};L.append(b)}}
function shot(p){const f=$('shot'),i=f.querySelector('img'),a=f.querySelector('a'),n=f.querySelector('p');f.hidden=false;f.classList.remove('big');n.hidden=true;i.hidden=false;i.alt=p[0];i.src=p[3];f.querySelector('b').textContent=p[0];a.href='https://commons.wikimedia.org/?curid='+p[7];a.textContent='צילום: '+p[4]+', '+p[6]+'. '+p[5]+', Wikimedia Commons'}
$('shot').querySelector('img').onerror=()=>{$('shot').querySelector('img').hidden=true;$('shot').querySelector('p').hidden=false};
$('shot').querySelector('img').onclick=()=>$('shot').classList.toggle('big');$('shx').onclick=()=>$('shot').hidden=true;$('pics').onclick=photos;
window.__back=()=>{if(!$('shot').hidden){$('shot').hidden=true;return true}""")
R("window.__t={","window.__t={photos,PHOTOS,")
# ---------- two floors and a roof room
R(" if(b[0]==='house'&&P.length===4&&b[1]>1&&q()<.72){",""" if(b[0]==='house'&&b[1]===2.5){const t4=P.length===4&&q()<.4;one(P,2,{main:1,tile:t4});if(!t4){let x=0,z=0;for(const p of P){x+=p[0]/P.length;z+=p[1]/P.length}const e=P[Math.floor(q()*P.length)],k=.5+q()*.12,X=x+(e[0]-x)*.3,Z=z+(e[1]-z)*.3;one(P.map(p=>[X+(p[0]-x)*k,Z+(p[1]-z)*k]),1,{wing:1,tile:false,F0:top+6.2,low:top+6.2})}return}
 if(b[0]==='house'&&P.length===4&&b[1]>1&&q()<.72){""")

# ---------- landmarks, shop fronts, building sites
R("/* ---------- moving about ---------- */",open('src2/marks.js').read().replace(' /* ===== building sites: fence',open('src2/places26.js').read()+open('src2/places27.js').read()+open('src2/places28.js').read()+open('src2/places29.js').read()+open('src2/places30.js').read()+open('src2/places33.js').read()+open('src2/places34.js').read()+open('src2/places35.js').read()+open('src2/places56.js').read()+open('src2/places58.js').read()+open('src2/square65.js').read()+open('src2/front67.js').read()+open('src2/places69.js').read()+open('src2/places70.js').read()+open('src2/places74.js').read()+open('src2/places75.js').read()+open('src2/parks.js').read()+' /* ===== building sites: fence',1)+"for(const l of LM)if(l.tag)TAGS.push({n:l.n,x:l.tx,z:l.tz,r:2,y:H(l.tx,l.tz)+18});TAGS.sort((a,b)=>a.r-b.r||(b.len||0)-(a.len||0));\n/* ---------- moving about ---------- */")
R(" const L=hi?new TB:null;if(hi){"," if(hi)for(const o of D.o||[])shopFront(g,gl,signs,ox+o[0]/10,oz-o[1]/10,o);\n const L=hi?new TB:null;if(hi){")
R("function* buildHouses(T,D,hi){",r"""// a shop: lit glass, a door, an awning and the name over it
const AWN=['#b23a2e','#2e6b4a','#23527c','#8a5a2b','#4a4e57','#a8792a'],SHOPS=new Map;
function shopFront(g,gl,signs,x,z,[,,a,w_,name,k]){const n=[Math.cos(a/100),-Math.sin(a/100)],t=[n[1],-n[0]],w=w_/10,at=(u,o=0)=>[x+t[0]*u+n[0]*o,z+t[1]*u+n[1]*o],q=Math.abs(Math.round(x*7+z*3)),c=k===2?'#1d4f86':AWN[q%6],e=at(0,.8),y=H(e[0],e[1]);g.oy=gl.oy=y;const B=(u,o,W,d,y0,y1,c,l,s)=>g.box(at(u,o),t,n,W,d,y0,y1,c,l,s,false);
 B(0,0,w,.16,-.6,.28,'#6f6b64',STONE,1.6);B(0,0,w,.1,.28,3.05,'#2a2e32');const dr=(q%2?1:-1)*(w/2-.75);const Q=(u,W,y0,y1,lit)=>{const p=at(u-W/2,.12),r=at(u+W/2,.12);gl.quad([p[0],y0,p[1]],[r[0],y0,r[1]],[r[0],y1,r[1]],[p[0],y1,p[1]],'#3a4852',lit)};
 const u0=dr>0?-w/2+.12:dr+.62,u1=dr>0?dr-.62:w/2-.12,m=Math.max(1,Math.round((u1-u0)/1.6));for(let i=0;i<m;i++)Q(u0+(u1-u0)*(i+.5)/m,(u1-u0)/m-.1,.4,2.92,.95);Q(dr,1.02,.05,2.4,.9);B(dr+.36,.13,.05,.06,1,1.35,'#d5d7d8');
 // goods behind the glass, as flat blocks of colour
 for(let i=0;i<m*3;i++){const u=u0+(u1-u0)*(i+.5)/(m*3),h=.35+((q+i*37)%10)/14;B(u,.125,(u1-u0)/(m*3)*.7,.006,.45,.45+h,['#d9b36a','#b9563f','#7fa07a','#d8d2c4','#5d7f9c'][(q+i*3)%5])}
 B(0,.02,w,.2,3.02,3.78,SHOPS.get(name)||(SHOPS.set(name,c),c));signs.push({t:name,x:at(0,.24)[0],z:at(0,.24)[1],y:y+3.4,ry:Math.atan2(n[0],n[1]),s:Math.min(w*.94,3.7)});
 if(k===1||q%3===0){const s=1.5,p=(u,o,h)=>{const v=at(u,o);return[v[0],h,v[1]]},N=Math.round(w/.55);for(let i=0;i<N;i++){const a1=-w/2+w*i/N,b1=-w/2+w*(i+1)/N,cl=i%2?'#f5f1e6':c;g.quad(p(a1,s,2.45),p(b1,s,2.45),p(b1,.1,3.02),p(a1,.1,3.02),cl);g.quad(p(b1,s,2.45),p(a1,s,2.45),p(a1,.1,3.02),p(b1,.1,3.02),cl,WHITE,1,1,.6,.6);g.quad(p(a1,s,2.2),p(b1,s,2.2),p(b1,s,2.45),p(a1,s,2.45),cl)}}
 if(k===1&&q%2)for(const u of [-w*.26,w*.2]){const v=at(u,2.3);if(!inside(v[0],v[1])){const Y=H(v[0],v[1])-y;const o=Math.abs(Y)<1?Y:0;g.box([v[0]-.35,v[1]-.35],[1,0],[0,1],.7,.7,o+.7,o+.74,'#e9e4d8');g.box(v,[1,0],[0,1],.06,.06,o,o+.7,'#44484c');for(const s of [-1,1]){const h=at(u+s*.75,2.3);g.box([h[0],h[1]-.2],[1,0],[0,1],.4,.4,o+.4,o+.45,c);g.box([h[0]+t[0]*s*.18,h[1]+t[1]*s*.18],n,t,.4,.04,o+.45,o+.85,c)}}}
 g.oy=gl.oy=0}
function* buildHouses(T,D,hi){""")
R("names.forEach((n,i)=>{const y=i*ch;x.fillStyle='#fff';x.fillRect(0,y,512,ch);x.fillStyle='#12489c';x.fillRect(5,y+5,502,ch-10);","names.forEach((n,i)=>{const y=i*ch,sc=SHOPS.get(n);x.fillStyle=sc||'#fff';x.fillRect(0,y,512,ch);x.fillStyle=sc||'#12489c';x.fillRect(5,y+5,502,ch-10);")
R(" CITY.streets.forEach(([n,...ls],i)=>{const l=ls.slice()"," for(const l of LM)put(l.n,l.x,l.z,'place',l.sub,l.yaw,' מקומות חשובים אתר');\n CITY.streets.forEach(([n,...ls],i)=>{const l=ls.slice()")
R("L.append(c);const he=","L.append(c);{const h=document.createElement('h3');h.textContent='מקומות חשובים';L.append(h);for(const l of LM)if(l.tag)row(L,l)}const he=")
R("function row(L,o){const b=document.createElement('button'),s=document.createElement('small');b.textContent=o.n;s.textContent=o.sub||KINDS[o.k][0];","function row(L,o){const b=document.createElement('button'),s=document.createElement('small');b.textContent=o.n;s.textContent=o.sub||KINDS[o.k]?.[0]||'';")
R("window.__t={","window.__t={LM,")
R("closeList();$('gl').focus();hint(label)};","if(!drone&&hit(st.x,st.z))unstick();closeList();$('gl').focus();hint(label)};")

# ---------- a wider view, and zoom by pinch or wheel both in the air and on foot
R("cam.fov=w<h?74:60;cam.updateProjectionMatrix()}","lens()}const zoomTag=$('zoom');function lens(){const w=innerWidth,h=innerHeight,z=st.zoom||1,wide=drone?(w<h?80:62):(w<h?90:72);cam.fov=2*Math.atan(Math.tan(wide*Math.PI/360)/z)*180/Math.PI;cam.updateProjectionMatrix();const on=!drone&&Math.abs(z-1)>.06;zoomTag.hidden=!on;if(on)zoomTag.textContent='×'+z.toFixed(1)}function setZoom(z){st.zoom=Math.max(.75,Math.min(5,z));lens()}zoomTag.onclick=()=>setZoom(1);")
R("function view(v){drone=v;","function view(v){drone=v;st.zoom=1;queueMicrotask(()=>lens());")
R("c.onpointerdown=e=>{P.set(e.pointerId,[e.clientX,e.clientY]);c.setPointerCapture(e.pointerId);","const pinch=()=>{pz=sp();id=null;dest=null};\n c.onpointerdown=e=>{P.set(e.pointerId,[e.clientX,e.clientY]);c.setPointerCapture(e.pointerId);\n  // a second finger soon after the first is a pinch, even when the first landed where the stick lives\n  if(sid!==null&&P.has(sid)&&(drone||mv<16||e.timeStamp-t0<260)&&e.pointerId!==sid){free();if(pair().length===2){pinch();return}}\n  if(P.size>2)return;")
R("if(pair().length===2){pz=sp();id=null;return}id=e.pointerId;","if(pair().length===2){pinch();return}id=e.pointerId;")
R("if(drone&&pz)st.h=Math.max(25,Math.min(1400,st.h*pz/Math.max(20,d)));pz=d;return}","if(pz){const k=Math.max(20,d)/Math.max(20,pz);if(drone)st.h=Math.max(25,Math.min(1400,st.h/k));else setZoom((st.zoom||1)*k)}pz=d;return}")
R("const k=touch?.0068:.0036,dx=","const k=(touch?.0068:.0036)*Math.max(.25,Math.min(1.2,cam.fov/72)),dx=")
R("if(drone)st.h=Math.max(25,Math.min(1400,st.h*(1+e.deltaY*.001)));e.preventDefault()","if(drone)st.h=Math.max(25,Math.min(1400,st.h*(1+e.deltaY*.001)));else if(st.mode!=='intro')setZoom((st.zoom||1)*Math.exp(-e.deltaY*.0012));e.preventDefault()")
R("sk.onpointerdown=e=>{sk.setPointerCapture(e.pointerId);","sk.onpointerdown=e=>{P.set(e.pointerId,[e.clientX,e.clientY]);t0=e.timeStamp;mv=0;sk.setPointerCapture(e.pointerId);")
R("sk.onpointermove=e=>{if(e.pointerId===sid)push(e)};sk.onpointerup=sk.onpointercancel=e=>{if(e.pointerId===sid)free()};","sk.onpointermove=e=>{if(!P.has(e.pointerId))return;if(e.pointerId===sid){P.set(e.pointerId,[e.clientX,e.clientY]);mv+=Math.abs(e.movementX||0)+Math.abs(e.movementY||0);push(e)}else c.onpointermove(e)};sk.onpointerup=sk.onpointercancel=e=>{P.delete(e.pointerId);if(e.pointerId===sid)free();pz=0};")
R("P.delete(e.pointerId);if(e.pointerId===sid)free();if(e.pointerId===id)id=null;","P.delete(e.pointerId);if(e.pointerId===sid)free();if(e.pointerId===id)id=null;pz=0;")
R("'העיגול הלבן לתנועה, שתי אצבעות לגובה, נגיעה בשם מעבירה אליו'","'העיגול הלבן לתנועה, צביטה לזום, נגיעה בשם מעבירה אליו'")
R("'אגודל שמאל להליכה, ימין להביט, נגיעה ברחוב הולכת לשם'","'אגודל שמאל להליכה, ימין להביט, צביטה לזום'")
R("window.__t={","window.__t={setZoom,lens,")
# ---------- a new version is ready
R("let hintT;","window.__fresh=v=>{const b=$('fresh');b.hidden=false;b.onclick=()=>{b.textContent='מעדכן…';v?location.href=v:location.reload()};if(st.mode==='intro'&&!window.__hold)b.click()};let hintT;")
exec(open('src2/roofs.py').read())
exec(open('src2/livepatch.py').read())
exec(open('src2/stickpatch.py').read())
exec(open('src2/hallpatch.py').read())
exec(open('src2/realpatch.py').read())
exec(open('src2/carpatch.py').read())
exec(open('src2/treepatch.py').read())
exec(open('src2/facadepatch.py').read())
exec(open('src2/newpatch.py').read())
exec(open('src2/facepatch.py').read())
exec(open('src2/realmore.py').read())
exec(open('src2/schools27.py').read())
exec(open('src2/cars31.py').read())
exec(open('src2/addr31.py').read())  # shops31.js
exec(open('src2/look32.py').read())
exec(open('src2/who32.py').read())
exec(open('src2/fix34.py').read())
exec(open('src2/venuepatch.py').read())
exec(open('src2/menu.py').read())
exec(open('src2/placepatch.py').read())
exec(open('src2/find42.py').read())
exec(open('src2/stops43.py').read())
exec(open('src2/fix46.py').read())
exec(open('src2/exp47.py').read())
exec(open('src2/exp48.py').read())
exec(open('src2/hwy49.py').read())
exec(open('src2/car50.py').read())
exec(open('src2/fu51.py').read())
exec(open('src2/ui52.py').read())
exec(open('src2/lite53.py').read())
exec(open('src2/pack54.py').read())
exec(open('src2/lite54.py').read())
exec(open('src2/fix55.py').read())
exec(open('src2/aviv57.py').read())
exec(open('src2/yard58.py').read())
exec(open('src2/calm63.py').read())
exec(open('src2/kerb66.py').read())
exec(open('src2/rail69p.py').read())
exec(open('src2/afek70p.py').read())
exec(open('src2/move71.py').read())
exec(open('src2/smooth76.py').read())
import os as _os
for _n in range(1,int(_os.environ.get('VU','52'))+1): exec(open('src2/vu%d.py'%_n).read())   # the visual upgrade: part of the main build since 7.7
open(p,'w').write(s)
h=open('pages/app/index.html').read()
if '#labels .r4' not in h:
    h=h.replace("#labels .r2{color:#cfe6ff}","#labels .r2{color:#cfe6ff}#labels .r4{font-size:12px;padding:1px 5px;border-radius:5px;background:#12489ce6;text-shadow:none}#labels .r5{font-size:12px;color:#ffd9c2}")
    a="#list button{display:block;width:100%;text-align:start;border-bottom:1px solid #ebe6da;border-radius:0;padding:0 6px}"; assert a in h
    h=h.replace(a,"#list>button{display:block;width:100%;text-align:start;border-bottom:1px solid #ebe6da;border-radius:0;padding:7px 6px;line-height:1.25}#list small{display:block;font-size:13px;color:#5b6675}.chips{display:flex;flex-wrap:wrap;gap:8px;padding:4px 0 6px}.chips button{background:#e6ecf6;color:var(--sign);min-height:40px;border-radius:20px;padding:0 14px}")
    h=h.replace('placeholder="רחוב, שכונה או מקום"','placeholder="כתובת, בית ספר, גן, עסק…"').replace('aria-label="חיפוש רחוב, שכונה או מקום"','aria-label="חיפוש כתובת, רחוב או מקום"')
    h=h.replace('<button data-t="day" aria-pressed="true">','<button data-t="day" aria-pressed="false">').replace('<button data-t="now" aria-pressed="false">','<button data-t="now" aria-pressed="true">')
    open('pages/app/index.html','w').write(h)

h=open('pages/app/index.html').read()
if 'id="shot"' not in h:
    def Q(a,b):
        global h
        assert h.count(a)==1,(h.count(a),a[:50]); h=h.replace(a,b)
    Q('<div id="shade" hidden></div>','<figure id="shot" hidden><img alt="" referrerpolicy="no-referrer"><p hidden>התמונה נטענת מהאינטרנט ואינה זמינה כרגע. אפשר לפתוח אותה בקישור.</p><figcaption><b></b><a target="_blank" rel="noopener"></a></figcaption><button id="shx" aria-label="סגירת הצילום">סגירה</button></figure>\n<div id="shade" hidden></div>')
    Q('  <button id="topo" class="row">','  <button id="pics" class="row">צילומים אמיתיים מהעיר</button>\n  <button id="topo" class="row">')
    Q('#shade{position','#shot{position:fixed;margin:0;z-index:2;left:50%;transform:translateX(-50%);bottom:calc(92px + var(--b));width:min(340px,calc(100vw - 28px));background:var(--paper);border-radius:16px;overflow:hidden;box-shadow:0 4px 22px #0007}#shot.big{width:min(1000px,calc(100vw - 16px));z-index:4}#shot img{display:block;width:100%;max-height:34vh;object-fit:cover;background:#dcd6c8;cursor:zoom-in}#shot.big img{max-height:72vh;object-fit:contain;background:#0c1826}#shot p{margin:14px 14px 0;font-size:14px}#shot figcaption{padding:8px 14px 10px;padding-inline-end:92px;line-height:1.3}#shot b{display:block}#shot a{font-size:12px;color:#5b6675}#shx{position:absolute;bottom:8px;inset-inline-end:8px;background:#ece8de;font-size:14px}\n#shade{position')
    Q('מבנים נוספים: Microsoft.','מבנים נוספים: Microsoft, Overture Maps. מגרשים, גני ילדים, בתי ספר, מקלטים ועצי רחוב: המידע הגאוגרפי הפתוח של עיריית ראש העין. שמות רחובות: data.gov.il.')
    open('pages/app/index.html','w').write(h)

h=open('pages/app/index.html').read()
if '#labels .r8' not in h:
    h=h.replace("#labels .r5{font-size:12px;color:#ffd9c2}","#labels .r5{font-size:12px;color:#ffd9c2}#labels .r8{font-size:12px;color:#c9f0c4}",1); assert '#labels .r8' in h
if 'GovMap' not in h:
    h=h.replace('<br>מפה: © OpenStreetMap contributors.','<br>מספרי הבתים: המרכז למיפוי ישראל, GovMap. מפה: © OpenStreetMap contributors.',1); assert 'GovMap' in h
open('pages/app/index.html','w').write(h)

for f in ('site5/index.html',):
    h=open(f).read()
    if '#labels .r8' not in h: h=h.replace("#labels .r5{font-size:12px;color:#ffd9c2}","#labels .r5{font-size:12px;color:#ffd9c2}#labels .r8{font-size:12px;color:#c9f0c4}",1); assert '#labels .r8' in h
    if 'GovMap' not in h: h=h.replace('<br>מפה: © OpenStreetMap contributors.','<br>מספרי הבתים: המרכז למיפוי ישראל, GovMap. מפה: © OpenStreetMap contributors.',1); assert 'GovMap' in h
    open(f,'w').write(h)

# the maker, the version, the opening screen and the menus: src2/ui52h.py, at the end
# 3.6: what the places inside were built from
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read()
    if 'BibleWalks' not in h:
        assert 'מפה: © OpenStreetMap contributors.' in h; h=h.replace('מפה: © OpenStreetMap contributors.','מגדל צדק מבפנים: לפי מאמר החפירה באתר ASOR וצילומי BibleWalks. שפיר סנטר ואגם הצלילים: לפי צילומים במפות Google ותצלום אוויר 2026 ב-GovMap. פנים החנויות, הבמה וההופעה הם הדמיה. מפה: © OpenStreetMap contributors.',1); open(_f,'w').write(h)
exec(open('src2/ui52h.py').read())

if int(_os.environ.get('VU','52'))>13: exec(open('src2/ui81.py').read())
if int(_os.environ.get('VU','52'))>20: exec(open('src2/ui82.py').read())
if int(_os.environ.get('VU','52'))>43: exec(open('src2/ui100.py').read())
