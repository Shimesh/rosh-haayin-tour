# 5.2: the opening screen, the menus and the panels; the version and the maker are written in from pkg.sh
import json as _j,re as _r,urllib.parse as _u
_v52=_r.search(r'android:versionName="([\d.]+)"',open('pkg.sh').read())[1]
_I=dict(find='<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.500 4.500"/>',place='<path d="M12 21s6.500-6.200 6.500-11a6.500 6.500 0 0 0-13 0c0 4.800 6.500 11 6.500 11z"/><circle cx="12" cy="10" r="2.300"/>',street='<path d="M8 3.500 5 20.500M16 3.500l3 17M12 4v3M12 10.500v3M12 17v3"/>',hood='<path d="M3.500 11 9 6.500l5.500 4.500v9h-11zM14.500 12h6v8h-6M7.500 20v-4h3v4"/>',school='<path d="m2.500 9 9.500-4.500L21.500 9 12 13.500zM6.500 11v5c3 2.300 8 2.300 11 0v-5"/>',play='<path d="M5 20 9 5h7M16 5v15M9.500 5v0M8 12h8M12 5v7"/>',syn='<path d="m12 3.500 7.400 12.800H4.600zM12 20.500 4.600 7.700h14.800z"/>',shelter='<path d="M12 3.500 19 6v6c0 4.500-3.500 7.300-7 8.500-3.500-1.200-7-4-7-8.500V6z"/>',food='<path d="M7 3.500v7a2 2 0 0 1-4 0M5 3.500V20.500M3 3.500v6M17 20.500V3.500c-3 1-4 4.500-4 9h4"/>',health='<path d="M12 5v14M5 12h14" stroke-width="3.500"/>',money='<path d="M3.500 9.500 12 4.500l8.500 5zM6 10v7M10 10v7M14 10v7M18 10v7M4 20h16"/>',sport='<path d="M7 8v8M4 10v4M17 8v8M20 10v4M7 12h10"/>',history='<path d="M4 20V8h2.500v2H9V8h2v2h2V8h2v2h2.500V8H20v12zM10 20v-4h4v4"/>',shop='<path d="M5 8.500h14l1 11.500H4zM8.500 11V7.500a3.500 3.500 0 0 1 7 0V11"/>',fuel='<path d="M4 20.500v-16h9v16M3 20.500h11M4 10h9M13 12h2.500v5a1.700 1.700 0 0 0 3.500 0V9l-3-3"/>',super='<path d="M3 4.500h2.500l2.500 11h9.500l2.500-8H6.500"/><circle cx="9" cy="19" r="1.400"/><circle cx="16.500" cy="19" r="1.400"/>',car='<path d="M4 15.500v-3l1.800-1 1.700-4h9l1.700 4 1.800 1v3zM6 15.500V18M18 15.500V18M7.500 13h.1M16.500 13h.1"/>',biz='<path d="M5 20.500v-16h9v16M14 9.500h5v11M3 20.500h18M8 8h.1M11 8h.1M8 12h.1M11 12h.1M8 16h.1M11 16h.1"/>')
_uri=lambda p:"url(\"data:image/svg+xml,"+_u.quote('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#000" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'+p+'</svg>')+"\")"
_K=dict(street='#c9661c',hood='#2a62bd',school='#8a55a8',gan='#a65590',play='#3f8f4e',sport='#3f8f4e',syn='#4c6fb0',shelter='#6a7787',food='#b9702a',health='#bf4640',money='#4a7f74',history='#97753f',shop='#8b6b2e',mall='#8b6b2e',fuel='#0f7d68',super='#2f7a93',car='#5b6b80',biz='#4f6480')
_css=':root{'+''.join(f'--m-{k}:{_uri(p)};' for k,p in _I.items())+'}'+open('src2/ui52.css').read()+''.join(f'#list .k-{k}{{--k:{c};--m:var(--m-{ {"gan":"play","mall":"shop"}.get(k,k)})}}' for k,c in _K.items())
_s=lambda p,x='':f'<svg viewBox="0 0 24 24" aria-hidden="true"{x}>{p}</svg>'
_walk='<circle cx="13" cy="4.500" r="1.900"/><path d="m8 20.500 2.500-5.500 2.500 2 1.500 4M10.500 15l1-6.200L15 11l2.800.8M11.500 8.800 8.300 11 7.500 14"/>'
_bike='<circle cx="6" cy="15.500" r="3.800"/><circle cx="18" cy="15.500" r="3.800"/><path d="M6 15.500 9.500 9h6l2.500 6.500M9.500 9l3 6.500H6M12.500 15.500l3-6.500-.8-2.500h2M8 7h3"/>'
_fly='<rect x="9" y="9.500" width="6" height="5" rx="1.500"/><path d="M9.500 10 6 7M14.500 10 18 7M9.500 14 6 17M14.500 14l3.500 3M3 7h6M15 7h6M3 17h6M15 17h6"/>'
_intro=f'''<div id="intro"><div id="ibox"><div id="ihd"><h1><span><small>סיור בתלת-ממד <i lang="en">Rosh HaAyin</i></small>ראש העין</span></h1>
<div id="iby">יצירה של <b>ירון אורבך</b><span>גרסה {_v52}</span><div id="inow"></div></div></div>
<div id="load">טוען את העיר…</div>
<div id="go" hidden><button id="g1">{_s('<path d="M8 5.500v13l10.500-6.500z"/>')}<span>להתחיל סיור מודרך</span></button><button id="gw" class="w">{_s(_walk)}ברגל</button><button id="gb" class="w">{_s(_bike)}אופניים</button><button id="gc" class="w">{_s(_I['car'])}רכב</button><button id="g2" class="w">{_s(_fly)}מלמעלה</button><button id="g3">{_s(_I['find'])}<span>כתובת, רחוב או מקום</span></button></div>
<div id="ift"><span>© 2026 ירון אורבך. כל הזכויות שמורות</span><button id="gn">מה חדש</button></div></div></div>'''
_nw='<h2>מה חדש</h2><ul id="news">'+''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in _j.load(open('src2/news.json')))+'</ul>'
_place='<path d="M4 9.500 5.500 4.500h13L20 9.500M4 9.500a2.700 2.700 0 0 0 5.300 0 2.700 2.700 0 0 0 5.400 0 2.700 2.700 0 0 0 5.300 0M5.500 12.500v7.500h13v-7.500M10 20v-4.500h4V20"/>'
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read()
    h=_r.sub(r'<style id="ui52">.*?</style>','',h,flags=_r.S);h=h.replace('</head>','<style id="ui52">'+_css+'</style></head>',1)
    a=h.index('<div id="intro">');b=h.index('<script',a);h=h[:a]+_intro+'\n'+h[b:]
    # about: who, which version, what is new; the long list of sources folds away
    h=h.replace('<span>מקורות</span>','<span>אודות</span>').replace('aria-label="מקורות"','aria-label="אודות"')
    h=_r.sub(r'<p id="by">.*?</p>','',h,flags=_r.S);a=b=h.index('>',h.index('<section id="about"'))+1
    h=h[:a]+f'<p id="by"><b>סיור בראש העין</b><br>יצירה: ירון אורבך<br>© 2026 ירון אורבך. כל הזכויות שמורות.<br><span class="v">גרסה {_v52}</span></p>'+h[b:]
    if 'id="news"' in h: h=_r.sub(r'<h2>מה חדש</h2><ul id="news">.*?</ul>',lambda m:_nw,h,flags=_r.S)
    else:
        a=h.index('<h2>מקורות וקרדיטים</h2>');b=h.index('<br><button id="abx">',a)
        h=h[:a]+_nw+'<details><summary>מקורות וקרדיטים</summary><p>'+h[a+len('<h2>מקורות וקרדיטים</h2>'):b]+'</p></details>'+h[b+4:]
    # tours page
    if 'id="ways"' not in h:
        def Q(a,b):
            global h
            assert h.count(a)==1,(_f,h.count(a),a[:70]); h=h.replace(a,b)
        Q('<div id="routes"></div>','<div class="seg" id="ways" role="group" aria-label="איך מסיירים"><button data-w="0" aria-pressed="true">ברגל</button><button data-w="1" aria-pressed="false">באופניים</button></div><div id="routes"></div>')
        Q('<h2>חיי העיר</h2><div class="cards">','<h2>חיי העיר</h2><h3>להיכנס פנימה</h3><div class="cards">')
        Q('<button id="dayb"',f'<button id="in-lev" style="--c:#8fd0e8">{_s(_place)}<b>מרכז לב טל</b><small></small></button></div><h3>לשחק עם העיר</h3><div class="cards two2"><button id="dayb"')
        for t in ('להיכנס למופע','ישר לשער המבצר','שתי קומות של חנויות','להקים או לסיים ערב'): Q('<small>'+t+'</small>','')
        h=h.replace('<b>מרכז לב טל</b><small></small>','<b>מרכז לב טל</b>')
        Q('<small>כל האוטובוסים ב-2 דקות</small>','<small>24 שעות ב-2 דקות</small>');Q('<small>מזג אוויר, סצנות ואורחים</small>','<small>מזג אוויר ואורחים</small>')
        Q('<span>אודות</span></button></div>','<span>אודות</span></button></div><button id="ver"></button>')
    h=_r.sub(r'<button id="ver">.*?</button>',f'<button id="ver">גרסה {_v52} · יצירה: <b>ירון אורבך</b></button>',h)
    h=h.replace('האוטובוסים בשתי דקות','24 שעות ב-2 דקות').replace('placeholder="כתובת, בית ספר, גן, עסק…"','placeholder="כתובת, רחוב או מקום"')
    if '__open' not in h and "s.register('sw.js'" in h:
        a=h.index("s.register('sw.js'");b=h.index(".catch(()=>{});",h.index("setInterval(u,18e5)",a))+len(".catch(()=>{});")
        h=h[:a]+"let go=()=>{go=()=>{};"+h[a:b]+"};window.__open=()=>setTimeout(()=>go(),5000);setTimeout(()=>go(),9e5);"+h[b:]
    h=h.replace('window.__open=()=>setTimeout(()=>go(),5000)',"window.__open=()=>setTimeout(()=>go(),/iP(hone|ad|od)/.test(navigator.userAgent)?45000:5000)").replace("const go=()=>{let t=0;try{t=+sessionStorage.lost||0","window.__heavy?.();const go=()=>{let t=0;try{t=+sessionStorage.lost||0")
    h=h.replace('window.__open=()=>setTimeout(','window.__open=()=>/[?&]perf/.test(location.search)||setTimeout(')   # no big download while the speed is being measured
    open(_f,'w').write(h)
# the hills beyond the map: a finer grid, so their slopes are measured over its own step
for _f in ('pages/app/app.js','site5/app.js','web/app.js'):
    q=open(_f).read();n=q.count("at(c+1,r))/1000")
    if n: open(_f,'w').write(q.replace("at(c+1,r))/1000","at(c+1,r))/(2*F.g)").replace("at(c,r-1))/1000","at(c,r-1))/(2*F.g)"))
