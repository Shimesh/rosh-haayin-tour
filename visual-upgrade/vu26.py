# 8.6: what stood in the middle of a path, a driveway, a road or inside a building is moved beside it (src2/fix26.json, from the audit of the whole city)
_fx=open('src2/fix26.json').read()
_K("const FCD="+open('src2/fcut.json').read()+",","const FCD="+_fx+",")
_K("const F=FCD[T.i+'_'+T.j];if(!F||!T.D)return;const D=T.D;","const X_=FCD[T.i+'_'+T.j];if(!X_||!T.D)return;const D=T.D,F=X_.w||[];for(const k of ['t','l','u','p','c']){const q=X_[k];if(!q||!D[k])continue;const M=new Map;for(let a=0;a<q.length;a+=3)M.set(q[a],q[a+1]<0?null:[q[a+1],q[a+2]]);D[k]=D[k].flatMap((e,i)=>{if(!M.has(i))return[e];const v=M.get(i);if(!v)return[];const n=e.slice();n[0]=v[0];n[1]=v[1];return[n]})}")
# and the ones that other parts of the program add later
_K("const t=performance.now();TIDY(all);","const t=performance.now();TIDY(all);{const Q="+open('src2/late26.json').read()+";for(const T of all){const q=Q[T.i+'_'+T.j];if(q&&T.D)for(const k in q){const L=q[k];if(T.D[k])T.D[k]=T.D[k].filter(e=>{for(let a=0;a<L.length;a+=2)if(Math.abs(e[0]-L[a])<6&&Math.abs(e[1]-L[a+1])<6)return false;return true})}}}")
# Park Givat Tal, with a tour
_gv=open('src2/giv.js').read()
_K("   done();spot('גינת דליה רביקוביץ',",_gv+"   done();spot('פארק גבעת טל: מתקני העץ',223,36,212,46,'פירמידות מבולי עץ, נדנדת סל וגשר אבן מעל אפיק הנחל',1);spot('גינת דליה רביקוביץ',")
_K("}M.G1=G1;","}{const O=(x0,y0,a,b,d)=>(x,y,m)=>{const t=d*.017453,u=(x-x0)*Math.cos(t)+(y-y0)*Math.sin(t),v=-(x-x0)*Math.sin(t)+(y-y0)*Math.cos(t);return(u/(a+m))**2+(v/(b+m))**2<1},A=O(223,36,12.6,8.7,-59),B=O(195.2,76.5,10.7,10.1,0),C=O(240,-30,12.7,8.3,-60),D=(x,y,m)=>{const t=-43.4*.017453,u=(x-231.2)*Math.cos(t)+(y-3.8)*Math.sin(t),v=-(x-231.2)*Math.sin(t)+(y-3.8)*Math.cos(t);return Math.abs(v)<18+m&&Math.abs(u)<3.2+m||Math.abs(u)<5.6+m&&Math.abs(v)<1.8+m},E=(x,y,m)=>{const t=-60*.017453,u=(x-206.2)*Math.cos(t)+(y-38.6)*Math.sin(t),v=-(x-206.2)*Math.sin(t)+(y-38.6)*Math.cos(t);return Math.abs(u)<3.6+m&&Math.abs(v)<1.9+m||Math.hypot(x-209.5,y-30.4)<1+m};G1.push([218,20,(x,y,m)=>A(x,y,m)||B(x,y,m)||C(x,y,m)||D(x,y,m)||E(x,y,m)])}M.G1=G1;")
_K("FNT.tidhar(T)}","FNT.tidhar(T);FNT.banks(T)}")
_K("FNT.tour4(),FNT.tour5()]));for(const T of TOURS.slice(-7))","FNT.tour4(),FNT.tour5(),FNT.tour6()]));for(const T of TOURS.slice(-8))")
_K(" M.tour5=()=>",""" // shrubs along the banks of the stream
 M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;if(!T.D||Math.abs(ox+160-231)>200||Math.abs(oy+160-4)>200)return;const R=rng(77+T.i*31+T.j);for(const s of [-1,1])for(let i=0;i<13;i++){const v=-17+i*2.8,h=Math.abs(Math.sin(i*7.3+s*2.1));if(Math.abs(v)<4||v>-9.2&&v<-2)continue;const u=s*(3.5+h*1.1),x=231.2+Math.cos(t)*u-Math.sin(t)*v-ox,y=3.8+Math.sin(t)*u+Math.cos(t)*v-oy;if(x>0&&x<S&&y>0&&y<S)T.D.t.push([x*10|0,y*10|0,5+(i%2),80+h*40|0,h*300|0])}};
 M.tour6=()=>{const f=(x,y)=>[x,-y],V='צילומי מבקרים בגוגל מפות',P=[f(181,88),f(182,79),f(182.6,70.5),f(190,63.4),f(201,54.4),f(207.5,45),f(211.8,36),f(212.8,24),f(218,16.4),f(220.6,8.2),f(222.6,3),f(227.2,-.6),f(231.4,-4.6),f(236.6,-8.6),f(247,-12.5),f(251,-17),f(252.4,-23),f(253.4,-29),f(252,-34)];
  return{name:'פארק גבעת טל: גשר, צינורות ובולי עץ',mk:8,v:2.2,hr:10,p:MKT.bend(P),s:0,at:[
   [f(196.5,77.5),f(182.6,72),1.6,'הנדנדה ומתקני הקפיץ','נדנדת עץ, אוטובוס קטן באדום ובכחול ומתקני קפיץ, על דשא ירוק עגול.',V+', צילום לוויין'],
   [f(219.8,41.6),f(210.4,40),2.1,'בולי העץ','שתי פירמידות מבולי עץ עם קירות טיפוס כתומים, מגלשה אדומה, ספירלה וחבלים. בהמשך נדנדת סל.',V],
   [f(231.2,3.8),f(221.4,7.4),1.2,'גשר האבן','גשר אבן קשתי עם מעקה מתכת, ומתחתיו שני צינורות בטון. אפיק הנחל יבש רוב השנה, בין סלעים ושיחים.',V],
   [f(240,-29),f(252.9,-26.5),1.5,'גן המשחקים','שני מגדלים עם גגות צהובים וצינור ביניהם, קיר טיפוס לבן, רשת ונדנדת איזון כחולה, על משטח ירוק עם שביל אדום.',V]]}};
 M.tour5=()=>""")
# the castle playground
_ti=open('src2/tira.js').read()+open('src2/sagol.js').read()
_K("   done();spot('פארק גבעת טל: מתקני העץ',",_ti+"   done();spot('הגן הסגול ברחוב הרב גורן',1478.5,-822.5,1488,-825,'מתקן סגול עם צמרות עצים, שתי מגלשות וקירות אבן',1);spot('גן מבצע דני: בית החללית',1238,258,1230,251,'בית משחק בצורת חללית עם מגלשה אדומה ומגלשה כחולה',0);spot('גן הטירה: ז׳בוטינסקי פינת כרמל',-108.5,-730,-100,-739,'טירה עם צריחים, מגלשה צהובה וצינור, מתחת לבד צהוב-אפור',1);spot('פארק גבעת טל: מתקני העץ',")
_K("G1.push([218,20,","G1.push([1479,-823,(x,y,m)=>{const P=[[1469.4,-810.7],[1495.1,-821.7],[1488.5,-827.8],[1478,-836.6],[1464.7,-817.3]];let o=1e9;for(let i=0;i<5;i++){const a=P[i],b=P[(i+1)%5],l=Math.hypot(b[0]-a[0],b[1]-a[1]);o=Math.min(o,-((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/l)}return o>-m}],[1240,261,(x,y,m)=>Math.hypot(x-1240.4,y-261)<9.6+m],[-108,-730,(x,y,m)=>Math.hypot(x+108.5,y+730)<10.1+m],[218,20,")
_K("[1711,-207,11,16]]","[1711,-207,11,16],[-108.5,-730,9.5,13]]")
_K(" M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;"," M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;if(T.D&&T.i===-1&&T.j===-3&&T.D.c)T.D.c=T.D.c.filter(q=>Math.hypot(ox+q[0]/10+97,oy+q[1]/10+734)>5);")
# what the map took for a little house is the white tent of the purple playground
_K("M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;","M.banks=T=>{const ox=T.i*S,oy=T.j*S,t=-43.4*.017453;if(T.D&&T.i===4&&T.j===-3)T.D.b=T.D.b.filter(b=>{const p=b[2],n=p.length>>1;let x=0,y=0;for(let i=0;i<n;i++){x+=p[i*2]/10/n;y+=p[i*2+1]/10/n}return Math.hypot(ox+x-1469.5,oy+y+811)>6});")
