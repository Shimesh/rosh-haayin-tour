# the garden of Tapuach 4 lies a storey below the street: three cuts in the hill, and the floor one walks on there
s=s.replace("[0,1,2,3,4].map(()=>new THREE.Vector4","[0,1,2,3,4,5,6,7,8].map(()=>new THREE.Vector4").replace("hoB[5],hoS[5]","hoB[9],hoS[9]").replace("i<5;i++){vec2 q=vHo","i<9;i++){vec2 q=vHo")
R("const lift=(x,z)=>{","""const YRD=(()=>{const y=78.45,DX=-1.9,DZ=-3.7,A=[[-98.9,172.9,Math.atan2(.349,.937),.25,.3,10.5,15.9],[-104.5,158,Math.atan2(.55,.835),.3,.2,19.6,12]];
 // each cut is a rectangle turned about its corner
 A.forEach(([X,Z,a],i)=>{HOL.b[5+i].set(X,Z,Math.cos(a),Math.sin(a))});HOL.s[5].set(.25,-15.9,10.5,-.3);HOL.s[6].set(.3,.2,19.6,12);HOL.b[7].set(0,0,1,0);HOL.s[7].set(-83.6,151.9,-81,172.9);HOL.b[8].set(0,0,1,0);HOL.s[8].set(-88.1,147.2,-81,158);
 const m=L=>L.map(([a,b])=>[a+DX,-b+DZ]),GP=m([[-99.35,-170.35],[-102.6,-161.7],[-86.2,-150.9],[-79.3,-150.9],[-79.3,-163],[-81.4,-163],[-81.4,-170.35]]),UP=m([[-96.7,-177.1],[-91,-177.1],[-91,-170.35],[-99.35,-170.35]]);
 // the way down from the gate: a gentle ramp, twelve steps, and the paved yard by the wing
 const f=(x,z)=>{if(x<-106||x>-80.9||z<146||z>173.6)return null;if(x>-83.4&&x<-81.05&&z>=159.3&&z<172.95){if(z>169.2)return y+1.98+(H(x,172.95)-y-1.98)*(z-169.2)/3.75;return z>165.12?y+.165*Math.min(12,Math.ceil((z-165.12)/.34)):y}if(inPoly(UP,x,z))return f.up;return inPoly(GP,x,z)?y:null};f.y=y;f.up=80.12;return f})();
// the public steps to Etrog street: four at a time, with a landing before each flight
const PTH=(()=>{const X=-99.8,Z=176.9,c=-.3163,s=-.9487,P=4.3,E=[0,1,2,3,4].map(k=>H(X+c*P*k,Z+s*P*k)+.22),at=u=>{const k=Math.min(3,Math.floor(u/P)),v=u-k*P;return E[k]-(v<1.82?0:(E[k]-E[k+1])/4*Math.min(4,Math.ceil((v-1.82)/.62)))},f=(x,z)=>{const a=x-X,b=z-Z,u=a*c+b*s,t=a*s-b*c;return u<0||u>=17.2||Math.abs(t)>1.3?null:at(u)};return Object.assign(f,{X,Z,c,s,P,at,L:17.2})})();
const lift=(x,z)=>{const yd=YRD(x,z)??PTH(x,z);if(yd!==null)return yd-H(x,z);""")

