# 8.8: "Halomot" (Shikun & Binui, built by Tidhar) in Psagot Afek, from the photos of the finished houses: a T of two volumes,
# white stone and dark stone, thick white balconies that turn the corner, the upper floors stepped back under a white frame
_K("function levyH(",r"""function halT(g,gl,e,fl,fh,HB,hi,K,r){const {a,l,t,n}=e,V=K.lv,up=V.k==='u',at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],F=(B,u,w,y0,y1,o,c,L,us=1,vs=1)=>{const p=at(u-w/2,o),q=at(u+w/2,o);B.quad([p[0],y0,p[1]],[q[0],y0,q[1]],[q[0],y1,q[1]],[p[0],y1,p[1]],c,L,us,vs)},GC=['#1b242a','#1f2a31','#222f37'],DS='#525a68',WS='#edf0f7',BK='#23282d',Y0=.12,
 dark=(u,w,y1=HB-.5)=>F(g,u,w,Y0,y1,.025,DS,STONE,w/1.75,y1/1.75),strip=(u,w)=>F(g,u,w,Y0,HB+.3,.035,BK,WHITE),
 W=(u,w,s,h=1.25,y=s*fh+1.02)=>{F(g,u,w+.12,y-.06,y+h+.06,.045,'#2f353a',WHITE);F(gl,u,w,y,y+h,.06,GC[(s*5+(u*3|0))%3],r()<.34?1:0);if(hi&&w>1)F(g,u,.05,y,y+h,.07,'#3a4146',WHITE);if(r()<.34)F(g,u,w,y+h*(r()<.4?0:.5),y+h,.075,'#6b7177',SLAT,w,.8)},
 rail=(p,q,y)=>{const D='#2c3136';for(const [x,z] of [[p,q],[q,p]]){g.quad([x[0],y+.29,x[1]],[z[0],y+.29,z[1]],[z[0],y+.35,z[1]],[x[0],y+.35,x[1]],D,WHITE);if(hi)g.quad([x[0],y+.1,x[1]],[z[0],y+.1,z[1]],[z[0],y+.13,z[1]],[x[0],y+.13,x[1]],D,WHITE)}},
 bal=(u0,u1,s0,o0=0,o1=0)=>{const w=u1-u0,c=(u0+u1)/2,d=1.65;for(let s=s0;s<fl;s++){const y=s*fh,ga=Math.min(w*.62,3.6),gx=c+(o0?w*.12:o1?-w*.12:0);F(g,gx,ga+.12,y+.1,y+2.5,.045,'#2f353a',WHITE);F(gl,gx,ga,y+.14,y+2.44,.06,GC[(s+(c|0))%3],r()<.4?1:0);if(hi)F(g,gx,.06,y+.14,y+2.44,.07,'#3a4146',WHITE);if(r()<.22)F(g,gx+ga*.25,ga*.5,y+.14,y+2.44,.08,'#6b7177',SLAT,1.4,2.4);
   if(!s&&!up)continue;const x0=u0-o0,x1=u1+o1;g.box(at((x0+x1)/2,0),t,n,x1-x0,d,y-.3,y+.78,WS,STONE,1.75,false);rail(at(x0+.05,d-.06),at(x1-.05,d-.06),y+.72);if(!o0)rail(at(x0+.05,.02),at(x0+.05,d-.06),y+.72);if(!o1)rail(at(x1-.05,d-.06),at(x1-.05,.02),y+.72);if(hi&&r()<.16)for(let i=0;i<3;i++)g.box(at(c-w*.2+i*.55,d-.02),t,n,.3,.22,y+.3,y+.58,['#b5423a','#d9824a','#c9b23e'][i],WHITE,1,false)}};
 const fd=n[0]*V.d[0]+n[1]*V.d[1],v=(e.m[0]-V.o[0])*V.d[0]+(e.m[1]-V.o[1])*V.d[1],s0=0;
 if(fd<-.9){if(l>15){const b=up?(l-6.6)/2:6.4,D0=b+.5,D1=l-b-.5;dark(b/2,b);dark(l-b/2,b);bal(0,b,s0,1.65,0);bal(l-b,l,s0,0,1.65);dark((D0+D1)/2,D1-D0,HB);for(const u of [b+.25,l-b-.25])g.box(at(u,0),t,n,.5,.75,0,HB+(up?-.3:.15),WS,STONE,1.75,false);for(let s=0;s<fl;s++)for(const k of [.27,.73])W(D0+(D1-D0)*k,Math.min(2.2,(D1-D0)*.32),s,1.45,s*fh+.85)}
  else if(l>2.5){dark(l/2,l-.5);bal(.25,l-.1,s0)}return}
 if(fd>.9){const m=l/2;for(const k of [-1,1]){const U=q=>m+k*(m-q),z=(p,q)=>{const x=U(p),y=U(q);return[Math.min(x,y),Math.max(x,y)]},b=z(0,5.4),j=z(5.9,9.4);dark((b[0]+b[1])/2,5.4);bal(b[0],b[1],s0,k<0?1.2:0,k>0?1.2:0);dark((j[0]+j[1])/2,3.5,HB);for(let s=0;s<fl;s++){W(U(7.6),1.7,s);W(U(11.2),.8,s,1);W(U(13.6),1.35,s)}strip(U(15.6),.95)}for(let s=1;s<fl;s++)W(m,1.5,s,.9);
  if(V.door&&!up){F(g,m,4.6,0,2.8,.05,'#3a4146',WHITE);F(gl,m,4.3,.08,2.7,.07,'#273238',.9);g.box(at(m,0),t,n,5.6,2,2.9,3.15,WS,STONE,1.75,false)}return}
 if(v<V.v1){const f=Math.hypot(a[0]-V.o[0],a[1]-V.o[1]),q=Math.hypot(e.b[0]-V.o[0],e.b[1]-V.o[1]),A=(a[0]-V.o[0])*V.d[0]+(a[1]-V.o[1])*V.d[1]<(e.b[0]-V.o[0])*V.d[0]+(e.b[1]-V.o[1])*V.d[1],U=x=>A?x:l-x;dark(U(2.9),5.8);strip(U(6.5),1);for(let s=0;s<fl;s++){const y=s*fh;if(s||up){g.box(at(U(1.9),0),t,n,3.8,1.65,y-.3,y+.78,WS,STONE,1.75,false);rail(at(U(.1),1.59),at(U(3.7),1.59),y+.72);rail(at(U(3.75),1.59),at(U(3.75),.02),y+.72)}F(g,U(1.7),2.3,y+.1,y+2.5,.045,'#2f353a',WHITE);F(gl,U(1.7),2.16,y+.14,y+2.44,.06,GC[s%3],r()<.4?1:0);W(U(4.8),1,s);W(U(8.6),.75,s,1);if(l>11.5)W(U(11),.75,s,1)}return}
 for(let s=0;s<fl;s++){const y=s*fh;F(g,l/2,l*.46,y+.85,y+2.45,.025,DS,STONE,l*.26,.9);W(l*.5,1.5,s);W(l*.36,.8,s);W(l*.12,.75,s,1);W(l*.86,.75,s,1)}}
function halH(g,gl,b,P,ox,oz,top,low,seed,hi,signs){const N=P.length,q=rng(seed+53);let i0=-1;for(let i=0;i<N;i++){const p=P[i],c=P[(i+1)%N],l=Math.hypot(c[0]-p[0],c[1]-p[1]);if(l>20&&l<25)i0=i}if(i0<0)return false;
 const a=P[i0],c=P[(i0+1)%N],l=Math.hypot(c[0]-a[0],c[1]-a[1]),t=[(c[0]-a[0])/l,(c[1]-a[1])/l];let x=0,z=0;for(const p of P){x+=p[0]/N;z+=p[1]/N}let d=[-t[1],t[0]];if((x-a[0])*d[0]+(z-a[1])*d[1]<0)d=[-d[0],-d[1]];
 const Q=(u,v)=>[a[0]+t[0]*u+d[0]*v,a[1]+t[1]*u+d[1]*v],uv=P.map(p=>[(p[0]-a[0])*t[0]+(p[1]-a[1])*t[1],(p[0]-a[0])*d[0]+(p[1]-a[1])*d[1]]),lo=Math.min(...uv.map(p=>p[0])),hiU=Math.max(...uv.map(p=>p[0])),v2=Math.max(...uv.map(p=>p[1])),v1=uv.filter(p=>p[1]>3&&p[1]<v2-3).reduce((s,p,_,A)=>s+p[1]/A.length,0),fl=b[1],n1=fl-3,fh=3.05,F0=top-.12,f=[ox+b[3][0]/10,oz-b[3][1]/10],door=1;
 const T=(e,u0,u1,w0,w1,vv)=>[Q(u0,e),Q(u1,e),Q(u1,vv),Q(w1,vv),Q(w1,v2),Q(w0,v2),Q(w0,vv),Q(u0,vv)],one=(R,k,o)=>block(g,gl,['apt',k,R,b[3],o.main?b[4]:null,19,null],ox,oz,rng(seed+(o.sd||0)),hi,signs,{F0,low,tile:false,...o});
 one(T(0,0,l,lo,hiU,v1),n1,{main:1,bare:1,lv:{k:'d',d,o:a,v1,door}});
 const F1=F0+n1*fh+.05;one(T(1.9,1.2,l-1.2,lo+2.7,hiU-2.7,v1),3,{wing:1,sd:3,F0:F1,low:F1-.05,lv:{k:'u',d,o:a,v1}});
 g.oy=F0;const W=(p,s,e,vv,y0,y1)=>g.box(Q((p+s)/2,e),t,d,s-p,vv-e,y0,y1,'#edf0f7',STONE,1.75,false),yt=fl*fh+.35;
 // the white frame over the terrace of the top floor
 for(const [p,s,e,vv] of [[1.2,l-1.2,.3,.75],[1.2,1.7,.3,2],[l-1.7,l-1.2,.3,2]])W(p,s,e,vv,yt-.35,yt+.82);for(let i=1;i<12;i++){const u=1.7+(l-3.4)*i/12;g.box(Q(u,.75),t,d,.14,1.2,yt+.3,yt+.5,'#f4f5f7',WHITE,1,false)}
 // the dark rail and plants round the terraces of the step
 const y=n1*fh+.35;for(const [p,s] of [[lo,lo+2.7],[hiU-2.7,hiU]]){for(let i=0;i<4;i++)if(q()<.7)g.box(Q(p<0&&i<9&&p===lo?p+.45:s-.45,v1+1.6+i*(v2-v1-3)/3),t,d,.5,1.1,y+.3,y+.95+q()*.6,['#d6e6b8','#c4d8a4','#e2efc8'][q()*3|0],HEDGE,1.2,false)}
 g.oy=gl.oy=0;return true}
function levyH(""")
_K("TS={18:{","TS={19:{w:'#edf0f7',p:'#525a68',d:'#525a68',r:'#2c3136',F:[]},18:{")
_K("if(K.lv){if(K.w==='#f0f4fc')","if(K.lv){if(K.w==='#edf0f7'){halT(g,gl,e,fl,fh,HB,hi,K,r);return}if(K.w==='#f0f4fc')")
_K(" if(b[7]===18&&b[0]==='apt'&&"," if(b[7]===9&&b[0]==='apt'&&P.length===8&&halH(g,gl,b,P,ox,oz,top,low,seed,hi,signs))return;\n if(b[7]===18&&b[0]==='apt'&&")
# Tidhar: 13 to 15 floors
_K("if(T.D&&T.i>3&&T.i<6&&T.j<-4&&T.j>-7)","if(T.D&&T.j===-4&&T.i>2&&T.i<5)for(const b of T.D.b)if(b[7]===9&&b[1]===16)b[1]=15;if(T.D&&T.i>3&&T.i<6&&T.j<-4&&T.j>-7)")
# the wide paved pavement of Haim Herzog in front of the two houses (satellite)
_K("   done();spot('הגן הסגול ברחוב הרב גורן',","   {const Q=(u,v)=>[1234.8+.855*u-.522*v,1269+.522*u+.855*v];pad([Q(-24,11.3),Q(70,11.3),Q(70,19.7),Q(-24,19.7)],'#e4dccf',PAVE,1.6,.07);for(const u of [-6,31,45]){const p=Q(u,12.6);bench(p[0],p[1],.5485,'#7a5a40')}}\n   done();spot('הגן הסגול ברחוב הרב גורן',")
