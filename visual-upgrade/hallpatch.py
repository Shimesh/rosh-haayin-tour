# the way into the Culture Hall (src2/hall.js, made by /home/claude/hall): the city rests while the hall is open
R("if(!window.__hold)requestAnimationFrame(frame)}","if(!window.__hold&&!HALL.on)requestAnimationFrame(frame);hallNear()}")
R("function hud(){","""const HALL={on:false,t:0,api:null};
function hallNear(){if(HALL.on||HALL.t++%20)return;const d=Math.hypot(st.x+1468,st.z+130);$('gohall').hidden=st.mode==='intro'||DAY.on||!$('play').hidden||!$('panel').hidden||d>(drone?170+Math.min(200,st.h*.6):110)}
async function enterHall(seat){if(HALL.on)return;HALL.on=true;$('gohall').hidden=true;if(!tm.hidden)shut();if(ORB)stopOrbit();SND.c?.suspend?.();const b=new URL('./hall/',document.baseURI).href;
 const out=()=>{HALL.on=false;HALL.api=null;HALL.t=0;if(SND.on)SND.c?.resume?.();t0=performance.now();document.body.classList.remove('inhall');$('gl').focus();if(!window.__hold)requestAnimationFrame(frame)};
 try{const m=await import(b+'hall.js');document.body.classList.add('inhall');HALL.api=await m.openHall({THREE,base:b,weak,touch,seat,onClose:out})}catch(e){console.warn(e);out();hint('לא הצלחנו לטעון את ההיכל. צריך חיבור לאינטרנט בפעם הראשונה.')}}
$('gohall').onclick=$('hallb').onclick=()=>enterHall();
function hud(){""")
R("window.__back=()=>{","window.__back=()=>{if(HALL.on){HALL.api?.close?.();return true}")
R("function fromLink(){","function fromLink(){if(/^#hall/.test(location.hash)){begin('walk');goTo(-1518,-134,-1.5);enterHall(+(location.hash.split('=')[1]??-1));return}")
