# commercial buildings whole, by photographs (Street View 2012 and later pictures): the colour of the walls, the arcade or the stone piers in front, the row of shops under it. src2/com101.json, made by mk41.py
_K("const SHZ=[];","const COM=%s;const SHZ=[];"%open('src2/com101.json').read())
_K("function queue40(D,ox,oy){","""function queue40(D,ox,oy){{const pv=COM.pv[Math.round(ox/S)+'_'+Math.round(oy/S)];if(pv){let i=D.g.findIndex(q=>q[0]==='drive'||q[0]==='walk'||q[0]==='road');if(i<0)i=D.g.length;D.g.splice(i,0,['path',pv[0],pv[1]]);if(D.t)D.t=D.t.filter(q=>{const X=ox+q[0]/10,Y=oy+q[1]/10;return!COM.f.some(f=>{if(!f.s.length)return false;const L=Math.hypot(f.b[0]-f.a[0],f.b[1]-f.a[1]),tx=(f.b[0]-f.a[0])/L,ty=(f.b[1]-f.a[1])/L,u=(X-f.a[0])*tx+(Y-f.a[1])*ty,o=(X-f.a[0])*ty-(Y-f.a[1])*tx;return u>-1&&u<L+1&&o>-4&&o<3})})}const O=D.o;D.o=O.filter(q=>!COM.rm.includes(q[4]));for(const [x,y,...r] of COM.add)if(x>=ox&&x<ox+S&&y>=oy&&y<oy+S)D.o.push([(x-ox)*10,(y-oy)*10,...r])}
 D.cm=COM.f.filter(f=>{const x=(f.a[0]+f.b[0])/2,y=(f.a[1]+f.b[1])/2;return x>=ox&&x<ox+S&&y>=oy&&y<oy+S});
 for(const [c,fl,wc,P] of COM.b)if(c[0]>ox-60&&c[0]<ox+S+60&&c[1]>oy-60&&c[1]<oy+S+60)for(const b of D.b){const p=b[2],n=p.length>>1;let x=ox,y=oy;for(let i=0;i<n;i++){x+=p[i*2]/10/n;y+=p[i*2+1]/10/n}if(Math.abs(x-c[0])>.4||Math.abs(y-c[1])>.4)continue;if(fl)b[1]=fl;if(wc)b.wc=wc;if(b[0]==='house')b[0]='apt';if(P)b[2]=P.map((v,i)=>(v-(i%2?oy:ox))*10)}
""")
# every tile passes through the queue, with shops or without
_K("if(D.o&&!D.sz){D.sz=1;queue40(D,ox,oy)}","if(!D.sz){D.sz=1;D.o=D.o||[];queue40(D,ox,oy)}")
_K("{F0:top-.12,low,...o});","{F0:top-.12,low,wcc:b.wc,...o});",s.count("{F0:top-.12,low,...o});"))
_K("wallL=opt.pent?PLAST:","wallL=opt.pent||opt.wcc?PLAST:");_K("baseL=opt.pent?PLAST:","baseL=opt.pent||opt.wcc?PLAST:");_K("wc=opt.pent?opt.pent:","wc=opt.wcc?opt.wcc:opt.pent?opt.pent:")
_K("if(hi)for(const o of D.o||[])shopFront(","if(hi)for(const f of D.cm||[])comFront(g,gl,signs,f);if(hi)for(const o of D.o||[])shopFront(")
# a shop under an arcade: flat on the inner wall, its board hangs outside on the parapet
_K("[,,a,w_,name,k,dp]){const s0=SF[name]","[,,a,w_,name,k,dp,arc]){const s0=SF[name]")
_K("o0=name==='פיצה אולימפיה'","o0=arc?arc[1]?.04:.12:name==='פיצה אולימפיה'")
_K("if(s.k!=='w'){B(0,.02,w,.2,3.02,top,s.b);","if(arc&&arc[1]){const h=Math.min(1.05,arc[3]-arc[2]-.25),m=(arc[2]+arc[3])/2+.06;B(0,arc[1]+(arc[0]==='pier'?.5:.02),Math.min(w,5.6),.14,m-h/2,m+h/2,s.b)}else if(s.k!=='w'){B(0,.02,w,.2,3.02,top,s.b);")
_K("const sp=at(0,s.k==='w'?.125:.24);","const sp=at(0,arc&&arc[1]?arc[1]+(arc[0]==='pier'?.66:.18):s.k==='w'?.125:.24);")
_K("y:y+(3.02+top)/2,ry:","y:y+(arc&&arc[1]?(arc[2]+arc[3])/2+.06:(3.02+top)/2),ry:")
_K("function cyl40(","""function comFront(g,gl,signs,f){const A=[f.a[0],-f.a[1]],B_=[f.b[0],-f.b[1]],L=Math.hypot(B_[0]-A[0],B_[1]-A[1]),t=[(B_[0]-A[0])/L,(B_[1]-A[1])/L],n=[-t[1],t[0]],d=f.d||0,at=(u,o=0)=>[A[0]+t[0]*u+n[0]*o,A[1]+t[1]*u+n[1]*o];let Y=-1e9;for(let i=0;i<=6;i++)Y=Math.max(Y,H(...at(L*i/6,-d*.3)));const V=(u,o,y)=>{const p=at(u,o);return[p[0],y,p[1]]},bx=(u,o,W,D,y0,y1,c,l=PLAST,q=2)=>g.box(at(u,o),t,n,W,D,y0,y1,c,l,q),fr=f.fr||'#2a2e32',{y1,y2,col}=f;g.oy=gl.oy=Y;if(f.o)bx(L/2,-f.o,L,f.o,-.8,y2,col);
 // between the shops that are known: plain glass without a name
 const gaps=[];let u0=.25;for(const s of [...f.s,[L-.25,L-.25]]){if(s[0]-u0>1.3)gaps.push([u0,s[0]-.05]);u0=Math.max(u0,s[1]+.05)}
 for(const [a,b] of gaps){const m=Math.max(1,Math.round((b-a)/3.4));for(let i=0;i<m;i++){const c=a+(b-a)*(i+.5)/m,w=(b-a)/m-.28,h0=Math.abs(Math.round(A[0]+a*3))+i*7,sh=f.work?h0%3>0:(i*7+Math.round(A[0]))%4===0&&!f.open,g0=Math.max(-1.6,Math.min(0,H(...at(c,.4))-Y));bx(c,-d+.01,w,.07,g0-.1,2.92,fr,WHITE);bx(c,-d+.005,w+.3,.05,g0-.3,2.98,f.wall||'#dcd8ce');const q=(W,y0,Y1,o,k,cc)=>(k?gl:g).quad(V(c-W/2,o,y0),V(c+W/2,o,y0),V(c+W/2,o,Y1),V(c-W/2,o,Y1),cc,k?.95:SLAT,1,1);if(sh)q(w-.12,g0+.1,2.8,-d+.09,0,f.work?['#b9bcbd','#8fa39a','#c9c4b6','#7f93a8'][(h0>>1)%4]:'#b9bcbd');else{q(w-.12,g0+.12,2.8,-d+.09,1,'#33424c');for(const e of w>2.2?[-w/6,w/6]:[0])bx(c+e,-d+.08,.05,.04,.1,2.82,fr,WHITE)}}}
 if(!d){bx(L/2,.02,L-.05,.12,y1,y2,col);if(f.can)bx(L/2,.02,L-.1,f.can,y1-.12,y1,f.canc||'#8f8f8c',WHITE)}
 else{const N=Math.max(1,Math.round(L/f.bay)),W=L/N;
  g.quad(V(0,-.02,y1+.42),V(L,-.02,y1+.42),V(L,-d-.02,y1+.42),V(0,-d-.02,y1+.42),f.ceil||'#efe6d6',PLAST,L/3,1,.6,.6);g.quad(V(0,-d,y2-.25),V(L,-d,y2-.25),V(L,0,y2-.25),V(0,0,y2-.25),'#cfc9bd',PLAST,L/3,1);
  if(f.k==='arch'){const R=W/2-.17,K=10,ys=Math.max(1.9,y1-Math.min(R,1.35)),rh=y1-ys;for(let i=0;i<N;i++){const c=(i+.5)*W;for(const o of [0,-.28])for(let k=0;k<K;k++){const p=Math.PI*(1-k/K),q=Math.PI*(1-(k+1)/K),x0=c+Math.cos(p)*R,x1=c+Math.cos(q)*R,h0=ys+Math.sin(p)*rh,h1=ys+Math.sin(q)*rh,P=[V(x0,o,h0),V(x1,o,h1),V(x1,o,y1+.02),V(x0,o,y1+.02)];o?g.quad(P[1],P[0],P[3],P[2],col,PLAST,.2,.3,.8,.8):g.quad(...P,col,PLAST,.2,.3);if(!o)g.quad(V(x0,0,h0),V(x0,-.28,h0),V(x1,-.28,h1),V(x1,0,h1),col,PLAST,.2,.1,.7,.7)}
    for(const o of [0,-.28])for(const e of [-1,1]){const x0=c+e*R,x1=c+e*W/2,a=Math.min(x0,x1),b=Math.max(x0,x1),P=[V(a,o,ys),V(b,o,ys),V(b,o,y1+.02),V(a,o,y1+.02)];o?g.quad(P[1],P[0],P[3],P[2],col,PLAST,.1,.5):g.quad(...P,col,PLAST,.1,.5)}}
   for(let i=0;i<=N;i++){const p=at(Math.max(.16,Math.min(L-.16,i*W)),-.14),h=Math.min(0,H(...p)-Y)-.3;cyl41(g,p[0],p[1],.16,h,ys,f.post);bx(Math.max(.16,Math.min(L-.16,i*W)),-.31,.36,.34,ys-.12,ys+.02,col)}}
  else for(let i=0;i<=N;i++){const pw=f.pw||.6,u=Math.max(pw/2,Math.min(L-pw/2,i*W)),h=Math.min(0,H(...at(u,-.2))-Y)-.3;bx(u,-.5,pw,f.pd||.5,h,y1+.02,f.post||col,f.stone?STONE:PLAST,f.stone?1.6:2.4)}
  // the parapet over the openings
  bx(L/2,-.28,L+.02,.28,y1,y2,col,f.stone===2?STONE:PLAST,f.stone===2?1.6:3);bx(L/2,-.33,L+.1,.4,y2,y2+.09,f.cap||col);
  if(f.holes)for(let i=0;i<N;i++)for(const e of [-1,0,1]){const u=(i+.5)*W+e*.95,q=[V(u-.2,.006,y2-.75),V(u+.2,.006,y2-.75),V(u+.2,.006,y2-.35),V(u-.2,.006,y2-.35)];g.quad(...q,'#4a4d50')}
  if(f.glz)for(let i=0;i<N;i++){const s=f.s[f.s.length-1];if((i+.5)*W<s[0]-1||(i+.5)*W>s[1]+3.6)continue;bx((i+.5)*W,-.2,W-.4,.05,0,.08,'#1b1c1e',WHITE);bx((i+.5)*W,-.2,W-.4,.05,.95,1.02,'#1b1c1e',WHITE);for(let k=0;k<9;k++)bx(i*W+.3+(W-.6)*k/8,-.2,.03,.04,.05,.98,'#1b1c1e',WHITE)}
  if(f.pots)for(let i=1;i<N;i++){const p=at(i*W,.45),h=H(...p)-Y;cyl40(g,p[0],p[1],.24,h,h+.42,'#c9602f',.3);cyl40(g,p[0],p[1],.3,h+.42,h+1,'#4f7f3c',.14)}
  for(let i=0;i<N;i++)if(f.k==='arch')bx(i*W+.0+W*.0,.0,.12,.14,ys41(f,W)+.35,ys41(f,W)+.62,'#3a3532',WHITE)}
 if(f.tile){const y=f.tile;for(let i=0,m=Math.round(L/.9);i<m;i++){const a=L*i/m,b=L*(i+1)/m;g.quad(V(a,.62,y),V(b,.62,y),V(b,-.02,y+.42),V(a,-.02,y+.42),i%3?'#c4714f':'#b8694a',ROOF,.35,.3);g.quad(V(b,.62,y-.01),V(a,.62,y-.01),V(a,-.02,y+.3),V(b,-.02,y+.3),'#8a6a52')}}
 if(f.band)for(const [h,k,c] of f.band)bx(L/2,-d+.015,L,.05,h,h+k,c);
 if(f.strip)for(const [h,k] of f.strip){const m=Math.max(1,Math.round((L-1)/1.15)),w=(L-1)/m;for(let i=0;i<m;i++){const u=.5+(i+.5)*w;bx(u,-d+.03,w-.02,.05,h-.05,h+k+.05,'#e4e6e5',WHITE);gl.quad(V(u-w/2+.06,-d+.09,h),V(u+w/2-.06,-d+.09,h),V(u+w/2-.06,-d+.09,h+k),V(u-w/2+.06,-d+.09,h+k),'#2f3d47',.95)}}
 // the raised end wall with the name of the house
 if(f.gab){const w=L,i0=f.iu[0],i1=f.iu[1],y=6.35,hh=2.1;const Z=-d-.02;g.quad(V(i0,Z,2.9),V(i1,Z,2.9),V(i1,Z,y+hh),V(i0,Z,y+hh),f.col,PLAST,w/3,2);g.quad(V(i1,Z-.25,y-1),V(i0,Z-.25,y-1),V(i0,Z-.25,y+hh),V(i1,Z-.25,y+hh),f.col,PLAST,w/3,1);g.quad(V(i0,Z,y+hh),V(i1,Z,y+hh),V(i1,Z-.25,y+hh),V(i0,Z-.25,y+hh),f.col,PLAST);if(f.gab!==' '){SHOPS.set(f.gab,f.col);SGN.set(f.gab,['#5a2d18',f.gab])}const p=at((i0+i1)/2,Z+.2);if(f.gab!==' ')signs.push({t:f.gab,x:p[0],z:p[1],y:Y+y+.9,ry:Math.atan2(n[0],n[1]),s:Math.min((i1-i0)*.96,6)});
  // the parapet falls away on both sides of the corner
  for(const [q,m] of [[f.g1,1],[f.g2,-1]])if(q){const X=[q[0],-q[1]],E=[q[2],-q[3]],K=(k,h)=>[X[0]+(E[0]-X[0])*k,h,X[1]+(E[1]-X[1])*k];const P=[K(0,y-.4),K(1,y-.4),K(1,y+.25),K(0,y+hh)];two41(g,P,f.col)}}
 g.oy=gl.oy=0}
const ys41=(f,W)=>Math.max(1.9,f.y1-Math.min(W/2-.17,1.35)),two41=(g,P,c)=>{g.quad(P[0],P[1],P[2],P[3],c,PLAST,3,.7);g.quad(P[1],P[0],P[3],P[2],c,PLAST,3,.7)};
function cyl41(g,x,z,R,y0,y1,c){for(let i=0;i<10;i++){const a=Math.PI*i/5,b=a+Math.PI/5,P=(q,y)=>[x+Math.cos(q)*R,y,z+Math.sin(q)*R];g.quad(P(b,y0),P(a,y0),P(a,y1),P(b,y1),c,PLAST,.1,1)}}
function cyl40(""")

# the ground in front of these buildings is open
_K("for(const q of D.o){if(SF[q[4]]===0)continue;const x=","for(const q of [...D.o,...D.cm.map(f=>[((f.a[0]+f.b[0])/2-ox)*10,((f.a[1]+f.b[1])/2-oy)*10,Math.atan2(-(f.b[0]-f.a[0]),f.b[1]-f.a[1])*100,(Math.hypot(f.b[0]-f.a[0],f.b[1]-f.a[1])+9)*10,'',2])]){if(SF[q[4]]===0)continue;const x=")
_K("SHZ.push([x,z,n[0],n[1],w]);","if(q[5]!==2)SHZ.push([x,z,n[0],n[1],w]);else{const f=D.cm.find(f=>Math.abs(((f.a[0]+f.b[0])/2-ox)*10-q[0])<.01),d=(f.d||0)+(f.o||0);SHZ.push([x-n[0]*d,z-n[1]*d,n[0],n[1],w-9.2,f.strip?6.2:f.d?Math.max(f.y2,3.9):3.95])}")
_K("return o>-.4&&o<8.5&&","return o>-.4&&o<(q[5]===2?13:8.5)&&")
_K("q[4]>7.5?4.95:3.95]","q[5]||(q[4]>7.5?4.95:3.95)]")
