# 11.1 more public buildings by the street photographs: bank, Meuhedet clinic, Ohel Shalom school, three synagogues
_K("if(k){b[7]=7;b[8]=k}}}","if(k){b[7]=7;b[8]=k}}const PB={'-6_0':[[2963,979,45,1,'pub']],'3_-1':[[508,1440,46,3]],'-4_-1':[[263,229,44,2],[41,552,44]],'-4_-2':[[259,3181,44]],'-7_1':[[2003,176,47,3]],'-1_-2':[[768,1022,48,1]],'-1_2':[[2424,878,49]]}[T.i+'_'+T.j];if(PB)for(const b of D.b){const p=b[2],n=p.length/2;let x=0,y=0;for(let i=0;i<p.length;i+=2){x+=p[i]/n;y+=p[i+1]/n}const q=PB.find(q=>Math.hypot(q[0]-x,q[1]-y)<60);if(q&&n>3){b[7]=7;b[8]=q[2];if(q[3])b[1]=q[3];if(q[4])b[0]=q[4]}}}")
_K("spec>=41&&spec<=43)","spec>=41&&spec<=49)")
_K("spec===43||spec===12?'#f1efe9'","spec===44?'#eef0ee':spec===45?'#b3a892':spec===46?'#b9bab4':spec===47?'#c9bb9c':spec===48?'#b9b4a8':spec===49?'#dfe3e6':spec===43||spec===12?'#f1efe9'")
_K(" if(S55&&spec===12){const X=14","""
 if(spec===48||spec===49){const mx=P.reduce((s,p)=>s+p[0],0)/P.length,mz=P.reduce((s,p)=>s+p[1],0)/P.length,V=(R,a,y,X,Z)=>[X+Math.cos(a)*R,y,Z+Math.sin(a)*R],ring=(X,Z,N,R0,R1,y0,y1,c,L,k=1,B=g)=>{for(let i=0;i<N;i++){const w=Math.PI/N*k,m=(i+.5)*Math.PI*2/N,a=V(R0,m+w,y0,X,Z),b=V(R0,m-w,y0,X,Z),d=V(R1,m-w,y1,X,Z),e=V(R1,m+w,y1,X,Z);B.quad(a,b,d,e,c,L,1.6,2.6)}};
  if(spec===48){const X=mx-.5,Z=mz-.9,T=12;ring(X,Z,12,9.6,7,0,T-.5,'#3a3b39',PLAST);ring(X,Z,12,10.4,7.7,0,T,CON48,PLAST,.9);for(let i=0;i<12;i++){const a=i*Math.PI/6,b=a+Math.PI/6;g.tri(V(7.2,b,T-.5,X,Z),V(7.2,a,T-.5,X,Z),[X,T-.2,Z],'#a8a498',PLAST,[0,0],[2,0],[1,2])}}
  else{const R=4.6;for(let j=0;j<5;j++){const p=j*Math.PI/10,q=(j+1)*Math.PI/10;ring(mx,mz,20,R*Math.cos(p),R*Math.cos(q)+.001,HB+R*Math.sin(p)*.92,HB+R*Math.sin(q)*.92,'#eef1f2',WHITE)}}}
 if(S55&&spec===12){const X=14""")
_K("function skol(","const CON48='#b9b4a8';function skol(")
_K(" if(k>=41&&k<=43){const WH='#f0ede5',",""" if(k===44){const BL='#4f86b5',TQ='#86c0d0';wall('#eef0ee',PLAST,3);Bx(l/2,l+.1,.3,HB-.28,HB+.1,BL,PLAST);if(l<2.6)return;
  if(l>14){const N=Math.round(l/3.5),c=l/N;for(let i=0;i<=N;i++)Bx(Math.min(l-.14,Math.max(.14,i*c)),.26,.26,0,HB-.2,BL,PLAST);for(let s=0;s<fl;s++){F(g,l/2,l,s*fh+.02,s*fh+.95,.02,s?TQ:'#dfe6e6',PLAST,l/3,.3);for(let i=0;i<N;i++)win((i+.5)*c,c-.5,s*fh+1.05,s*fh+2.45,i+s,'#d9dcd8')}return}
  F(g,l/2,l,0,1.25,.02,'#6db4cc',PLAST,l/3,.4);F(g,l/2,l,1.25,2.1,.02,'#b9dbe2',PLAST,l/3,.3);if(l>4){const N=Math.max(1,Math.round(l/5)),c=l/N;for(let i=0;i<N;i++)for(let s=0;s<fl;s++)win((i+.6)*c,1.9,s*fh+1.2,s*fh+2.15,i+s,'#a88a4a')}return}
 if(k===45){const CC='#8f877a';wall('#b3a892',PLAST,3);const T=HB-.8,N=Math.max(1,Math.round(l/4)),c=l/N;Bx(l/2,l+1.7,1.7,T,HB+.12,CC,PLAST,2.6);for(let i=0;i<N;i++){const u=(i+.5)*c;F(g,u,c-.36,.45,T,.02,'#4b4a46',WHITE);F(gl,u,c-.5,.5,T-.06,.04,GC[i%3],.85);if(hi){F(g,u,.06,.5,T,.055,'#4b4a46',WHITE);F(g,u,c-.5,2.1,2.16,.055,'#4b4a46',WHITE)}}for(let i=0;i<=N;i++)Bx(Math.min(l-.2,Math.max(.2,i*c)),.4,.5,0,T,'#a39a88',PLAST,2);return}
 if(k===46){const S_=n[1]>.5;if(S_){wall('#ebe5d6',PLAST,3);Bx(l/2,l,.1,HB-.12,HB+.1,'#dcd5c4',PLAST);if(l<3)return;const N=Math.max(1,Math.round(l/2.5)),c=l/N;for(let s=0;s<fl;s++)for(let i=0;i<N;i++)win((i+.5)*c,.95,s*fh+1.1,s*fh+2.3,i+s,'#5b5348');if(l>12&&front){const BL='#4a7f9f';for(const u of [l*.62,l*.62+5])Bx(u,.5,.5,0,5.2,BL,PLAST,3,2.2);Bx(l*.62+2.5,5.5,.5,4.5,5.3,BL,PLAST,3,2.2)}return}
  wall('#b9c0c2',PLAST,2.4);F(g,l/2,l,0,fh-.3,.02,'#3b3b39',PLAST,l/3,1);Bx(l/2,l+.1,.24,fh-.35,fh,'#a7a69e',PLAST);Bx(l/2,l,.14,HB-.7,HB+.1,'#a7a69e',PLAST);if(hi)for(let y=fh+1.2;y<HB-.7;y+=1.2)F(g,l/2,l,y,y+.03,.012,'#9aa0a2',WHITE);const M=Math.max(1,Math.round(l/5));for(let i=0;i<=M;i++)Bx(Math.min(l-.25,Math.max(.25,i*l/M)),.5,.4,0,fh-.3,'#b5b3ab',PLAST);if(l<4)return;const N=Math.max(1,Math.round(l/3.6)),c=l/N,rb=l>16?N*.4|0:0;
  for(let s=1;s<fl;s++)for(let i=0;i<N;i++){const u=(i+.5)*c;if(s===fl-1&&i<rb){F(g,u,c,s*fh+1,s*fh+2.3,.03,'#9a9486',WHITE);F(gl,u,c-.14,s*fh+1.08,s*fh+2.22,.05,'#1f3a3d',lit());continue}F(g,u,2.3,s*fh+.8,s*fh+2.45,.02,'#a7a69e',PLAST);F(g,u,1.95,s*fh+.98,s*fh+2.27,.04,'#857f70',WHITE);F(gl,u,1.8,s*fh+1.05,s*fh+2.2,.055,'#1f3a3d',lit());if(hi)F(g,u,.05,s*fh+1.05,s*fh+2.2,.07,'#857f70',WHITE)}return}
 if(k===47){wall('#c9bb9c',PLAST,2.6);Bx(l/2,l+.1,.3,HB-.16,HB+.06,'#8a7d68',PLAST);if(l<3)return;const N=Math.max(1,Math.round(l/2.3)),c=l/N;for(let i=0;i<N;i++){const u=(i+.5)*c;win(u,1,1,2.1,i,'#d8d2c4');Bx(u,1.35,.12,fh+.72,fh+.86,'#b3a586',PLAST);win(u,.95,fh+.9,fh+2.35,i+1,'#d8d2c4');if(fl>2)win(u,.7,fh*2+1.45,fh*2+2.15,i+2,'#d8d2c4')}return}
 if(k===48){wall(CON48,PLAST,2.2);if(hi)for(let y=.5;y<HB;y+=.5)F(g,l/2,l,y,y+.025,.012,'#a09b8f',WHITE);Bx(l/2,l,.16,HB-.1,HB+.35,CON48,PLAST);if(l>12.8&&l<13.9&&n[1]>.4)for(const u of [2.6,5.6]){F(g,u,2.1,.5,2.6,.03,'#35332f',WHITE);for(let i=0;i<8;i++){const a=i*Math.PI/8,b=(i+1)*Math.PI/8,V=(q)=>{const p=at(u+Math.cos(q)*1.05,.03);return[p[0],2.6+Math.sin(q)*1.05,p[1]]},o=at(u,.03);g.tri([o[0],2.6,o[1]],V(a),V(b),'#35332f',WHITE,[0,0],[1,0],[0,1]);g.tri([o[0],2.6,o[1]],V(b),V(a),'#35332f',WHITE,[0,0],[1,0],[0,1])}}return}
 if(k===49){wall('#ccd1d5',PLAST,3);F(g,l/2,l,0,1.3,.02,'#d9d6cd',PLAST,l/3,.4);const N=Math.max(1,Math.round(l/4.4)),c=l/N;for(let i=0;i<N;i++){const u=(i+.5)*c;if(l>3&&hi)for(const d of [-.24,.24])win(u+d*c,c*.3,.35,1.1,i,'#2f4a42');Bx(u,c-.5,.55,1.35,HB+.5,'#dfe3e6',PLAST,3.2);if(i)F(gl,i*c,.5,1.4,HB-.1,.05,GC[i%3],lit())}Bx(l/2,l,.62,1.25,1.42,'#c6cacc',PLAST);return}
 if(k>=41&&k<=43){const WH='#f0ede5',""")
# 11.2 Symphony hall and conservatory, Zekharya Moshe 9, by the photographs: a copper gate, white walls with slit windows, a paved square
_K("const PB={'-6_0':[","const PB={'-6_0':[[2944,1836,50,2],")
_K("spec>=41&&spec<=49)","spec>=41&&spec<=50)")
_K("spec===44?'#eef0ee'","spec===50?'#ece7df':spec===44?'#eef0ee'")
_K("spec===23||spec===24))&&(apt","spec===23||spec===24||spec>=48&&spec<=50))&&(apt")
_K("].map(img)].map(count)).catch(fail);\nCITY.extra=CITY.extra.filter(","].map(img)].map(count)).catch(fail);\n{const p=CITY.places.find(p=>/^סימפוניה/.test(p[0]));if(p){p[0]='אולם סימפוניה';p[1]=-1609;p[2]=196;p[4]='זכריה משה 9'}}\nCITY.extra=CITY.extra.filter(")
_K("spot('היכל התרבות',-1480,130,-1518,134,'אולם המופעים העירוני')","spot('היכל התרבות',-1480,130,-1518,134,'אולם המופעים העירוני');spot('אולם סימפוניה',-1610,196,-1590,209,'אולם מופעים וקונסרבטוריון')")
_K("stripe(D.sl||[],1.7,'#e2e0d8');","""stripe(D.sl||[],1.7,'#e2e0d8');
 if((T.i===-6||T.i===-5)&&T.j===0){const E=[-1593.1-T.i*S,170],t=[-.528,.849],n=[.849,.528],Q=(u,o)=>[E[0]+t[0]*u+n[0]*o,E[1]+t[1]*u+n[1]*o],pl=(u0,u1,o0,o1,c,s=1.6)=>{const N=Math.max(1,Math.round((u1-u0)/6)),M=Math.max(1,Math.round((o1-o0)/6));for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=u0+(u1-u0)*i/N,b=u0+(u1-u0)*(i+1)/N,d=o0+(o1-o0)*j/M,e=o0+(o1-o0)*(j+1)/M;drape(g,T,[Q(a,e),Q(b,e),Q(b,d),Q(a,d)],rgb(c),BRICKS,s)}};pl(1,57,.1,17,'#d3c1a8');for(let i=0;i<10;i++)pl(3+i*5.6,3.9+i*5.6,.1,17,'#66615d')}""")
_K("\n if(spec===48||spec===49){","""
 if(spec===50){const q=E.find(e=>e.n[0]>.7&&e.l>40);if(q){const {a,t,n}=q,at=(u,o)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o];g.box(at(31,-33),t,n,22,24,HB-.2,HB+2.9,'#d9d5cd',PLAST,3);g.box(at(31,-32.6),t,n,21.2,23.2,HB+2.9,HB+2.95,'#a9a69f',PLAST,3);g.box(at(12,-31),t,n,13,16,HB-.2,HB+1.5,'#dedad2',PLAST,3);
  if(solid)for(const [u,v] of [[23,25.2],[35.1,38.5]])solid([at(u,0),at(v,0),at(v,4.6),at(u,4.6)]);
  if(hi){const W=T_=>H(T_[0],T_[1])-F0;for(const [u,o,r_] of [[20,7,.3],[24,13,1.4],[28.5,9.5,2.2],[33,15,.8],[39,8,2.9],[43,13,1.1],[48,8.5,.2]]){const c=at(u,o),y=W(c),R=.62,A=[];for(let i=0;i<=5;i++){const p=-Math.PI/2+i*Math.PI/5*.86;A.push([Math.cos(p)*R*(i===5?.5:1),y+.5+Math.sin(p)*.5])}for(let i=0;i<5;i++)for(let k=0;k<10;k++){const f=k*Math.PI/5,h=f+Math.PI/5,V=(r,yy,f)=>[c[0]+Math.cos(f)*r,yy+(r>.1&&yy>y+.7?Math.cos(f-r_)*.22:0),c[1]+Math.sin(f)*r],[r0,y0]=A[i],[r1,y1]=A[i+1];g.quad(V(r0,y0,h),V(r0,y0,f),V(r1,y1,f),V(r1,y1,h),'#57534f',PLAST)}for(let k=0;k<10;k++){const f=k*Math.PI/5,h=f+Math.PI/5,[r1,y1]=A[5];g.tri([c[0]+Math.cos(h)*r1,y1+Math.cos(h-r_)*.22,c[1]+Math.sin(h)*r1],[c[0]+Math.cos(f)*r1,y1+Math.cos(f-r_)*.22,c[1]+Math.sin(f)*r1],[c[0],y1-.12,c[1]],'#4a4643',PLAST,[0,0],[1,0],[.5,1])}}}}}
 if(spec===48||spec===49){""")
_K("const CON48='#b9b4a8';","const CON48='#b9b4a8';")
_K(" if(k===44){const BL=",""" if(k===50){const WH='#ece7df',slit=(u,w,y0,y1,i)=>{F(g,u,w+.12,y0-.06,y1+.06,.02,'#4a4540',WHITE);const a=y0+(y1-y0)*(.3+(i%3)*.05),b=a+(y1-y0)*(.18+(i%4)*.07);F(gl,u,w,y0,a-.05,.04,GC[i%3],i%4===1?0:.85);F(g,u,w,a,b,.045,'#6f6a63',PLAST);F(gl,u,w,b+.05,y1,.04,GC[(i+1)%3],.85)},run=(u0,u1)=>{const N=Math.max(1,Math.round((u1-u0)/2));for(let i=0;i<N;i++){const z=(i*7+3)%5;slit(u0+(i+.5)*(u1-u0)/N+((i*3)%4-1.5)*.14,z%2?.5:.72,.95+(z%3)*.12,HB-1.9+((i*5)%4)*.28,i)}};
  wall(WH,PLAST,3.4);Bx(l/2,l,.12,HB-.1,HB+.25,'#ddd7cd',PLAST);if(hi)F(g,l/2,l,HB*.47,HB*.47+.03,.014,'#cfc8bc',WHITE);if(l<4)return;
  if(n[0]>.7&&l>40){const u0=23,u1=38.5,CU='#86685c',D=4.6,T=HB+1.9,Y=5,o=0;run(1,u0-.6);run(u1+.8,l-.8);
   Bx((u0+u1)/2,u1-u0,D,Y,T,CU,PLAST,3,o);Bx(u1-1.7,3.4,D,0,Y,CU,PLAST,3,o);Bx(u0+1.1,2.2,D,0,Y,CU,PLAST,3,o);
   const G0=u0+2.2,G1=u1-3.4,w=G1-G0,m=(G0+G1)/2;F(g,m,w,0,Y,.05,'#5b564f',WHITE);F(gl,m,w-.1,.08,Y-.1,.08,GC[0],.85);if(hi){for(let i=0;i<=8;i++)Bx(G0+w*i/8,i%3?.07:.16,.16,0,Y,i%3?'#3c3a37':'#7d7a74',WHITE,1,.16);F(g,m,w,2.35,2.45,.12,'#3c3a37',WHITE);
    for(let u=u0+.9,i=0;u<u1;u+=.95+(i++%3)*.22)F(g,u,.035,u>G0&&u<G1?Y:.05,T-.05,D+.02,'#5e3f35',WHITE);F(g,(u0+u1)/2,u1-u0,Y+(T-Y)*.45,Y+(T-Y)*.45+.035,D+.02,'#5e3f35',WHITE)}return}
  if(l>12)run(l*.08,l*.92);return}
 if(k===44){const BL=""")
# the square in front of it is open: no yard walls round the cafe, no parking on the paving, no row of shops in the wall
_K("[-16056,1991],[-15840,2113],[-15663,1804],[-15879,1682]","[-15922,2075],[-15840,2113],[-15663,1804],[-15745,1766]")
_K("D.cm=COM.f.filter(f=>{","D.cm=COM.f.filter(f=>{if(f.a[0]===-1593&&f.a[1]===170.06)return false;")
_K("function lotTile(T,ox,oy){const D=T.D;","function lotTile(T,ox,oy){const D=T.D;if(!D.sy&&oy===0&&(ox===-1920||ox===-1600)){D.sy=1;const inS=(X,Y)=>{const x=ox+X/10+1593.1,y=Y/10-170,u=x*-.528+y*.849,o=x*.849+y*.528;return u>-1&&u<58&&o>-1&&o<17.5};for(const k of ['d','z','sl'])if(D[k])D[k]=D[k].filter(q=>!inS((q[0]+q[2])/2,(q[1]+q[3])/2));const near=l=>{let k=0;for(let i=0;i<l.length;i+=2){const x=ox+l[i]/10,y=oy+l[i+1]/10;if(x>-1615&&x<-1569&&y>193&&y<246)k++}return k*4>=l.length};D.s=(D.s||[]).filter(l=>!near(l));D.f=(D.f||[]).filter(l=>!near(l));D.t=(D.t||[]).filter(q=>{const x=ox+q[0]/10+1593.1,y=q[1]/10-170,u=x*-.528+y*.849,o=x*.849+y*.528;return!(u>0&&u<58&&o>-2&&o<19)})}")
_K("-1605.18,189.68,56,56,","-1600.5,216.2,-262,56,")
for _a,_b in ((-15938,1961),(-15913,1917),(-15858,1822),(-15833,1779)): _K(f"[{_a},{_b},-1051,4]",f"[{_a+81},{_b+50},-1051,4]")
# 11.3 the Symphony hall can be entered: its own room in the same player as the Culture Hall
_K("b:'כניסה להיכל התרבות'}];","b:'כניסה להיכל התרבות'},{k:'symph',x:-1602,z:-201,r:24,b:'כניסה לאולם סימפוניה'}];")
_K("new URL(k==='hall'?'./hall/':'./'","new URL(k==='hall'||k==='symph'?'./hall/':'./'")
_K("import(b+(k==='hall'?'hall.js'","import(b+(k==='hall'||k==='symph'?'hall.js'")
_K("await(k==='hall'?m.openHall({THREE,","await(k==='hall'||k==='symph'?m.openHall({v:k,THREE,")
_K("$('hallb').onclick=()=>enterHall();","$('hallb').onclick=()=>enterHall();{const b=document.createElement('button');b.id='in-sym';b.style.setProperty('--c','#d9a27c');b.innerHTML='<svg viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"M9 17.500V5.500l10-2v12M9 9l10-2\"/><circle cx=\"6.500\" cy=\"17.500\" r=\"2.500\"/><circle cx=\"16.500\" cy=\"15.500\" r=\"2.500\"/></svg><b>אולם סימפוניה</b>';b.onclick=()=>enterHall(undefined,'symph');$('hallb').after(b)}")
# the sports hall beside the Yovel school (Begin 69), by the photographs and the picture from above
_K("'-1_2':[[2424,878,49]]}","'-1_2':[[2424,878,49]],'-1_0':[[2894,2773,51,2.5]]}")
_K("spec>=41&&spec<=50)","spec>=41&&spec<=51)")
_K("spec===50?'#ece7df':","spec===50?'#ece7df':spec===51?'#d8cbb0':")
_K("spec>=48&&spec<=50))&&(apt","spec>=48&&spec<=51))&&(apt")
_K("signs.push({t:name,x:front.m[0]+front.n[0]*.14,z:front.m[1]+front.n[1]*.14,y:F0+HB-.75,","signs.push({t:name,x:front.m[0]+front.n[0]*.14,z:front.m[1]+front.n[1]*.14,y:F0+HB-.75,",1) if 0 else None
_K("\n if(spec===50){const q=E.find(","""
 if(spec===51){const q=E.find(e=>e.n[1]>.7);if(q){const {t,n,l}=q,at=(u,o)=>[q.a[0]+t[0]*u+n[0]*o,q.a[1]+t[1]*u+n[1]*o],M=12,D=26.2;for(let i=0;i<M;i++)g.box(at(l/2,-D*(i+.9)/M-.4),t,n,l-2.4,D/M*.52,HB+.02,HB+.16+.05*Math.min(i,M-1-i),i===5||i===6?'#f4f5f4':'#eef0ef',SLAT,1);
  if(solid){const A=l*.43,e=A+3.6;solid([at(0,0),at(A,0),at(A,5.6),at(0,5.6)]);solid([at(e,0),at(l,0),at(l,10.2),at(e,10.2)])}
  signs.push({t:'היכל פיס לספורט',x:at(l*.44,.2)[0],z:at(l*.44,.2)[1],y:F0+HB-2.05,ry:Math.atan2(n[0],n[1]),s:7})}}
 if(spec===50){const q=E.find(""")
_K(" if(k===50){const WH=",""" if(k===51){const ST='#dccfb2',PB='#c9d8de',BU='#2f5fae',Y=3.9;F(g,l/2,l,0,Y,0,ST,STONE,l/1.9,Y/1.9);F(g,l/2,l,Y,HB,0,PB,SLAT,l/.9,(HB-Y)/.9);Bx(l/2,l+.1,.16,Y-.08,Y+.1,'#b9ad92',PLAST);Bx(l/2,l+.16,.22,HB-.18,HB+.2,BU,PLAST);if(l<4)return;
  const S_=n[1]>.7,N=Math.round(l/4.6),c=l/N;if(!S_){for(let i=0;i<N;i++){win((i+.5)*c,c-1.1,HB-2.5,HB-1,i,'#4d5a63');if(hi)Bx((i+1)*c,.22,.14,Y,HB-.2,'#a9bcc4',PLAST)}return}
  for(let i=0;i<7;i++){const u=l*.70+i*1.55-3,V=q=>{const p=at(u+Math.cos(q)*.55,.03);return[p[0],HB-3.15+Math.sin(q)*.3,p[1]]},o=at(u,.03);for(let j=0;j<12;j++){const a=j*Math.PI/6,b=a+Math.PI/6;g.tri([o[0],HB-3.15,o[1]],V(a),V(b),'#5d7f92',WHITE,[0,0],[1,0],[0,1]);g.tri([o[0],HB-3.15,o[1]],V(b),V(a),'#5d7f92',WHITE,[0,0],[1,0],[0,1])}}
  const A=l*.43;Bx(A/2,A,5.6,-2.2,3.35,ST,STONE,1.9);Bx(A/2,A+.16,5.76,3.35,3.6,'#b9ad92',PLAST);const e0=A+3.6,W2=l-e0;Bx(e0+W2/2,W2,10.2,-2.2,3.75,ST,STONE,1.9);Bx(e0+W2/2,W2+.16,10.36,3.75,4.0,'#b9ad92',PLAST);
  for(let i=0;i<3;i++){F(g,2.4+i*4,2.3,1.1,2.4,5.63,'#f0efe9',WHITE);F(gl,2.4+i*4,2.1,1.2,2.3,5.65,GC[i%3],lit())}for(let i=0;i<4;i++){F(g,e0+2+i*(W2-3)/3.2,1.9,1.3,2.5,10.23,'#f0efe9',WHITE);F(gl,e0+2+i*(W2-3)/3.2,1.7,1.4,2.4,10.25,GC[i%3],lit())}
  Bx(A+1.8,3.6,3.4,2.9,3.15,BU,PLAST);Bx(A+1.8,3.6,3.6,-2.2,.06,'#c9b79a',PLAST);F(g,A+1.8,3.2,0,2.8,1.2,BU,PLAST);F(gl,A+1.8,2.6,.15,2.5,1.24,GC[1],.85);for(const d of[-1.6,1.6])Bx(A+1.8+d,.16,.16,0,2.95,BU,PLAST,1,3.2);if(hi)for(let i=0;i<5;i++)Bx(A+1.8-1.2+i*.6,.05,.04,.1,2.5,BU,WHITE,1,1.26);return}
 if(k===50){const WH=""")
