# the movement circle stays where it is: only a finger that lands on it moves you, every other touch looks around or zooms
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); assert s.count(a)==1,a; s=s[:i]+new+s[j:]
cut(" const push=e=>{let X=(e.clientX-ox)/RAD"," free=()=>{sid=null"," const push=e=>{let X=(e.clientX-ox)/RAD,Y=(e.clientY-oy)/RAD;const l=Math.hypot(X,Y);if(l>1){X/=l;Y/=l}joy.x=X;joy.y=Y;kn.style.transform=`translate(${X*36}px,${Y*36}px)`},\n")
R("kn.style.transform='';sk.style.left=sk.style.top=sk.style.bottom=''};","kn.style.transform=''};")
cut(" // the left thumb can start anywhere"," const pinch=()=>","")
R("if(P.size>2)return;if(e.pointerType==='touch'&&sid===null&&st.mode==='walk'&&e.clientX<innerWidth*.46&&e.clientY>innerHeight*.5){grab(e);t0=e.timeStamp;mv=0;return}","if(P.size>2)return;")
cut(" sk.onpointerdown=e=>{","sk.onpointermove=e=>",""" sk.onpointerdown=e=>{P.set(e.pointerId,[e.clientX,e.clientY]);sk.setPointerCapture(e.pointerId);
  // the other finger is already on the city and has only just landed: this is a pinch, not a step
  if(sid===null&&pair().length===2&&(mv<16||e.timeStamp-t0<350)){pinch();return}
  if(sid!==null)return;const r=sk.getBoundingClientRect();ox=r.left+r.width/2;oy=r.top+r.height/2;sid=e.pointerId;t0=e.timeStamp;mv=0;dest=null;push(e)};""")
R("(drone||mv<16||e.timeStamp-t0<260)","(mv<16||e.timeStamp-t0<350)")
R("const pinch=()=>{pz=sp();id=null;dest=null};","const pinch=()=>{pz=sp();id=null;dest=null;for(const k of P.keys())if(k!==sid)hold(k)},hold=k=>{try{c.setPointerCapture(k)}catch{}},first=e=>{if(e.isPrimary&&e.pointerType==='touch'){P.clear();free();id=null;pz=0}};")
R("c.onpointerdown=e=>{P.set(e.pointerId,[e.clientX,e.clientY]);c.setPointerCapture(e.pointerId);","c.onpointerdown=e=>{first(e);P.set(e.pointerId,[e.clientX,e.clientY]);if(e.currentTarget===c)hold(e.pointerId);")
R("sk.onpointerdown=e=>{P.set","sk.onpointerdown=e=>{first(e);P.set")
R(" sk.onpointerdown=e=>{first"," // a finger that lands on a name still turns the view and zooms; a short touch opens the name\n {const L=$('labels');L.addEventListener('pointerdown',e=>{if(e.pointerType==='touch')c.onpointerdown(e)});L.addEventListener('pointermove',e=>{if(!P.has(e.pointerId))return;c.onpointermove(e);if(mv>9)hold(e.pointerId)});for(const t of['pointerup','pointercancel'])L.addEventListener(t,e=>{if(!P.has(e.pointerId))return;mv=99;c.onpointerup(e)})}\n sk.onpointerdown=e=>{first")
