# ---------- 2.5: every tower wears the face it has in the drone photographs
R("walkg:[BRICKS,'#c3c7cf',2.0],","walkg:[BRICKS,'#c3c7cf',2.0],laneb:[BRICKS,'#d99a84',2.1],")
R("*mix(1.,dot(q.rgb,vec3(.333))/av0,.75);}","*mix(1.,dot(q.rgb,vec3(.333))/av0,.75);}else if(abs(L-7.)<.5&&vColor.g>vColor.r*1.02){float av0=dot(textureLod(aC,vec3(.5,.5,7.),9.).rgb,vec3(.333));q.rgb=vec3(.80,.755,.68)*vColor.g/vColor.rgb*mix(1.,dot(q.rgb,vec3(.333))/av0,.8);}")
R("twr=sty===3||sty===4,","twr=!!TS[sty],"); R("[b[0],fl,P,b[3],o.main?b[4]:null,b[7]]","[b[0],fl,P,b[3],o.main?b[4]:null,b[7],b[8]]"); R("const [ty,fl,raw,fr,name,sty]=b,pick=","const [ty,fl,raw,fr,name,sty,spec]=b,pick=")
R("wallL=twr||syn||lev||","wallL=opt.pent?PLAST:twr||syn||lev||sty===7||"); R("baseL=lev||twr?STONE:","baseL=opt.pent?PLAST:lev||twr||sty===7?STONE:")
R("wc=twr?'#eef2ff':wallL===STONE?","wc=opt.pent?opt.pent:twr?TS[sty].w:sty===7?(spec===2||spec===5||spec===6||!spec?'#dcebd6':'#eef2ff'):wallL===STONE?")
R("const tw=twr?{pc:pick(PANEL),dk:pick(['#4b4f54','#5b5e62','#3f4347']),rail:pick(['#a9bcc0','#b7c6c8','#9db0b3']),lay:r()*3|0,slab:'#f3f4f8'}:null;","const tw=twr?{...TS[sty],pent:opt.pent,h0:F0-low}:null;")
R("tower(g,gl,e,e===front,fl,fh,HB,hi,sty,tw,r)","tower(g,gl,e,e===front,fl,fh,HB,hi,tw,r)")
a=s.index("function tower(g,gl,e,front,fl,fh,HB,hi,sty,K,r){"); b=s.index("// Nitsba Center: silver bands",a)
s=s[:a]+r"""// B balcony, W wide window with a panel beside it, S small square window, s blank margin, D dark recess with windows, L louvre strip
const cW='#eef2ff',cC='#dcebd6',TS={3:{w:cW,p:'#8b8780',d:'#5b5e62',r:'#a9bcc0',F:['s','S','SB','BWDB','BWSDWB']},
 4:{w:cW,p:'#a9abac',d:'#8c9195',r:'#a3b7bb',b:'#82878b',F:['s','S','WS','sWBs','sWBDWBs']},
 8:{w:cC,p:'#94735a',d:'#8f9296',r:'#a9bcc0',band:'#a27a5c',F:['s','W','WB','sWBBs','sWsBBBWs']},
 9:{w:cW,p:'#74787c',d:'#5a5f64',solid:'#f3f1ec',band:'#e9e4da',F:['s','S','BD','BDB','BDSDB']},
 10:{w:cW,p:'#6f7377',d:'#5f6468',r:'#8d9a9c',pent:'#6a6e72',awn:1,F:['s','S','SS','SBDS','SSBDBSS']},
 11:{w:cC,p:'#8f8c86',d:'#55585c',r:'#a9bcc0',F:['s','S','SDS','sDSDSB','BsDSDsDSB']},
 12:{w:cW,p:'#5e6367',d:'#4e5358',r:'#8fa0a4',band:'#565b60',F:['D','DS','BD','DBWB','DBWDBWD']},
 13:{w:'#d9ead0',p:'#a39a88',d:'#8d8474',r:'#b3b8b0',F:['s','S','SS','SBS','SSBBSS']},
 14:{w:cW,p:'#9aa0a4',d:'#a79e90',r:'#c3cccf',b:'#33403f',F:['s','S','sSLSs','sSLSs','SSBBBSS']},
 15:{w:cW,p:'#9a9791',d:'#b5aa98',r:'#a9b4b6',F:['s','S','SB','SBWS','SWBSBWS']},
 16:{w:cC,p:'#8f8c86',d:'#8c8f90',r:'#a9bcc0',F:['s','S','SB','SDBS','sSDBBBDSs']}};
function tower(g,gl,e,front,fl,fh,HB,hi,K,r){const {a,l,t,n}=e;if(l<1.6)return;const at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>{const p=at(u-w/2,o),q=at(u+w/2,o);B.quad([p[0],y0,p[1]],[q[0],y0,q[1]],[q[0],y1,q[1]],[p[0],y1,p[1]],c,L,us,vs)},GC=['#1b242a','#1f2a31','#222f37'];
 if(K.pent){const k=Math.max(1,Math.round(l/3.4));for(let i=0;i<k;i++)if(l>3)F(gl,(i+.5)*l/k,l/k*.72,.25,2.45,.04,GC[i%3],r()<.4?1:0);g.box([e.m[0],e.m[1]],t,n,l+.8,1.1,2.75,2.95,'#d9d6cf',WHITE,1);return}
 let C=l<3.2?K.F[0]:l<6?K.F[1]:l<10.5?K.F[2]:l<18?K.F[3]:K.F[4];const wd={B:4,W:3.3,S:2.1,s:1.3,D:1.9,L:2.6};let W=0;for(const c of C)W+=wd[c];if(l>30){const k=Math.round(l/W);if(k>1){C=C.repeat(k);W*=k}}const q=l/W;let u0=0;
 if(K.b)F(g,l/2,l,-.05,fh*.96,.025,K.b,PLAST,l/3,1);if(K.band)g.box([e.m[0],e.m[1]],t,n,l,.05,HB-1.5,HB-.35,K.band,PLAST,3,false);
 for(const c of C){const w=wd[c]*q,u=u0+w/2;u0+=w;if(c==='s')continue;
  if(c==='L'){F(g,u,w*.7,fh,HB+.2,.03,K.d,SLAT,1,HB/1.2);continue}
  if(c==='D'){F(g,u,w*.94,.2,HB+.55,.035,K.d,PLAST,w/3,HB/3);for(let s=1;s<fl;s++){const y=s*fh;F(gl,u,Math.min(1.15,w*.6),y+.95,y+2.25,.055,GC[s%3],r()<.35?1:0)}continue}
  for(let s=0;s<fl;s++){const y=s*fh,lit=r()<.36?1:0;
   if(c==='B'&&s>0){const bw=Math.min(w*.95,6.4),d=1.6;F(gl,u,bw*.8,y+.12,y+2.42,.045,GC[s%3],lit);if(hi)F(g,u-bw*.2,bw*.05,y+.12,y+2.42,.06,'#dfe2e4',WHITE);
     if(K.solid)g.box(at(u,0),t,n,bw,d,y-.24,y+.92,K.solid,PLAST,3);else{g.box(at(u,0),t,n,bw,d,y-.26,y+.08,'#f3f4f8',PLAST,3);F(g,u,bw-.06,y+.12,y+1.05,d+.012,K.r,WHITE);for(const k of [-1,1]){const x=at(u+k*(bw/2-.03),0),z=at(u+k*(bw/2-.03),d-.04),A=k>0?z:x,B=k>0?x:z;g.quad([A[0],y+.12,A[1]],[B[0],y+.12,B[1]],[B[0],y+1.05,B[1]],[A[0],y+1.05,A[1]],K.r,WHITE)}if(hi&&s<9)g.box(at(u,d-.07),t,n,bw,.05,y+1.05,y+1.1,'#c9cdd0',WHITE,1,false)}
     if(r()<.2)F(g,u+bw*.24,bw*.26,y+.12,y+2.42,.09,r()<.5?'#d8d4ca':'#9fa3a5',SLAT,1.5,3);if(K.awn&&hi&&r()<.3)g.quad([...at(u-bw*.45,d+.5)].toSpliced(1,0,y+2.15),[...at(u+bw*.45,d+.5)].toSpliced(1,0,y+2.15),[...at(u+bw*.45,.1)].toSpliced(1,0,y+2.75),[...at(u-bw*.45,.1)].toSpliced(1,0,y+2.75),'#c4b79c',PLAST,2,1);continue}
   if(s===0&&front&&c!=='S'&&Math.abs(u-l/2)<w){F(gl,u,w*.86,.1,2.8,.05,'#273238',.9);g.box(at(u,0),t,n,w+.8,2.2,2.95,3.2,K.d,PLAST,3);continue}
   if(c==='S'){const y0=y+1.1,y1=y+2.2,ww=1.05;F(g,u,ww+.12,y0-.06,y1+.06,.02,'#5a5e62',WHITE);F(gl,u,ww,y0,y1,.04,GC[s%3],lit);if(r()<.35)F(g,u,ww,y1-(y1-y0)*.6,y1,.055,'#8f9294',SLAT,1.2,.8);continue}
   const y0=y+1.02,y1=y+2.2;F(g,u,w*.88,y0-.05,y1+.05,.02,K.p,PLAST,w/3,.4);F(gl,u-w*.17,w*.46,y0,y1,.04,GC[s%3],lit);if(hi)F(g,u-w*.17,.05,y0,y1,.055,'#3c4146',WHITE);if(r()<.4){const h=r()<.5?.55:1;F(g,u-w*.17,w*.46,y1-(y1-y0)*h,y1,.06,'#b4b4b0',SLAT,w*.6,1.4*h)}}}
 if(hi)for(let s=1;s<fl;s+=2)g.box([e.m[0],e.m[1]],t,n,l,.012,s*fh-.015,s*fh+.015,'#c2c5cc',PLAST,3,false)}
"""+s[b:]
# schools: only colours that were seen on the building itself
i=s.index("if(sty===7){const ac="); j=s.index("\n",i)
s=s[:i]+r"""if(sty===7){const Bx=(u,w,y0,y1,c,d=.05)=>g.box([a[0]+t[0]*u,a[1]+t[1]*u],t,n,w,d,y0,y1,c,PLAST,2,false),k=Math.max(1,Math.floor(l/3.3)),w=l/k;
   if(spec===2&&l>6)for(let i=0;i<k;i++)for(let s=0;s<fl;s++)Bx((i+.5)*w,w*.84,s*fh+.04,s*fh+.94,['#dd9449','#d9b04a','#8ba653','#dd9449'][((i/3|0)+s)%4]);
   if(spec===1&&l>6)for(let i=0;i<k;i++)if(i%3===1)Bx((i+.5)*w,w*.9,fh-.7,fh+.95,'#c9774a');
   if(spec===3&&l>30){for(const [f,c] of [[.10,'#b7cb78'],[.46,'#8eafc6'],[.80,'#e0d893']]){const q=l*.135;g.box([a[0]+t[0]*l*f,a[1]+t[1]*l*f],t,n,q,.9,0,HB+.7,c,PLAST,3,false);for(let s=0;s<fl;s++){const p=[a[0]+t[0]*l*f+n[0]*.93,a[1]+t[1]*l*f+n[1]*.93],h=q*.38;gl.quad([p[0]-t[0]*h,s*fh+.7,p[1]-t[1]*h],[p[0]+t[0]*h,s*fh+.7,p[1]+t[1]*h],[p[0]+t[0]*h,s*fh+3,p[1]+t[1]*h],[p[0]-t[0]*h,s*fh+3,p[1]-t[1]*h],'#24323a',r()<.4?1:0)}}}
   if(spec===4&&l>25){Bx(l*.14,1.5,.1,HB-.6,'#c4902f',.12);Bx(l*.42,l*.16,.1,fh*2.6,'#c4902f',.1);Bx(l*.9,l*.09,fh*3.2,fh*4.8,'#c4902f',.1)}
   if(spec===6&&l>8)Bx(l/2,l*.9,2.55,3.1,'#e2bd4c',1.6)}"""+s[j:]
# penthouse set back on the ring-road blocks; the one-slope tiled roof of Neve Afek
R(" one(P,b[1],{main:1,tile:b[5]===1,rr:b[6],ox,oz})}",r""" const K=TS[b[7]];if(K&&K.pent&&b[1]>4){let x=0,z=0;for(const p of P){x+=p[0]/P.length;z+=p[1]/P.length}one(P,b[1]-1,{main:1,tile:false});one(P.map(p=>[x+(p[0]-x)*.76,z+(p[1]-z)*.76]),1,{wing:1,tile:false,pent:K.pent,F0:top-.12+(b[1]-1)*3.05+.05,low:top+(b[1]-1)*3.05});return}
 if(b[7]===20){one(P,1,{wing:1,tile:false});g.oy=top-.12;const [A,B,C,D]=P,mx=(p,q,k)=>[p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k],L=Math.hypot(C[0]-B[0],C[1]-B[1]),W=Math.hypot(B[0]-A[0],B[1]-A[1]),y0=3.25,y1=6.55,o=.55/L,sd=.3/W,V=(p,y)=>[p[0],y,p[1]],a0=mx(A,D,-o),b0=mx(B,C,-o),q0=mx(a0,b0,-sd),q1=mx(b0,a0,-sd),q2=mx(C,D,-sd),q3=mx(D,C,-sd),yl=y0-(y1-y0)*o,col=['#ffffff','#f3e6dc','#ffe2d0'][seed%3],T=2.6,up=(a,b,c,d,co,l,w=1,h=1)=>{const nz=(b[2]-a[2])*(c[0]-a[0])-(b[0]-a[0])*(c[2]-a[2]);nz>0?g.quad(a,b,c,d,co,l,w,h):g.quad(b,a,d,c,co,l,w,h)},sl=Math.hypot(L,y1-y0);
  up(V(q0,yl+.16),V(q1,yl+.16),V(q2,y1+.16),V(q3,y1+.16),col,ROOF,W/T,sl/T);{const dn=(a,b,c,d)=>{const nz=(b[2]-a[2])*(c[0]-a[0])-(b[0]-a[0])*(c[2]-a[2]);nz<0?g.quad(a,b,c,d,'#d8c9ae',PLAST):g.quad(b,a,d,c,'#d8c9ae',PLAST)};dn(V(q0,yl),V(q1,yl),V(q2,y1),V(q3,y1))}
  for(const [p,q,h] of [[A,D,1],[B,C,1]])for(const k of [0,1]){const x=[V(p,3.2),V(q,3.2),V(q,y1)];k?g.tri(x[0],x[1],x[2],'#efe2c6',PLAST,[0,0],[L/3,0],[L/3,1]):g.tri(x[1],x[0],x[2],'#efe2c6',PLAST,[0,0],[L/3,0],[0,1])}
  for(const [p,q,yp,yq] of [[q0,q1,yl,yl],[q0,q3,yl,y1],[q1,q2,yl,y1]])for(const k of [0,1]){const x=[V(p,yp),V(q,yq),V(q,yq+.17),V(p,yp+.17)];k?g.quad(...x,'#b5583a'):g.quad(x[1],x[0],x[3],x[2],'#b5583a')}g.oy=0;return}
 one(P,b[1],{main:1,tile:b[5]===1,rr:b[6],ox,oz})}""")
