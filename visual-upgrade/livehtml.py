# the page side of the living city, for both copies of the page
import sys
for f in ('pages/app/index.html','site5/index.html'):
    h=open(f).read()
    if 'id="dayb"' in h: continue
    def Q(a,b):
        global h
        assert h.count(a)==1,(f,h.count(a),a[:60]); h=h.replace(a,b)
    Q('<b id="st"></b><span id="sub"></span>','<b id="st"></b><span id="sub"></span><i id="wx" hidden></i>')
    i=h.index('  <h3>מסלול הסיור</h3>')
    h=h[:i]+'''  <h3>העיר החיה</h3>
  <button id="dayb" class="row">יום שלם בעיר ב-2 דקות</button>
  <button id="gplay" class="row">מצב משחק: מזג אוויר, סצנות ואורחים</button>
  <button id="busb" class="row sw" aria-pressed="true">אוטובוסים בזמן אמת</button>
  <button id="orb" class="row sw" aria-pressed="false">סיבוב איטי סביב המקום</button>
  <button id="snd" class="row sw" aria-pressed="false">צלילי העיר</button>
  <button id="share" class="row">שיתוף המבט הזה</button>
'''+h[i:]
    Q('<div id="shade" hidden></div>','''<div id="shade" hidden></div>
<section id="play" hidden aria-label="מצב משחק"><header><b>מצב משחק</b><button id="plx">סגירה</button></header><div id="scn" class="pills"></div><div id="sl"></div><div id="gst" class="pills"></div></section>
<section id="day" hidden aria-label="שחזור של יום שלם"><div id="d1"><button id="dp" aria-label="הפעלה או השהיה">❚❚</button><b id="dt">05:00</b><span><span id="dn"></span><small>נתוני אמת מ-22 בדצמבר</small></span><button id="ds" aria-label="מהירות">×1</button><button id="dx">יציאה</button></div><canvas id="dh" height="68" tabindex="0" role="slider" aria-label="השעה ביום"></canvas><div id="d2"><span>05:00</span><span>12:00</span><span>19:00</span><span>02:00</span></div></section>''')
    Q('#shade{position','''#wx{display:block;font-style:normal;font-size:13px;margin-top:2px;color:#ffe08a}#labels .r6{font-size:13px;font-weight:700;color:#14202e;background:#ffd45c;border-radius:9px;padding:2px 8px;text-shadow:none;box-shadow:0 1px 5px #0007}
#play,#day{position:fixed;z-index:2;background:#0f1b2beb;color:#fff;border-radius:18px;box-shadow:0 6px 26px #0007}#play button,#day button{background:#ffffff1f;color:#fff}#play [aria-pressed=true]{background:#ffd45c;color:#14202e}
#play{left:50%;transform:translateX(-50%);bottom:calc(92px + var(--b));width:min(440px,calc(100vw - 20px));max-height:46vh;overflow-y:auto;padding:12px 14px 14px}#play header{display:flex;justify-content:space-between;align-items:center;font-size:18px;margin-bottom:8px}.playing #hint,.playing #stick,.playing #zoom{display:none}
.pills{display:flex;flex-wrap:wrap;gap:7px}.pills button{min-height:42px;padding:0 13px;border-radius:21px;font-size:15px}#sl{display:grid;grid-template-columns:1fr 1fr;gap:4px 18px;margin:10px 0}#sl label{display:grid;grid-template-columns:auto 1fr;gap:0 8px;align-items:center;font-size:14px}#sl output{text-align:left;opacity:.8;order:1}#sl input{order:2;grid-column:1/-1;width:100%;height:30px;margin:0;accent-color:#ffd45c}
#day{left:50%;transform:translateX(-50%);bottom:calc(14px + var(--b));width:min(720px,calc(100vw - 20px));padding:12px 14px 9px}#d1{display:flex;align-items:center;gap:10px}#d1>span{flex:1;font-size:14px;line-height:1.3;min-width:0}#d1 small{display:block;opacity:.75;font-size:12px}#dt{font-size:30px;font-variant-numeric:tabular-nums;direction:ltr}#dp{width:48px;height:48px;border-radius:50%;padding:0;background:#ffd45c!important;color:#14202e!important;flex:none}#d1 button{padding:0 12px;font-size:14px;white-space:nowrap}#dh{width:100%;height:34px;margin-top:9px;display:block;touch-action:none;cursor:pointer;direction:ltr}#d2{display:flex;justify-content:space-between;direction:ltr;font-size:11px;opacity:.7}.replay #hint{display:none}
@media(max-width:560px){#d1{gap:8px}#dt{font-size:25px}#d1 button{padding:0 9px}}
#shade{position''')
    Q('<br>מפה: © OpenStreetMap contributors.','<br>אוטובוסים: משרד התחבורה דרך Open Bus Stride של הסדנא לידע ציבורי, באיחור של כשלוש דקות. מזג אוויר: MET Norway (CC BY 4.0) ו-Open-Meteo.<br>מפה: © OpenStreetMap contributors.')
    open(f,'w').write(h)
