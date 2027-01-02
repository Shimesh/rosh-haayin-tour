# 11.8: Taglit school (municipal site photograph), the twin-block school of Psagot Afek A (press photograph), Mitzpe Afek synagogue under its grey pyramid roof and Magen Avraham under its tiles, the tiled terrace on Ramat HaGolan that stood as an office
_K("'7_-8':[[2715,2611,60]]","'7_-8':[[2715,2611,60],[2569,3020,69]]")
_K("'1_-5':[[1254,1930,60]]","'1_-5':[[1254,1930,60],[1220,2569,70],[1220,2861,70],[1220,2252,70],[1612,2795,70]],'-2_-3':[[1447,343,71,1.6]]")
_K("'-7_1':[[2003,176,47,3]]","'-7_1':[[2003,176,47,3],[2860,621,72,1]]")
_K("if(!D.v60){D.v60=1;","if(!D.v60){D.v60=1;const K_=T.i+'_'+T.j;for(const b of D.b){const c=b[3];if(K_==='-2_-3'&&b[0]==='pub'&&b[2].length===8&&Math.hypot(b[2][0]-2394,b[2][1]-1678)<900&&Math.hypot(b[2][0]-b[2][2],b[2][1]-b[2][3])+Math.hypot(b[2][2]-b[2][4],b[2][3]-b[2][5])>1000){b[0]='house';b[1]=2;b[5]=1}if(b[0]==='syn'&&(K_==='-2_-3'&&Math.hypot(c[0]-1447,c[1]-343)<80||K_==='-7_1'&&Math.hypot(c[0]-2860,c[1]-621)<80))b[5]=1}")
_K("spec>=41&&spec<=68)","spec>=41&&spec<=72)")
_K("spec>=48&&spec<=68))&&(apt","spec>=48&&spec<=72))&&(apt")
_K("spec===62?'#dfe3e6':","spec===62?'#dfe3e6':spec===69?'#ded3bf':spec===70?'#dad4ae':spec===71?'#e6dfcf':spec===72?'#e2cf9c':")
_K("clay=r()<.75?ROOF:ROOF2","clay=sty===7&&spec===71?SLAT:r()<.75?ROOF:ROOF2")
_K("clayC=(q=>sty===41?","clayC=(q=>sty===7&&spec===71?'#8f979c':sty===41?")
_K(" if(k===62){const ST='#e6e9f0'",""" if(k===69){const ST='#ebe4da',RB='#8a4a3c',FR='#4b5357',front=l>50;wall(ST,STONE,1.5);Bx(l/2,l,.1,HB-.03,HB+.55,'#ddd6cc',STONE,1.5);F(g,l/2,l,0,.45,.02,'#8f887c',PLAST,l/3,.15);if(l<3)return;
  const sq=(u,s,w=1.25,h=1.25)=>{const y=s*fh+1.15;F(g,u,w+.16,y-.08,y+h+.08,.012,'#3b4145',WHITE);F(gl,u,w,y,y+h,.03,GC[(s+(u|0))%3],lit())};
  const bay=(u,w)=>{for(let s=0;s<fl;s++){const y=s*fh;F(g,u,w,y+.15,y+1.15,.02,RB,PLAST,w/2,.5);const n=Math.max(2,Math.round(w/1.15)),c=w/n;F(g,u,w,y+1.15,y+2.75,.02,FR,WHITE);for(let i=0;i<n;i++)F(gl,u-w/2+(i+.5)*c,c-.09,y+1.22,y+2.68,.04,GC[(i+s)%3],lit())}F(g,u,w,fl*fh-.95,HB+.2,.02,'#ddd6cc',STONE,w/1.5,.6);for(const q of[-1,1])Bx(u+q*(w/2+.22),.44,.55,0,HB+.55,ST,STONE,1.5)};
  if(front){for(const u of[2.6,7,11.2])for(let s=0;s<fl;s++)sq(u,s);
   // the bowed stone portal over the recessed entrance
   const a=14,b_=38,N=14,D=t=>.7+2.3*(2*t-1)*(2*t-1),T=HB+1.5,V=(u,o,y)=>{const p=at(u,o);return[p[0],y,p[1]]},x0=a+(b_-a)*.29,x1=a+(b_-a)*.75,o0=D(.29),o1=D(.75),Y=HB-2.3;
   const qd=(p,q,y0,y1)=>{const P_=(p-a)/(b_-a),Q_=(q-a)/(b_-a);g.quad(V(p,D(P_),y0),V(q,D(Q_),y0),V(q,D(Q_),y1),V(p,D(P_),y1),ST,STONE,(q-p)/1.5,(y1-y0)/1.5);g.quad(V(p,D(P_),T),V(q,D(Q_),T),V(q,-.5,T),V(p,-.5,T),'#ddd6cc',STONE,(q-p)/1.5,1)};
   const cut=[];for(let i=0;i<=N;i++)cut.push(a+(b_-a)*i/N);for(const x of[x0,x1])cut.push(x);cut.sort((p,q)=>p-q);for(let i=1;i<cut.length;i++){const p=cut[i-1],q=cut[i],m=(p+q)/2;if(q-p<.02)continue;m>x0&&m<x1?qd(p,q,Y,T):qd(p,q,0,T)}
   for(const [u,o,s]of[[a,D(0),1],[b_,D(1),-1],[x0,o0,-1],[x1,o1,1]]){const top=u===x0||u===x1?Y:T,A=V(u,0,0),B_=V(u,o,0),C=V(u,o,top),E_=V(u,0,top);s>0?g.quad(A,B_,C,E_,ST,STONE,o/1.5,top/1.5):g.quad(B_,A,E_,C,ST,STONE,o/1.5,top/1.5)}
   const w=x1-x0,m=(x0+x1)/2;Bx(m,w,.6,Y-.05,Y+.02,'#c9bb9c',STONE);F(g,m,w,0,fh-.1,.03,'#33383b',WHITE);for(let i=0;i<7;i++)F(gl,x0+(i+.5)*w/7,w/7-.12,.1,2.7,.05,GC[i%3],.845);Bx(m,w,.35,fh-.1,fh+.95,'#9fa9ae',WHITE);F(g,m,w,fh+.95,Y,.34,FR,WHITE);const R=Math.max(2,Math.round((Y-fh-1)/1.25)),h=(Y-fh-1)/R;for(let i=0;i<6;i++)for(let j=0;j<R;j++)F(gl,x0+(i+.5)*w/6,w/6-.1,fh+1+j*h,fh+1+(j+1)*h-.09,.37,GC[(i+j)%3],lit());
   for(let s=0;s<fl;s++)F(gl,40,.32,s*fh+1.1,s*fh+2.3,.03,GC[s%3],lit());for(let i=0;i<4;i++)bay(44+i*4.95,3.9);return}
  if(l>8.5){const N=Math.max(1,Math.floor((l-1)/4.9)),c=l/N;for(let i=0;i<N;i++)bay((i+.5)*c,Math.min(3.9,c-1.1))}else for(let s=0;s<fl;s++)sq(l/2,s,l>5?1.25:.5,1.25);return}
 if(k===70){const W='#dcd7b6',ST='#e6e7e4',FR='#50585a',big=l>15,nub=l>5&&l<9.5;if(nub){wall(ST,STONE,1.35);Bx(l/2,l,.1,HB-.5,HB+.2,W,PLAST);for(let i=0;i<4;i++){F(g,l/2-1.5+i,.44,HB-2.2,HB-1.3,.012,'#3b4145',WHITE);F(gl,l/2-1.5+i,.34,HB-2.15,HB-1.35,.03,GC[i%3],lit())}return}
  wall(W,PLAST,3);if(l<3.6){Bx(l/2,l,.1,HB-.5,HB+.2,W,PLAST);return}
  Bx(l/2,l,big?.62:.18,HB-1.15,HB+.3,W,PLAST,3);const pn=Math.max(1,Math.round(l/3.25)),c=l/pn;if(l>11&&l<18){F(g,l/2,l-2.4,.1,HB-1.3,.02,ST,STONE,(l-2.4)/1.35,5);for(let i=0;i<4;i++)for(const s of[0,1]){const y=s*fh+1.2;F(gl,l*.5-1.5+i,.55,y,y+1.3,.04,GC[(i+s)%3],lit())}return}
  for(let i=0;i<pn;i++){const u=(i+.5)*c;for(let s=0;s<fl;s++){const y=s*fh;F(g,u,c-.5,y+.1,y+1.05,.015,ST,STONE,2,.7);F(g,u,1.75,y+1.0,y+2.6,.02,FR,WHITE);for(const q of[-.43,.43])F(gl,u+q,.78,y+1.08,y+2.52,.04,GC[(i+s)%3],lit())}}if(big)for(let i=0;i<=pn;i++)Bx(Math.min(l-.18,Math.max(.18,i*c)),.34,.6,0,HB-1.1,W,PLAST,3);return}
 if(k===71){const ST='#eef0f2';wall('#e6dfcf',PLAST,3);F(g,l/2,l,0,1,.02,ST,STONE,l/1.9,.55);Bx(l/2,l+.1,.16,HB-.45,HB-.05,'#f2eee3',PLAST);const N=Math.max(3,Math.round(l/2.6)),c=l/N,door=n[0]>.3&&n[1]>.3;for(let i=0;i<N;i++){const u=(i+.5)*c;if(door&&i===N>>1){F(g,u,2,.02,2.7,.03,'#6a4a33',PLAST);Bx(u,2.8,1.3,2.85,3.05,'#f2eee3',PLAST);continue}F(g,u,1.05,1.5,HB-1.05,.015,'#f5f1e6',PLAST);F(gl,u,.78,1.65,HB-1.2,.04,GC[i%3],lit());if(hi)for(const y of[2.7,3.8])if(y<HB-1.4)F(g,u,.78,y,y+.05,.055,'#5b6265',WHITE)}return}
 if(k===72){const W='#e2cf9c',WD='#7a4f33',st=n[0]<-.6&&l>20;wall(W,PLAST,3);F(g,l/2,l,0,.5,.014,'#cdb988',PLAST,l/3,.2);Bx(l/2,l+.3,.32,HB-.12,HB+.06,WD,PLAST);const N=Math.max(2,Math.round(l/4.2)),c=l/N;for(let i=0;i<N;i++){const u=(i+.5)*c;if(st&&i===1){F(g,u,1.1,.02,2.2,.03,'#5d4630',PLAST);continue}win(u,1.5,1.05,2.3,i,'#8a8f90')}
  if(st){const u0=c*.5,u1=c*3.4,V=(u,o,y)=>{const p=at(u,o);return[p[0],y,p[1]]};for(const [o,y,w,z]of[[.1,2.95,2.3,2.05]]){const a=V(u0,o,y),b_=V(u1,o,y),d=V(u1,w,z),e=V(u0,w,z);g.quad(e,d,b_,a,'#2f7a5c',PLAST,4,1);g.quad(a,b_,d,e,'#28694f',PLAST,4,1);for(const u of[u0,(u0+u1)/2,u1])Bx(u,.09,.09,0,z,'#8d9296',WHITE,1,w)}for(let u=u0-.6;u<u1;u+=.11)if(hi&&Math.abs(u-c*1.5)>.8)Bx(u,.09,.04,0,1.55+Math.sin(u*37)*.07,(u*9|0)%3?'#8b7552':'#a08a63',PLAST,1,3)}return}
 if(k===62){const ST='#e6e9f0'""")
# the two frames that tie the twin blocks across their court
_K("\n if(spec===51){const q=E.find(","""
 if(spec===70&&P[0][1]>1290){const e=E.find(e=>e.l>15.5&&e.l<17&&e.n[0]>.9);if(e&&Math.abs(Math.min(e.a[1],e.b[1])-1338)<3.5&&Math.max(e.a[1],e.b[1])>1350){const z0=1318.9,z1=1338,x=e.a[0]-1.6;for(const [a,c]of[[0,1.1],[fh-.55,fh+.75],[HB-1.15,HB+.3]])g.box([x,(z0+z1)/2],[0,1],[1,0],z1-z0,1.5,a,c,'#d6d0a8',PLAST,3)}}
 if(spec===51){const q=E.find(""")
