R(' /* ===== British watchtowers ===== */',open('src2/brit43.js').read()+' /* ===== British watchtowers ===== */')
_f=open('src2/stops43.js').read()
R("mc.onclick=openTopo;",_f+"mc.onclick=openTopo;")
R("if(st.mode==='tour'){tour.s+=dt*8*speed;if(tour.name==='שביל המורשת')trail();if(tour.s>=tour.p.length-2){mode('walk');tour.s=0;hint('הסיור הסתיים. אפשר להמשיך ללכת לבד')}const p=on(tour.s),q=on(tour.s+11);st.x=p[0];st.z=p[1];let d=Math.atan2(p[0]-q[0],p[1]-q[1])+look-st.yaw;d=Math.atan2(Math.sin(d),Math.cos(d));st.yaw+=d*Math.min(1,dt*3.2*Math.sqrt(speed))}","if(st.mode==='tour'){if(tour.name==='שביל המורשת'&&!AT)trail();tourStep(dt)}")
R("function mode(m){st.mode=m;","function mode(m){const was=st.mode;st.mode=m;queueMicrotask(()=>tourMode(m,was));")
R("st.mode==='tour'?2.1:1.68","st.mode==='tour'?2.1+(st.up||0):1.68")
# the trail's one-line notes give way to the full stops
R("for(const h of HER)if(!trS.has(h)){","for(const h of HER)if(!trS.has(h)&&!tour.st.some(q=>Math.hypot(q.x-h[1],q.z-h[2])<40)){")
R("$('which').onchange=e=>{tour=TOURS[+e.target.value];tour.s=0;begin('tour')};","$('which').onchange=e=>{tour=TOURS[+e.target.value];begin('tour')};")
R("if(tour.s>=tour.p.length-3)tour.s=0;look=0;","if(tour.s>=tour.p.length-3)tour.s=0;look=0;if(WHO.on())WHO.set('me');")
_i=s.index("function routesUI(){");_j=s.index("\n",_i)
s=s[:_i]+"""function routesUI(){const R=$('routes'),B=$('tour').lastElementChild;if(!R.childElementCount)TOURS.forEach((t,i)=>{const b=document.createElement('button');b.style.setProperty('--i',i+2);b.innerHTML='<b></b><small></small>';b.firstChild.textContent=t.name;b.onclick=()=>{$('which').value=i;tour=TOURS[i];menuTo(null);begin('tour');hint(begun(tour)?'ממשיכים מאיפה שעצרת':'הסיור עוצר ליד '+tour.st.length+' נקודות ומספר עליהן')};R.append(b)});[...R.children].forEach((b,i)=>{const t=TOURS[i];b.setAttribute('aria-pressed',t===tour);b.lastChild.textContent=begun(t)?placeNow(t):(t.p.length/1000).toFixed(0)+' ק״מ, '+t.st.length+' תחנות'});for(const b of $('spd').children)b.setAttribute('aria-pressed',+b.dataset.s===speed);if(st.mode!=='tour')B.textContent=begun(tour)?'להמשיך את הסיור':'להתחיל סיור';$('again').hidden=!begun(tour)}
$('again').onclick=()=>{tour.s=0;DONE.get(tour).clear();tKeep();menuTo(null);begin('tour');hint('מתחילים מההתחלה')};if(begun(tour))$('g1').textContent='להמשיך את הסיור';"""+s[_j:]
# on the small map the stops of the tour that is on
R("if(DST){let x=(DST.x-st.x)/s*380","if(liveT)for(const q of tour.st){const x=(q.x-st.x)/s*380,y=(q.z-st.z)/s*380;if(Math.hypot(x,y)>176)continue;mg.beginPath();mg.arc(190+x,190+y,q===AT?13:9,0,7);mg.fillStyle=DONE.get(tour).has(q)&&q!==AT?'#8ea0b8':'#ffd45c';mg.strokeStyle='#14202e';mg.lineWidth=3;mg.fill();mg.stroke()}resumeUI();\n if(DST){let x=(DST.x-st.x)/s*380")
R("window.__back=()=>{","window.__back=()=>{if(AT&&!MENU&&st.mode==='tour'){leave();return true}")
R("window.__t={","window.__t={AT:()=>AT,tourStep,leave,nextStop,goOn,STP,")
_css2="""#stop{position:fixed;z-index:3;left:50%;transform:translateX(-50%);bottom:calc(16px + var(--b));width:min(460px,calc(100vw - 20px));max-height:52vh;overflow-y:auto;background:var(--paper);color:#14202e;border-radius:22px;padding:14px 18px 14px;box-shadow:0 8px 34px #0009;animation:rise .4s cubic-bezier(.2,1.1,.4,1)}#stop[hidden],#resume[hidden]{display:none}#stn{display:block;font-size:13px;color:#8a4b12;font-weight:500}#stop h3{margin:1px 0 5px;font-size:21px;line-height:1.2}#stop p{margin:0;font-size:16px;line-height:1.5}#stop small{display:block;margin-top:6px;font-size:12px;color:#5b6675}#stop div{display:flex;gap:8px;margin-top:11px}#stop button{flex:1;min-height:46px;padding:0 8px;border-radius:15px;background:#ece8de;color:#14202e;font-size:15px;font-weight:500;white-space:nowrap}#stop #stgo{flex:1.5;background:#12489c;color:#fff;font-weight:700}
.atstop #hint{opacity:0!important}.atstop #dock,.atstop #stick,.atstop #zoom,.atstop #gohall{opacity:0!important;pointer-events:none!important}.menu #stop,.inhall #stop,.inhall #resume,.menu #resume,.playing #resume,.replay #resume{display:none}
#resume{position:fixed;z-index:1;left:50%;transform:translateX(-50%);top:calc(146px + var(--t));display:flex;align-items:center;background:#ffd45c;border-radius:22px;box-shadow:0 2px 12px #0007;overflow:hidden}#resume button{min-height:44px;background:none!important;color:#14202e!important;font-size:16px;font-weight:700;padding:0 18px 0 6px;white-space:nowrap}#resume button+button{padding:0 6px 0 14px;font-size:20px;font-weight:400}
#again{width:100%;min-height:42px;margin-top:8px;border-radius:14px;background:#ffffff14;font-size:15px}#again[hidden]{display:none}
"""
for _p in ('pages/app/index.html','site5/index.html'):
    _h=open(_p).read()
    if '/*s43*/' in _h: _a=_h.index('/*s43*/');_b=_h.index('/*s43e*/');_h=_h[:_a]+'/*s43*/'+_css2+_h[_b:]
    else: assert _h.count('/*f42e*/')==1,_p;_h=_h.replace('/*f42e*/','/*f42e*/\n/*s43*/'+_css2+'/*s43e*/')
    if 'id="stop"' not in _h:
        assert _h.count('<div id="hint" role="status"></div>')==1
        _h=_h.replace('<div id="hint" role="status"></div>','<section id="stop" hidden aria-live="polite" aria-label="הסבר על המקום"><span id="stn"></span><h3></h3><p></p><small></small><div><button id="stgo">להמשיך בסיור</button><button id="stnx">לתחנה הבאה</button><button id="stwk">לסייר כאן</button></div></section><div id="resume" hidden><button>להמשיך את הסיור</button><button aria-label="לסיים את הסיור">×</button></div>\n  <div id="hint" role="status"></div>')
    if 'id="again"' not in _h:
        assert _h.count('<div id="routes"></div>')==1
        _h=_h.replace('<div id="routes"></div>','<div id="routes"></div><button id="again" hidden>להתחיל את הסיור הזה מההתחלה</button>')
    open(_p,'w').write(_h)
