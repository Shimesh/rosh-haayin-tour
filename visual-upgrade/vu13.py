# loading on a weak network: a file that stops arriving is asked for again, the screen shows that things move, and a failure is said out loud
_K("let got=0;const count=p=>","""const DLN={b:0,open:false,txt:''};
const fetch=(()=>{const F=window.fetch.bind(window),D='מ״ב';if(IOS)return F;
 const iv=setInterval(()=>{const e=$('load');if(!e||e.hidden||DLN.open){clearInterval(iv);return}if(!/^(טוען|מוריד)/.test(e.textContent))return;const t=e.textContent.split(' · ')[0],m=(DLN.b/1048576).toFixed(1);e.textContent=t+' · '+m+' '+D+(DLN.w>0?' · הרשת איטית, ממשיך לנסות':'')},400);
 return async(u,o)=>{if(o||typeof u!=='string'||/^[a-z]+:|^\\/\\//i.test(u))return F(u,o);
  for(let n=0;;n++){const c=new AbortController;let t,slow=0;const live=()=>{clearTimeout(t);t=setTimeout(()=>{slow=1;c.abort()},12000+n*6000)};let sum=0;try{live();const r=await F(u,{signal:c.signal});if(!r.ok||!r.body){clearTimeout(t);if(r.status>=500&&n<6)throw Error(r.status);return r}const R=r.body.getReader(),a=[];for(;;){live();const {done,value}=await R.read();if(done)break;a.push(value);sum+=value.length;DLN.b+=value.length}clearTimeout(t);if(n)DLN.w--;return new Response(new Blob(a),{status:200,headers:{'Content-Type':r.headers.get('Content-Type')||''}})}
   catch(e){clearTimeout(t);DLN.b-=sum;if(n>=7){DLN.w=0;throw e}if(!n)DLN.w=(DLN.w||0)+1;await new Promise(r=>setTimeout(r,slow?50:Math.min(6000,600*2**n)))}}}})();
const imgAt=f=>fetch(f).then(r=>{if(!r.ok)throw Error(f);return r.blob()}).then(b=>{const u=URL.createObjectURL(b);return new THREE.TextureLoader().loadAsync(u).catch(()=>new THREE.TextureLoader().loadAsync(f)).finally(()=>URL.revokeObjectURL(u))});
addEventListener('error',e=>{if(DLN.open||e.target!==window)return;const l=$('load');if(l&&!l.hidden&&!/נכשלה/.test(l.textContent))l.textContent='הטעינה נכשלה. רעננו את הדף כדי לנסות שוב. ('+String(e.message||e).slice(0,80)+')'});
let got=0;const count=p=>""")
_K("new THREE.TextureLoader().loadAsync(f).then(t=>{t.flipY=false;t.colorSpace=i?","imgAt(f).then(t=>{t.flipY=false;t.colorSpace=i?")
_K("const CARX=await(async()=>{","say('טוען רכבים…');const CARX=await(async()=>{")
_K("$('intro').classList.add('ready');$('load').hidden=true;","DLN.open=true;$('intro').classList.add('ready');$('load').hidden=true;")
# on a phone the full car is for the ones beside you; it is chosen again every few steps
_K("NR=weak?20:34;let b=0;for(const c of CAR?.LEFT","NR=touch?21:weak?20:34;let b=0;for(const c of CAR?.LEFT")
_K("(drone?st.h<CFAR+20?15:120:12)||drone","(drone?st.h<CFAR+20?15:120:touch?6:12)||drone")
