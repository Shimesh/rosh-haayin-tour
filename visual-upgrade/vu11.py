# one number on a house, once. The older plates stay only where the municipal list has none; several addresses of one door hang one above the other
_K("function plates(g,T,D){const p=[],u=[],nn=[],ix=[];for(const [X,Y,a,n] of D.h||[]){const x0=T.i*S+X/10,z0=-T.j*S-Y/10,","""const HPN=(()=>{const hp=CITY.hp||[],G=new Map;for(let i=0;i<hp.length;i+=4){const k=Math.floor(hp[i]/200)+'_'+Math.floor(hp[i+1]/200);G.has(k)?G.get(k).push(i):G.set(k,[i])}
 const all=(x,z,R)=>{const o=[],a=Math.floor(x/20),b=Math.floor(-z/20);for(let i=-1;i<2;i++)for(let j=-1;j<2;j++)for(const k of G.get((a+i)+'_'+(b+j))||[])if(Math.hypot(hp[k]/10-x,-hp[k+1]/10-z)<R)o.push(k);return o};
 // addresses that share a door: [sideways, up] for each of them
 const S1=new Map,seen=new Set;for(let i=0;i<hp.length;i+=4){if(seen.has(i))continue;const g=[i];seen.add(i);for(let q=0;q<g.length;q++)for(const k of all(hp[g[q]]/10,-hp[g[q]+1]/10,1.7))if(!seen.has(k)&&Math.abs(Math.sin((hp[k+2]-hp[i+2])/200))<.3){seen.add(k);g.push(k)}
  if(g.length>1){const v=k=>parseInt(CITY.hn[hp[k+3]][1])||0;g.sort((a,b)=>v(a)-v(b));const B=[hp[i]/10,-hp[i+1]/10,hp[i+2]/100];if(g.length>3)g.forEach((k,q)=>S1.set(k,q?0:[...B,0,0,CITY.hn[hp[g[0]+3]][1]+'–'+CITY.hn[hp[g[g.length-1]+3]][1]]));else g.forEach((k,q)=>S1.set(k,[...B,0,(g.length-1-q)*.58]))}}
 return{all,at:k=>S1.get(k),n:S1.size}})();
function plates(g,T,D){const p=[],u=[],nn=[],ix=[];for(const [X,Y,a,n] of D.h||[]){if(HPN.all(T.i*S+X/10,-T.j*S-Y/10,14).length)continue;const x0=T.i*S+X/10,z0=-T.j*S-Y/10,""")
_K("const k=v[1],x=HP[k]/10,z=-HP[k+1]/10;m.material=mat(String(HNS[HP[k+3]][1]));m.position.set(x,H(x,z)+2.45,z);m.rotation.y=HP[k+2]/100;","const k=v[1],q=HPN.at(k);if(q===0){m.visible=false;continue}const a=q?q[2]:HP[k+2]/100,x=q?q[0]:HP[k]/10,z=q?q[1]:-HP[k+1]/10;m.material=mat(q&&q[5]||String(HNS[HP[k+3]][1]));m.position.set(x+(q?Math.cos(a)*q[3]:0),H(x,z)+2.45+(q?q[4]:0),z-(q?Math.sin(a)*q[3]:0));m.rotation.y=a;")
_K("else if(z>.90&&s<4){const c=['#c98f5c'","else if(z>.90&&s<4&&!HPN.all(...at(u,0),1.9).length){const c=['#c98f5c'")
_K("${n.length>3?48:66}px","${n.length>4?36:n.length>3?46:66}px")
_K("window.__t={FXQ,","window.__t={HPN,guide,FXQ,")
