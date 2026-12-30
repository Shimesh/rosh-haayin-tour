import re
# 8.1: the pages of the menu, the search and the opening screen (runs last, on a clean copy kept in src2/base81_*.html)
import shutil as _sh
_GH='https://github.com/shimesh/rosh-haayin-tour/raw/main/download/'
for _f,_b in (('pages/app/index.html','app'),('site5/index.html','art')):
    _sh.copy(_f,f'src2/base81_{_b}.html'); h=open(_f).read()
    def Q(a,b,n=1):
        global h
        assert h.count(a)==n,(_f,h.count(a),a[:70]); h=h.replace(a,b)
    def X(a,b,new='',keep=False):
        global h
        assert h.count(a)==1,(_f,h.count(a),a[:70]); i=h.index(a); j=h.index(b,i)+(0 if keep else len(b)); r=h[i:j]; h=h[:i]+new+h[j:]; return r
    # places
    Q('<h2>חיי העיר</h2><h3>להיכנס פנימה</h3>','<h2>מקומות ותחבורה</h2>'); Q('aria-label="חיי העיר"','aria-label="מקומות ותחבורה"'); Q('<span>חיי העיר</span>','<span>מקומות</span>')
    snd=X('<button id="snd"','</button>'); play=X('<button id="gplay"','</button>'); day=X('<button id="dayb"','</button>')
    Q('<h3>לשחק עם העיר</h3><div class="cards two2"></div>','')
    # display
    play=play.replace('<b>מצב משחק</b><small>מזג אוויר ואורחים</small>','<b>מזג אוויר וסצנות</b><small>גשם, שלג, ערפל ועוד</small>'); assert 'סצנות' in play
    play=re.sub(r'<svg.*?</svg>','<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 15.500a4 4 0 0 1 .3-8 5.500 5.500 0 0 1 10.400 1.600 3.300 3.300 0 0 1-.4 6.400zM8.500 18.500l-1 2M12.500 18.500l-1 2M16.500 18.500l-1 2"/></svg>',play,flags=re.S)
    Q('<div class="tog"><button id="names"','<h3>אווירה</h3><div class="cards two2">'+play+day+'</div><h3 id="fxh" hidden>איכות התמונה</h3><i id="fxat" hidden></i><h3>על המסך</h3><div class="tog"><button id="names"')
    i=h.index('<button id="orb"'); j=h.index('</button>',i)+9; h=h[:j]+snd.replace('צלילי העיר','צלילים')+h[j:]
    X('<button id="pics"','</button>'); X('<a id="real"','</a>'); X('<button id="ver">','</button>')
    X('<figure id="shot"','</figure>')
    Q('<header><b>מצב משחק</b>','<header><b>מזג אוויר וסצנות</b>'); Q('aria-label="מצב משחק"','aria-label="מזג אוויר וסצנות"'); Q('<div id="gst" class="pills"></div>','<h3>אורחים בעיר</h3><div id="gst" class="pills"></div>')
    # about: once, and how to install
    v=_v52
    X('<p id="by">','</ul>','<p id="by"><b>סיור בראש העין</b> <span class="v">גרסה '+v+'</span><br>© 2026 ירון אורבך. כל הזכויות שמורות.</p><div id="dl"><h2>להתקין במכשיר</h2><div><a href="'+_GH+'rosh-haayin-tour.apk">אנדרואיד</a><a href="'+_GH+'rosh-haayin-tour.exe">ווינדוס</a><button id="dlip">אייפון</button></div><p id="dlt">באנדרואיד ובווינדוס פותחים את הקובץ אחרי ההורדה ומאשרים. ייתכן שתופיע אזהרה, כי האפליקציה לא מגיעה מהחנות.</p></div>')
    # the opening screen
    X('<div id="ift">','</div>','<div id="ift" hidden></div>')
    # the search
    Q('<div><input id="find" type="search" placeholder="כתובת, רחוב או מקום"','<div><label id="srch"><input id="find" type="search" enterkeyhint="search" placeholder="לאן הולכים?"'); Q('<button id="px">סגירה</button>','<button id="fx0" aria-label="ניקוי" hidden></button></label><button id="px">ביטול</button>')
    css='''
#panel{width:min(480px,100vw)!important}#panel>div:first-child{align-items:center;gap:4px}#panel>div:first-child::before{display:none}
#srch{position:relative;flex:1;display:flex;align-items:center;height:56px;border-radius:28px;background:#fff;box-shadow:0 0 0 0 #4db4ff;transition:box-shadow .2s}#srch:focus-within{box-shadow:0 0 0 3px #4db4ff}
#srch::before{content:"";flex:none;width:23px;height:23px;margin-inline:17px 0;background:#12489c;-webkit-mask:var(--m-find) center/contain no-repeat;mask:var(--m-find) center/contain no-repeat;pointer-events:none}
#srch #find{flex:1;height:56px;padding:0 11px;border:0;outline:0;background:none;color:#14202e;font-size:18px;font-weight:500}#srch #find::placeholder{color:#6a7787;font-weight:400}#find::-webkit-search-cancel-button{display:none}
#fx0{flex:none;position:relative;width:48px;min-height:48px;padding:0;margin-inline-end:4px}#fx0::before{content:"";position:absolute;inset:11px;border-radius:50%;background:#dfe5ec}#fx0::after{content:"";position:absolute;inset:18px;background:linear-gradient(45deg,#0000 44%,#33404f 44% 56%,#0000 56%),linear-gradient(-45deg,#0000 44%,#33404f 44% 56%,#0000 56%)}#fx0[hidden]{display:none}
#px{background:none!important;padding:0 10px;font-size:16px}
#list h3{display:flex;justify-content:space-between;align-items:center;min-height:40px;margin:10px 2px 2px}#list h3 button{min-height:40px;padding:0 8px;color:#8fd0ff;font-size:15px}
.cats{display:grid;grid-template-columns:repeat(5,1fr);gap:8px 4px;padding:4px 0 10px}.cats button{display:grid;justify-items:center;gap:6px;padding:4px 0;min-height:76px;color:#fff;font-size:13px;line-height:1.15}.cats i{width:50px;height:50px;border-radius:17px;background:var(--k);position:relative}.cats i::before{content:"";position:absolute;inset:13px;background:#fff;-webkit-mask:var(--m) center/contain no-repeat;mask:var(--m) center/contain no-repeat}.cats button:active i{transform:scale(.93)}
.alls{display:grid;grid-template-columns:1fr 1fr;gap:8px}.alls button{background:var(--lift);color:#fff;border-radius:15px;min-height:48px;font-size:15px}
#list mark{background:none;color:#ffd45c}.none{color:var(--soft);line-height:1.5;padding:12px 4px}
.pg h3{margin:14px 4px 7px}.pg .seg+h3,.pg #arc+h3{margin-top:14px}#tray{max-height:calc(100dvh - 104px);overflow-y:auto;scrollbar-width:none}.tog #orb~#snd{flex:1}
#play h3{margin:12px 2px 6px;font-size:15px;font-weight:500;opacity:.85}
#by .v{padding:2px 9px;border-radius:8px;background:var(--sun);color:#14202e;font-weight:700;margin-inline-start:6px}#dl{margin:0 0 14px}#dl>div{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}#about #dl a,#about #dl button{display:grid;place-items:center;min-height:48px;margin:0;border-radius:14px;background:#ffffff1f;color:#fff;text-decoration:none;font-size:15px}#dlt{color:var(--soft);font-size:14px;line-height:1.45;margin:8px 2px 0}
'''
    i=h.rindex('</style>'); h=h[:i]+css+h[i:]
    if _b=='app':
        Q("if(ios&&!alone)b.hidden=false;","if(!native&&!alone&&!/\\.invalid$/.test(location.hostname))b.hidden=false;else document.getElementById('dl').hidden=true;document.getElementById('dlip').onclick=()=>document.getElementById('dlt').textContent='באייפון פותחים את הקישור ב-Safari, לוחצים על כפתור השיתוף ובוחרים \"הוספה למסך הבית\".';")
        X("b.onclick=()=>{if(ask)",'};',"b.onclick=()=>{if(ask){ask.prompt();ask=null}else window.__inst?.()};")
    open(_f,'w').write(h)
# the link opens straight into the city
g=open('pages/index.html').read(); i=g.index('<body'); 
g=re.sub(r'<style.*?</style>','',g[:i],flags=re.S) if 'location.replace' not in g else g
if 'location.replace' not in g:
    g=g.replace('</head>','<style>html{background:#0c1826}a{color:#fff}</style><script>location.replace("app/"+location.search+location.hash)</script><noscript><meta http-equiv="refresh" content="0;url=app/"></noscript></head>')+'<body><noscript><a href="app/">סיור בראש העין</a></noscript></body></html>\n'
    open('pages/index.html','w').write(g)
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read(); i=h.rindex('</style>')
    h=h[:i]+'#veil{position:fixed;inset:0;z-index:2;display:grid;place-items:center;background:#0c1826;opacity:0;pointer-events:none;transition:opacity .45s}#veil.on{opacity:1;transition:opacity .08s}#veil i{width:46px;height:46px;border-radius:50%;border:4px solid #ffffff2b;border-top-color:#ffd45c;animation:veil 1s linear infinite}@keyframes veil{to{transform:rotate(1turn)}}\n'+h[i:]
    open(_f,'w').write(h)
