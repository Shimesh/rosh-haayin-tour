# 4.8: the deck and the floating bridge of the lake carry whoever climbs them; the show can be started on the spot
R("const lift=(x,z)=>{","""// the deck of the lake, its steps, the bridge to the bird hide: height over the water, or null
const DKW=CITY.water,DKP=DKW?[...Array(10)].map((_,j)=>{const i=j-1,q=i/8,o=1.3*Math.sin(q*6.28);return i<0?[-10.9,28.1]:[-9.4+22*q+.64*o,29.6+18.6*q-.77*o]}):[];
const deckAt=(x,z)=>{if(!DKW)return null;const [fx,fy,rx,ry,vx,vy]=DKW.ax,X=x-fx,Y=-z-fy;if(X*X+Y*Y>4200)return null;const u=X*rx+Y*ry,v=X*vx+Y*vy;
 if(u>14.35&&u<27.65&&v>-6.3&&v<6.1)return v>-4.5?.92:v>-5.1?.69:v>-5.7?.46:.23;
 const [gu,gv]=[DKP[9][0]+1.6,DKP[9][1]+.3];if(Math.abs(u-gu)<1.45&&Math.abs(v-gv)<1.45)return .68;
 for(let i=0;i<9;i++){const a=DKP[i],b=DKP[i+1],A=b[0]-a[0],B=b[1]-a[1],t=((u-a[0])*A+(v-a[1])*B)/(A*A+B*B);if(t<-.05||t>1.05)continue;if(Math.abs((u-a[0])*B-(v-a[1])*A)/Math.hypot(A,B)<.55)return i?.68:Math.max(0,Math.min(1,t))*.68}return null};
const lift=(x,z)=>{const dk=deckAt(x,z);if(dk!==null)return Math.max(0,DKW.lake[0][0]+dk-H(x,z));""")
R("const hit=(x,z)=>{if(UPT","const hit=(x,z)=>{if(!drone&&WHOY.y<-1e8&&!(SHW&&SHW.hit(x,z))&&deckAt(x,z)!==null)return false;if(UPT")
R("  B(21,1,14,11,.1,.82,WR);","  B(21,-4.8,14,.6,-.2,.69,WR);B(21,-5.4,14,.6,-.2,.46,WR);B(21,-6,14,.6,-.2,.23,WR);for(const [v,h] of [[-4.8,.69],[-5.4,.46],[-6,.23]])B(21,v-.02,14.1,.64,h-.05,h+.01,WD);\n  {const a=at(-10.9,28.1),b=at(-9.4,29.6),l=Math.hypot(b[0]-a[0],b[1]-a[1]),q=[(b[0]-a[0])/l,(b[1]-a[1])/l],m=[-q[1]*.9,q[0]*.9],V=(p,s,y)=>[p[0]+m[0]*s,y,p[1]+m[1]*s];g.quad(V(a,1,.02),V(b,1,.69),V(b,-1,.69),V(a,-1,.02),WD,SLAT,1,1.6);g.quad(V(a,-1,.02),V(b,-1,.69),V(b,1,.69),V(a,1,.02),WD,SLAT,1,1.6);for(const s of [-1,1]){g.quad(V(a,s,-.2),V(b,s,-.2),V(b,s,.69),V(a,s,.02),WR,SLAT,1,.5);g.quad(V(b,s,-.2),V(a,s,-.2),V(a,s,.02),V(b,s,.69),WR,SLAT,1,.5)}}\n  B(21,1,14,11,.1,.82,WR);")
R("if(u>13.6&&u<28.4||","const v_=((a[0]-fx)*vx+(-a[1]-fy)*vy);if(u>13.6&&u<28.4||Math.hypot(u+9.9,v_-29)<2.6||")
R("if(q&&q!==inAt){inAt=q;$('gohall').textContent=q.b}","if(q&&(q!==inAt||q.k==='lake')){inAt=q;$('gohall').textContent=q.k==='lake'&&SHW?.on()?'לסיים את ההופעה':q.b}")
R("$('gohall').onclick=()=>!UPT&&EXP?.any","$('gohall').onclick=()=>inAt?.k==='lake'&&!UPT&&!EXP?.any?show('lake'):!UPT&&EXP?.any")
R("INSIDE.push({k:'mus'","INSIDE.push({k:'lake',x:150,z:-458,r:62,b:'להתחיל הופעה באגם'},{k:'mus'")
R("window.__t={","window.__t={deckAt,")

# levtal: the old block, its roof and its fronts give way to the new one
s=s.replace("HOL={b:[0,1,2].map","HOL={b:[0,1,2,3,4].map").replace("s:[0,1,2].map(()=>new THREE.Vector4(0,0,0,0))","s:[0,1,2,3,4].map(()=>new THREE.Vector4(0,0,0,0))").replace("uniform vec4 hoB[3],hoS[3]","uniform vec4 hoB[5],hoS[5]").replace("for(int i=0;i<3;i++){vec2 q=vHo","for(int i=0;i<5;i++){vec2 q=vHo")
R(" {const X=402,Z=392,y=H(404,386);"," if(0){const X=402,Z=392,y=H(404,386);")
R(" {const px=(X,Z)=>[375+(X-755)*.159"," if(0){const px=(X,Z)=>[375+(X-755)*.159")
R("const lift=(x,z)=>{const dk=","const lift=(x,z)=>{const lt=EXP?.LT.ground(x,z);if(lt!=null)return lt-H(x,z);const dk=")
R("const hit=(x,z)=>{if(!drone&&WHOY","const hit=(x,z)=>{if(!drone&&WHOY.y<-1e8&&EXP?.LT.hit(x,z))return true;if(!drone&&WHOY")
s=s.replace("let WHOY={y:-1e9},EXP=null;","");R("const lift=(x,z)=>{const lt","let WHOY={y:-1e9},EXP=null;\nconst lift=(x,z)=>{const lt")
