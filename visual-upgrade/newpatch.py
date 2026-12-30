# ---------- 2.4: raised pavements, the violin roundabout, and the real faces of the new quarters
R("walk:[PAVE,'#ffffff',1.7],","walk:[PAVE,'#ffffff',1.7],walkg:[BRICKS,'#c3c7cf',2.0],")
# the pavement stands level with its kerb: its own surface, with a side where it drops to a drive or a garden
R("const g=new Buf(24000);let cnt=0;for(const [k,v,ix] of D.g){const [l,c,s]=GL[k]||GL.build,q=rgb(c);","""const g=new Buf(24000),gw=new Buf(9000),wk=T.wk=new Uint8Array(S*S);let cnt=0;for(const [k,v,ix] of D.g){const [l,c,s]=GL[k]||GL.build,q=rgb(c);if(k==='walk'||k==='walkg'){gw.oy=KERB;const E=new Map;
   for(let i=0;i<ix.length;i+=3){const P=[0,1,2].map(e=>[v[ix[i+e]*2]/10,v[ix[i+e]*2+1]/10]);drape(gw,T,P,q,l,s);for(let e=0;e<3;e++){const a=ix[i+e],b=ix[i+(e+1)%3],r=b+'_'+a;E.has(r)?E.delete(r):E.set(a+'_'+b,[a,b])}
    const x0=Math.max(0,Math.floor(Math.min(P[0][0],P[1][0],P[2][0]))),x1=Math.min(S-1,Math.floor(Math.max(P[0][0],P[1][0],P[2][0]))),y0=Math.max(0,Math.floor(Math.min(P[0][1],P[1][1],P[2][1]))),y1=Math.min(S-1,Math.floor(Math.max(P[0][1],P[1][1],P[2][1])));for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++){const X=x+.5,Y=y+.5,f=(a,b)=>(b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]);if(f(P[0],P[1])>=0&&f(P[1],P[2])>=0&&f(P[2],P[0])>=0)wk[y*S+x]=1}if(++cnt%120===0)yield}
   const kc=rgb('#b9b5aa');for(const [a,b] of E.values()){const A=[v[a*2]/10,v[a*2+1]/10],B=[v[b*2]/10,v[b*2+1]/10];if(A[0]===B[0]&&(A[0]<=0||A[0]>=S)||A[1]===B[1]&&(A[1]<=0||A[1]>=S))continue;const L=Math.hypot(B[0]-A[0],B[1]-A[1]),n=Math.ceil(L/3);if(!L)continue;for(let i=0;i<n;i++){const P=t=>[ox+A[0]+(B[0]-A[0])*t,oz-A[1]-(B[1]-A[1])*t],p=P(i/n),r=P((i+1)/n),h=H(...p),j=H(...r);gw.quad([p[0],h-.2,p[1]],[r[0],j-.2,r[1]],[r[0],j,r[1]],[p[0],h,p[1]],'#b9b5aa',PLAST,L/n,.1)}}gw.oy=0;continue}""")
R(" if(g.n)keep(new THREE.Mesh(g.geo(),mGround),-90);yield;"," if(g.n)keep(new THREE.Mesh(g.geo(),mGround),-90);if(gw.n)keep(new THREE.Mesh(gw.geo(),mWalk));yield;")
R("const mCity=photo({}),","const KERB=.125,mWalk=photo({ground:1});\n// how far the paving stands above the ground here\nconst lift=(x,z)=>{const i=Math.floor(x/320),j=Math.floor(-z/320),T=TILES.get(i+'_'+j);return T&&T.wk&&T.wk[Math.min(319,Math.floor(-z-j*320))*320+Math.min(319,Math.floor(x-i*320))]?KERB:0};\nconst mCity=photo({}),")
R("'#bdb9ae',PLAST,2);continue}for(let u=0","'#c9c5ba',PLAST,2);continue}for(let u=0"); R("g.wall(x,y,X,Y,.17,-.1,.12,","g.wall(x,y,X,Y,.17,-.1,.142,"); R(",.18,-.1,.13,Math.floor",",.18,-.1,.15,Math.floor")
R("lie(M4,hx,hq,0,18,.09)","lie(M4,hx,hq,0,18,.17)")
R("setPosition(x,H(x,z)+.02,z);p.o.setMatrixAt(i,M4a)","setPosition(x,(w.h=w.h===undefined?H(x,z)+lift(x,z):w.h+(H(x,z)+lift(x,z)-w.h)*Math.min(1,dt*9))+.02,z);p.o.setMatrixAt(i,M4a)")
R("bl.setMatrixAt(nb++,lie(M4a,x,z,w.r,.95,.03,.8))","bl.setMatrixAt(nb++,lie(M4a,x,z,w.r,.95,.03+lift(x,z),.8))")
R("  const g=H(st.x,st.z);if(st.g===undefined","  const g=H(st.x,st.z)+(drone?0:lift(st.x,st.z));if(st.g===undefined")
# white stone, told from the warm kind by a touch of blue in its colour
R("if(abs(L-6.)<.5){float up=abs(","if(abs(L-7.)<.5&&vColor.b>vColor.r*1.02){float av0=dot(textureLod(aC,vec3(.5,.5,7.),9.).rgb,vec3(.333));q.rgb=vec3(.80,.785,.75)*mix(1.,dot(q.rgb,vec3(.333))/av0,.75);}if(abs(L-6.)<.5){float up=abs(")
# ---- faces of the towers: one drawing for a whole column, repeated floor by floor, as they are built
R("lev=sty===2,rnd=sty===1,","lev=sty===2,twr=sty===3||sty===4,nit=sty===6,rnd=sty===1,")
R("wallL=syn||lev||","wallL=twr||syn||lev||"); R("baseL=lev?STONE:","baseL=lev||twr?STONE:sty===5?PLAST:"); R("wc=wallL===STONE?'#ffffff':col","wc=twr?'#eef2ff':wallL===STONE?'#ffffff':sty===5?WHT[r()*4|0]:col")
R("const CREAM=[","const WHT=['#fbfaf7','#f6f4ef','#ffffff','#efece5'],PANEL=['#8b8780','#77787a','#a38c76','#5e6266'],CREAM=[")
R("  if(office){const L=R<.5","  if(nit){nitsba(g,gl,e,HB);continue}\n  if(office){const L=R<.5")
R("  if(lev){for(let y=.9;","  if(twr){tower(g,gl,e,e===front,fl,fh,HB,hi,sty,tw,r);continue}\n  if(lev){for(let y=.9;")
R(" const front=E.filter("," const tw=twr?{pc:pick(PANEL),dk:pick(['#4b4f54','#5b5e62','#3f4347']),rail:pick(['#a9bcc0','#b7c6c8','#9db0b3']),lay:r()*3|0,slab:'#f3f4f8'}:null;\n const front=E.filter(")
R("function block(g,gl,b,ox,oz,r,hi,signs,opt){",r"""function tower(g,gl,e,front,fl,fh,HB,hi,sty,K,r){const {a,l,t,n}=e;if(l<1.6)return;const at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>{const p=at(u-w/2,o),q=at(u+w/2,o);B.quad([p[0],y0,p[1]],[q[0],y0,q[1]],[q[0],y1,q[1]],[p[0],y1,p[1]],c,L,us,vs)};
 // the columns of this side: balconies B, wide windows with a panel beside them W, small ones S, a dark strip D
 let C=l<3.2?'S':l<5.2?(K.lay===1?'W':'S'):l<8.5?'BS':l<12?(K.lay?'BWS':'WDB'):l<17?(K.lay===2?'BWDWB':'BWSB'):l<24?'BWSDWB':'BWWSDSWWB';const wd={B:3.9,W:3.1,S:1.7,D:1.5};let W=0;for(const c of C)W+=wd[c];if(l>31){const k=Math.round(l/W);if(k>1){C=C.repeat(k);W*=k}}const q=l/W;let u0=0;
 for(const c of C){const w=wd[c]*q,u=u0+w/2;u0+=w;
  if(c==='D'){F(g,u,w*.92,.2,HB+.75,.03,K.dk,PLAST,w/3,HB/3);for(let s=1;s<fl;s++){const y=s*fh;F(gl,u,Math.min(1.1,w*.6),y+1,y+2.25,.05,'#1d262c',r()<.35?1:0)}continue}
  for(let s=0;s<fl;s++){const y=s*fh,lit=r()<.36?1:0;
   if(c==='B'&&s>0){const bw=Math.min(w*.94,5.2),d=s===fl-1?1.1:1.65;F(gl,u,bw*.78,y+.12,y+2.42,.04,'#1b242a',lit);if(hi)F(g,u-bw*.2,bw*.05,y+.12,y+2.42,.06,'#dfe2e4',WHITE);g.box(at(u,0),t,n,bw,d,y-.26,y+.08,K.slab,PLAST,3);
     F(g,u,bw-.06,y+.12,y+1.05,d+.012,K.rail,WHITE);{const p=at(u,d-.07);for(const k of [-1,1]){const x=at(u+k*(bw/2-.03),.0),z=at(u+k*(bw/2-.03),d-.04),A=k>0?z:x,B=k>0?x:z;g.quad([A[0],y+.12,A[1]],[B[0],y+.12,B[1]],[B[0],y+1.05,B[1]],[A[0],y+1.05,A[1]],K.rail,WHITE)}if(hi&&s<9)g.box(p,t,n,bw,.05,y+1.05,y+1.1,'#c9cdd0',WHITE,1,false)}
     if(r()<.22)F(g,u+bw*.24,bw*.26,y+.12,y+2.42,.09,r()<.5?'#d8d4ca':'#9fa3a5',SLAT,1.5,3);continue}
   if(s===0&&front&&c!=='S'&&Math.abs(u-l/2)<w){F(gl,u,w*.86,.1,2.8,.05,'#273238',.9);g.box(at(u,0),t,n,w+.8,2.2,2.95,3.2,K.dk,PLAST,3);continue}
   if(c==='S'){const y0=y+1.15,y1=y+2.2,ww=.75;F(gl,u,ww,y0,y1,.04,'#1f292f',lit);F(g,u,ww+.14,y0-.07,y1+.07,.02,'#5a5e62',WHITE);continue}
   const y0=y+1,y1=y+2.25,ww=w*.46;F(g,u,w*.9,y0-.06,y1+.06,.02,K.pc,PLAST,w/3,.4);F(gl,u-w*.18,ww,y0,y1,.04,'#1f292f',lit);if(hi)F(g,u-w*.18,.05,y0,y1,.055,'#3c4146',WHITE);if(r()<.45){const h=r()<.5?.55:1;F(g,u-w*.18,ww,y1-(y1-y0)*h,y1,.06,'#c4c3be',SLAT,ww/.8,1.4*h)}}}
 // stone courses every two floors, and the pale band of the roof storey
 if(hi)for(let s=1;s<fl;s+=1)g.box([e.m[0],e.m[1]],t,n,l,.015,s*fh-.02,s*fh+.02,'#c9cbd2',PLAST,3,false)}
// Nitsba Center: silver bands, a dark curtain wall, shops under a ring canopy
function nitsba(g,gl,e,HB){const {a,b,l,t,n}=e,at=(u,o)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u0,u1,y0,y1,o,c,L,q=1,v=1)=>{const p=at(u0,o),z=at(u1,o);B.quad([p[0],y0,p[1]],[z[0],y0,z[1]],[z[0],y1,z[1]],[p[0],y1,p[1]],c,L,q,v)},T=16.6,k=Math.max(1,Math.round(l/2.4));
 F(g,0,l,0,T,0,'#c9ced4',PLAST,l/3,4);const rows=[[.3,3.9,.7,.9],[6.4,8.6,.12,0],[9.9,12.6,.25,0],[12.6,15.3,.25,0]];for(const [y0,y1,,lit] of rows)for(let i=0;i<k;i++){const u0=l*i/k+.05,u1=l*(i+1)/k-.05,x=Math.abs(Math.sin(a[0]*3+i*7.7+y0));F(gl,u0,u1,y0,y1,.06,['#1b2c3b','#22384a','#17242f'][x*3|0],lit||(x>.75?1:0))}
 for(const [y0,y1,d] of [[4.2,6.1,.3],[8.8,9.8,.45],[15.4,17.2,.55]])g.box([e.m[0],e.m[1]],t,n,l+d*.7,d,y0,y1,'#d3d7dc',WHITE,1,false);
 if(l>3)g.box([e.m[0],e.m[1]],t,n,l+2,3.1,4.35,4.55,'#e6e9ec',SLAT,1.2,false)}
function block(g,gl,b,ox,oz,r,hi,signs,opt){""")
# ---------- roundabouts sit with their outer ring flush; the one below Lev Tal carries the violin, the spiral mast and the ring of keys
R("so=j===rows-1&&big&&!k,","so=k?j===0||j===1&&i%3===0:j===rows-1&&big,")
R("if(k===1){const N=34,a0=.35,a1=5.95,ra=R2*.42,rb=R2*.80,","if(k===1){violin(g,x,z,R2);const N=42,a0=0,a1=6.2832,ra=R2*.54,rb=R2*.80,")
R("key(a+s*.05,a+s*.95,ra,rb,.2,'#e9dfc8')","key(a+s*.05,a+s*.95,ra,rb,.07,'#dccfb4')"); R("ra+(rb-ra)*.62,.36,'#2a2623')","ra+(rb-ra)*.62,.15,'#2e2a27')")
R("const add=(T,m,ro)=>{if(ro",r"""function violin(g,x,z,R2){const y0=H(x,z)+.95,q=(a,b,c)=>[x+a,y0+b,z+c],pipe=(A,B,w,c)=>{const d=B.map((v,i)=>v-A[i]),l=Math.hypot(...d)||1,u=Math.abs(d[1])/l>.8?[1,0,0]:[0,1,0],X=(p,r)=>[p[1]*r[2]-p[2]*r[1],p[2]*r[0]-p[0]*r[2],p[0]*r[1]-p[1]*r[0]],N=v=>{const m=Math.hypot(...v)||1;return v.map(e=>e/m)},P=N(X(d,u)),Q=N(X(d,P)),n=8,f=(E,i)=>{const a=i/n*6.2832;return E.map((v,k)=>v+(P[k]*Math.cos(a)+Q[k]*Math.sin(a))*w)};for(let i=0;i<n;i++)g.quad(f(A,i),f(A,i+1),f(B,i+1),f(B,i),c,WHITE);for(let i=1;i<n-1;i++)g.tri(f(B,0),f(B,i),f(B,i+1),c,WHITE,[0,0],[1,0],[1,1])};
 pipe(q(0,-.5,0),q(0,7.9,0),.085,'#c4c4bf');pipe(q(0,7.85,0),q(0,8.1,0),.16,'#d6d6d2');
 for(let i=0;i<34;i++){const f=i/33,a=f*6.6+.6,h=3.5+f*4.4,o=1.12;pipe(q(0,h-.25,0),q(Math.cos(a)*o,h,Math.sin(a)*o),.018,'#9ba1a4');pipe(q(Math.cos(a)*o,h-.28,Math.sin(a)*o),q(Math.cos(a)*o,h+.05,Math.sin(a)*o),.06,'#9aa3ad');pipe(q(Math.cos(a)*o,h+.05,Math.sin(a)*o),q(Math.cos(a)*o,h+.34,Math.sin(a)*o),.058,'#f4f5f6')}
 // the body: a long neck widening to the bout, one steel plate leaning on two posts
 {const W=[[0,.24],[.12,.25],[.26,.29],[.38,.36],[.48,.47],[.56,.60],[.66,.72],[.78,.78],[.88,.74],[.95,.60],[1,.40]],D=[-.27,-.58,-.71],L=4.3,A=[.85,2.6,1.9],l=Math.hypot(...D),d=D.map(v=>v/l),s=[-d[2],0,d[0]],m=Math.hypot(...s),S1=s.map(v=>v/m),n=[S1[1]*d[2]-S1[2]*d[1],S1[2]*d[0]-S1[0]*d[2],S1[0]*d[1]-S1[1]*d[0]],sg=n[1]<0?-1:1,P=([t,w],e,h)=>q(...A.map((v,k)=>v+d[k]*L*t+S1[k]*w*e+n[k]*sg*h)),c='#7f878d';for(let i=0;i+1<W.length;i++){const p=W[i],r=W[i+1],Q4=(a,b,c1,d1)=>{g.quad(a,b,c1,d1,c,SLAT,.8,.5);g.quad(d1,c1,b,a,c,SLAT,.8,.5)};Q4(P(p,-1,.06),P(p,1,.06),P(r,1,.06),P(r,-1,.06));Q4(P(p,1,-.06),P(p,1,.06),P(r,1,.06),P(r,1,-.06));Q4(P(p,-1,-.06),P(p,-1,.06),P(r,-1,.06),P(r,-1,-.06))}
  const t0=P([.1,0],0,-.06),t1=P([.86,0],0,-.06);pipe([t0[0],y0-.6,t0[2]],t0,.05,'#5d6469');pipe([t1[0],y0-.6,t1[2]],t1,.06,'#5d6469')}
 for(let i=0;i<70;i++){const a=i*2.4,o=.35+((i*13)%17)/17*1.5,p=[x+Math.cos(a)*o+1.1,z+Math.sin(a)*o+.9],h=.12+((i*37)%10)/40,f=i%3===0,w=f?.09:.24;g.oy=H(p[0],p[1]);g.box(p,[Math.cos(a),Math.sin(a)],[-Math.sin(a),Math.cos(a)],w,w,f?.92+h:.8,f?1.0+h:.9+h,f?['#c8325c','#d85a7c'][i%2]:'#7d9a58',f?PLAST:HEDGE,.6);g.oy=0}}
const add=(T,m,ro)=>{if(ro""")

R("e.c<3&&Math.hypot(e.mx-st.x,e.mz-st.z)<130","e.c<3&&!(e.rb??=(CITY.rb||[]).some(([x,y,r])=>Math.hypot(e.mx-x,e.mz+y)<r+6))&&Math.hypot(e.mx-st.x,e.mz-st.z)<130")
# schools of the new quarters: white, with coloured panels under some of the windows
R("sty===5?WHT[r()*4|0]:col","sty===5||sty===7?WHT[r()*4|0]:col")
R("  if(shed||l<2.2)continue;\n","  if(shed||l<2.2)continue;if(sty===7){const ac=['#c9774a','#a9bd62','#7fa8c6','#dcb455'][Math.floor(R*4)],k=Math.max(1,Math.floor(l/3.3)),w=l/k;for(let i=0;i<k;i++)if((i+(l*3|0))%4===1)for(let s=0;s<fl;s++)g.box([a[0]+t[0]*(i+.5)*w,a[1]+t[1]*(i+.5)*w],t,n,w*.86,.05,s*fh+.08,s*fh+.93,ac,PLAST,2,false)}\n")
