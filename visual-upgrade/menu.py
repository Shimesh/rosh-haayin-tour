# ---------- 2.6: the menu. `s` is app.js here; the two pages are rewritten below
import re as _re
R("$('sheet').hidden&&$('panel').hidden","!MENU&&$('panel').hidden")
R("const sheet=v=>{$('sheet').hidden=!v;$('shade').hidden=!v;$('more').setAttribute('aria-expanded',v);if(v)closeList(1)};$('more').onclick=()=>sheet($('sheet').hidden);$('sx').onclick=()=>sheet(false);","const sheet=v=>{if(!v&&MENU)menuTo(null)};")
R("else if(!$('sheet').hidden)sheet(false)","else if(!$('about').hidden)$('about').hidden=true;else if(MENU)menuTo(null)")
R("let idleT;function awake()","let MENU=null;let idleT;function awake()") if "let idleT;function awake()" in s else R("function awake()","let MENU=null;function awake()")
R("function mode(m){st.mode=m;","function mode(m){st.mode=m;document.body.dataset.mode=m;")
R("$('tour').lastElementChild.textContent=t?'עצירה':'סיור'","$('tour').lastElementChild.textContent=t?'לעצור את הסיור':'להתחיל סיור'")
R("textContent=v?'נחיתה':'מלמעלה'","textContent=v?'לרחוב':'מלמעלה'")
R("b.setAttribute('aria-pressed',b.dataset.t===k);paint(true);","b.setAttribute('aria-pressed',b.dataset.t===k);paint(true);if(window.__menu)arcDraw();")
s=s.rstrip()+"\n"+open('src2/menu.js').read()
_M=open('src2/menu.html').read();_C=open('src2/menu.css').read()
_M=_re.sub(r'(\d\.\d)00\b',r'\1',_M);INST='<button id="inst" hidden><svg viewBox="0 0 24 24"><path d="M12 4v10M8 10.500 12 14.500l4-4M5 19.500h14"/></svg><span>התקנה</span></button>'
import os as _o
_o.makedirs('html25',exist_ok=True)
for _f,_k in (('pages/app/index.html','app.html'),('site5/index.html','art.html')):
    if not _o.path.exists('html25/'+_k): open('html25/'+_k,'w').write(open(_f).read())
    h=open('html25/'+_k).read()
    a=h.index('<nav id="dock">');b=h.index('</nav>',a)+6;h=h[:a]+_M.replace('INST',INST if 'id="inst"' in h else '')+h[b:]
    a=h.index('<section id="sheet"');b=h.index('</section>',a)+10;cr=_re.search(r'<small>(.*?)</small>',h[a:b],_re.S)[1]
    h=h[:a]+'<section id="about" hidden role="dialog" aria-label="מקורות"><h2>מקורות וקרדיטים</h2>'+cr+'<br><button id="abx">סגירה</button></section>'+h[b:]
    h=_re.sub(r'^#dock[ {].*\n','',h,flags=_re.M);h=h.replace('@media(max-height:480px){#dock button{height:46px;grid-auto-flow:column;gap:6px;width:92px}','@media(max-height:480px){')
    i=h.index('</style></head>') if '</style></head>' in h else h.rindex('</style>');h=h[:i]+_C+h[i:]
    if 'id="inst"' in h: h=h.replace("else b.textContent='ב-Safari","else b.lastElementChild.textContent='ב-Safari")
    open(_f,'w').write(h)
