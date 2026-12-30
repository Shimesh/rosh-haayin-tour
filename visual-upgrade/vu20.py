# 8.2: no long pictures while a street is being built: the packing of a big shape and its cutting into squares are done in slices
import re as _re20
_a=s.index(' mesh(m){const {p,q,c,t,n}=this,'); _b=s.index('\nBuf.ix=new Uint32Array(3e4)',_a); _m=s[_a:_b]; assert _m.endswith('return o}}')
_g=_m[:-1].replace(' mesh(m){',' *slices(m){',1)
def _q(a,b,n=1):
    global _g
    assert _g.count(a)==n,(_g.count(a),a[:80]); _g=_g.replace(a,b)
_q("for(let i=0;i<n*3;i+=3){const x=p[i]","for(let i=0;i<n*3;i+=3){if(i%36864===36861)yield;const x=p[i]")
_q("if(Buf.ix.length<n)Buf.ix=new Uint32Array(n*2),Buf.kp=new Uint32Array(n*2);const ix=Buf.ix,kp=Buf.kp;let k=0;for(let i=0;i<n;){","const ix=new Uint32Array(n+6),kp=new Uint32Array(n+6);yield;let k=0,z_=0;for(let i=0;i<n;){if(i-z_>9000){z_=i;yield}")
_q("for(let v=0;v<k;v++){const a=kp[v]*3,o=v*4;","for(let v=0;v<k;v++){if((v&8191)===8191)yield;const a=kp[v]*3,o=v*4;")
_q("for(let i=0,v=0;i<n;){if(ix[i+3]===ix[i]","let z2=0;for(let i=0,v=0;i<n;){if(i-z2>5000){z2=i;yield}if(ix[i+3]===ix[i]")
_q("Buf.back([p,q,c,t],this.cap)","yield;Buf.back([p,q,c,t],this.cap)")
s=s[:_b-1]+'\n'+_g+'}'+s[_b:]
_K("const cells=(o,ox,oz)=>{const g=o.geometry","const cells=function*(o,ox,oz){const g=o.geometry")
_K("thin=new Uint8Array(I.length/3);for(let i=0;i<I.length;i+=3){let x=0,z=0;","thin=new Uint8Array(I.length/3);for(let i=0;i<I.length;i+=3){if(i%12288===12285)yield;let x=0,z=0;")
_K("for(const [c,n] of Q){const ix=new I.constructor(n);","for(const [c,n] of Q){yield;const ix=new I.constructor(n);")
_K("yield;const mk=(b,m,cast)=>{if(!b.n)return;const x=b.mesh(m);if(!hi)","yield;const mk=(b,m,cast,x=null)=>{if(!b.n&&!x)return;x??=b.mesh(m);if(!hi)")
_K("mk(g,mCity,hi);if(out.length>nG)","mk(g,mCity,hi,hi&&g.n?yield* g.slices(mCity):null);if(out.length>nG)")
_K("out.splice(nG,1,...cells(w,ox,oz))","out.splice(nG,1,...(yield* cells(w,ox,oz)))")
# roads, pavements and fences are laid in shorter turns too
_K("   for(let i=0;i<ix.length;i+=3){const P=[0,1,2].map(e=>[v[ix[i+e]*2]/10,v[ix[i+e]*2+1]/10]);drape(gw,T,P,q,l,s);","   for(let i=0;i<ix.length;i+=3){if(i%180===177)yield;const P=[0,1,2].map(e=>[v[ix[i+e]*2]/10,v[ix[i+e]*2+1]/10]);drape(gw,T,P,q,l,s);")
_K(" if(g.n)keep(g.mesh(mGround),-90);if(gw.n)keep(gw.mesh(mWalk));yield;"," yield;if(g.n)keep(yield* g.slices(mGround),-90);yield;if(gw.n)keep(yield* gw.slices(mWalk));yield;")
_K("if(w.n){const m=keep(w.mesh(mCity));T.fen=m}return o}","if(w.n){const m=keep(yield* w.slices(mCity));T.fen=m}return o}")
_L=s.index('function* fences(g,L,T,D,hi){'); _e=s.index('\n// a shop: lit glass',_L); _f=s[_L:_e]; assert _f.count('if(hi)yield}')==1,_f.count('if(hi)yield}'); s=s[:_L]+_f.replace('if(hi)yield}','yield}')+s[_e:]
