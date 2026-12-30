
/* ---------- the menu: a bar that grows into pages; tap, swipe between them, pull down to close ---------- */
const PG=['tour','city','view'],DK=$('dock'),TRAY=$('tray'),RAIL=$('rail');
const tabOf=p=>$('tabs').querySelector(`[data-p=${p}]`),pageH=()=>MENU?$('p-'+MENU).offsetHeight:0;
function trayH(){TRAY.style.height=pageH()+'px'}
function menuTo(p){if(p&&p===MENU)p=null;const was=MENU;MENU=p;document.body.classList.toggle('menu',!!p);TRAY.inert=!p;
 for(const q of PG){const o=q===p;tabOf(q).setAttribute('aria-expanded',o);if(p)$('p-'+q).classList.toggle('on',o)}
 if(p){if(!$('panel').hidden)closeList();const i=PG.indexOf(p),b=tabOf(p);if(!was){RAIL.classList.add('drag');RAIL.offsetWidth}RAIL.style.setProperty('--p',i);$('blob').style.width=b.offsetWidth+'px';DK.style.setProperty('--x',b.offsetLeft+'px');if(!was){RAIL.offsetWidth;RAIL.classList.remove('drag')}if(p==='view')arcDraw();if(p==='tour')routesUI()}
 trayH();awake()}
for(const q of PG)tabOf(q).onclick=()=>{navigator.vibrate?.(8);menuTo(q)};
for(const box of DK.querySelectorAll('.cards,.tog,.acts'))[...box.children].forEach((e,i)=>e.style.setProperty('--i',i+1));
addEventListener('resize',()=>{if(MENU){const p=MENU;MENU=null;menuTo(p)}});new ResizeObserver(()=>MENU&&trayH()).observe(RAIL);
$('gl').addEventListener('pointerdown',()=>MENU&&menuTo(null));addEventListener('keydown',e=>{if(e.key==='Escape'&&MENU)menuTo(null)});
{let d=null;TRAY.addEventListener('pointerdown',e=>{if(!MENU||e.target.closest('#arc'))return;d={x:e.clientX,y:e.clientY,k:0,i:PG.indexOf(MENU)}});
 addEventListener('pointermove',e=>{if(!d)return;const x=e.clientX-d.x,y=e.clientY-d.y;if(!d.k){if(Math.hypot(x,y)<9)return;d.k=Math.abs(x)>Math.abs(y)?1:2;(d.k===1?RAIL:TRAY).classList.add('drag')}if(d.k===1)RAIL.style.setProperty('--p',Math.max(-.25,Math.min(2.25,d.i+x/TRAY.clientWidth)));else TRAY.style.height=Math.max(0,Math.min(pageH(),pageH()-y))+'px'});
 const up=e=>{if(!d)return;const q=d,x=e.clientX-q.x,y=e.clientY-q.y;d=null;RAIL.classList.remove('drag');TRAY.classList.remove('drag');if(!q.k)return;const stop=v=>{v.stopPropagation();v.preventDefault()};addEventListener('click',stop,{capture:true,once:true});setTimeout(()=>removeEventListener('click',stop,true),60);
  if(q.k===1){const i=Math.max(0,Math.min(2,q.i+(x>46?1:x<-46?-1:0)));RAIL.style.setProperty('--p',i);if(i!==q.i)menuTo(PG[i])}else y>54?menuTo(null):trayH()};addEventListener('pointerup',up);addEventListener('pointercancel',()=>{if(d){d=null;RAIL.classList.remove('drag');TRAY.classList.remove('drag');MENU&&RAIL.style.setProperty('--p',PG.indexOf(MENU));trayH()}})}
// tours
function routesUI(){const R=$('routes');if(!R.childElementCount)TOURS.forEach((t,i)=>{const b=document.createElement('button');b.style.setProperty('--i',i+2);b.innerHTML='<b></b><small></small>';b.firstChild.textContent=t.name;b.lastChild.textContent=(t.p.length/1000).toFixed(0)+' ק״מ';b.onclick=()=>{$('which').value=i;tour=TOURS[i];tour.s=0;menuTo(null);begin('tour')};R.append(b)});[...R.children].forEach((b,i)=>b.setAttribute('aria-pressed',TOURS[i]===tour));for(const b of $('spd').children)b.setAttribute('aria-pressed',+b.dataset.s===speed)}
$('spd').onclick=e=>{const v=+e.target.dataset.s;if(v){speed=v;routesUI()}};
{const go=$('tour').onclick;$('tour').onclick=e=>{go(e);menuTo(null)}}
// the sun is dragged along its path and the city changes light with it
const ARC=$('arc'),hY=h=>{const k=(h-SUNRISE)/(SUNSET-SUNRISE);return k>=0&&k<=1?70-52*Math.sin(Math.PI*k):70-40*Math.sin(Math.PI*((h<SUNRISE?h+24:h)-SUNSET)/(24-SUNSET+SUNRISE))};
function skyInk(){const h=((clockH%24)+24)%24,k=(h-SUNRISE)/(SUNSET-SUNRISE),low=k>-.07&&k<1.07&&(k<.12||k>.88),day=k>=.12&&k<=.88;DK.style.setProperty('--ac',low?'#ffa14d':day?'#4db4ff':'#a79dff');const [a,b,l]=low?['#4a5f9e','#ffb27a',.8]:day?['#3a8fdc','#c2e4f6',.95]:['#0b1230','#2b3a6b',.45];ARC.style.setProperty('--s1',a);ARC.style.setProperty('--s2',b);ARC.style.setProperty('--l',l);return[h,k>=0&&k<=1]}
function arcDraw(){const [h,sun]=skyInk(),w=ARC.clientWidth||360,p=ARC.querySelector('.path');if(!p.getAttribute('d')){let s='';for(let i=0;i<=48;i++)s+=(i?'L':'M')+(SUNRISE+(SUNSET-SUNRISE)*i/48)/24*400+' '+hY(SUNRISE+(SUNSET-SUNRISE)*i/48);p.setAttribute('d',s)}$('sun').style.transform=`translate(${h/24*w}px,${hY(h)}px)`;$('sun').className=sun?'':'moon';ARC.classList.toggle('pm',h>12.5);const m=Math.floor(h*60+.01);$('clk').textContent=String(m/60|0).padStart(2,'0')+':'+String(m%60).padStart(2,'0');ARC.setAttribute('aria-valuenow',h.toFixed(1));ARC.setAttribute('aria-valuetext',$('clk').textContent)}
{let on=0,want=null;const at=e=>{const r=ARC.getBoundingClientRect();want=Math.max(.05,Math.min(23.95,(e.clientX-r.left)/r.width*24));requestAnimationFrame(()=>{if(want===null)return;setTime(want);want=null})};ARC.onpointerdown=e=>{on=1;ARC.setPointerCapture(e.pointerId);at(e)};ARC.onpointermove=e=>on&&at(e);ARC.onpointerup=ARC.onpointercancel=()=>on=0;ARC.onkeydown=e=>{const d=e.key==='ArrowRight'?.5:e.key==='ArrowLeft'?-.5:0;if(d){e.preventDefault();e.stopPropagation();setTime(((clockH+d)%24+24)%24)}}}
setInterval(()=>{skyInk();if(MENU==='view')arcDraw()},4000);skyInk();
$('abt').onclick=()=>{menuTo(null);$('about').hidden=false;$('abx').focus()};$('abx').onclick=()=>$('about').hidden=true;
window.__menu=menuTo;
