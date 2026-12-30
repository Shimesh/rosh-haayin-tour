# 9.1: real heights in the Neviim quarter, measured by the shadows of the 2026 aerial photograph (it was a building site when the first heights were taken)
import json as _j32
_K("M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;","""M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;if(T.D&&T.i>4&&T.i<9&&T.j<-4&&T.j>-9)for(const b of T.D.b){if(b[0]!=='apt')continue;const p=b[2],n=p.length>>1;let x=0,y=0;for(let i=0;i<n;i++){x+=p[i*2]/10/n;y+=p[i*2+1]/10/n}x+=ox;y+=oy;const f=FL91.find(q=>Math.abs(q[0]-x)<1.2&&Math.abs(q[1]-y)<1.2);if(!f)continue;b[1]=f[2];
  if(f[2]===9&&n===4){const V=[0,1,2,3].map(i=>[p[i*2],p[i*2+1]]),d=(i,j)=>Math.hypot(V[i][0]-V[j][0],V[i][1]-V[j][1]),[A,B_,C,D]=d(0,1)>=d(1,2)-1?V:[V[1],V[2],V[3],V[0]],L=Math.hypot(B_[0]-A[0],B_[1]-A[1]),W=Math.hypot(D[0]-A[0],D[1]-A[1]),a=(L-164)/2/L,c=26/W,Q=(u,v)=>[A[0]+(B_[0]-A[0])*u+(D[0]-A[0])*v,A[1]+(B_[1]-A[1])*u+(D[1]-A[1])*v].map(Math.round);b[2]=[Q(a,0),Q(1-a,0),Q(1-a,c),Q(1,c),Q(1,1-c),Q(1-a,1-c),Q(1-a,1),Q(a,1),Q(a,1-c),Q(0,1-c),Q(0,c),Q(a,c)].flat();b[7]=3}
  else if(x>2390&&y>-1920&&(f[2]===5||f[2]===6))b[7]=18;else if(f[2]>4)b[10]=1}""")
_K("const NVT=","const FL91="+open('src2/fl91.json').read()+",NVT=")
_K("const K=TS[b[7]];if(K&&K.pent&&b[1]>4){","const K=TS[b[7]];if((K&&K.pent||b[10])&&b[1]>4){")
_K("{wing:1,tile:false,pent:K.pent,F0:top-.12+(b[1]-1)*3.05+.05","{wing:1,tile:false,pent:K&&K.pent||'#eceef0',F0:top-.12+(b[1]-1)*3.05+.05")
