# ---------- roofs as they are: tiled or flat house by house, stepped tiled roofs, solar panels on the flat ones (run by edit7.py)
R("one(P,2,{main:1,tile:t4})","one(P,2,{main:1,tile:t4,rr:b[6],ox,oz})")
R("const t4=P.length===4&&q()<.4;","const t4=b[5]===1&&q()<.8;")
R("one(big,Math.max(2,b[1]),{main:1,tile:q()<.86});one(w,1,{tile:q()<.55,wing:1});return}}","{const z=q(),z2=q();one(big,Math.max(2,b[1]),{main:1,tile:b[5]===1&&z<.97});one(w,1,{tile:b[5]===1&&z2<.6,wing:1})}return}}")
R(" one(P,b[1],{main:1})}"," one(P,b[1],{main:1,tile:b[5]===1,rr:b[6],ox,oz})}")
R("const tiled=(house||shed)&&P.length===4&&(shed||(opt.tile??r()<.86));","const tiled=P.length===4&&(shed||!office&&!!opt.tile),rr=!tiled&&opt.tile&&opt.rr||null,flatC=pick(['#e2dfd8','#d8d4ca','#cfcac0','#dcd9d2','#c6c0b4']),clay=r()<.75?ROOF:ROOF2,clayC=pick(['#ffffff','#f3e6dc','#ffeee2','#e8d8cc','#ffe2d0']);")
a0=s.index(" if(tiled){const L0="); a1=s.index(" }else{const sh=THREE.ShapeUtils",a0); body=s[a0:a1]
for x,y in((" if(tiled){const L0=E[0].l+E[2].l,L1=E[1].l+E[3].l,"," const hip=(P,cx,cz,over)=>{const D4=i=>Math.hypot(P[(i+1)%4][0]-P[i][0],P[(i+1)%4][1]-P[i][1]),L0=D4(0)+D4(2),L1=D4(1)+D4(3),"),("rl=r()<.75?ROOF:ROOF2,c=pick(['#ffffff','#f3e6dc','#ffeee2','#e8d8cc','#ffe2d0']),","rl=clay,c=clayC,"),("over=shed?.2:.62,","")):
    assert body.count(x)==1,x; body=body.replace(x,y)
s=s[:a0]+body+"};\n if(tiled)hip(P,cx,cz,shed?.2:.62);else{const sh=THREE.ShapeUtils"+s[a1+len(" }else{const sh=THREE.ShapeUtils"):]
R("a2<0?g.tri(v(i),v(j),v(k),'#cfcac0'","a2<0?g.tri(v(i),v(j),v(k),flatC")
R(":g.tri(v(i),v(k),v(j),'#cfcac0'",":g.tri(v(i),v(k),v(j),flatC")
R("e.l,.22,HB-.03,HB+(office?1.1:.8)","e.l,.22,HB-.03,HB+(rr?.06:office?1.1:.8)")
R("  if(office||pub||apt)for(let i=0;i<(apt?2:4);i++){","  if(rr)for(let i=0;i+7<rr.length;i+=8){let Q=[0,2,4,6].map(j=>[opt.ox+rr[i+j]/10,opt.oz-rr[i+j+1]/10]),A=0,x=0,z=0;Q.forEach((a,j)=>{const b=Q[(j+1)%4];A+=a[0]*b[1]-b[0]*a[1];x+=a[0]/4;z+=a[1]/4});if(A>0)Q.reverse();hip(Q,x,z,.4)}\n  else if(office||pub||apt)for(let i=0;i<(apt?2:4);i++){")
R(" if((house&&opt.main)||apt){const N=apt?4:1,","""  // panels in rows, tilted to the south
 if(!tiled&&!rr&&(apt&&fl>2?R<.8:office?R<.55:pub?R<.6:house&&opt.main&&R<.13)){const e=E.reduce((a,b)=>b.l>a.l?b:a),t=e.t,n=[-t[1],t[0]],S2=n[1]<0?-1:1;let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=(p[0]-cx)*t[0]+(p[1]-cz)*t[1],v=((p[0]-cx)*n[0]+(p[1]-cz)*n[1])*S2;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  const inP=(x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>z)!==(P[j][1]>z)&&x<(P[j][0]-P[i][0])*(z-P[i][1])/(P[j][1]-P[i][1])+P[i][0])c=!c;return c},at=(u,v)=>[cx+t[0]*u+n[0]*v*S2,cz+t[1]*u+n[1]*v*S2],gap=apt?2.7:3.1,cell=house?3:5.2;let made=0;
  for(let v=v0+2.2;v<v1-2&&made<60;v+=gap)for(let u=u0+1.4;u+cell<u1-1;u+=cell+.5){if([at(u-.5,v-.6),at(u+cell+.5,v-.6),at(u+cell+.5,v+1.9),at(u-.5,v+1.9)].some(p=>!inP(p[0],p[1]))||Math.hypot(u+cell/2,v)<(apt?3.6:2)||r()<.18)continue;made++;const y0=HB+.18,y1=HB+.68,V=(p,y)=>[p[0],y,p[1]],q=[V(at(u,v+1.5),y0),V(at(u+cell,v+1.5),y0),V(at(u+cell,v),y1),V(at(u,v),y1)];if(S2<0)[q[0],q[1],q[2],q[3]]=[q[1],q[0],q[3],q[2]];gl.quad(...q,'#16243a',0);if(hi)g.quad(q[1],q[0],q[3],q[2],'#9ba1a6')}}
 if((house&&opt.main)||apt){const N=apt?4:1,""")

# ---------- open land in its real winter colours (Sentinel-2, 22 December 2026)
R("const HW=HT.w,HH=HT.h,","const LAND=await new Promise(r=>{if(!CITY.land)return r(null);const i=new Image;i.onload=()=>{const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);r({w:i.width,h:i.height,d:x.getImageData(0,0,i.width,i.height).data})};i.onerror=()=>r(null);i.src=CITY.land}),LP=[...Array(256)].map((_,i)=>Math.pow(i/255,2.2));\n// the colour of the open ground at a point, relative to the ground texture\nconst landAt=(x,z)=>{if(!LAND)return[106,106,106];const u=Math.max(0,Math.min(LAND.w-1.01,(x+2700)/10-.5)),v=Math.max(0,Math.min(LAND.h-1.01,(2300+z)/10-.5)),i=u|0,j=v|0,a=u-i,b=v-j,o=[];for(let c=0;c<3;c++){const p=(I,J)=>LP[LAND.d[(J*LAND.w+I)*4+c]];o.push(Math.min(255,106.25*((p(i,j)*(1-a)+p(i+1,j)*a)*(1-b)+(p(i,j+1)*(1-a)+p(i+1,j+1)*a)*b)/[.185,.165,.085][c]))}return o};\nconst HW=HT.w,HH=HT.h,")
R("for(const v of [V[0],V[n],V[n+1]])g.v(...v,q,1,","for(const v of [V[0],V[n],V[n+1]])g.v(...v,typeof q==='function'?q(v[0],v[2]):q,1,")
R("[i,j+HG]],W,DRY,3.4)","[i,j+HG]],landAt,DRY,3.4)")
R("for(const v of [a,b,d,a,d,e])g.v(...v,q,.9,","for(const v of [a,b,d,a,d,e])g.v(...v,landAt(v[0],v[2]),.9,")
R("const mFar=(()=>{","mLand.color.setScalar(2.4);\nconst mFar=(()=>{")
# the dry-ground photo keeps its grain, the colour comes from the land itself
R("}diffuseColor.rgb*=q.rgb;${ground?","}if(abs(L-4.)<.5){float y=dot(q.rgb,vec3(.333));q.rgb=mix(q.rgb,av*y/max(.02,dot(av,vec3(.333))),.85);}diffuseColor.rgb*=q.rgb;${ground?")
