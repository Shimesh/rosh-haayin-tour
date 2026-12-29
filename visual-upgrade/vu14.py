# 8.1 menus: places, display and about each hold their own things; no photographs, no street view link, no list of news
def _cut(a,b):
    global s
    i=s.index(a); j=s.index(b,i); assert s.count(a)==1; s=s[:i]+s[j:]
_K("$('gc').onclick=()=>{begin('walk');WHO.set('car')};$('gn').onclick=()=>$('abt').onclick();","$('gc').onclick=()=>{begin('walk');WHO.set('car')};")
_K(";$('real').href=`https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=${la},${lo}&heading=${Math.round(((-st.yaw*180/Math.PI)%360+360)%360)}`","")
_cut("function photos(){openList()","window.__back=()=>")
_K("if(!$('shot').hidden){$('shot').hidden=true;return true}","")
_K("LM,photos,PHOTOS,find","LM,find")
_K("$('ver').onclick=()=>$('abt').onclick();","window.__inst=()=>{$('abt').onclick();$('dl').scrollIntoView({block:'start'})};")
# the passport is one of the places
_K("$('again').after(BT);{const c=","{const c=")
_K("<b>אתרים ומערות</b>'","<b>דרכון העיר</b><small></small>'")
_K("BT.style.setProperty('--w',n/PASS.length*100+'%')","{const q=$('in-pass');if(q)q.querySelector('small').textContent=n+' מתוך '+PASS.length+' חותמות'}")
_K("$('sky').after(d);const s=document.createElement('style')","$('fxat').replaceWith(d);$('fxh').hidden=false;const s=document.createElement('style')")
_K("b.onclick=()=>setScene(k);S0.append(b)","b.onclick=()=>setScene(k);S0.append(b)")
_K("$('dayb').hidden=!DATA_;","$('dayb').hidden=!DATA_;")
# ---- the search
_K("const CHIPS=['תחנת דלק','סופרמרקט','מוסך','בית ספר','גן ילדים','גן שעשועים','בית כנסת','מקלט','מסעדה','בית מרקחת'];",
"const CHIPS=[['סופרמרקט','super'],['מסעדה','food','אוכל'],['בית מרקחת','health','מרקחת'],['תחנת דלק','fuel','דלק'],['גן שעשועים','play','שעשועים'],['בית ספר','school','בתי ספר'],['גן ילדים','gan','גנים'],['בית כנסת','syn','בתי כנסת'],['מוסך','car'],['מקלט','shelter','מקלטים']];let QRY='';const mark=(e,n)=>{const q=QRY.trim(),i=q.length>1?n.indexOf(q):-1;e.textContent='';if(i<0){e.textContent=n;return}const m=document.createElement('mark');m.textContent=q;e.append(n.slice(0,i),m,n.slice(i+q.length))};")
_K("t.textContent=o.n;s.textContent=[...new Set(","mark(t,o.n);s.textContent=[...new Set(")
i=s.index("function fill(q=''){"); j=s.index("\n const r=find(q)",i)
s=s[:i]+"""const head=(L,t,b,f)=>{const h=document.createElement('h3');h.textContent=t;if(b){const x=document.createElement('button');x.textContent=b;x.onclick=f;h.append(x)}L.append(h)};
function every(k){const L=$('list');L.textContent='';L.scrollTop=0;const l=ITEMS.filter(o=>o.k===k).sort((a,b)=>a.n.localeCompare(b.n,'he'));head(L,`${k==='hood'?'כל השכונות':'כל הרחובות'} (${l.length})`,'חזרה',()=>fill());for(const o of l)row(L,o)}
function fill(q=''){const L=$('list');QRY=q;$('fx0').hidden=!q;L.textContent='';L.scrollTop=0;if(!q.trim()){if(RECN.length){head(L,'חיפושים אחרונים','ניקוי',()=>{RECN=[];try{localStorage.removeItem('rec')}catch{}fill()});for(const o of RECN.slice(0,4))row(L,o)}
 head(L,'מה מחפשים?');const c=document.createElement('div');c.className='cats';for(const [w,k,n] of CHIPS){const b=document.createElement('button'),i=document.createElement('i'),t=document.createElement('span');b.className='k-'+k;t.textContent=n||w;b.append(i,t);b.onclick=()=>{$('find').value=w;fill(w)};c.append(b)}L.append(c);
 const a=document.createElement('div');a.className='alls';for(const [k,n] of [['hood','כל השכונות'],['street','כל הרחובות']]){const b=document.createElement('button');b.textContent=n;b.onclick=()=>every(k);a.append(b)}L.append(a);head(L,'מקומות חשובים');for(const l of LM)if(l.tag)row(L,l);return}"""+s[j:]
_K("p.textContent='לא מצאתי. נסו מילה אחת מהשם, או רחוב ומספר בית';L.append(p)","p.textContent=`לא מצאתי את \"${q.trim()}\". אפשר לנסות רק מילה אחת מהשם, או רחוב ומספר בית.`;p.className='none';L.append(p)")
_K("$('px').onclick=()=>closeList();$('find').oninput=","$('px').onclick=()=>closeList();$('fx0').onclick=()=>{$('find').value='';fill();$('find').focus()};$('find').oninput=")
_K("if(!$('list').childElementCount)fill();if(!touch)$('find').focus()}","if(!$('find').value)fill();if(!touch)$('find').focus()}")
_K("openList();$('find').value='';const L=$('list');L.textContent='';L.scrollTop=0;const h=document.createElement('h3');h.textContent='דרכון העיר","openList();$('find').value='';$('fx0').hidden=true;const L=$('list');L.textContent='';L.scrollTop=0;const h=document.createElement('h3');h.textContent='דרכון העיר")
_K("if(e.key==='Enter'){const b=$('list').querySelector(':scope>button');if(b)b.click()}","if(e.key==='Enter'){const b=$('find').value.trim()&&$('list').querySelector(':scope>button');if(b)b.click()}")
