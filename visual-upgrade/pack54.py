# 5.4: shapes packed small. Four corners instead of six for every quad, 24 bytes a corner in steps of four (what the graphics of an iPhone takes as it is)
i=s.index("\n geo(){const g=new THREE.BufferGeometry,n=this.n,w=[");j=s.index("return g}}",i)+len("return g}}")
s=s[:i]+"""
 // as it is, for shapes that are copied or changed afterwards
 geo(){const g=new THREE.BufferGeometry,n=this.n,t=this.t.slice(0,n*3);for(let i=0;i<t.length;i+=3){t[i]*=512;t[i+1]*=512}g.setAttribute('position',new THREE.BufferAttribute(this.p.slice(0,n*3),3));g.setAttribute('normal',new THREE.BufferAttribute(this.q.slice(0,n*3),3,true));g.setAttribute('color',new THREE.BufferAttribute(this.c.slice(0,n*3),3,true));g.setAttribute('tx',new THREE.BufferAttribute(t,3));return g}
 // packed, with the place and the size on the mesh
 mesh(m){const {p,q,c,t,n}=this,g=new THREE.BufferGeometry;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,z0=1e9,z1=-1e9;for(let i=0;i<n*3;i+=3){const x=p[i],y=p[i+1],z=p[i+2];if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;if(z<z0)z0=z;if(z>z1)z1=z}
  const cx=(x0+x1)/2,cy=(y0+y1)/2,cz=(z0+z1)/2,R=Math.max(x1-x0,y1-y0,z1-z0,.02)/2,K=32767/R,same=(a,b)=>{a*=3;b*=3;for(let e=0;e<3;e++)if(p[a+e]!==p[b+e]||t[a+e]!==t[b+e]||q[a+e]!==q[b+e]||c[a+e]!==c[b+e])return false;return true};
  if(Buf.ix.length<n)Buf.ix=new Uint32Array(n*2),Buf.kp=new Uint32Array(n*2);const ix=Buf.ix,kp=Buf.kp;let k=0;for(let i=0;i<n;){if(i+6<=n&&same(i,i+3)&&same(i+2,i+4)){kp[k]=i;kp[k+1]=i+1;kp[k+2]=i+2;kp[k+3]=i+5;ix[i]=k;ix[i+1]=k+1;ix[i+2]=k+2;ix[i+3]=k;ix[i+4]=k+2;ix[i+5]=k+3;k+=4;i+=6}else{for(let e=0;e<3;e++){kp[k+e]=i+e;ix[i+e]=k+e}k+=3;i+=3}}
  const P=new Int16Array(k*4),N=new Int8Array(k*4),C=new Uint8Array(k*4),need=m.userData.tx,T=need?new Int16Array(k*4):null;
  for(let v=0;v<k;v++){const a=kp[v]*3,o=v*4;P[o]=Math.round((p[a]-cx)*K);P[o+1]=Math.round((p[a+1]-cy)*K);P[o+2]=Math.round((p[a+2]-cz)*K);for(let e=0;e<3;e++){N[o+e]=q[a+e];C[o+e]=c[a+e]}}
  if(need){const put=(l)=>{for(let e=0;e<2;e++){let a=1e9,b=-1e9;for(const v of l){const w=t[kp[v]*3+e];if(w<a)a=w;if(w>b)b=w}const d=a<-62||b>62?Math.round((a+b)/2):0,h=(b-a)/2>63?63/((b-a)/2):1;for(const v of l)T[v*4+e]=Math.round((t[kp[v]*3+e]-d)*h*512)}for(const v of l)T[v*4+2]=t[kp[v]*3+2]};for(let i=0,v=0;i<n;){if(ix[i+3]===ix[i]&&i+6<=n&&ix[i+5]===v+3&&ix[i+4]===v+2){put([v,v+1,v+2,v+3]);v+=4;i+=6}else{put([v,v+1,v+2]);v+=3;i+=3}}}
  const A=(k,a,nm)=>{const b=new THREE.InterleavedBuffer(a,4);g.setAttribute(k,new THREE.InterleavedBufferAttribute(b,3,0,nm))};A('position',P,true);A('normal',N,true);A('color',C,true);if(need)A('tx',T,false);g.setIndex(new THREE.BufferAttribute(k<65536?new Uint16Array(ix.subarray(0,n)):ix.slice(0,n),1));
  Buf.back([p,q,c,t],this.cap);this.p=this.q=this.c=this.t=null;this.cap=this.n=0;g.computeBoundingSphere();for(const a of Object.values(g.attributes))a.data.onUpload(freeUp);g.index.onUpload(freeUp);const o=new THREE.Mesh(g,m);o.position.set(cx,cy,cz);o.scale.setScalar(R);o.updateMatrix();o.matrixAutoUpdate=false;return o}}
Buf.ix=new Uint32Array(3e4);Buf.kp=new Uint32Array(3e4);"""+s[j:]
s=s.replace("+=1:0","+=1:0")
R("\\nvT=tx;vY=position.y;","\\nvT=vec3(tx.xy/512.,tx.z);vY=(modelMatrix*vec4(position,1.)).y;")
# every whole mesh made straight from a buffer is packed
import re as _r54
_c=0
def _m(m):
    global _c;_c+=1;return m[1]+'.mesh('+m[2]+')'
for v in ('land','g','gw','w','b','ao'):
    s=_r54.sub(r"new THREE\.Mesh\((%s)\.geo\(\),(m|mLand|mPlain|mCity|mGround|mWalk|mShade)\)"%v,_m,s)
print('packed at',_c)
s=s.replace("const G=b.geo();G.computeBoundingSphere();const o=new THREE.Mesh(G,m);","const o=b.mesh(m);")
R("m.customProgramCacheKey=()=>ground?'ground':'city';return m}","m.customProgramCacheKey=()=>ground?'ground':'city';m.userData.tx=1;return m}")
s=s.replace("Buf.sub=true;let done=0;","BIN.clear();toChip([scene]);let done=0;").replace("BIN.clear();Buf.sub=touch}","BIN.clear()}")
R("if(!m.isMesh||m.isInstancedMesh||!g||!g.attributes.position?.array","if(!m.isMesh||m.isInstancedMesh||m.isSkinnedMesh||!g||!g.attributes.position?.array")
