# visual upgrade, stage 5: houses of the trial street with openings cut into the wall, and roofs with a thickness
_K(" for(const e of E){const {a,b:q,l,t,n}=e,W=(y0,y1,c,L,lo=1,up=1)=>{const s=sc(L);g.quad(","""
 const rec=hi&&house&&!lev&&!old&&TRY.at(cx,cz),CUTS=[];let WS=null,OP=null;
 // the wall round its openings, with the sides of every opening
 const wall=()=>{for(const [e,S_,O] of CUTS){const {a,l,t,n}=e,V=(u,y,o=0)=>[a[0]+t[0]*u+n[0]*o,y,a[1]+t[1]*u+n[1]*o];for(const [y0,y1,c,L,lo,up] of S_){const s=sc(L),ys=[...new Set([y0,y1,...O.flatMap(o=>[o[2],o[3]]).filter(y=>y>y0&&y<y1)])].sort((p,q)=>p-q);for(let i=1;i<ys.length;i++){const ya=ys[i-1],yb=ys[i],m=(ya+yb)/2,la=lo+(up-lo)*(ya-y0)/(y1-y0),lb=lo+(up-lo)*(yb-y0)/(y1-y0);let u=0;const put=(p,q)=>{if(q-p>.004)g.quad(V(p,ya),V(q,ya),V(q,yb),V(p,yb),c,L,(q-p)/s,(yb-ya)/s,la,lb,p/s,ya/s)};for(const o of O.filter(o=>o[2]<m&&o[3]>m).sort((p,q)=>p[0]-q[0])){put(u,o[0]);u=o[1]}put(u,l)}}
  const c=wc,L=wallL,D=-.17;for(const [p,q,y0,y1] of O){g.quad(V(p,y0),V(p,y0,D),V(p,y1,D),V(p,y1),c,L,.05,.4,.8,.8);g.quad(V(q,y0,D),V(q,y0),V(q,y1),V(q,y1,D),c,L,.05,.4,.8,.8);g.quad(V(p,y1),V(p,y1,D),V(q,y1,D),V(q,y1),c,L,.05,.4,.6,.6);g.quad(V(p,y0,D),V(p,y0),V(q,y0),V(q,y0,D),c,L,.05,.4,.9,.9)}}};
 for(const e of E){const {a,b:q,l,t,n}=e;if(rec){WS=[];OP=[];CUTS.push([e,WS,OP])}const W=(y0,y1,c,L,lo=1,up=1)=>{if(rec){WS.push([y0,y1,c,L,lo,up]);return}const s=sc(L);g.quad(""")
_K(" if(old)oldRoof(g,gl,P,E,front,cx,cz,fl,fh,HB,wc,hi,r);"," if(rec)wall();if(old)oldRoof(g,gl,P,E,front,cx,cz,fl,fh,HB,wc,hi,r);")
# the door
_K("if(s===0&&mid&&!pub){if(hi){g.box(at(u,0),t,n,1.35,.1,.12,2.5,'#f2eee4');g.box(at(u,.08),t,n,1.08,.05,.14,2.38,","if(s===0&&mid&&!pub){if(hi){const D=rec&&l>1.9?-.17:0;if(D)OP.push([u-.68,u+.68,.12,2.5]);g.box(at(u,D),t,n,1.35,.1,.12,2.5,'#f2eee4');g.box(at(u,D+.08),t,n,1.08,.05,.14,2.38,")
_K("g.box(at(u+.42,.13),t,n,.05,.05,1.05,1.3,'#c9c9c6');","g.box(at(u+.42,D+.13),t,n,.05,.05,1.05,1.3,'#c9c9c6');")
# the windows
_K("const dk=.055,fw=.075;g.box(at(u,0),t,n,w+.16,dk+.04,y1,y1+fw,fc,WHITE,1,false);g.box(at(u,0),t,n,w+.36,.17,y0-.1,y0-.02,'#e9e0cf',STONE,2,false);for(const q of [-1,1])g.box(at(u+q*(w/2+fw/2),0),t,n,",
"const dk=.055,fw=.075,D=rec&&w+.4<l?-.17:0;if(D)OP.push([u-w/2-fw,u+w/2+fw,y0-.02,y1+.24]);g.box(at(u,D),t,n,w+.16,dk+.04,y1,y1+fw,fc,WHITE,1,false);g.box(at(u,D),t,n,w+(D?.15:.36),.17-D,y0-.1,y0-.02,'#e9e0cf',STONE,2,false);if(D)g.box(at(u,0),t,n,w+.36,.06,y0-.1,y0-.02,'#e9e0cf',STONE,2,false);for(const q of [-1,1])g.box(at(u+q*(w/2+fw/2),D),t,n,")
_K("Q(gl,.025,w,y0-.02,y1,glassC[z2*3|0],lit);","Q(gl,D+.025,w,y0-.02,y1,glassC[z2*3|0],lit);")
_K("g.box(at(u-w/2+w*j/mu,.02),t,n,.055,.04,","g.box(at(u-w/2+w*j/mu,D+.02),t,n,.055,.04,")
_K("Q(g,.03,w*.3,y0,y1,'#d9d4c8',WHITE,1,1,-w*.33)","Q(g,D+.03,w*.3,y0,y1,'#d9d4c8',WHITE,1,1,-w*.33)")
_K("g.box(at(u,0),t,n,w+.12,.15,y1+.0,y1+.24,shutter,WHITE,1,false);","g.box(at(u,D),t,n,w+.14,.15,y1+.0,y1+.24,shutter,WHITE,1,false);")
_K("if(shut)Q(g,.07,w,","if(shut)Q(g,D+.07,w,")
# the roof: tile ends along the eaves, a gutter under them
_K("   const ridge=(m,z)=>{","""   if(TRY.at(cx,cz)&&!gb&&!shed)for(let i=0;i<4;i++){const x=Qd[i],y=Qd[(i+1)%4],l=Math.hypot(y[0]-x[0],y[1]-x[1]);if(l<1)continue;const t=[(y[0]-x[0])/l,(y[1]-x[1])/l],n=[-t[1],t[0]],s=(cx-x[0])*n[0]+(cz-x[1])*n[1]>0?1:-1,ix=n[0]*s,iz=n[1]*s,sl=rh/(sh/2+over),k=Math.floor((l-.3)/.29),V=(u,o,h)=>[x[0]+t[0]*u+ix*o,Y+h+o*sl,x[1]+t[1]*u+iz*o];
    for(let j=0;j<k;j++){const u=(l-k*.29)/2+(j+.5)*.29,R=.142,e=-.07,b=Math.min(.24/sl+.1,Math.max(.1,Math.min(u,l-u)-.12)),h0=.245-e*sl,h1=Math.max(.03,.27-b*sl),A=[V(u-R,e,h0),V(u-R*.5,e,h0+.075),V(u+R*.5,e,h0+.075),V(u+R,e,h0)],B=[V(u-R,b,h1-.02),V(u-R*.5,b,h1+.035),V(u+R*.5,b,h1+.035),V(u+R,b,h1-.02)],f=.76+((j*7+i*3)%5)*.055;
     const Z=(p,q,r_,w_,lo)=>s>0?g.quad(p,q,r_,w_,'#c9805c',PLAST,.05,.1,lo,lo):g.quad(q,p,w_,r_,'#c9805c',PLAST,.05,.1,lo,lo);for(let m=0;m<3;m++)Z(A[m],A[m+1],B[m+1],B[m],f);Z(A[0],A[3],A[2],A[1],.5)}
    if(!wood){const G=[x[0]-ix*.02,x[1]-iz*.02],o=[-ix,-iz];g.box([(x[0]+y[0])/2,(x[1]+y[1])/2],t,o,l,.11,Y-.05,Y-.015,'#d8d2c6',WHITE,1,false);g.box([(x[0]+y[0])/2-ix*.1,(x[1]+y[1])/2-iz*.1],t,o,l+.1,.022,Y-.05,Y+.075,'#e4dfd4',WHITE,1,false)}}
   const ridge=(m,z)=>{""")
