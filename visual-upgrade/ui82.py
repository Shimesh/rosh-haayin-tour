# 8.2: two more places to go to, first in the row
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read(); _a='<h2>מקומות ותחבורה</h2><div class="cards">'; assert h.count(_a)==1
    h=h.replace(_a,_a+'<button id="in-mkt" style="--c:#9bd66f"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3.500 10.500c0-3.500 2-5.500 4.250-5.500S12 7 12 10.500C12 7 14 5 16.250 5s4.250 2 4.250 5.500M3.500 10.500h17M5 10.500V20M19 10.500V20M5 15h14M9 15v5M15 15v5"/></svg><b>שוק ראש העין</b></button><button id="in-ftr" style="--c:#ffc15a"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17V7.500h12.500V17M15.500 10.500h3L21 13.500V17h-1.500M3 17h1.500M8.500 17h6.500M5.500 10h7M5.500 13h7V10M4 7.500l1.500-3h8l1.500 3"/><circle cx="6.500" cy="17.500" r="2"/><circle cx="17.500" cy="17.500" r="2"/></svg><b>מתחם הפודטראקים</b></button>'+('' if int(_os.environ.get('VU','56'))<22 else '<button id="in-fnt" style="--c:#7fc4ff"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V7M12 7c0-2.500-4-3-4.500 1M12 7c0-2.500 4-3 4.500 1M7.500 19v-5c0-2.500-3.500-2.500-3.500 0M16.500 19v-5c0-2.500 3.500-2.500 3.500 0M3 20.500h18"/></svg><b>מופע המזרקה</b></button>'))
    open(_f,'w').write(h)
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read(); i=h.rindex('</style>'); h=h[:i]+'body.atstop #plc,body.atstop .plcb{opacity:0!important}\n'+h[i:]; open(_f,'w').write(h)

for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read(); _a='פנים החנויות, הבמה וההופעה הם הדמיה.'; assert h.count(_a)==1
    h=h.replace(_a,_a+' שוק ראש העין ומתחם הפודטראקים: לפי סרטוני השוק, צילומים במפות Google ותצלום אוויר. סידור הדוכנים ומיקום המשאיות הם הדמיה.'); open(_f,'w').write(h)
