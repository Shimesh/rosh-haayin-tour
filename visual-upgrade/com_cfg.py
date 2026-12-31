REMOVE=[]
ADD=[[-1811.2,60.3,218,60,'מאפיית הכפר',1,1],[791.0,1003.8,-62,90,'Hyundai Israel יונדאי',1,1]]
NEWSF={
'בית גרמה ':dict(b='#16233f',f='#f4f4f2',k='g',dark=1,text='בית גרמה'),
'סודוך':dict(b='#141414',f='#f4f4f2',k='g',dark=1),
'נתן שירותי סיעוד':dict(b='#eef2f4',f='#2a6fb0',k='g'),
'ראש הנרגילה':dict(b='#f1ece6',f='#c8242c',k='g',dark=1),
"צ'יטה שופס":dict(b='#17181a',f='#f2c21a',k='g',dark=1),
"ג'ונסון קלין":dict(b='#17181a',f='#f4f4f2',k='g',text='Johnson Clean',racks=1,fr='#1b1c1e'),
'פרטנר':dict(b='#1fb3a9',f='#10312f',k='g',text='Partner',side='#f2f4f4'),
'פיצה הונדלוס':dict(b='#17324f',f='#6fc6ff',k='c',text='רונדלו׳ס פיצה',awn='#a83228',tbl='#3b3f44'),
'עדו אריזות':dict(b='#f4f5f3',f='#23357f',k='g',text='עדן אריזות',side='#e2632b',racks=1),
'בית מרקחת לב הארץ':dict(b='#1d2024',f='#f0c42a',k='g',text='בית מרקחת לב הארץ',dark=1),
'קפאין':dict(b='#3f6a69',f='#f6f5f0',k='g',text='cafein קפאין',umb='#d8cba8',tbl='#8a6541',plants=1),
'הפריקסה של חיימיקו':dict(b='#3b2216',f='#e8a640',k='c',awn='#c2261f',fridge='#c8242c'),
'האומנות שבריהוט':dict(b='#d9b56a',f='#3a2412',k='g',side='#8a5a33'),
'גארדיני ריהוט גן':dict(b='#8a5034',f='#46c4b2',k='g',text='GARDINI ריהוט גן',side='#8a5034',plants=1),
'חן החנות שלנו':dict(b='#efe6cf',f='#b5322a',k='g',text='חן החנות שלנו',fr='#2f8a86',racks=1),
'קינג סטור':dict(b='#c9252c',f='#f5e04a',k='k',text='KING STORE',side='#c9252c',stripe='#f0c42a',racks=1),
'שופרסל אקספרס':dict(b='#8a2038',f='#ffffff',k='g',text='שופרסל שלי פסגות אפק',side='#8a2038',racks=1),
'קצבוס':dict(b='#1b1b1c',f='#f4f4f2',k='g',text='קצב׳וס',dark=1,side='#d3c3a0'),
'טכנו דרור':dict(b='#1c1c1e',f='#f4f4f2',k='k',text='טמבור · טכנו דרור',awn='#e07a3a',tubs=1,side='#e2692a'),
'רמי לוי בשכונה':dict(b='#f4f5f2',f='#c8242c',k='g',racks=1,side='#1f8a4a'),
}
OR='#e8953f';ORP='#c8542a';ST='#d8c8a8'
A=dict(k='arch',d=2.7,y1=3.3,y2=4.7,bay=3.7,col=OR,post=ORP)
CFG=[
 dict(n='בית גרמה',c=(-1528,-327),fl=2,wc='#e39144',chamfer=[((-1534.4,-305.3),8.5,4,2)],faces=[
  dict(h=39,min=20,**A,glz=1,shops=[('סודוך',26.5,6.4),('חומוס נרי',18.5,6.4),('עולם ה שקל',11,6),('הפריקסה של חיימיקו',4.4,5)]),
  dict(h=48,min=5,**A,gab='בית גרמה',sl='a',shops=[('בית גרמה ',2.75,4.5)]),
  dict(h=100,min=3,**A,gab=' ',sl='b',shops=[('סביחוס',1.98,3.3)]),
  dict(h=129,**{**A,'bay':3.5},pots=1,shops=[('נתן שירותי סיעוד',3.05,3.5),('ראש הנרגילה',6.8,3.8),("צ'יטה שופס",11.4,3.9)])]),
 # שבזי 55: stone podium with four tall bays, the tower steps back above
 dict(n='שבזי 55',c=(-1493,-289),fl=6,wc='#e2ddd1',faces=[dict(h=213,min=20,k='pier',d=.7,y1=3.5,y2=5.6,bay=4.9,pw=1.1,col=ST,stone=2,shops=[('מזרחי טפחות',None,5.4)])]),
 dict(n='שבזי 49',c=(-1539,-221),fl=7,wc='#eceae4',faces=[dict(h=214,k='pier',d=.6,y1=3.5,y2=5.2,bay=5.7,pw=1.2,col='#dddad2',stone=2,shops=[("ג'ונסון קלין",5.7,7)])]),
 dict(n='שבזי 47',c=(-1551,-203),fl=7,wc='#eceae4',faces=[dict(h=214,k='pier',d=2.4,y1=3.4,y2=5,bay=5.7,pw=.8,col='#e3e0d8',stone=2,shops=[('Toys 4 Us',3,5.2),('דרס וור',8.75,5.2),('סמוקי',14.5,5.2)])]),
 dict(n='שבזי 43',c=(-1581,-167),fl=7,wc='#e9e4d6',faces=[dict(h=214,min=15,k='pier',d=2.2,y1=3.1,y2=4.9,bay=4.6,pw=.42,pd=.42,col='#ebe7dc',post='#b9603f',shops=[('BE YOU',None,4.6),('פלאפל שבזי',None,4.4),('הבאגט של ערון',None,5),('אמריקן פיצה',22.5,5.2)])]),
 # the blue-grey corner of Shlomo HaMelekh
 dict(n='שלמה המלך פינת שבזי',c=(-1664,-128),fl=2,wc='#7d93a1',faces=[
  dict(h=129,k='flat',y1=3.02,y2=3.3,col='#5f7686',strip=[[4.05,1.35]],shops=[('מלך הפלאפל',2.9,5),('פיצה גולד',10.5,5.4),]),
  dict(h=39,k='flat',y1=3.02,y2=3.3,col='#5f7686',strip=[[4.05,1.35]],shops=[('הזולה שלי',18,5.4),('רמה קרני יודאיקה',11.5,5)])]),
 dict(n='מרכז עדן',c=(-1707,-154),fl=4,wc='#cbbfa6',faces=[dict(h=137,k='arch',d=2.6,y1=3.2,y2=4.5,bay=4.1,col='#6b7b87',post='#6b7b87',band=[[6.1,.55,'#6b7b87'],[9.15,.55,'#6b7b87'],[12.1,.5,'#6b7b87']],name='מרכז עדן',shops=[('אילן אספקה טכנית',8,6)])]),
 # the two-storey row on Shabazi: large windows above, an eave of red tiles
 dict(n='שבזי 28',c=(-1756,9),fl=2,wc='#eeeae0',faces=[dict(h=35,k='flat',y1=3.0,y2=3.12,col='#dcd6ca',tile=6.2,strip=[[4.1,1.5]],shops=[('פיצוציית שבזי',26.6,5.4),('המעורב שאין עליו',18.4,6),('שוקולטה',10,5.6),('קומל טורטיה',3.3,5.6)])]),
 dict(n='תרשיש',c=(-1650,-160),fl=2,wc='#d9cdb2',faces=[dict(h=45,k='flat',y1=3,y2=3.1,col='#cfc3a8',shops=[('תרשיש',3.6,6.2),("טאצ' מעבדת סלולר",9.2,4)])]),
 dict(n='צהל 27',c=(-1613,325),fl=8,wc='#f1f0eb',faces=[dict(h=-61,min=9,k='pier',d=2.6,y1=3.2,y2=5.2,bay=4,pw=.9,pd=.55,col='#f3f2ed',holes=1,shops=[('מרכז החשמל',None,5.6)])]),
 # the single-storey centre at the top of Shabazi: sandstone piers under a long dark beam
 dict(n='שבזי 12',c=(-1935,264),faces=[dict(h=34,min=50,k='pier',d=2.8,y1=3.3,y2=4.6,bay=6.2,pw=1.1,pd=.6,col='#8b867e',post='#d6c19a',stone=1,open=1,shops=[('סופר-פארם',None,11),('גולדה',None,6),('קליית יבגי',None,5.2),('רמי לוי בשכונה',27.4,11)])]),
 dict(n='שבזי 12ב',c=(-1901,218),faces=[dict(h=34,min=40,k='pier',d=2.8,y1=3.3,y2=4.6,bay=6.2,pw=1.1,pd=.6,col='#8b867e',post='#d6c19a',stone=1,open=1,shops=[('זול סטוק',None,7)])]),
 dict(n='מרקט העיר',c=(-1482,-11),fl=3,wc='#cfc4ae',faces=[dict(h=-156+0,k='flat',y1=3,y2=3.1,col='#bfb49e',shops=[('מרקט העיר',None,11.5)])]),

 # the old centre: a low flat-roofed arcade with a deep white band (photographs of the shawarma and the pharmacy)
 dict(n='מרבד הקסמים 7',c=(-1657,80),wc='#e6e2d8',auto=dict(k='pier',d=2.1,y1=2.95,y2=3.95,bay=4.2,pw=.32,pd=.32,col='#eceae3',post='#d9d5ca')),
 dict(n='זכריה משה',c=(-1624,98),wc='#e6e2d8',auto=dict(k='flat',y1=3,y2=3.1,col='#d9d5ca')),
 # Lev HaAretz: white boxes with narrow dark windows over black glass (Take It, the leasing photographs)
 *[dict(n='לב הארץ',c=c,auto=dict(k='pier',d=2.2,y1=3.5,y2=5,bay=7,pw=.5,pd=.5,col='#eff1f1',post='#3b4046',fr='#1c1f22',open=1)) for c in((-1106,1539),(-1181,1408),(-717,1292),(-504,1354))],
 # King Store: white slanted sheeting, a red-orange stripe and a brown wooden band over the shops
 *[dict(n='קינג סטור',c=c,auto=dict(k='flat',o=.35,y1=3.05,y2=4.75,col='#8d5534',band=[[4.95,.7,'#d9532b']],open=1)) for c in((-1151,1724),(-1097,1699))],
 dict(n='רמי לוי',c=(-563,1211),auto=dict(k='flat',o=.35,y1=3.05,y2=4.9,col='#d8b893',open=1)),
 dict(n='העבודה 11',c=(-2019,1127),auto=dict(k='flat',o=.35,y1=3.05,y2=4.2,col='#6b7278',band=[[4.5,.9,'#2c3338']],open=1)),
 dict(n='המלאכה 4',c=(371,1394),auto=dict(k='pier',d=.8,y1=3.3,y2=4.7,bay=5.4,pw=.8,col='#cdbb95',stone=2)),
 dict(n='עמל 13',c=(591,1166),auto=dict(k='pier',d=2.8,y1=3.3,y2=4.1,bay=4.4,pw=.22,pd=.22,col='#dfe2e1',post='#8f9698',open=1)),
 dict(n='שילה 99',c=(-318,-991),auto=dict(k='flat',o=.3,y1=3.02,y2=3.95,col='#2b2e33',open=1)),
 *[dict(n='אזור תעשייה ישן',c=c,auto=dict(k='flat',o=.3,y1=3.05,y2=3.9,col=k)) for c,k in(((-2069,1082),'#b9b6ae'),((-2199,1110),'#c8c4ba'),((-2268,1188),'#d9a48c'),((-2265,1124),'#c4bfb4'),((-1963,1058),'#b9b6ae'),((-2116,1299),'#8d9298'),((-2187,1328),'#c4bfb4'))],
 *[dict(n='אזור תעשייה: מוסכים וסדנאות',c=c,auto=dict(k='flat',o=.3,y1=3.05,y2=3.8,col=k,work=1)) for c,k in(((-1992,1255),'#c4bfb4'),((-2122,1188),'#b9b6ae'),((-1958,1083),'#c9c4b8'),((-2035,1292),'#b9b6ae'),((-2060,1223),'#c4bfb4'),((-1960,1169),'#1f6fc0'),((-2065,1323),'#c4bfb4'),((-2167,1349),'#c9c8c0'),((-2177,1421),'#dfe1e1'),((-2199,1293),'#c4bfb4'),((-2029,1168),'#b9b6ae'))],
 dict(n='גם וגם',c=(-1626,184),fl=1,wc='#7d8790',auto=dict(k='flat',o=.12,y1=2.95,y2=3.05,col='#7d8790',wall='#7d8790')),
 dict(n='מכבי, דרך הציונות 17',c=(-103,651),wc='#dcc6a2',auto=dict(k='flat',o=.2,y1=3.05,y2=3.9,col='#dcc6a2',band=[[2.98,.14,'#8d6a4c'],[4.0,.14,'#8d6a4c']],wall='#dcc6a2')),
 dict(n='מסעדת דובאי',c=(-985,1508),auto=dict(k='pier',d=2.2,y1=3.2,y2=4.1,bay=5,pw=.14,pd=.14,col='#1f4a35',post='#26352d',fr='#1c1f22',open=1)),
 dict(n='ארומה',c=(483,1274),auto=dict(k='flat',o=.3,y1=3.05,y2=4.3,col='#3a4a5a',fr='#1c1f22',wall='#3a4a5a',open=1)),
 dict(n='ויקטורי עמל 2',c=(181,1353),auto=dict(k='flat',o=.4,y1=3.1,y2=4.6,col='#dcc68c',open=1)),
 dict(n='הבוסתן',c=(-536,1068),auto=dict(k='pier',d=2.6,y1=2.95,y2=3.2,bay=3.6,pw=.16,pd=.16,col='#7a5a3c',post='#7a5a3c',open=1)),
 *[dict(n='פסגות אפק: קומת מסחר',c=c,auto=dict(k='flat',o=.3,y1=3.05,y2=4.3,col='#dccfb4',stone=2,wall='#dccfb4',fr='#1c1f22',open=1)) for c in((38,-1210),(442,-1256),(477,-1256),(378,-1308),(107,-1290),(147,-1366),(394,-1345),(101,-1239),(130,-1244))],
 dict(n='גארדיני',c=(-1218,1612),auto=dict(k='flat',o=.3,y1=3.05,y2=4.7,col='#8a5034',open=1)),
 dict(n='נצבא סנטר',c=(-1877,946),auto=dict(k='flat',o=.3,y1=3.05,y2=3.8,col='#c9cdd0',fr='#1c1f22',open=1)),
 dict(n='שילה 90',c=(-319,-863),auto=dict(k='flat',o=.12,y1=3.0,y2=3.1,col='#dcd3c4',fr='#2f8a86')),
 dict(n='שוק בעיר',c=(-887,-896),wc='#cfc6b4',auto=dict(k='flat',o=.2,y1=3.05,y2=3.5,col='#b9ae9a')),
 # the Partner building: seven floors of beige stone, long ribbon windows
 dict(n='פרטנר, עמל 8',c=(327,1228),wc='#d3bd97',auto=dict(k='flat',o=.3,y1=3.05,y2=4.2,col='#d3bd97',stone=2,wall='#d3bd97',fr='#2a3034',open=1)),
 dict(n='טכנו דרור',c=(-918,-946),wc='#e2692a',auto=dict(k='flat',o=.12,y1=3.0,y2=3.1,col='#e2692a',wall='#e2692a')),
 dict(n='בית מרקחת לב הארץ',c=(-811,1156),auto=dict(k='flat',o=.3,y1=3.05,y2=4.4,col='#6b7176',wall='#8a9094',fr='#1c1f22',open=1)),
 dict(n='עדן אריזות',c=(-984,1335),auto=dict(k='flat',o=.3,y1=3.05,y2=4.0,col='#c9cbc8',work=1)),
 # no picture of the building itself was found for these: a plain ground floor in the manner of their street
 *[dict(n='פארק אפק (הערכה)',c=c,auto=dict(k='flat',o=.3,y1=3.05,y2=4.0,col='#cfc8ba',wall='#cfc8ba',fr='#2a3034',open=1)) for c in((373,1447),(488,1416),(543,1219),(636,1130),(694,1093),(773,1215),(230,1430),(356,1337))],
 *[dict(n='לב הארץ והאזור הישן (הערכה)',c=c,auto=dict(k='flat',o=.3,y1=3.05,y2=3.8,col='#c4bfb4',work=1)) for c in((-686,1068),(-798,993),(-2168,1329))],
 *[dict(n='פסגות ונווה אפק (הערכה)',c=c,auto=dict(k='flat',o=.3,y1=3.05,y2=4.0,col='#dccfb4',stone=2,wall='#dccfb4',fr='#1c1f22',open=1)) for c in((1337,-1109),(1152,-237))],
]
