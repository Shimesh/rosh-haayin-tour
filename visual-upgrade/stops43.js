/* ===== 4.3: the tours stop beside what matters, tell about it, and go on from where they were left ===== */
const TW=n=>{const t=TWR.find(q=>q.n.includes(n));return t?[t.x,-t.z]:[1e6,1e6]},
STRT=n=>{const q=CITY.streets.find(v=>v[0].includes(n));if(!q)return[1e6,1e6];const l=q.slice(1).sort((a,b)=>b.length-a.length)[0],m=Math.floor(l.length/4)*2;return[l[m]/10,l[m+1]/10]},
STP=[
['בית המייסדים, מוזיאון יהדות תימן',-1583,-133,'מבנה מבסיס התחזוקה של חיל האוויר הבריטי משנות ה-40. ב-1949 הפך המחנה הנטוש למחנה לעולי תימן, וכאן היה בית התינוקות. אחר כך שכנו בו בית ספר לבנות, מחסן המועצה ותחנת כיבוי אש. היום הוא מוזיאון, ולצידו בית יד לבנים.','המועצה לשימור אתרים, עיריית ראש העין',95,[-1616,-147,3]],
['מגדל שמירה בריטי',...TW('גבירול'),'אחד מחמישה מגדלים שנשארו מהבסיס הבריטי. הוא בנוי לבני סיליקט, עלו אליו בסולם, ומעמדת השמירה שבראשו השקיפו דרומה על מחסני התחמושת ועל הדרך שהיא היום כביש 444. המגדל חוזק ב-2012.','שלט המועצה לשימור אתרים',90,[-1795,-57,3]],
['בית המועצה המקומית',-1726,60,'נבנה בסוף שנות ה-50 בתכנון משרד סירקין, במקום שיועד להיות מרכז היישוב. שתי קומות פשוטות וסימטריות, והחזית נשמרה ברובה. בתחילת שנות ה-90 עברה הרשות לרחוב שילה.','שלט המועצה לשימור אתרים',60],
['בית זכריה משה',-2114,1,'ביתו של ראש המועצה הראשון. זכריה משה עלה מתימן ב-1949 במבצע "על כנפי נשרים", עמד בראש המועצה בשנות ה-50 ופתח ביישוב את הסניף הראשון של מפא"י.','משרד החינוך, המועצה לשימור אתרים',72],
['קולנוע ירקון',-2155,-8,'הבריטים בנו אותו ב-1943 ליד חדר האוכל של הבסיס. בימי מחנה העולים היה כאן מטבח שחילק שלוש ארוחות ביום. ב-1955 פתחו בו חיים מליחי, עובדיה גמליאל ויעקב בן שאול את הקולנוע היחיד בעיר, כ-450 מושבים, וצלצול פעמון הכריז על תחילת הסרט.','המועצה לשימור אתרים, ויקיפדיה, אבני מורשת',62],
['בית הפועל',-2209,-12,'עוד מבנה מהבסיס הבריטי. בשנות ה-50 פעלו בו לשכת העבודה ומועדון הספורט של הפועל. אחר כך שימש את מפלגת העבודה, ובסוף שנות ה-90 נמכר והפך למגורים.','שלט המועצה לשימור אתרים',50],
['עצי האקליפטוס',-2489,115,'חורשות האקליפטוס הן חלק ממה שנשאר מהמחנה הבריטי, לצד מגדלי השמירה והמחסנים. כאן עומדים אקליפטוס וחרוב שהעירייה מסמנת כעצים עתיקים.','משרד החינוך, מפת העירייה',40],
['הגרעין הכלכלי הראשון',-2195,102,'כאן גר צוות האוויר הבריטי. אחרי קום היישוב נפתחו במבנים האלה ובסביבתם חנויות ובתי מלאכה, והם היו מרכז המסחר הראשון של ראש העין.','שלט המועצה לשימור אתרים',40],
['מתחם הדסה',-2058,184,'במחנה הבריטי היו כאן מרפאות, מטבחים, באר ושני מגדלי מים. בשנים 1949 עד 1951 פעל כאן המרכז הרפואי של מחנה העולים: בית חולים לילדים בניהול הדסה, בית חולים למבוגרים ובית תינוקות. מכאן השם שנשאר עד היום.','שלט המועצה לשימור אתרים',40],
['בית הכנסת אלבום',-2083,539,'הקימה אותו משפחת קרוואני בשנות ה-50. הוא נקרא על שם ספר התורה "אלבום", שלפי המסורת נכתב בתימן לפני מאות שנים והגיע לכאן עם העולים. לפני כן עלו אליו לרגל בתימן, והיום באים להתפלל לידו מכל הארץ.','שלט המועצה לשימור אתרים',100],
['מפעל הטבק',-2011,592,'גם זה מבנה מהבסיס הבריטי, על הדרך הראשית שבין המחסנים. בתחילת שנות ה-50 פתחה בו משפחת משרקי, שייצרה טבק עוד בצנעא, את חברת "פיל". עלי הטבק הגיעו מהודו, ויובשו, נטחנו ונארזו כאן.','המועצה לשימור אתרים, אבני מורשת',45,[-1984,594,2.4]],
['היכל התרבות',-1480,130,'אולם המופעים העירוני, 608 מושבים ב-18 שורות שעוטפות את הבמה בקשת. הוא הושק רשמית בנובמבר 2022 בהופעה של שלום חנוך. להיכנס פנימה: חיי העיר, היכל התרבות.','mynet ראש העין, Xnet',45,[-1524,136,2.6]],
['גן לב העיר',-1406,207,'הגן המרכזי של שכונת המייסדים, שהיה מוכר בשם גן המומינים. הוא נבנה מחדש בהשקעה של כ-20 מיליון שקל ונפתח שוב ביוני 2025.','mynet ראש העין',105],
['סביל משפחת חלא',-681,-423,'סביל הוא ברזייה שפתוחה לכל מי שעובר ברחוב. את זה הקים שלום חלא לזכר אביו שלמה ודודו משה, שעלו מתימן. ב-2007 נספרו בעיר שמונה סבילים כאלה.','הארץ, 2007',30],
['סביל משפחת בן שאול',-868,-413,'הסביל הזה הוקם בסוף שנות ה-90 לזכרו של בן המשפחה, שבימים חמים היה ממלא קנקן מים ומשקה את הילדים שחזרו מבית הספר.','הארץ, 2007',30],
['עיריית ראש העין',-551,-314,'לכאן עברה הרשות המקומית מהבניין הישן ברחוב שבזי בתחילת שנות ה-90, כשהוקמו השכונות החדשות. ביולי 1994 הוכרזה ראש העין עיר.','המועצה לשימור אתרים, ויקיפדיה',45],
['שכונת נופרים',-1526,1150,'19 בניינים של 12 עד 18 קומות סביב פארק אחד, כ-1,300 דירות. השכונה נקראה בעבר נצבא, על שם היזם.','אתר השכונה',110,[-1560,1070,32]],
['אגם הצלילים',150,462,'אגם מלאכותי שניזון מנחל רבה, אחד מיובלי הירקון. גשר צף מוביל למסתור לצפייה בציפורים בעונת הנדידה. להופעת ערב על הדשא: חיי העיר, אגם הצלילים.','מגה פרו, mynet ראש העין',140],
['כיכר התווים',137,372,'ראש העין מכנה את עצמה עיר המוזיקה, וברבות מהכיכרות עומדים פסלים של כלי נגינה. את פסל התווים כאן יצר הפסל ישראל פרימו מברזל, ב-2011.','המכלול',75],
['גבעת טל',361,-372,'השכונה נבנתה בתחילת שנות ה-90 לגמלאי צה"ל וכוחות הביטחון, בתים פרטיים על מגרשים של כחצי דונם. חמישית מהבתים הוקצו לתושבי ראש העין. מול לב טל נמצא מרכז הקניות של השכונה.','TheMarker, קהילת גבעת טל',60],
['כיכר הפסנתר',1e6,1e6,'קלידים שחורים ולבנים מקיפים את הכיכר ובמרכזה כנף של פסנתר. זו אחת מכמה כיכרות מוזיקה שהעירייה הזמינה מהאמן יאיר גדסי.','כלכליסט',45,[348,-445,8]],
['פארק טל',254,-35,'פארק השכונה: מדשאות, גן שעשועים וגשרים קטנים, במרחק הליכה מאגם הצלילים ומיער ראש העין.','ביקורות מבקרים',45],
['בית הקשת',1604,-62,'מרכז התרבות והחוגים של נווה אפק. השכונה נבנתה בשנות ה-90, באותו גל בנייה של גבעת טל וגבעת הסלעים, שבו הכפילה ראש העין את אוכלוסייתה מ-20 אלף ל-40 אלף.','עיריית ראש העין',90,[1606,-106,5]],
['פסגות אפק',1625,-1120,'השכונה הגדולה בעיר, שישה מתחמים שמתוכננות בהם יותר מ-13 אלף דירות. התוכנית הראשונה הוגשה ב-1990, והבנייה התחילה רק בעשור השני של שנות האלפיים. מולך שפיר סנטר. להיכנס לחנויות: חיי העיר, שפיר סנטר.','ויקיפדיה, ynet',135],
['שמות הרחובות בפסגות אפק',...STRT('שייקה אופיר'),'לכל מתחם בשכונה יש נושא: כאן, במתחם B שהתאכלס ראשון, הרחובות נקראים על שם אמנים. במתחם A הם על שם זוכי פרס נובל, ובמתחם E על שם הנביאים.','ויקיפדיה, אתר פסגות אפק',160],
['יער ראש העין',1826,300,'יער קהילתי של 1,050 דונם לאורך נחל רבה. על הגבעה שמולך חורבת דיר, אחד מהאתרים מהתקופה הביזנטית שנמצאו סביב הנחל. על שם הנחל נקראת גם תרבות ואדי רבה, מכפר קדום שהתגלה בעיר.','ויקיפדיה',270],
// 4.7: the forest, Even HaEzer and the ring round Migdal Tzedek
['שער היער',900,560,'1,050 דונם של יער קהילתי. קק"ל התחילה לנטוע כאן ב-1976: אורנים, אקליפטוסים, ברושים, חרובים, שקדים ואלות.','טיולי, המכלול',90,undefined,['יער ראש העין']],
['חניון היער',1012,276,'אחד מאזורי הפיקניק. מכאן והלאה הדרך סגורה למכוניות ונשארת להולכי רגל ולאופניים.','טיולי',60,undefined,['יער ראש העין']],
['צל האקליפטוס',1093,504,'שולחנות בצל העצים ומתקני משחק. אחד מאזורי הפיקניק ביער מונגש גם לכיסאות גלגלים.','טיולי, ynet',80,undefined,['יער ראש העין']],
['שביל פרחי הבר',1476,512,'לולאה של כקילומטר. בסתיו פורחים כאן חצב וחבצלת קטנת עלים, ובחורף ובאביב רקפות, כלניות וצבעוני ההרים. הפרחים מוגנים, מסתכלים ולא קוטפים.','טיולי',45,undefined,['יער ראש העין']],
['חורבת דיר',1822,289,'שרידים מהתקופה הביזנטית בראש הגבעה. מהתצפית רואים את נחל רבה, את כביש 5 ואת הרי השומרון.','טיולי',60,undefined,['יער ראש העין']],
['נחל רבה',1247,424,'הנחל חוצה את היער מזרח למערב ומזין בהמשך את אגם הצלילים. על שמו נקראת תרבות ואדי רבה, מכפר קדום שנחפר בעיר.','ויקיפדיה',50,undefined,['יער ראש העין']],
['השיטה הבוכייה',862,568,'פינת הפיקניק האחרונה במסלול. שימו לב לעצים: השיטה, האקליפטוס והאורן ניטעו כאן בידי אדם.','מפת היער',60,undefined,['יער ראש העין']],
['תחילת שביל אבן העזר',-137,1150,'את השביל הזה סימנו תלמידים מהעיר. הוא עולה אל הגבעה של עזבת צרתה ויורד אל הנחל ואל אגם הצלילים.','ynet',60,undefined,['שביל אבן העזר']],
['עזבת צרתה',218,939,'כפר מראשית המאה ה-12 לפני הספירה, מתקופת השופטים. הוא התגלה ב-1973 ונחפר ב-1976 עד 1978 בידי משה כוכבי וישראל פינקלשטיין. רוצים לראות אותו חי? "לסייר כאן" ואז "לראות את הכפר".','BAR, המכלול',95,undefined,['שביל אבן העזר']],
['האלף-בית מהבור',353,895,'באחד מבורות התבואה נמצא ב-1976 שבר חרס עם חמש שורות וכ-80 אותיות, ובהן תרגול של האלף-בית. זו אחת הכתובות האלפביתיות הקדומות שנמצאו בארץ.','BAR, JTA',60,undefined,['שביל אבן העזר']],
['אבן העזר',492,709,'יש חוקרים שמזהים את המקום עם אבן העזר המקראית, שבה חנו ישראל מול הפלשתים באפק ואיבדו את ארון הברית. תל אפק נמצא מערבה מכאן.','שמואל א ד, BAR',60,undefined,['שביל אבן העזר']],
['אל הנחל',446,567,'כאן השביל יורד אל גדת נחל רבה וממשיך לאורכה אל האגם ואל כיכר התווים.','ynet',60,undefined,['שביל אבן העזר']],
['אגם הצלילים',150,462,'סוף המסלול. אפשר לשבת על הדשא, או להמשיך משם ברכיבה בטבעת הירוקה.','מפת העיר',140,undefined,['שביל אבן העזר']],
['שער הפארק',-634,-1560,'גן לאומי מ-1994. הוא הורחב ב-2005 וב-2021, אחרי ששיקמו את המחצבות. היום יש בו שבילי הליכה ואופניים.','טיולי, ynet',60,undefined,['סובב מגדל צדק','מהמעברה למגדל צדק']],
['המבצר',-504,-1690,'כאן עמדה מיראבל, מצודה צלבנית שנכבשה ונהרסה בידי צבא צלאח א-דין במאה ה-12. במאה ה-18 הפך אותה שיח׳ סאדק אל-ג׳מאעיני לבית אחוזה, ועל שמו מגדל צדק. אפשר להיכנס: "לסייר כאן".','טיולי, אתר עמותת אתרי מורשת',90,undefined,['סובב מגדל צדק','מהמעברה למגדל צדק']],
['מצפה אפק',-553,-1801,'השביל שיורד מראש הגבעה עובר ליד מערות קבורה וקבר שיח׳. מערבה רואים את תל אפק, וביום בהיר גם את הים.','טיולי',60,undefined,['סובב מגדל צדק']],
['המחצבות וכבשני הסיד',-405,-1679,'בתחילת המאה ה-20 פעלו באזור כ-35 כבשני סיד ומחצבות, וניסו להקים כאן כפר של חוצבים. בשנים 1937 עד 1947 היה במקום מחנה עבודה ושמירה, וכאן ייסד יצחק שדה את הפו"ש.','טיולי, בחדרי חרדים',60,undefined,['סובב מגדל צדק']],
['ברכות החורף',-516,-1987,'שלוש ברכות, כ-80 דונם, שמתמלאות בגשמים ומתייבשות בקיץ. בסביבה חיים צבאים, תנים, שועלים וצבוע מפוספס.','טיולי, ynet',60,undefined,['סובב מגדל צדק']],
['קרב יולי 1948',-316,-1729,'במלחמת העצמאות החזיק כאן כוח עיראקי במחצבות, בראש העין ובמעיינות הירקון. חטיבת אלכסנדרוני כבשה את מגדל צדק בליל 12 ביולי 1948.','אתרי מורשת, ynet',60,undefined,['סובב מגדל צדק']]
];
{let b=null;for(const r of CITY.rb||[])if(r[3]===1)b=r;const q=STP.find(s=>s[0]==='כיכר הפסנתר');if(b){q[1]=b[0];q[2]=b[1]}}
{const r=CITY.water?.ring,q=STP.find(s=>s[0]==='כיכר התווים');if(r){q[1]=r[0];q[2]=r[1]}}
// where on each route one stands closest to each place; two stops are never crowded together
for(const T of TOURS){const L=[];for(const p of STP){let d=1e9,s=0;for(let i=4;i<T.p.length-4;i+=2){const k=Math.hypot(T.p[i][0]-p[1],T.p[i][1]+p[2]);if(k<d-.5){d=k;s=i}}if(d<p[5])L.push({s,d,n:p[0],x:p[1],z:-p[2],t:p[3],src:p[4],v:p[6]})}
 L.sort((a,b)=>a.s-b.s);T.st=[];for(const q of L){const o=T.st[T.st.length-1];if(o&&q.s-o.s<34){if(q.s+34<T.p.length-6)q.s=o.s+34;else continue}T.st.push(q)}}
const CD=$('stop'),RS=$('resume'),tkey=T=>'tour:'+T.name;let vY=0,vP=0,AT=null,offK=0,offX=0,offZ=0,offT=0,liveT=false,tSave=0,hopS=-1;
const DONE=new Map(TOURS.map(T=>[T,new Set]));
const tKeep=()=>{try{const o={};TOURS.forEach((T,i)=>{if(T.s>25)o[i]=Math.round(T.s)});o.at=TOURS.indexOf(tour);localStorage.tours=JSON.stringify(o)}catch{}};
try{const o=JSON.parse(localStorage.tours||'{}');TOURS.forEach((T,i)=>{const s=+o[i];if(s>25&&s<T.p.length-20){T.s=s;for(const q of T.st)if(q.s<=s)DONE.get(T).add(q)}});const T=TOURS[o.at];if(T&&T.s>25){tour=T;$('which').value=o.at}}catch{}
const nextStop=()=>tour.st.find(q=>q.s>=tour.s-2&&!DONE.get(tour).has(q)),begun=T=>T.s>25;
const placeNow=T=>{const q=[...T.st].reverse().find(q=>q.s<=T.s+3);return q?'עצרת ליד '+q.n:'עצרת אחרי '+(T.s/1000).toFixed(1)+' ק״מ'};
// a place to stand from which the site is really seen: near the route, outside the walls, with no crown or roof in between
function viewOf(q){const p=on(q.s),B=[],TR=[];for(const T of TILES.values()){if(Math.hypot(T.x-q.x,T.z-q.z)>460)continue;const ox=T.i*S,oz=-T.j*S;for(const b of T.D?.b||[]){const x=ox+b[2][0]/10,z=oz-b[2][1]/10;if(Math.hypot(x-q.x,z-q.z)>150)continue;const P=[];for(let i=0;i<b[2].length;i+=2)P.push([ox+b[2][i]/10,oz-b[2][i+1]/10]);B.push({P,h:H(x,z)+b[1]*(DM[b[0]]||3.2)+(b[5]?2.5:1)})}for(const t of T.trees||[])if(Math.min(Math.hypot(t[0]-q.x,t[1]-q.z)-90,Math.hypot(t[0]-p[0],t[1]-p[1]))<40)TR.push([t[0],t[1],H(t[0],t[1]),t[2]])}
 const inside=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>z)!==(P[j][1]>z)&&x<(P[j][0]-P[i][0])*(z-P[i][1])/(P[j][1]-P[i][1])+P[i][0])c=!c;return c};
 // a view point may never be inside a building, nor touching one
 const IN=(x,z,y)=>[[0,0],[2.5,0],[-2.5,0],[0,2.5],[0,-2.5]].some(([a,b])=>insideAt(x+a,z+b,y-2));let me=null,m=16;for(const b of B){const d=inside(b.P,q.x,q.z)?0:Math.min(...b.P.map(v=>Math.hypot(v[0]-q.x,v[1]-q.z)));if(d<m){m=d;me=b}}if(me&&/מגדל|כיכר/.test(q.n))me=null;if(me&&m>9&&/אגם|גן |פארק|כיכר|עצי|יער|סביל/.test(q.n))me=null;
 const tx=me?me.P.reduce((a,v)=>a+v[0],0)/me.P.length:q.x,tz=me?me.P.reduce((a,v)=>a+v[1],0)/me.P.length:q.z,g=H(tx,tz),ty=me?g+(me.h-g)*.6:g+(/מגדל/.test(q.n)?6.5:1.5),rad=me?Math.max(...me.P.map(v=>Math.hypot(v[0]-tx,v[1]-tz))):q.r||4,d0=Math.hypot(tx-p[0],tz-p[1]),go=Math.max(46,d0-rad-8);let best=null;
 const far=d0>150,OP=!me&&/אגם|פארק|כיכר|יער|נופרים/.test(q.n);for(let i=0;i<24;i++)for(const w of far?[0]:OP?[14,22,32,44]:rad>16?[8,13,19,27]:[9,15,23,33])for(const hh of OP?[3,7,12,18,26]:rad>16?[6,9,13,18]:[2.1,5,9,14,20]){const a=i/24*6.2832,x=far?p[0]+Math.cos(a)*18*(i%3):tx+Math.cos(a)*(rad+w),z=far?p[1]+Math.sin(a)*18*(i%3):tz+Math.sin(a)*(rad+w),e=Math.hypot(x-p[0],z-p[1]);if(e>go)continue;const y=H(x,z)+hh,D=Math.hypot(tx-x,tz-z);let c=e*.22+hh*(hh>3?.9:.2)+(w===9?3:0)+(w-15)*.12;
   if(hh<3&&hit(x,z)||IN(x,z,y))continue;let bad=false;for(const b of B){const L=Math.hypot(...[b.P[0][0]-x,b.P[0][1]-z]);if(L>D+60)continue;if(y<b.h+1.5&&(inside(b.P,x,z)||b.P.some(v=>Math.hypot(v[0]-x,v[1]-z)<4))){bad=true;break}if(b!==me)for(let k=1;k<12;k++){const f=k/12*Math.max(.1,(D-(me?rad*.8:2))/D);if(y+(ty-y)*f<b.h&&inside(b.P,x+(tx-x)*f,z+(tz-z)*f)){c+=26;break}}for(let k=1;k<8;k++){const f=k/8,Y=2+hh*Math.min(1,f*2);if(g+Y<b.h&&inside(b.P,p[0]+(x-p[0])*f,p[1]+(z-p[1])*f)){c+=14;break}}}
   if(bad)continue;const ux=(tx-x)/D,uz=(tz-z)/D;for(const t of TR){const X=t[0]-x,Z=t[1]-z,f=X*ux+Z*uz,o=Math.abs(-X*uz+Z*ux),dd=Math.hypot(X,Z);const K=t[3]||1,Y0=y-H(x,z)<1?0:y-t[2];if(dd<4.6*Math.max(1,K)&&Y0<9*Math.max(1,K))c+=45;if(f<1||f>D-1||o>4.6)continue;if(o<1.1&&f<30)c+=12;const Y=y+(ty-y)*f/D-t[2];if(Y>.4&&Y<9.5*Math.max(1,K))c+=(f<14?20:11)*(1-o/6)}
   if(!best||c<best[0])best=[c,x,z,hh,y,D]}
 if(!best)best=[0,p[0],p[1],2.1,H(p[0],p[1])+2.1,Math.max(1,d0)];let [,x,z,hh,y,D]=best;if(q.v&&!IN(q.v[0],-q.v[1],H(q.v[0],-q.v[1])+(q.v[2]||2.1))){x=q.v[0];z=-q.v[1];hh=q.v[2]||2.1;y=H(x,z)+hh;D=Math.hypot(tx-x,tz-z)}return{x:x-p[0],z:z-p[1],y:hh-2.1,p:Math.atan2(ty-y,D)-(innerWidth<innerHeight?.3:.14),tx,tz}}
// when a house stands on the way to the view, the picture dips to dark instead of flying through its walls
let cutTo=false;const VEIL=document.createElement('div');VEIL.style.cssText='position:fixed;inset:0;background:#0b1018;opacity:0;pointer-events:none;transition:opacity .22s;z-index:1';$('hud').before(VEIL);
const blink=f=>{VEIL.style.opacity=1;setTimeout(()=>{f();setTimeout(()=>VEIL.style.opacity=0,90)},window.__hold?0:230)},through=()=>{const p=on(tour.s),a=H(p[0],p[1])+2.1;for(let k=1;k<26;k++){const f=k/26,x=p[0]+offX*f,z=p[1]+offZ*f;if(insideAt(x,z,H(x,z)+2.1+vY*f-.6))return true}return false};
function stopAt(q){AT=q;const i=tour.st.indexOf(q);DONE.get(tour).add(q);tour.s=q.s;tKeep();
 const V=viewOf(q);offX=V.x;offZ=V.z;vY=V.y;vP=V.p;AT.lx=V.tx;AT.lz=V.tz;offT=1;look=0;cutTo=through();if(cutTo)blink(()=>{if(AT===q)offK=1});
 CD.querySelector('h3').textContent=q.n;CD.querySelector('p').textContent=q.t;CD.querySelector('small').textContent='מקור: '+q.src;$('stn').textContent=`תחנה ${i+1} מתוך ${tour.st.length}`;$('stnx').hidden=i>=tour.st.length-1;CD.hidden=false;document.body.classList.add('atstop');$('hint').style.opacity=0;awake()}
function leave(){if(AT&&cutTo&&offK>.5)blink(()=>{if(!AT)offK=0});AT=null;vP=0;offT=0;look=0;CD.hidden=true;document.body.classList.remove('atstop')}
$('stgo').onclick=()=>leave();
$('stnx').onclick=()=>{const q=nextStop();leave();if(q){offK=0;offX=offZ=0;tour.s=Math.max(tour.s,q.s-45);last.set(1e9,0,0);const a=on(tour.s),b=on(tour.s+11);st.yaw=Math.atan2(a[0]-b[0],a[1]-b[1]);st.g=undefined;plan();roster()}};
$('stwk').onclick=()=>{mode('walk');hint('אפשר להסתובב כאן חופשי. הכפתור "להמשיך את הסיור" מחזיר למסלול')};
// called by mode(): entering or leaving a tour
function tourMode(m,was){if(m==='tour'){st.up=0;liveT=true;RS.hidden=true}else if(was==='tour'){const w=AT;if(AT)leave();offK=0;st.up=0;if(m==='walk'&&!drone&&hit(st.x,st.z)){const p=on(tour.s);st.x=p[0];st.z=p[1];if(w)st.yaw=Math.atan2(p[0]-w.lx,p[1]-w.lz)}tKeep()}}
function resumeUI(){const v=liveT&&st.mode==='walk'&&begun(tour)&&$('gohall').hidden&&!HALL.on;if(RS.hidden===v)RS.hidden=!v}
RS.firstElementChild.onclick=()=>goOn();RS.lastElementChild.onclick=()=>{liveT=false;RS.hidden=true};
function goOn(){if(drone)setDrone(false);WHO.on()&&WHO.set('me');menuTo(null);begin('tour');hint(begun(tour)?'ממשיכים מאיפה שעצרת':'גררו כדי להביט סביב')}
function tourStep(dt){const q=nextStop();offK+=(offT-offK)*Math.min(1,dt*1.5);st.up=vY*offK;if(!LK.on&&(AT?offK<.97:offK>.02))st.pitch+=(vP-st.pitch)*Math.min(1,dt*1.8);if(!AT){let k=1;if(q&&q.s>tour.s-2){const d=q.s-tour.s;k=Math.max(.16,Math.min(1,(d+2)/(26*Math.sqrt(speed))));if(d<=.4){stopAt(q);k=0}}tour.s+=dt*8*speed*k*(1-Math.min(.9,offK))}
 if((tSave-=dt)<0){tSave=4;tKeep()}if(tour.s>=tour.p.length-2){mode('walk');liveT=false;tour.s=0;DONE.get(tour).clear();tKeep();hint('הסיור הסתיים. אפשר להמשיך ללכת לבד');return}
 const p=on(tour.s),n=on(tour.s+11);st.x=p[0]+offX*offK;st.z=p[1]+offZ*offK;let a=AT?Math.atan2(st.x-AT.lx,st.z-AT.lz):Math.atan2(p[0]-n[0],p[1]-n[1]);let d=a+look-st.yaw;d=Math.atan2(Math.sin(d),Math.cos(d));st.yaw+=d*Math.min(1,dt*(AT?2:3.2*Math.sqrt(speed)))}
