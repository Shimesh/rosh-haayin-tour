import json,re,numpy as np,sys
sys.argv=['x'];src=open('/tmp/fitE.py').read();exec(src[:src.index("P=[(x,y+900")]);A_,C_,F_=A,C,F
exec(open('/tmp/fit2.py').read().split("print([(b")[0]); 
exec("for b,y in zip(six,(107,163,222,280,337,397)): add((1295,y+504),b['c'])")
exec("P=np.array(P,float);M=np.array(M)\n"+open('/tmp/fit2.py').read().split("M=np.array(M)\n")[1].split("print(abs")[0])
pts=[(x,y+504,F_[k]) for k,v in A_.items() for x,y in v]+[(x-290,y+896,F_[k]) for k,v in C_.items() for x,y in v]
V2={(5):[(228,103),(400,160),(515,185),(655,175),(643,270),(634,318)],6:[(735,155)],10:[(735,263),(787,280),(797,335),(693,298),(703,357),(763,372)],
 3:[(238,220),(310,290),(355,330),(410,360),(355,227),(410,245),(478,265),(556,347),(582,405),(587,463),(570,532),(570,590),(692,465),(668,510),(653,548),(640,595),(782,597),(740,642),(748,713),(775,765),(1215,180),(1227,250),(1222,350),(1218,425),(1220,530),(1222,635),(1310,160),(1305,240),(1315,357),(1308,433),(1302,513),(1302,620)],
 4:[(458,313),(825,685),(880,738),(875,330),(870,380),(800,420),(985,297),(1075,257),(1040,350),(1095,345),(1098,410),(1100,525),(1092,585),(915,450),(845,490),(865,570),(938,500),(945,550),(918,655),(1003,620),(1010,675)]+[(1173,y) for y in(170,210,258,335,380,425,505,552)]}
V3={3:[(852,310),(845,370),(858,445),(898,503),(930,365),(957,412),(970,460),(1040,455),(1085,540),(1118,580),(1205,607)],8:[(1103,325),(1103,398),(1140,490),(1225,530),(1311,530),(1311,635)]}
pts+=[(x,y+1232,f) for f,v in V2.items() for x,y in v]+[(x,y+1848,f) for f,v in V3.items() for x,y in v]
Q=ap([(x,y) for x,y,_ in pts],f); FL=[p[2] for p in pts]
from shapely.geometry import Polygon
from st import near
from scipy.spatial import cKDTree
t=cKDTree(Q);O={}
def S(ids,v,src,ty=None):
    for i in ids: O[i]=[v,src]+([ty] if ty else [])
inE=lambda x,y:(x>1720 and y<-1900) or (x>2110 and y<-1560) or (x>2280 and y<-1370)
ar=lambda b:Polygon(b['P']).buffer(0).area
sys.path.insert(0,'/tmp')
exec(open('/tmp/planB.py').read().split("from pyproj")[0].split("sys.argv=['x'];")[1])
def gba(b):
    g=Polygon(b['P']).buffer(0);w=h=0
    for j in mt.query(g,predicate='intersects'): i=MS[j][0].intersection(g).area;w+=i;h+=i*MS[j][1]
    return h/w if w>.3*g.area else None
B={b['id']:b for b in json.load(open('/tmp/B.json'))}
for b in B.values():
    x,y=b['c']
    if inE(x,y) and b['ty'] in('house','apt') and ar(b)>150:
        d,i=t.query((x,y)); v=FL[i] if d<40 else 4
        if v>4 and ar(b)<250: v=4 if d>18 else v
        O[b['id']]=[v,'plan E','apt']
    elif -260<x<1010 and y<-1080+.0*x and b['ty']=='apt' or (650<x<1010 and -1120<y<-640 and b['ty']=='apt'):
        h=gba(b);s=near(x,y);v=4 if h is None or h<12.6 else 5 if h<13.6 else 6 if h<14.6 else 7
        if s=='שדרות בן גוריון' and ar(b)>380: v=7
        if s=='אלברט איינשטיין': v=4
        if s in('חיים ויצמן','קרל לנדשטיינר'): v=max(v,6)
        O[b['id']]=[v,'A']
S([6402,6460,6461,6462,6478],10,'plan E','apt');S([6401],5,'plan E','apt');S([6231,6232,6235],11,'plan E');S([6233,6234],10,'plan E');S([6410],4,'reg E')
for b in B.values():
    x,y=b['c']
    if b['ty']=='house' and ar(b)>110 and 1720<x<2110 and -2140<y<-2000: O[b['id']]=[6 if x<1880 else 4,'plan E','apt']
S([4972,4973,4974],7,'eye');S([5311,5312,5313],7,'eye');S([5317,5318],5,'eye','apt')
S([5598,5906,5940],14,'registry');S([5599],16,'registry');S([5907,5908,5909,5917],17,'listing')
S([5938,5939,6193,6194],16,'listing');S([6191,6378],23,'registry')
S([6385,6386,6387,6388,6393],16,'listing');S([6383,6384],18,'plan B');S([6379,6380],10,'listing');S([6285,6286,6287,6161,6196,6197,6198,6381,6382],8,'listing')
S([6189,6188,6377,6213,6396,6398],16,'listing');S([6190,6391,6397],17,'eye');S([6392,6214,6215],18,'listing');S([6206],2,'eye','pub')
S([5942,5943,5944,5945,6208,6217,6219,6220],6,'plan C')
S([3778,3779,3780,3781,3782,3783,3784,3785,3786,3787,3788,3839],9,'eye')
for i,b in B.items():
    if b['fl']==16 and b['c'][0]<0: O[i]=[18 if near(*b['c'])=='נחשול' else 17,'listing']
S([4619],7,'A');S([4586,4625],6,'A')
import shapely
for b in B.values():
    x,y=b['c']
    if b['ty']=='house' and ar(b)>200 and (640<x<1010 and -1120<y<-640 or -260<x<640 and y<-1080): O[b['id']]=[4,'A','apt']
    if b['ty']=='house' and ar(b)>200 and 1600<x<1700 and -1680<y<-1590: O[b['id']]=[6,'plan C','apt']

new=[]; kx=111320*np.cos(np.radians(32.0961997));ky=110900
def px(cx,cy,L0,A0,L1,A1): return ((L0+(cx-310)/1280*(L1-L0))-34.9621599)*kx+3,((A1-(cy-16)/957*(A1-A0))-32.0961997)*ky-3
K=(34.9711,32.0813,34.9771,32.0851);N=(34.9780,32.0800,34.9856,32.0848)
def T(l,ox,oy,s,V,v):
    m=(V[2]-V[0])*kx/1280/s
    for X,Y,w,d in l: 
        x,y=px(ox+X/s,oy+Y/s,*V); new.append([round(x,1),round(y,1),round(w*m,1),round(d*m,1),v])
T([(1070,95,120,95),(1215,175,130,85),(985,215,120,95),(1120,295,130,85),(1240,385,110,80)],310,20,1.96,K,6)
T([(135,275,125,100),(55,400,120,85),(410,450,140,95),(600,560,130,110),(345,590,150,90),(505,690,150,90)],310+630,20,1.96,K,6)
T([(870,430,120,95),(1040,440,130,85),(850,565,110,80),(1035,575,130,90),(1185,590,120,95)],310,20,1.96,K,6)
T([(300,110,120,95),(530,150,130,95),(700,270,120,95),(610,385,120,90),(255,215,110,80),(430,300,110,80)],310,20,1.96,K,6)
T([(120,740,120,90),(250,800,120,90),(385,850,120,90)],940,20,1.96,K,6)
T([(820,205,120,90),(745,365,120,80),(600,290,130,80),(1065,555,130,80),(1195,620,110,75)],940,480,1.94,K,6)
T([(85,215,150,110),(330,370,170,115),(250,535,190,105),(545,490,160,115),(425,645,170,110),(740,650,160,130),(650,890,190,110)],410,640,3.06,N,6)
T([(200,770,150,115),(40,870,150,105)],310,420,3.16,N,6)
from shapely.affinity import rotate,translate
from shapely.geometry import box
kp=[];gs=[]
for n in new:
    g=translate(rotate(box(-n[2]/2,-n[3]/2,n[2]/2,n[3]/2),-31),n[0],n[1])
    if any(g.intersection(h).area>.03*g.area for h in gs) or any(Polygon(b['P']).buffer(0).intersection(g).area>.1*g.area for b in B.values() if abs(b['c'][0]-n[0])<80 and abs(b['c'][1]-n[1])<80 and b['id'] not in(5613,5615,5616,6224)): print('skip',n); continue
    gs.append(g);kp.append(n)
new=kp
json.dump(dict(fix=[[*[round(v,1) for v in B[i]['c']],*o] for i,o in O.items()],new=new,drop=[B[5613]['c'],B[5615]['c'],B[5616]['c'],B[6224]['c']]),open('/home/claude/gt/src2/floors.json','w'),ensure_ascii=False)
json.dump(O,open('/tmp/O.json','w'))
import collections;print(len(O),collections.Counter((o[1],o[0]) for o in O.values()),len(new))
# draw
import cairosvg
def draw(x0,x1,y0,y1,out,W=1400):
    s=W/(x1-x0);H=(y1-y0)*s;q=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="#fff"/>']
    for i,b in B.items():
        x,y=b['c']
        if x0<x<x1 and y0<y<y1:
            q.append('<polygon points="'+' '.join(f'{(a-x0)*s:.0f},{(y1-c)*s:.0f}' for a,c in b['P'])+f'" fill="{"#cfe3ff" if i in O else "#eee"}" stroke="#345"/>'); 
            if b['ty']!='house' or i in O: q.append(f'<text x="{(x-x0)*s-6:.0f}" y="{(y1-y)*s+4:.0f}" font-size="13">{O[i][0] if i in O else b["fl"]}</text>')
    for x,y,w,d,v in new: q.append(f'<g transform="translate({(x-x0)*s},{(y1-y)*s}) rotate(31)"><rect x="{-w/2*s}" y="{-d/2*s}" width="{w*s}" height="{d*s}" fill="#ffd9a0" stroke="#a50"/></g>')
    cairosvg.svg2png(bytestring=(''.join(q)+'</svg>').encode(),write_to=out)
draw(1000,2720,-2420,-930,'/tmp/m1.png',1800);draw(-300,1050,-1650,-650,'/tmp/m2.png')
