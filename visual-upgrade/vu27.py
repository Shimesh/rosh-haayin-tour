# 8.7: complex E of Psagot Afek (Guy & Doron Levy): white stone houses with a tall middle, lower wings with roof terraces, framed pairs of balconies
_K("const cW='#eef2ff',",r"""function levy(g,gl,e,fl,fh,HB,hi,K,r){const {a,l,t,n}=e,V=K.lv,at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>{const p=at(u-w/2,o),q=at(u+w/2,o);B.quad([p[0],y0,p[1]],[q[0],y0,q[1]],[q[0],y1,q[1]],[p[0],y1,p[1]],c,L,us,vs)},B=(u,o,w,d,y0,y1,c=cS,L=STONE,s=1.75)=>g.box(at(u,o),t,n,w,d,y0,y1,c,L,s,false),cS='#f4f6fb',GC=['#1b242a','#1f2a31','#222f37'],
 W=(u,w,s,h=1.25)=>{const y=s*fh+1.02;F(g,u,w+.16,y-.07,y+h+.08,.02,'#8f979b',WHITE);F(gl,u,w,y,y+h,.04,GC[(s*5+(u*3|0))%3],r()<.34?1:0);if(hi){B(u,0,w+.3,.13,y-.14,y-.06,'#eceae4');if(w>1)F(g,u,.05,y,y+h,.055,'#dfe2e4',WHITE);if(r()<.3)F(g,u,w,y+h*.45,y+h,.06,'#c9cbca',SLAT,w,.8)}};
 if((e.m[0]-V.x)*n[0]+(e.m[1]-V.z)*n[1]<0)return;
 if(V.k==='w'){if(l<6)for(let s=0;s<fl;s++)W(l/2,1.35,s);else for(let s=0;s<fl;s++){W(l*.2,.75,s,1);W(l*.5,1.35,s);W(l*.82,.75,s,1)}if(l<6){B(l/2,0,l,.45,HB-.5,HB+.82);B(V.o(e)?l-.3:.3,0,.6,.45,0,HB-.4)}return}
 if(V.k==='t'){const k=Math.max(1,Math.round(l/4.6));if(l>17)return;for(let i=0;i<k;i++){const u=(i+.5)*l/k;F(g,u,l/k*.7+.14,.1,2.5,.02,'#8f979b',WHITE);F(gl,u,l/k*.7,.15,2.42,.04,GC[i%3],r()<.5?1:0);if(hi)F(g,u,.06,.15,2.42,.055,'#dfe2e4',WHITE)}return}
 if(l>18){for(let s=0;s<fl;s++){W(1.7,.8,s,1);W(l-1.7,.8,s,1);if(s===V.wf){F(g,l/2,2.9,s*fh+.1,s*fh+2.5,.02,'#8f979b',WHITE);F(gl,l/2,2.75,s*fh+.15,s*fh+2.42,.04,GC[1],r()<.5?1:0)}else if(s>V.wf){W(l*.36,1.3,s);W(l*.64,.8,s,1)}}return}
 const m=.9+(l-4.1)/2,top=V.k==='m'?fl-1:fl,Dp=1.7,door=e.d>-10.5;
 for(let s=0;s<fl;s++){const y=s*fh;W(l-1.85,1.35,s);if(s>=top){W(2.4,1.9,s);W(5.4,.9,s);W(8,.9,s);W(10.8,1.9,s);continue}
  for(const [p,q] of [[.8,m-.17],[m+.17,l-3.15]]){const w=q-p,c=(p+q)/2,f=q>m+1?1:-1,lit=r()<.36?1:0;
   if(s||!door){F(g,c-f*w*.2,w*.52+.12,y+.1,y+2.5,.02,'#8f979b',WHITE);F(gl,c-f*w*.2,w*.52,y+.14,y+2.44,.04,GC[(s+f+1)%3],lit);if(hi)F(g,c-f*w*.2,.06,y+.14,y+2.44,.055,'#dfe2e4',WHITE);F(g,c+f*w*.3,w*.26+.12,y+.95,y+2.5,.02,'#8f979b',WHITE);F(gl,c+f*w*.3,w*.26,y+1,y+2.44,.04,GC[s%3],r()<.3?1:0);if(r()<.2)F(g,c-f*w*.33,w*.26,y+.14,y+2.44,.07,'#d3d4d0',SLAT,1.2,2.4)}
   if(!s)continue;B(c,0,w,Dp,y-.3,y+.1,'#f7f8fb',PLAST,3);F(g,c,w-.08,y+.14,y+1.06,Dp-.05,K.r,WHITE);
   for(const k of [-1,1]){const x=at(c+k*(w/2-.04),0),z=at(c+k*(w/2-.04),Dp-.06),A=k>0?z:x,Z=k>0?x:z;g.quad([A[0],y+.14,A[1]],[Z[0],y+.14,Z[1]],[Z[0],y+1.06,Z[1]],[A[0],y+1.06,A[1]],K.r,WHITE)}
   if(hi&&s<9)B(c,Dp-.08,w-.06,.05,y+1.06,y+1.11,'#eef0f1',WHITE,1);if(r()<.34){const pw=.7+r()*1.1,pu=c+(r()-.5)*(w-pw-.4);B(pu,Dp-.42,pw,.52,y+.72,y+1.3+r()*.25,['#d6e6b8','#c4d8a4','#e2efc8'][r()*3|0],HEDGE,1.2);if(r()<.4)B(pu,Dp-.02,pw*.7,.12,y+.25,y+1,'#d6e6b8',HEDGE,1.2)}}}
 if(door){F(g,m,5.6,0,2.75,.02,'#5d6468',WHITE);F(gl,m,5.4,.08,2.68,.04,'#273238',.9);for(const k of [-1.35,0,1.35])F(g,m+k,.07,.08,2.68,.055,'#dfe2e4',WHITE)}
 B(m,0,.34,Dp-.1,door?fh-.3:0,top*fh+(V.k==='m'?-.3:.3));
 if(V.k==='c'){const y0=V.wf*fh-.35;for(const u of [.36,l-.36])B(u,0,.72,Dp+.12,y0,HB+.8);B(l/2,0,l-1.44,Dp+.12,HB-.42,HB+.8);B(l-1.95,0,2.4,.4,y0,y0+.45)}
 else B(l/2,0,l,.35,HB-.35,HB+.2)}
// the white slatted pergola and the plants of a roof terrace: rectangle u0..u1, v0..v1 in the frame of the house
function levyT(g,Q,t,d,u0,u1,v0,v1,y,hi,r){const c=(u,v,w,D,y0,y1,k,L,s)=>{const p=Q(u,v-D/2);g.box(p,t,d,w,D,y0,y1,k,L,s,false)},m=(u0+u1)/2,z=(v0+v1)/2,w=u1-u0,D=v1-v0,H2=y+2.62;for(const v of [v0+.12,v1-.12])c(m,v,w,.12,H2-.2,H2,'#f4f5f7',WHITE,1);const k=Math.max(3,Math.round(D/(hi?.42:.8)));if(D>w)for(let i=1;i<k;i++)c(m,v0+D*i/k,w,hi?.09:.16,H2-.16,H2,'#f4f5f7',WHITE,1);else{const q=Math.max(3,Math.round(w/(hi?.42:.8)));for(let i=1;i<q;i++)c(u0+w*i/q,z,hi?.09:.16,D,H2-.16,H2,'#f4f5f7',WHITE,1)}}
function levyH(g,gl,b,P,ox,oz,top,low,seed,hi,signs){const N=P.length,q=rng(seed+91);let E=null;for(let i=0;i<N&&!E;i++){const a=P[i],c=P[(i+1)%N],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l>15.4&&l<17.5)E=[a,c,l]}if(!E)return false;
 let x=0,z=0;for(const p of P){x+=p[0]/N;z+=p[1]/N}const [a,c,l]=E,t=[(c[0]-a[0])/l,(c[1]-a[1])/l];let d=[-t[1],t[0]];if((x-a[0])*d[0]+(z-a[1])*d[1]<0)d=[-d[0],-d[1]];const Q=(u,v)=>[a[0]+t[0]*u+d[0]*v,a[1]+t[1]*u+d[1]*v],uv=P.map(p=>[(p[0]-a[0])*t[0]+(p[1]-a[1])*t[1],(p[0]-a[0])*d[0]+(p[1]-a[1])*d[1]]),lo=Math.min(...uv.map(p=>p[0])),up=Math.max(...uv.map(p=>p[0])),dp=Math.max(...uv.map(p=>p[1])),v0=Math.min(...uv.filter(p=>p[0]<lo+.5).map(p=>p[1])),v1=Math.max(...uv.filter(p=>p[0]<lo+.5).map(p=>p[1]));
 const fl=b[1],small=fl<9,wf=small?fl-2:Math.round(fl*.64),fh=3.05,F0=top-.12,R4=(u0,u1,a0,a1)=>[Q(u0,a0),Q(u1,a0),Q(u1,a1),Q(u0,a1)],C=Q(l/2,dp/2);
 const one=(P,f,o)=>block(g,gl,['apt',f,P,b[3],o.main?b[4]:null,17,null],ox,oz,rng(seed+(o.sd||0)),hi,signs,{F0,low,tile:false,...o});
 one(R4(0,l,0,dp),small?fl-1:fl,{main:1,bare:small,lv:{k:small?'m':'c',wf,x:C[0],z:C[1]}});
 for(const [p,s,k] of [[lo,.06,1],[l-.06,up,2]])one(R4(p,s,v0,v1),wf,{wing:1,bare:1,sd:k,lv:{k:'w',x:C[0],z:C[1],o:e=>{const f=[(e.a[0]-C[0])*t[0]+(e.a[1]-C[1])*t[1],(e.b[0]-C[0])*t[0]+(e.b[1]-C[1])*t[1]];return Math.abs(f[1])>Math.abs(f[0])}}});
 if(small)one(R4(1.2,l-1.2,2.3,dp-2.3),1,{wing:1,F0:F0+(fl-1)*fh+.05,low:F0+(fl-1)*fh,lv:{k:'t',x:C[0],z:C[1]}});
 g.oy=F0;const y=wf*fh+.35,G=(u,v,w,D,h)=>g.box(Q(u,v-D/2),t,d,w,D,y+.3,y+h,['#d6e6b8','#c4d8a4','#e2efc8'][q()*3|0],HEDGE,1.2,false);
 for(const [p,s,o] of [[lo,0,-1],[l,up,1]]){const w=s-p;levyT(g,Q,t,d,o<0?p+w*.35:p,o<0?s:s-w*.35,dp/2-2.6,dp/2+2.6,y,hi,q);for(let i=0;i<4;i++)if(q()<.8)G(o<0?p+.55:s-.55,v0+1.4+i*(v1-v0-2.8)/3,.5,.9+q()*1.3,1+q()*.7);if(q()<.7)G((p+s)/2,v0+.6,w*.5,.5,1.2)}
 if(small){const y2=(fl-1)*fh+.35;for(const [A,Z] of [[.45,2.3],[dp-2.3,dp-.45]])levyT(g,Q,t,d,1.6,l-1.6,A,Z,y2,hi,q)}
 g.oy=gl.oy=0;return true}
const cW='#eef2ff',""")
_K("TS={3:{w:cW,p:'#8b8780'","TS={17:{w:'#f4f6fb',p:'#8f979b',d:'#8f979b',r:'#b9c9cd',F:[]},3:{w:cW,p:'#8b8780'")
_K("if(l<1.6)return;const at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>","if(l<1.6)return;if(K.lv){levy(g,gl,e,fl,fh,HB,hi,K,r);return}const at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>")
_K("{...TS[sty],pent:opt.pent,h0:F0-low}","{...TS[sty],pent:opt.pent,lv:opt.lv,h0:F0-low}")
_K("else if((office||pub||apt)&&!lev)for(","else if((office||pub||apt)&&!lev&&!opt.bare)for(")
_K("if(hi&&!tiled&&!rr&&(house||apt)&&P.length>3)roofStuff","if(hi&&!tiled&&!rr&&!opt.bare&&(house||apt)&&P.length>3)roofStuff")
_K("if(!tiled&&!rr&&!(sty===7&&(spec===17","if(!tiled&&!rr&&!opt.bare&&!(sty===7&&(spec===17")
_K(" const K=TS[b[7]];if(K&&K.pent&&b[1]>4){"," if((b[7]===3||b[7]===15)&&b[0]==='apt'&&P.length===12&&ox>=1600&&oz>=1280&&levyH(g,gl,b,P,ox,oz,top,low,seed,hi,signs))return;\n const K=TS[b[7]];if(K&&K.pent&&b[1]>4){")
_K("if((house&&opt.main)||apt){const N=apt?4:1","if((house&&opt.main)||apt&&!opt.bare){const N=apt?4:1")
# the Shabiro houses between Haim Herzog and Shabazi: ground floor and four more, balconies with dark rails, a corner terrace under a pergola on the top floor
_K("function levyH(",r"""function bouT(g,gl,e,fl,fh,HB,hi,K,r){const {a,l,t,n}=e,V=K.lv,at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>{const p=at(u-w/2,o),q=at(u+w/2,o);B.quad([p[0],y0,p[1]],[q[0],y0,q[1]],[q[0],y1,q[1]],[p[0],y1,p[1]],c,L,us,vs)},GC=['#1b242a','#1f2a31','#222f37'],DK='#3b4045',
 W=(u,w,s,h=1.25)=>{const y=s*fh+1.02;F(g,u,w+.14,y-.07,y+h+.07,.02,'#6d7377',WHITE);F(gl,u,w,y,y+h,.04,GC[(s*5+(u*3|0))%3],r()<.34?1:0);if(hi){if(w>1)F(g,u,.05,y,y+h,.055,'#8a9094',WHITE);if(r()<.28)F(g,u,w,y+h*.45,y+h,.06,'#c9cbca',SLAT,w,.8)}},
 D=(u,w,s)=>{const y=s*fh;F(g,u,w+.14,y+.08,y+2.5,.02,'#6d7377',WHITE);F(gl,u,w,y+.12,y+2.44,.04,GC[(s+(u|0))%3],r()<.42?1:0);if(hi)F(g,u,.06,y+.12,y+2.44,.055,'#8a9094',WHITE)};
 if(V.k==='t'){if(l>4&&l<5.6){D(l/2,2.6,0);return}if(l<2.6)return;const k=Math.max(1,Math.floor(l/3.7));for(let i=0;i<k;i++)r()<.3&&l>6?D((i+.5)*l/k,1.7,0):W((i+.5)*l/k,1.1,0);return}
 if(l<2.6)return;const nb=l<7.4?0:l<15?1:l<24?2:3,bw=Math.min(3.9,l*.42),U=[];for(let i=0;i<nb;i++)U.push((i+.5)*l/nb+(nb===1?l*.08*V.s:0));
 const door=V.door===e.a[0]+e.a[1]*3;
 for(let s=0;s<fl;s++){const y=s*fh;for(const u of U){D(u-bw*.12,bw*.58,s);if(!s)continue;g.box(at(u,0),t,n,bw,1.65,y-.24,y+.1,'#f6f5f1',PLAST,3,false);
   const y1=y+1.1,R=(p,q)=>{g.quad([p[0],y1-.05,p[1]],[q[0],y1-.05,q[1]],[q[0],y1,q[1]],[p[0],y1,p[1]],DK,WHITE);g.quad([q[0],y1-.05,q[1]],[p[0],y1-.05,p[1]],[p[0],y1,p[1]],[q[0],y1,q[1]],DK,WHITE);if(!hi){g.quad([p[0],y+.12,p[1]],[q[0],y+.12,q[1]],[q[0],y1-.05,q[1]],[p[0],y1-.05,p[1]],'#8d9396',WHITE);return}const L=Math.hypot(q[0]-p[0],q[1]-p[1]),k=Math.round(L/.2),dx=(q[0]-p[0])/L*.022,dz=(q[1]-p[1])/L*.022;for(let i=0;i<=k;i++){const x=p[0]+(q[0]-p[0])*i/k,z=p[1]+(q[1]-p[1])*i/k;g.quad([x-dx,y+.1,z-dz],[x+dx,y+.1,z+dz],[x+dx,y1,z+dz],[x-dx,y1,z-dz],DK,WHITE)}};
   R(at(u-bw/2+.05,1.58),at(u+bw/2-.05,1.58));R(at(u-bw/2+.05,.02),at(u-bw/2+.05,1.58));R(at(u+bw/2-.05,1.58),at(u+bw/2-.05,.02));
   if(r()<.4)g.box(at(u+(r()-.5)*bw*.5,1.1),t,n,.6+r()*.8,.4,y+.7,y+1.25+r()*.3,['#d6e6b8','#c4d8a4','#e2efc8'][r()*3|0],HEDGE,1.2,false)}
  if(!nb){W(l/2,l>4?1.35:.8,s);continue}const E=[0,...U,l];for(let i=0;i<E.length-1;i++){const p=E[i]+(i?bw/2:.4),q=E[i+1]-(i<nb?bw/2:.4),w=q-p;if(w>1.6)W((p+q)/2,w>2.6?1.35:.8,s);if(w>5.4){W(p+w*.2,.8,s,1);W(p+w*.8,.8,s,1)}}}
 if(door){const u=nb?Math.max(1.3,U[0]-bw/2-1.1):l/2;F(g,u,1.9,0,2.6,.06,'#5d6468',WHITE);F(gl,u,1.7,.06,2.52,.08,'#273238',.9);g.box(at(u,0),t,n,2.6,1.3,2.75,2.92,'#f1efe9',PLAST,3)}}
function bouH(g,gl,b,P,ox,oz,top,low,seed,hi,signs){const N=P.length,q=rng(seed+37),fl=b[1],fh=3.05,F0=top-.12;let A=0,x=0,z=0;P.forEach((p,i)=>{const c=P[(i+1)%N];A+=p[0]*c[1]-c[0]*p[1];x+=p[0]/N;z+=p[1]/N});const S=A>0?1:-1;
 const f=[ox+b[3][0]/10,oz-b[3][1]/10];let door=null,bd=-1e9;const Pq=A>0?P.slice().reverse():P;Pq.forEach((p,i)=>{const c=Pq[(i+1)%N],l=Math.hypot(c[0]-p[0],c[1]-p[1])||1,d=((f[0]-(p[0]+c[0])/2)*-(c[1]-p[1])+(f[1]-(p[1]+c[1])/2)*(c[0]-p[0]))/l*Math.min(l,9);if(l>5&&d>bd){bd=d;door=p[0]+p[1]*3}});
 const one=(R,f,o)=>block(g,gl,['apt',f,R,b[3],o.main?b[4]:null,18,null],ox,oz,rng(seed+(o.sd||0)),hi,signs,{F0,low,tile:false,...o});
 one(P,fl-1,{main:1,bare:1,lv:{k:'b',s:seed&1?1:-1,door}});
 // the corners of the top floor that are open terraces: up to two, far from each other
 const C=[];for(let i=0;i<N;i++){const p=P[(i+N-1)%N],c=P[i],e=P[(i+1)%N],l0=Math.hypot(p[0]-c[0],p[1]-c[1]),l1=Math.hypot(e[0]-c[0],e[1]-c[1]),cr=((c[0]-p[0])*(e[1]-c[1])-(c[1]-p[1])*(e[0]-c[0]))*S;if(cr>0&&l0>6.8&&l1>6.8)C.push([i,c,[(p[0]-c[0])/l0,(p[1]-c[1])/l0],[(e[0]-c[0])/l1,(e[1]-c[1])/l1]])}
 let ch=[];if(C.length){const a=C[Math.floor(q()*C.length)];ch=[a];const o=C.map(c=>[Math.hypot(c[1][0]-a[1][0],c[1][1]-a[1][1]),c]).sort((m,n)=>n[0]-m[0])[0];if(o[0]>20)ch.push(o[1])}
 const T=[],K=5;P.forEach((p,i)=>{const c=ch.find(c=>c[0]===i);if(!c){T.push(p);return}const [,o,u,v]=c;T.push([o[0]+u[0]*K,o[1]+u[1]*K],[o[0]+(u[0]+v[0])*K,o[1]+(u[1]+v[1])*K],[o[0]+v[0]*K,o[1]+v[1]*K])});
 one(T,1,{wing:1,sd:5,F0:F0+(fl-1)*fh+.05,low:F0+(fl-1)*fh,lv:{k:'t'}});
 g.oy=F0;const y=(fl-1)*fh+.35;for(const [,o,u,v] of ch){const Q=(a,c)=>[o[0]+u[0]*a+v[0]*c,o[1]+u[1]*a+v[1]*c];levyT(g,Q,u,v,1.2,K,K-2.4,K,y,hi,q);for(let i=0;i<3;i++)if(q()<.75)g.box(Q(1+i*1.4,.35),u,v,.9,.5,y+.35,y+1.05+q()*.5,['#d6e6b8','#c4d8a4','#e2efc8'][q()*3|0],HEDGE,1.2,false);if(hi){g.box(Q(2.1,1.5),u,v,1.9,.7,y,y+.42,'#8f969a',PLAST,2,false);g.box(Q(2.1,2.6),u,v,.9,.55,y,y+.33,'#a98a63',SLAT,.8,false)}}
 g.oy=gl.oy=0;return true}
function levyH(""")
_K("TS={17:{","TS={18:{w:'#f0f4fc',p:'#6d7377',d:'#6d7377',r:'#3b4045',F:[]},17:{")
_K("if(K.lv){levy(","if(K.lv){if(K.w==='#f0f4fc'){bouT(g,gl,e,fl,fh,HB,hi,K,r);return}levy(")
_K(" if((b[7]===3||b[7]===15)&&b[0]==='apt'&&P.length===12&&"," if(b[7]===18&&b[0]==='apt'&&bouH(g,gl,b,P,ox,oz,top,low,seed,hi,signs))return;\n if((b[7]===3||b[7]===15)&&b[0]==='apt'&&P.length===12&&")
_K("M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;","M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;if(T.D&&T.i>3&&T.i<6&&T.j<-4&&T.j>-7)for(const b of T.D.b){if(b[0]!=='apt'||b[7]!==15)continue;const p=b[2],n=p.length>>1;let x=0,y=0;for(let i=0;i<n;i++){x+=p[i*2]/10/n;y+=p[i*2+1]/10/n}x+=ox;y+=oy;if([[1527,-1534],[1507,-1561],[1544,-1582],[1561,-1554],[1569,-1654],[1599,-1712],[1532,-1628],[1504,-1645],[1488,-1600],[1475,-1628],[1627,-1596],[1607,-1623],[1635,-1647],[1687,-1635],[1670,-1663],[1658,-1611],[1613,-1682],[1653,-1704],[1631,-1732],[1683,-1747]].some(c=>Math.hypot(c[0]-x,c[1]-y)<5)){b[7]=18;b[1]=5}}")
