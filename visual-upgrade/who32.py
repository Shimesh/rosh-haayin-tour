R32("function inside(x,z){for(const P of solids.get(Math.floor(x/SG)+','+Math.floor(z/SG))||[]){let c=false;","function inPoly(P,x,z){let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>z)!==(b[1]>z)&&x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0])c=!c}return c}\nfunction insideAt(x,z,y){for(const P of solids.get(Math.floor(x/SG)+','+Math.floor(z/SG))||[])if(!(y>(P.top??H(x,z)+12))&&inPoly(P,x,z))return true;return false}\nfunction inside(x,z){for(const P of solids.get(Math.floor(x/SG)+','+Math.floor(z/SG))||[]){let c=false;")
R32("some(([a,b])=>inside(x+a,z+b));","some(([a,b])=>WHOY.y>-1e8?insideAt(x+a,z+b,WHOY.y+.35):inside(x+a,z+b));")
R32("const hit=(x,z)=>","let WHOY={y:-1e9};const hit=(x,z)=>")
# how high the roof is, so that a bird can cross it or land on it
R32("top=Math.max(top,h);low=Math.min(low,h)}\n","top=Math.max(top,h);low=Math.min(low,h)}if(solid)P.top=top-.12+(b[0]==='house'&&b[1]>1&&b[1]%1?2:b[1])*(DM[b[0]]||3.1)+(b[0]==='shed'?0:.33),P.tl=b[5]===1;\n")
R32("let top=drone?st.h*.75:run?17:7+6*st.hold;","let top=drone?st.h*.75:WHO.on()?WHO.top():run?17:7+6*st.hold;st.go=Math.max(-1,Math.min(1,fw));if(WHO.on()&&WHO.fly()&&dest)st.go=0;")
R32("cam.rotation.set(st.pitch+st.lean,st.yaw,0)}","cam.rotation.set(st.pitch+st.lean,st.yaw,0);WHO.step(dt,g)}")
R32("const high=drone||st.mode==='intro',e=high?320:tier>1?45:78;if((pt","const high=drone||st.mode==='intro',e=high?320:WHO.on()&&WHO.fly()&&st.air>16?170:tier>1?45:78;if((pt")
R32("/* ---------- loop ---------- */",open('src2/who.js').read()+"WHOY=WHO;\n/* ---------- loop ---------- */")
R32("window.__t={","window.__t={WHO,")
R32("function walkTo(X,Y){","function walkTo(X,Y){if(WHO.tap(X,Y))return;")

# buildings drawn by hand in places33.js keep only their outline here
R32("function block(g,gl,b,ox,oz,r,hi,signs,opt){const [ty,fl,raw,fr,name,sty,spec]=b,","function block(g,gl,b,ox,oz,r,hi,signs,opt){const [ty,fl,raw,fr,name,sty,spec]=b;if(sty===40)return;const ")
