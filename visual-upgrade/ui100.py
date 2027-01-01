# 10.0: the opening screen, and one way to have the tour: in the browser, installable to the home screen
import re as _re
_KAR=open('src2/kar.b64').read().strip()
_IC={'walk':'<circle cx="13" cy="4.500" r="1.900"/><path d="m8 20.500 2.500-5.500 2.500 2 1.500 4M10.500 15l1-6.200L15 11l2.800.8M11.500 8.800 8.300 11 7.500 14"/>','bike':'<circle cx="6" cy="15.500" r="3.800"/><circle cx="18" cy="15.500" r="3.800"/><path d="M6 15.500 9.500 9h6l2.500 6.500M9.500 9l3 6.500H6M12.500 15.500l3-6.500-.8-2.500h2M8 7h3"/>','car':'<path d="M4 15.500v-3l1.800-1 1.700-4h9l1.700 4 1.800 1v3zM6 15.500V18M18 15.500V18M7.500 13h.1M16.500 13h.1"/>','up':'<rect x="9" y="9.500" width="6" height="5" rx="1.500"/><path d="M9.500 10 6 7M14.500 10 18 7M9.500 14 6 17M14.500 14l3.500 3M3 7h6M15 7h6M3 17h6M15 17h6"/>','find':'<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>','inst':'<rect x="6.500" y="2.500" width="11" height="19" rx="2.600"/><path d="M12 7v7M9.300 11.500 12 14.200l2.700-2.700M10.500 18.500h3"/>'}
def _S(k): return '<svg viewBox="0 0 24 24" aria-hidden="true">'+_IC[k]+'</svg>'
_BODY='''<div id="intro"><div id="ov" aria-hidden="true"><div id="osky"></div><div id="ottl"><i>ראש</i><i>העין</i></div><img id="ocity" alt=""><div id="oink"></div></div>
<h1 class="vh">סיור בתלת-ממד בראש העין</h1>
<header id="otop"><p id="iby">סיור בתלת-ממד<b>יצירה של ירון אורבך</b></p><button id="iin" hidden>'''+_S('inst')+'''<span>להתקין</span></button></header>
<div id="ibox"><div id="inow"></div>
<div id="load">טוען את העיר…</div>
<div id="go" hidden><button id="g1"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.500v13l10.500-6.500z"/></svg><span>להתחיל סיור מודרך</span></button>
<div id="gm" role="group" aria-label="לסייר לבד"><button id="gw">'''+_S('walk')+'''ברגל</button><button id="gb">'''+_S('bike')+'''אופניים</button><button id="gc">'''+_S('car')+'''רכב</button><button id="g2">'''+_S('up')+'''מלמעלה</button></div>
<button id="g3">'''+_S('find')+'''<span>כתובת, רחוב או מקום</span></button></div>
<div id="ift" hidden></div></div></div>
<section id="ins" hidden role="dialog" aria-modal="true" aria-labelledby="insh"><div><h2 id="insh">להתקין את הסיור</h2><p id="insl">הסיור נפתח מהמסך הראשי כמו אפליקציה, ותמיד בגרסה האחרונה.</p><ol id="inso"></ol><button id="insa" hidden></button><button id="insx">סגירה</button></div></section>
<script>
// the light of the opening picture is the light outside now; the name of the city comes up behind the towers as the city loads
(()=>{const q=/[?&]sky=([dsn])/.exec(location.search),n=new Date,h=n.getHours()+n.getMinutes()/60,y=Math.sin(((n-new Date(n.getFullYear(),0,0))/864e5-80)/365*6.283),set=18.2+1.55*y,rise=6.2-.8*y,k=q?q[1]:h>rise+.9&&h<set-1.1?'d':h>rise-.6&&h<set+.45?'s':'n',I=document.getElementById('intro'),c=document.getElementById('ocity');
I.dataset.k=k;document.getElementById('osky').style.backgroundImage=`url(real/opsky_${k}.webp)`;c.onload=c.onerror=()=>I.classList.add('pic');c.src=`real/open_${k}.webp`;
let p=0;window.__prog=t=>{const m=/(\\d+)\\/13/.exec(t),x=/(\\d+)%/.exec(t),v=x?+x[1]/100:0,z=m?.02+.34*m[1]/13:/רכבים/.test(t)?.36:/מפת/.test(t)?.36+.14*v:/בניינים/.test(t)?.5+.25*v:/התצוגה/.test(t)?.76:/אנשים/.test(t)?.8:/הרחובות/.test(t)?.82+.16*v:/עוד רגע/.test(t)?.99:0;if(z>p){p=z;I.style.setProperty('--p',p.toFixed(3))}};
// into the city: the picture comes closer and gives way to the streets
window.__dive=()=>{const o=document.getElementById('ov');if(!o)return;o.dataset.k=k;document.body.append(o);o.className='dive';setTimeout(()=>o.remove(),1300)};
if(matchMedia('(hover:hover)').matches&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const o=document.getElementById('ov');I.addEventListener('pointermove',e=>{o.style.setProperty('--mx',(e.clientX/innerWidth-.5).toFixed(3));o.style.setProperty('--my',(e.clientY/innerHeight-.5).toFixed(3))})}})();
</script>
'''
_CSS='''
@font-face{font-family:Kar;font-weight:700;src:url(data:font/woff2;base64,'''+_KAR+''')}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);margin:0}
#intro{position:fixed;inset:0;z-index:3;overflow:hidden;background:#0a1222;color:#fff;--p:0;display:flex;flex-direction:column;justify-content:space-between}
/* the name always stands clear above the roofs: --y follows from the bottom of the letters */
/* sizes: --c height of the picture of the city, --y its top, --f size of the letters, --t0 their top */
#ov{position:absolute;inset:0;overflow:hidden;--c:min(56vh,122vw);--t0:calc(var(--t) + 76px);--f:min(53vw,23vh);--y:calc(var(--t0) + var(--f)*1.395 + 14px - var(--c)*.07);--mx:0;--my:0;background:#0a1222}
#osky{position:absolute;inset:-3% -6% 17%;background:#22305c center bottom/cover;animation:osk 90s ease-in-out infinite alternate}
#ottl{position:absolute;inset:0;direction:rtl;text-align:center;font:700 var(--f)/1 Kar,Rubik,sans-serif;transform:translate(calc(var(--mx)*-10px),calc(var(--my)*-6px))}
#ottl i{position:absolute;left:0;right:0;top:var(--t0);font-style:normal;height:.62em;line-height:.62em;color:#0000;background:linear-gradient(#fffaf0,#ffe3b0 55%,#ffb765);-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 .02em .05em #5a1f1f66)}
#ottl i+i{top:calc(var(--t0) + var(--f)*.665);height:.76em}
/* the name comes up once, in its own time: only transform and opacity, so it stays smooth while the city is being built */
#ottl i{opacity:0;will-change:transform,opacity}.pic #ottl i{animation:orise 2.6s cubic-bezier(.16,.84,.28,1) .25s both}.pic #ottl i+i{animation-delay:.6s}#ov.dive #ottl i{opacity:1}@keyframes orise{from{transform:translateY(calc(var(--f)*.12));opacity:0}35%{opacity:1}to{transform:none;opacity:1}}
#ocity{position:absolute;top:var(--y);height:var(--c);left:50%;width:auto;max-width:none;transform:translateX(calc(-43% + var(--mx)*14px));opacity:0;transition:opacity .5s}.pic #ocity,.dive #ocity{opacity:1}
#oink{position:absolute;inset:auto 0 0;top:calc(var(--y) + var(--c)*.42);background:linear-gradient(#0a122200,#0a1222d9 34%,#0a1222 62%)}
[data-k=d] #ottl i{background-image:linear-gradient(#fff,#fff 60%,#ffeccb);filter:drop-shadow(0 .02em .06em #1d4f8a73)}
[data-k=n] #ottl i{background-image:linear-gradient(#fffdf6,#ffeec4 60%,#ffd27a);filter:drop-shadow(0 0 .09em #ffc96a80)}
@keyframes osk{to{transform:translateX(5%) scale(1.05)}}
#ov.dive{position:fixed;z-index:4;pointer-events:none;--p:1;animation:odv 1.15s cubic-bezier(.5,0,.8,.4) both}@keyframes odv{45%{opacity:1}to{transform:scale(2.1);opacity:0}}#ov.dive #ottl{opacity:1}
#otop{position:relative;display:flex;justify-content:space-between;align-items:flex-start;gap:14px;padding:calc(14px + var(--t)) calc(18px + var(--r)) 0 calc(18px + var(--l))}
#iby{margin:0;font-size:15px;line-height:1.35;text-shadow:0 1px 8px #0a122299}#iby b{display:block;font-size:17px;font-weight:700}
#iin{display:flex;align-items:center;gap:7px;min-height:44px;padding:0 15px 0 17px;border-radius:22px;background:#0a1222b8;color:#fff;font-size:16px;font-weight:500}#intro svg{width:26px;height:26px;fill:none;stroke:currentColor;stroke-width:1.800;stroke-linecap:round;stroke-linejoin:round;flex:none}#iin svg{width:22px;height:22px}
#ibox{position:relative;width:min(460px,100%);margin:0 auto;padding:0 calc(18px + var(--r)) calc(16px + var(--b)) calc(18px + var(--l))}
#inow{min-height:20px;margin-bottom:12px;font-size:15px;text-align:center;color:#dfe7f3}
#load{min-height:96px;font-size:16px;text-align:center;font-variant-numeric:tabular-nums}#load::before{content:"";display:block;height:3px;margin-bottom:14px;border-radius:2px;background:#ffffff2e}#load{position:relative}#load::after{content:"";position:absolute;inset:0 0 auto;height:3px;border-radius:2px;background:#ffd45c;transform:scaleX(var(--p));transform-origin:right;transition:transform 1s cubic-bezier(.3,.6,.3,1)}
#go{display:grid;gap:10px}#go>*{animation:oup .55s cubic-bezier(.2,.7,.2,1) both}#go>:nth-child(2){animation-delay:.08s}#go>:nth-child(3){animation-delay:.16s}@keyframes oup{from{opacity:0;transform:translateY(18px)}}
#go button{display:flex;align-items:center;justify-content:center;gap:10px;color:#fff;font-size:16px;font-weight:500;transition:background .2s,transform .15s}#go button:active{transform:scale(.97)}
#go #g1{min-height:62px;border-radius:31px;background:#ffd45c;color:#14202e;font-size:20px;font-weight:700}#g1 svg{fill:currentColor!important}#go #g1:hover{background:#ffe08a}
#gm{display:grid;grid-template-columns:repeat(4,1fr);border-radius:22px;background:#ffffff1f}#go #gm button{flex-direction:column;gap:5px;min-height:74px;padding:0;border-radius:22px;font-size:15px}#go #gm button:hover{background:#ffffff24}
#go #g3{justify-content:flex-start;min-height:52px;padding:0 20px;border-radius:26px;background:#fff;color:#4a586a;font-weight:400}#go #g3 svg{width:22px;color:#12489c}
#ifell{display:block;margin-top:4px;font-size:14px;color:#ffd45c}
#ins{position:fixed;inset:0;z-index:12;display:grid;place-items:end center;background:#060b16b0;padding:0 10px calc(10px + var(--b))}#ins>div{width:min(440px,100%);max-height:88vh;overflow-y:auto;padding:22px 22px 18px;border-radius:28px;background:#14203a;color:#fff;animation:oup .3s both}#ins h2{margin:0 0 6px;font-size:23px;line-height:1.2}#ins p{margin:0 0 16px;font-size:16px;color:#cfdaea}
#ins ol{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:9px;counter-reset:n}#ins li{display:grid;grid-template-columns:34px 1fr auto;gap:12px;align-items:center;min-height:56px;padding:8px 12px;border-radius:17px;background:#ffffff14;font-size:17px;line-height:1.35;counter-increment:n}#ins li::before{content:counter(n);display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#ffd45c;color:#14202e;font-weight:700}#ins li svg{width:30px;height:30px;fill:none;stroke:#8fd0ff;stroke-width:1.800;stroke-linecap:round;stroke-linejoin:round}
#ins button{width:100%;min-height:54px;border-radius:27px;background:#ffffff1f;color:#fff;font-size:17px;font-weight:500}#ins #insa{margin-bottom:9px;background:#ffd45c;color:#14202e;font-weight:700}
#dl p{color:var(--soft);font-size:15px;line-height:1.45;margin:8px 2px 0}#dl #dlb{width:100%}
@media(min-aspect-ratio:1/1){#ov{--c:max(47vw,82vh);--t0:calc(var(--t) + 10vh);--f:min(23vw,40vh);--y:calc(var(--t0) + var(--f)*.73 + 14px - var(--c)*.07)}#ottl i,#ottl i+i{position:static;display:inline-block;height:auto;line-height:1;margin:calc(var(--t0) - .26em) .1em 0;padding:0 .02em}#ocity{transform:translateX(calc(-50% + var(--mx)*26px))}
 #otop{padding-inline:clamp(18px,3vw,44px)}#ibox{width:min(980px,100%);padding-bottom:calc(clamp(14px,4vh,40px) + var(--b))}#go{grid-template-columns:1.25fr 1.5fr;gap:12px}#go #g1{min-height:60px;font-size:21px}#gm{grid-row:1/3;grid-column:2}#go #gm button{min-height:120px}#load{max-width:460px;min-height:70px;margin:auto}}
@media(min-aspect-ratio:1/1) and (max-height:480px){#inow{display:none}#go #gm button{min-height:92px}#go #g1{min-height:44px;font-size:18px}#go #g3{min-height:42px}#ibox{padding-bottom:calc(8px + var(--b))}#load{min-height:50px}#ov{--t0:calc(var(--t) + 4vh);--f:min(20vw,38vh);--y:calc(var(--t0) + var(--f)*.73 + 22px - var(--c)*.07)}}
@media(max-aspect-ratio:1/1) and (max-height:640px){#go #gm button{min-height:60px}#go #g1{min-height:52px}#go{gap:8px}#inow{margin-bottom:8px}#ov{--t0:calc(var(--t) + 66px);--f:min(46vw,21vh)}}
#veil{overflow:hidden;background:#0a1222!important;color:#fff}#veil s{position:absolute;inset:0 -6% 30%;background:center bottom/cover}#veil img{position:absolute;top:40vh;left:50%;height:max(52vh,46vw);max-width:none;transform:translateX(-44%)}#veil b{position:absolute;inset:56vh 0 0;background:linear-gradient(#0a122200,#0a1222e6 34%,#0a1222 56%)}#veil p{position:absolute;left:18px;right:18px;top:16vh;margin:0;text-align:center;font:700 clamp(40px,12vw,84px)/1.05 Rubik,Arial,sans-serif;color:#ffe9c4;text-shadow:0 3px 22px #0a1222a0}#veil i{position:absolute!important;left:50%;bottom:calc(150px + var(--b));margin-left:-23px}body:has(#veil.on) #hud{visibility:hidden}
@media(prefers-reduced-motion:reduce){#osky,#go>*{animation:none}#ottl i,.pic #ottl i{animation:none;opacity:1}#load::after{transition:none}#ov.dive{animation:none;display:none}}
'''
for _f in ('pages/app/index.html','site5/index.html'):
    h=open(_f).read()
    i=h.index('<div id="intro">'); e='<div id="ift" hidden></div></div></div>'; j=h.index(e,i)+len(e); h=h[:i]+_BODY+h[j:]
    b=h.index('<body'); hd=h[:b].split('\n'); n0=len(hd)
    hd=[l for l in hd if not _re.match(r'\s*(#intro|#ibox|#ihd|#iby|#inow|#load|#go[ {]|#ift)',l) and not (_re.match(r'\s*@media',l) and '#intro' in l)]
    hd=[l.replace('#ifell{flex-basis:100%;font-size:13px;color:var(--sun)}','') for l in hd]
    h='\n'.join(hd)+h[b-1:] if h[b-1]!='\n' else '\n'.join(hd)+h[b:]
    i=h.rindex('</style>',0,h.index('<body')); h=h[:i]+_CSS+h[i:]
    # about: no files to download
    i=h.index('<div id="dl">'); j=h.index('</p></div>',i)+len('</p></div>'); h=h[:i]+'<div id="dl" hidden><button id="dlb">להתקין במכשיר</button><p>הסיור עובד בדפדפן ואפשר להוסיף אותו למסך הבית. הוא מתעדכן לבד.</p></div>'+h[j:]
    if 'beforeinstallprompt' in h:
        i=h.index("let ask;addEventListener('beforeinstallprompt'"); e="else window.__inst?.()};"; j=h.index(e,i)+len(e)
        h=h[:i]+r'''let ask;const UA=navigator.userAgent,E=i=>document.getElementById(i),A=[b,E('iin'),E('dl')],can=!native&&!alone&&!/\.invalid$/.test(location.hostname);
A.forEach(e=>e.hidden=!can);addEventListener('beforeinstallprompt',e=>{e.preventDefault();ask=e});addEventListener('appinstalled',()=>{ask=null;A.forEach(e=>e.hidden=true);E('ins').hidden=true});
const X={share:'<path d="M12 14.500V3.500M8.300 7 12 3.300 15.700 7M8 10.500H6v10h12v-10h-2"/>',plus:'<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8.500v7M8.500 12h7"/>',dots:'<path d="M12 5.500h.1M12 12h.1M12 18.500h.1" stroke-width="3"/>',ok:'<path d="m5 12.500 4.500 4.500L19 7.500"/>',bar:'<rect x="3" y="7" width="18" height="10" rx="5"/><path d="M15.500 9.500v3.500M14 12l1.500 1.500L17 12"/>',web:'<circle cx="12" cy="12" r="8.500"/><path d="M3.500 12h17M12 3.500c3 3 3 14 0 17M12 3.500c-3 3-3 14 0 17"/>'};
// what to press, by the phone and the browser the tour is open in
const how=()=>{const box=/FBAN|FBAV|FB_IAB|Instagram|TikTok|musical_ly|BytedanceWebview|Line\/|; wv\)/i.test(UA),and=/Android/.test(UA),a=E('insa');a.hidden=true;let l;
 if(ios&&box){l=[['web','פותחים את הסיור ב-Safari'],['share','לוחצים על שיתוף'],['plus','בוחרים "הוספה למסך הבית"']];a.hidden=false;a.textContent='להעתיק את הקישור';a.onclick=()=>navigator.clipboard?.writeText(location.origin+location.pathname).then(()=>a.textContent='הקישור הועתק')}
 else if(ios)l=[['share','לוחצים על שיתוף. אם הוא לא מופיע, הוא נמצא בתפריט שלוש הנקודות'],['plus','גוללים ובוחרים "הוספה למסך הבית"'],['ok','לוחצים על "הוספה"']];
 else if(and&&box){l=[['web','פותחים את הסיור ב-Chrome'],['plus','לוחצים שוב על "להתקין"']];a.hidden=false;a.textContent='לפתוח ב-Chrome';a.onclick=()=>location.href='intent://'+location.host+location.pathname+'#Intent;scheme=https;package=com.android.chrome;end'}
 else if(and)l=[['dots','פותחים את תפריט הדפדפן'],['plus','בוחרים "התקנת האפליקציה" או "הוספה למסך הבית"'],['ok','מאשרים']];
 else if(/Firefox/.test(UA))l=[['web','פותחים את הסיור ב-Chrome או ב-Edge'],['bar','לוחצים על סמל ההתקנה בשורת הכתובת']];
 else if(/Safari/.test(UA)&&!/Chrome|Chromium|Edg/.test(UA))l=[['share','פותחים את תפריט "קובץ" או את כפתור השיתוף'],['plus','בוחרים "הוספה ל-Dock"']];
 else l=[['bar','לוחצים על סמל ההתקנה בשורת הכתובת'],['ok','מאשרים "התקנה"']];
 E('inso').innerHTML=l.map(([k,t])=>`<li><span>${t}</span><svg viewBox="0 0 24 24" aria-hidden="true">${X[k]}</svg></li>`).join('');E('ins').hidden=false;E('insx').focus()};
const put=async()=>{if(!ask)return how();const p=ask;ask=null;p.prompt();try{if((await p.userChoice).outcome==='accepted')A.forEach(e=>e.hidden=true)}catch{}};
b.onclick=put;E('iin').onclick=put;E('dlb').onclick=()=>{E('about').hidden=true;put()};E('insx').onclick=()=>E('ins').hidden=true;E('ins').onclick=e=>{if(e.target===E('ins'))E('ins').hidden=true};addEventListener('keydown',e=>{if(e.key==='Escape')E('ins').hidden=true});'''+h[j:]
    if _f.startswith('pages') and 'og:image' not in h: h=h.replace('</title>','</title>'+'<meta property="og:site_name" content="סיור בראש העין"><meta property="og:locale" content="he_IL"><meta property="og:title" content="ראש העין בתלת-ממד"><meta property="og:description" content="מטיילים ברחובות, נכנסים לחנויות וטסים מעל העיר. נפתח ישר בדפדפן."><meta property="og:type" content="website"><meta property="og:url" content="https://shimesh.github.io/rosh-haayin-tour/"><meta property="og:image" content="https://shimesh.github.io/rosh-haayin-tour/share10.jpg"><meta property="og:image:secure_url" content="https://shimesh.github.io/rosh-haayin-tour/share10.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="השם ראש העין מאחורי מגדלי העיר בשקיעה"><meta name="twitter:card" content="summary_large_image">',1)
    h=h.replace("e.preventDefault();window.__heavy?.();","e.preventDefault();if(!document.hidden&&performance.now()-(window.__vis||-9e9)>5000)window.__heavy?.();").replace("document.getElementById('gl').addEventListener('webglcontextlost'","document.addEventListener('visibilitychange',()=>{if(!document.hidden)window.__vis=performance.now()});document.getElementById('gl').addEventListener('webglcontextlost'")
    assert 'tour.apk' not in h and 'tour.exe' not in h,_f
    open(_f,'w').write(h)
