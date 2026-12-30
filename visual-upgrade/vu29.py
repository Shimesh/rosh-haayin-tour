# Miriam HaNevia 27 and 29, from the owner's own photos of the building time: marble courses, a recessed middle with glass balconies,
# terraces that step back on the two top floors, louvres on the side, garages under a terrace at the back
_K("function levyH(",r"""function mirT(g,gl,e,fl,fh,HB,hi,K,r){const {a,l,t,n}=e,V=K.lv,at=(u,o=0)=>[a[0]+t[0]*u+n[0]*o,a[1]+t[1]*u+n[1]*o],A=V.loc(a),Z=V.loc(e.b),nu=n[0]*V.t[0]+n[1]*V.t[1],nv=n[0]*V.d[0]+n[1]*V.d[1],front=nv<-.9,side=Math.abs(nu)>.9,k=side?1:0,rev=A[k]>Z[k],c0=Math.min(A[k],Z[k]),c1=Math.max(A[k],Z[k]),U=q=>rev?c1-q:q-c0,DF='#33383d',
 F=(B,q,w,y0,y1,o,c,L,us=1,vs=1)=>{const u=U(q),p=at(u-w/2,o),s=at(u+w/2,o);B.quad([p[0],y0,p[1]],[s[0],y0,s[1]],[s[0],y1,s[1]],[p[0],y1,p[1]],c,L,us,vs)},IN=q=>q>c0+.3&&q<c1-.3,GC=['#1b242a','#1f2a31','#223a48'],
 W=(q,w,s,y0=1.02,h=1.3,fc=DF)=>{if(!IN(q))return;const y=s*fh+y0;F(g,q,w+.14,y-.07,y+h+.07,.03,fc,WHITE);F(gl,q,w,y,y+h,.045,GC[(s+(q*3|0))%3],r()<.34?1:0);if(hi&&w>1)F(g,q,.06,y,y+h,.055,DF,WHITE);if(r()<.25)F(g,q,w,y+h*.5,y+h,.06,'#c4c6c6',SLAT,w,.8)},
 D=(q,w,s)=>{const y=s*fh;F(g,q,w+.14,y+.08,y+2.52,.03,DF,WHITE);F(gl,q,w,y+.12,y+2.46,.045,GC[s%3],r()<.4?1:0);if(hi)F(g,q,.07,y+.12,y+2.46,.055,DF,WHITE)};
 if(hi)for(let y=.62;y<HB-.2;y+=.61){const p=at(0,.014),q=at(l,.014);g.quad([p[0],y,p[1]],[q[0],y,q[1]],[q[0],y+.022,q[1]],[p[0],y+.022,p[1]],'#a3a5a8',WHITE)}
 if(V.k==='L'){
  if(front){if(c1<9)for(let s=0;s<4;s++)W(5.9,1.55,s);else if(c0<9){for(let s=0;s<4;s++){D(10.1,2.6,s);W(14.1,1.3,s);if(s)W(17.3,1.3,s);D(20.2,2.4,s);W(23.1,1.05,s)}F(g,17.4,2.2,0,2.7,.03,'#5d6468',WHITE);F(gl,17.4,2,.06,2.6,.05,'#1d272d',.9)}return}
  if(side){if(c1-c0<3)return;const lv=nu<0;for(let s=0;s<4;s++){W(2.6,.65,s,1.55,.75);W(7.3,1.5,s);W(12.4,1,s,1.02,1.3,'#e8e9e8');if(!lv)W(17.6,1.1,s)}
   if(lv){F(g,16.7,2.3,0,4*fh,.02,'#8f9193',PLAST,1,4);for(let s=0;s<4;s++){const y=s*fh;F(g,16.7,2.1,y+(s?.62:.1),y+2.75,.035,s?'#6f7377':'#23272a',WHITE);if(s)for(let i=0;i<(hi?13:6);i++){const h=2.1/(hi?13:6);F(g,16.7,2.1,y+.64+i*h,y+.64+i*h+h*.55,.06,'#c3c5c4',WHITE)}}g.box(at(U(16.3),.02),t,n,.62,.3,.1,1.75,'#ececea',WHITE,1,false)}return}
  for(let s=0;s<4;s++)for(const [q,w] of [[3.4,1.3],[7.2,.95],[11.6,.95],[15.8,1.1],[19.6,.95],[24.2,1.3]])if(s||q>0)W(q,w,s);return}
 if(V.k==='M'){if(front){if(c0>7&&c1<25){D(9.4,2.9,0);W(12.3,1.4,0);W(17.8,1.2,0);D(21.2,2.7,0)}else if(c1-c0>2)D((c0+c1)/2,2.2,0);return}
  if(side){for(const q of [12.4,17.8])W(q,1,0);return}for(const q of [3.4,7.2,15.8,24.2])W(q,1.1,0);return}
 if(front){if(c1>20){W(10,2.4,0,.95,1.4);W(13.1,1.15,0);D(17.8,2.1,0);W(20.3,1.1,0);W(22.3,1.1,0)}return}
 if(side){if(c1-c0>6)W(9,2,0);return}for(const q of [10,15.8,20])W(q,1.1,0)}
function mirH(g,gl,b,P,ox,oz,top,low,seed,hi,signs,solid){const S0=[[2333.1,2091.7],[2353.3,2121.1]].find(s=>P.some(p=>Math.hypot(p[0]-s[0],p[1]-s[1])<1.5));if(!S0)return false;const i0=P.findIndex(p=>Math.hypot(p[0]-S0[0],p[1]-S0[1])<1.5),A=P[i0],N=[P[(i0+1)%4],P[(i0+3)%4]].map(p=>[p,Math.hypot(p[0]-A[0],p[1]-A[1])]).sort((x,y)=>y[1]-x[1]),l=N[0][1],dp=N[1][1],t=[(N[0][0][0]-A[0])/l,(N[0][0][1]-A[1])/l],d=[(N[1][0][0]-A[0])/dp,(N[1][0][1]-A[1])/dp],Q=(u,v)=>[A[0]+t[0]*u+d[0]*v,A[1]+t[1]*u+d[1]*v],loc=p=>[(p[0]-A[0])*t[0]+(p[1]-A[1])*t[1],(p[0]-A[0])*d[0]+(p[1]-A[1])*d[1]],R=a=>a.map(p=>Q(p[0],p[1])),fh=3.05,F0=top-.12,q=rng(seed+71),X=l,Y=dp;
 const one=(R,f,o)=>block(g,gl,['apt',f,R,b[3],o.main?b[4]:null,44,null],ox,oz,rng(seed+(o.sd||0)),hi,signs,{F0,low,tile:false,...o}),lv=k=>({k,t,d,loc});
 one(R([[0,0],[8.2,0],[8.2,1.1],[24,1.1],[24,0],[X,0],[X,Y],[0,Y]]),4,{main:1,bare:1,lv:lv('L')});
 one(R([[4,5.2],[7.6,5.2],[7.6,1.6],[24,1.6],[24,6.5],[X,6.5],[X,Y],[0,Y],[0,9],[4,9]]),1,{wing:1,bare:1,sd:2,F0:F0+4*fh+.05,low:F0+4*fh,lv:lv('M')});
 one(R([[7.6,1.6],[23.4,1.6],[23.4,Y],[2.6,Y],[2.6,14.5],[7.6,14.5]]),1,{wing:1,sd:4,F0:F0+5*fh+.1,low:F0+5*fh+.05,lv:lv('T')});
 g.oy=gl.oy=F0;const B=(u0,u1,v0,v1,y0,y1,c='#eff1f5',L=STONE,s=1.75)=>g.box(Q((u0+u1)/2,v0),t,d,u1-u0,v1-v0,y0,y1,c,L,s),GR=(pts,y,bars)=>{for(let i=0;i+1<pts.length;i++){const p=Q(...pts[i]),z=Q(...pts[i+1]),L=Math.hypot(z[0]-p[0],z[1]-p[1]),m=Math.max(1,Math.round(L/1.45)),tt=[(z[0]-p[0])/L,(z[1]-p[1])/L],nn=[-tt[1],tt[0]];g.box([(p[0]+z[0])/2,(p[1]+z[1])/2],tt,nn,L,.05,y+1.02,y+1.07,'#8d9295',WHITE,1);if(bars){for(let j=0;j<=L/.13;j++)g.box([p[0]+tt[0]*j*.13,p[1]+tt[1]*j*.13],tt,nn,.025,.025,y,y+1.02,'#e9eaea',WHITE,1);continue}for(const [x,w] of [[p,z],[z,p]])g.quad([x[0],y+.06,x[1]],[w[0],y+.06,w[1]],[w[0],y+1,w[1]],[x[0],y+1,x[1]],'#a9c4cc',WHITE);if(hi)for(let j=0;j<=m;j++)g.box([p[0]+(z[0]-p[0])*j/m,p[1]+(z[1]-p[1])*j/m],tt,nn,.05,.06,y,y+1.04,'#8d9295',WHITE,1)}};
 // the balconies of the recessed middle
 for(let s=1;s<4;s++)for(const [p,z] of [[8.5,15.8],[18.6,24.05]]){B(p,z,-1.25,1.1,s*fh-.42,s*fh+.08,'#d9dbdd');GR([[p+.05,1.08],[p+.05,-1.2],[z-.05,-1.2],[z-.05,1.08]],s*fh+.08)}
 // fifth floor: the terrace over the left wing, a stone band over the balconies, the open corner with its column
 const y4=4*fh+.35,y5=5*fh+.4;B(8.2,16.6,-.05,1.1,4*fh-.55,4*fh+1.12);GR([[.08,5.2],[.08,.08],[8.2,.08]],y4+.45);GR([[X-3.62,.08],[X-.08,.08],[X-.08,6.5]],y4+.45);
 B(0,7.6,5.2,9.1,5*fh-.28,5*fh+.12);B(0,.4,5.25,5.65,4*fh,5*fh-.25,'#c9cbcc',PLAST);GR([[.08,14.4],[.08,5.28],[7.6,5.28]],y5+.02);
 // the top floor: a deep balcony on the right
 B(15.6,23.4,-.15,1.65,5*fh-.35,5*fh+.16,'#d9dbdd');GR([[15.65,1.6],[15.65,-.1],[23.35,-.1],[23.35,1.6]],5*fh+.16);GR([[23.5,6.6],[X-.08,6.6],[X-.08,12]],y5,1);
 // garages under the terrace of the garden flats, at the back
 const D=5.4,ph=3.05,G=[Q(0,Y+D),Q(X,Y+D)],y0=Math.min(H(...G[0]),H(...G[1]))-F0-.3,yb=ph;B(0,X,Y+.02,Y+D,yb-.62,yb);for(const u of [.45,7.1,13.85,20.6,X-.45])B(u-.45,u+.45,Y+D-.9,Y+D,y0,yb-.6);B(0,.2,Y+.02,Y+D-.9,y0,yb-.6);B(X-.2,X,Y+.02,Y+D-.9,y0,yb-.6);
 for(let i=0;i<4;i++){const u=[.9,7.55,14.3,21.05][i],w=[5.75,5.85,5.85,5.75][i],p=Q(u,Y+D-.95),z=Q(u+w,Y+D-.95);g.quad([z[0],y0,z[1]],[p[0],y0,p[1]],[p[0],yb-.6,p[1]],[z[0],yb-.6,z[1]],i%3?'#e4e4e0':'#4a4e52',SLAT,3,3)}
 GR([[.08,Y+.1],[.08,Y+D-.1],[X-.08,Y+D-.1],[X-.08,Y+.1]],yb);for(const [u,w] of [[3.4,5],[13.8,9],[24,5.4]])B(u-w/2,u+w/2,Y+.5,Y+D-.5,yb,yb+.03,'#b9cf98',GRASS,2);for(const u of [6.5,X-6.5])B(u-.06,u+.06,Y+.05,Y+D-.12,yb,yb+1.7,'#d8d3c6',SLAT,1);for(const u of [1.4,9.8,18,26])if(q()<.8)B(u-.6,u+.6,Y+D-1,Y+D-.4,yb,yb+.7+q()*.4,'#d6e6b8',HEDGE,1.2);
 if(solid)solid(R([[0,Y],[X,Y],[X,Y+D],[0,Y+D]]));g.oy=gl.oy=0;return true}
function levyH(""")
_K("TS={19:{","TS={44:{w:'#eff1f5',p:'#c3c5c4',d:'#c3c5c4',r:'#a9c4cc',F:[]},19:{")
_K("if(K.lv){if(K.w==='#edf0f7')","if(K.lv){if(K.w==='#eff1f5'){mirT(g,gl,e,fl,fh,HB,hi,K,r);return}if(K.w==='#edf0f7')")
_K(" if(b[7]===9&&b[0]==='apt'&&P.length===8&&"," if(b[7]===15&&b[1]===6&&P.length===4&&ox===2240&&mirH(g,gl,b,P,ox,oz,top,low,seed,hi,signs,solid))return;\n if(b[7]===9&&b[0]==='apt'&&P.length===8&&")
# what stood where the garages are
_K("if(T.D&&T.j===-4&&T.i>2&&T.i<5)","if(T.D&&T.i===7&&T.j===-7){const Z=[[2333.1,-2091.7],[2353.3,-2121.1]],IN=(x,y)=>Z.some(o=>{const X=x-o[0],Y=y-o[1],u=X*.572-Y*.82,v=X*.82+Y*.572;return u>-1.2&&u<29&&v>-1&&v<27.2});for(const k of ['t','l','u'])T.D[k]=T.D[k].filter(q=>!IN(2240+q[0]/10,-2240+q[1]/10));for(const k of ['f','s'])T.D[k]=T.D[k].filter(q=>{const v=(Array.isArray(q[1])?q[1]:Array.isArray(q[0])?q[0]:q).filter(n=>typeof n==='number');let c=0,m=0;for(let i=0;i+1<v.length;i+=2){m++;if(IN(2240+v[i]/10,-2240+v[i+1]/10))c++}return c<m*.5||!c})}if(T.D&&T.j===-4&&T.i>2&&T.i<5)")
