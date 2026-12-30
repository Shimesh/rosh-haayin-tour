const V='@V@',F=@F@;
// only the files that changed are fetched again; the rest move over from the version already here
addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(V),old=[];for(const n of await caches.keys())if(n.startsWith('rosh-')&&n!==V){const o=await caches.open(n),m=await o.match('__files');old.push([o,m?await m.json():{}])}
 const get=async f=>{for(const [o,m] of old)if(m[f]===F[f]){const r=await o.match(f);if(r)return c.put(f,r)}
  const r=await fetch(f+'?v='+F[f],{cache:'reload'});if(!r.ok)throw Error(f);const b=await r.arrayBuffer(),h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',b))].map(x=>x.toString(16).padStart(2,'0')).join('');if(!h.startsWith(F[f]))throw Error('hash '+f);
  return c.put(f,new Response(b,{headers:{'Content-Type':r.headers.get('Content-Type')||''}}))};
 const l=Object.keys(F);await Promise.all((/iP(hone|ad|od)/.test(navigator.userAgent)?[0]:[0,1,2,3,4,5]).map(async()=>{while(l.length)await get(l.pop())}));await c.put('__files',new Response(JSON.stringify(F)));await skipWaiting()})()));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('rosh-')&&n!==V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.endsWith('/files.json'))return;
 const k=e.request.mode==='navigate'&&!/licenses/.test(u.pathname)?'index.html':e.request;
 e.respondWith(caches.open(V).then(c=>c.match(k,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
