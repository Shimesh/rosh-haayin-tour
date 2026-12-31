# 10.0: shops one can walk into (src2/rooms.js)
_K("const SHZ=[];\nfunction shopFront(",open('src2/rooms.js').read()+"const SHZ=[];\nfunction shopFront(")
_K("a1=sd>0?du-.56:W/2;B(0,0,W,.085","a1=sd>0?du-.56:W/2;RM.add({name,s,x,z,n,t,w,y,o0,sd});B(0,0,W,.085")
_K("}s.fragmentShader='#define SKYL\\n'+","}if(!LITE&&(m.userData.sh||'hole' in m.userData)){s.uniforms.shB=RM.US.b;s.uniforms.shS=RM.US.s;s.uniforms.shY=RM.US.y;s.vertexShader='varying vec3 vSh;\\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\n#ifdef USE_INSTANCING\\nvSh=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;\\n#else\\nvSh=(modelMatrix*vec4(transformed,1.)).xyz;\\n#endif');s.fragmentShader='uniform vec4 shB[3],shS[3];uniform vec2 shY[3];varying vec3 vSh;\\n'+s.fragmentShader.replace('void main() {','void main() {\\nfor(int i=0;i<3;i++){if(vSh.y<shY[i].x-.6||vSh.y>shY[i].y)continue;vec2 q=vSh.xz-shB[i].xy;q=vec2(q.x*shB[i].z-q.y*shB[i].w,q.x*shB[i].w+q.y*shB[i].z);if(q.x>shS[i].x&&q.x<shS[i].z&&q.y>shS[i].y&&q.y<shS[i].w&&(q.y<-.03||vSh.y>shY[i].x))discard;}')}s.fragmentShader='#define SKYL\\n'+")
_K("+(m.userData.hole?'hole':'')+","+(m.userData.hole?'hole':'')+(!LITE&&(m.userData.sh||'hole' in m.userData)?'sh':'')+")
_K("mLand.color.setScalar(2.4);","mLand.color.setScalar(2.4);if(!LITE)for(const m of [mCity,mGround,mLand,mWalk])m.userData.sh=1;")
_K("mGlass.userData.tx=1;","mGlass.userData.tx=1;if(!LITE)mGlass.userData.sh=1;")
_K("if(PLC?.step(dt,drone))","RM.step(dt,drone);if(PLC?.step(dt,drone))")
# the malls whose fronts are drawn by hand
_K("if(name)board(name,e.at(m),e.n,Y+(2.74+top)/2,","if(name){const q=e.at(m);RM.add({name,s:SF[name]||{b:bg,f:fg,k:'g'},x:q[0],z:q[1],n:e.n,t:[e.n[1],-e.n[0]],w:w-.1,y:Y+fl-.03,o0:0,sd:1,top:2.72-fl+.03})}if(name)board(name,e.at(m),e.n,Y+(2.74+top)/2,")
_K("board('שופרסל',S1.at(8.6),","{const q=S1.at(8.6),p=S1.at(8.6,.8);RM.add({name:'שופרסל',s:{b:'#d4212b',f:'#ffffff',k:'g',crates:1},x:q[0],z:q[1],n:S1.n,t:[S1.n[1],-S1.n[0]],w:9,y:H(p[0],p[1]),o0:0,sd:1,max:16})}board('שופרסל',S1.at(8.6),")
_K("op(e.at(C),e.n,e.l*.21,3.1,Y+.05,'#1f2a31',0,.08,gl,.6);","{const q=e.at(C),p=e.at(C,.8);RM.add({name:'קניון הסלע',s:{b:'#e9e4da',f:'#3a4a78',k:'g'},x:q[0],z:q[1],n:e.n,t:[e.n[1],-e.n[0]],w:e.l*.21,y:H(p[0],p[1]),o0:0,sd:1,top:3.1,hall:[15.4,42]})}op(e.at(C),e.n,e.l*.21,3.1,Y+.05,'#1f2a31',0,.08,gl,.6);")
_K("window.__t={","window.__t={RM,")
# nothing stands in the middle doorway of a big shop
_K("const u=a0+(a1-a0)*(i+.5)/m;if(!free(u,.7,.2))continue;","const u=a0+(a1-a0)*(i+.5)/m;if(big&&Math.abs(u)<1.65||!free(u,.7,.2))continue;")
_K("const u=a0+(a1-a0)*q;if(!free(u,.85,.2))continue;","const u=a0+(a1-a0)*q;if(big&&Math.abs(u)<1.65||!free(u,.85,.2))continue;")
# a house number that would hang in a shop window goes above the board
_K("y=H(x0+f[0],z0+f[1])+2.05;g.oy=y;","y=H(x0+f[0],z0+f[1])+(SHZ.some(q=>{const dx=x0-q[0],dz=z0-q[1];return Math.abs(dx*q[2]+dz*q[3])<1.8&&Math.abs(dx*q[3]-dz*q[2])<q[4]/2+.4&&q[2]*f[0]+q[3]*f[1]>.7})?4.85:2.05);g.oy=y;")
