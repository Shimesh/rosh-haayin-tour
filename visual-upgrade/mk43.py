# streets: gaps in the paving, crossings at the roundabouts, stop lines, tactile slabs, bollards, cycle paths, street signs
import json,math,collections,sys,re,pickle,os
import xml.etree.ElementTree as ET
import shapely
from shapely.geometry import Polygon,LineString,Point,box,MultiLineString
from shapely.ops import unary_union,linemerge
from shapely.strtree import STRtree
R='/home/claude/gt/';D=json.load(open('/tmp/tiles.json'));C=json.load(open(R+'pages/app/city.json'));S=320
def PO(g):
    r=[]
    def f(q):
        if q.geom_type=='Polygon':
            if not q.is_empty:r.append(q)
        elif hasattr(q,'geoms'):[f(e) for e in q.geoms]
    f(g);return shapely.MultiPolygon(r)
U=lambda g,s=.01:PO(shapely.union_all([PO(q) for q in g],grid_size=s)) if g else PO(Polygon())
if not os.path.exists('/tmp/base43.pkl'):
    W={};Rd={};O={};BL={};FN={}
    for k,d in D.items():
        i,j=map(int,k.split('_'));L={'w':[],'r':[],'o':[]}
        for kd,v,ix in d['g']:
            if kd=='build':continue
            t=L['w' if kd in('walk','walkg') else 'r' if kd in('road','lane','laneb') else 'o']
            for a in range(0,len(ix),3):
                q=Polygon([(i*S+v[ix[a+e]*2]/10,j*S+v[ix[a+e]*2+1]/10) for e in range(3)])
                if q.area>1e-3:t.append(q)
        W[k],Rd[k],O[k]=U(L['w']),U(L['r']),U(L['o'])
        BL[k]=U([shapely.make_valid(Polygon([(i*S+b[2][q]/10,j*S+b[2][q+1]/10) for q in range(0,len(b[2]),2)])) for b in d['b'] if len(b[2])>=6])
        FN[k]=U([LineString([(i*S+l[q]/10,j*S+l[q+1]/10) for q in range(0,len(l),2)]).buffer(.15) for l in d['f']+d['s'] if len(l)>=4])
    pickle.dump((W,Rd,O,BL,FN),open('/tmp/base43.pkl','wb'))
W,Rd,O,BL,FN=[{k:PO(v) for k,v in M.items()} for M in pickle.load(open('/tmp/base43.pkl','rb'))]
parts=lambda g:[q for q in (g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon']
allp=lambda M:[q for g in M.values() for q in parts(g)]
class IX:
    def __init__(s,M):s.g=allp(M);[shapely.prepare(q) for q in s.g];s.t=STRtree(s.g)
    def near(s,g):return [s.g[i] for i in s.t.query(g)]
    def has(s,x,y):p=Point(x,y);return any(q.covers(p) for q in s.near(p))
iw,ir,ib,ifn=IX(W),IX(Rd),IX(BL),IX(FN)
HOOD=[(h[0],Polygon([(h[3][i],h[3][i+1]) for i in range(0,len(h[3]),2)]).buffer(0)) for h in C['hoods'] if len(h)>3 and h[3]]
if max(abs(v) for v in C['hoods'][0][3])>9000: sys.exit('hood units')
def hood(x,y):
    p=Point(x,y);b=(1e9,'')
    for n,g in HOOD:
        d=g.distance(p)
        if d<b[0]:b=(d,n)
    return b[1] if b[0]<120 else ''
tile=lambda x,y:'%d_%d'%(math.floor(x/S),math.floor(y/S))
out=collections.defaultdict(lambda:collections.defaultdict(list));st=collections.Counter()
loc=lambda k,x,y:(lambda i,j:[round((x-i*S)*10),round((y-j*S)*10)])(*map(int,k.split('_')))
# 1 ---- gaps
tri=lambda q:[t for t in shapely.constrained_delaunay_triangles(q).geoms]
def put(kind,k,polys):
    V={};v=[];ix=[]
    for q in polys:
        for t in tri(shapely.simplify(q,.1)):
            c=list(t.exterior.coords)[:3]
            if (c[1][0]-c[0][0])*(c[2][1]-c[0][1])-(c[1][1]-c[0][1])*(c[2][0]-c[0][0])<0:c.reverse()
            if t.area<.004:continue
            I=[]
            for p in c:
                a=tuple(loc(k,*p))
                if a not in V:V[a]=len(v)//2;v+=a
                I.append(V[a])
            if len(set(I))==3:ix+=I
    if ix:out[k][kind]=[v,ix]
for k in D:
    i,j=map(int,k.split('_'));T=box(i*S,j*S,i*S+S,j*S+S);B=T.buffer(8);nb=['%d_%d'%(i+a,j+c) for a in(-1,0,1) for c in(-1,0,1)]
    g=lambda M:U([q for n in nb if n in M for q in [shapely.intersection(M[n],B,grid_size=.01)] if not q.is_empty])
    w=g(W)
    if w.is_empty:continue
    rd,o,b,f=g(Rd),g(O),g(BL),g(FN)
    hard=U([w,rd.buffer(.05),b,f,U([p for p in parts(g({n:M for n,M in O.items()}))]).buffer(.05)])
    al=U([w,b,f]);r=1.1
    c=PO(al.buffer(r,quad_segs=3).buffer(-r,quad_segs=3))
    G=[q for q in parts(shapely.intersection(PO(shapely.difference(c,hard,grid_size=.01)),T,grid_size=.01)) if q.area>1 and q.buffer(-.16).area>.1]
    G=[q for q in G if shapely.intersection(q.buffer(.15),w,grid_size=.01).area>.15]
    st['fill']+=sum(q.area for q in G);gg=U([Polygon([(i*S+v[ix[a+e]*2]/10,j*S+v[ix[a+e]*2+1]/10) for e in range(3)]) for kd,v,ix in D[k]['g'] if kd=='walkg' for a in range(0,len(ix),3)]).buffer(.15);hv={kd for kd,_,_ in D[k]['g']}
    gA=[q for q in G if gg.intersection(q).area>.12*.15 and gg.intersection(q).area*2>w.buffer(.15).intersection(q).area];put('fg',k,gA);put('fw',k,[q for q in G if q not in gA])
    c2=PO(w.buffer(2.4,quad_segs=3).buffer(-2.4,quad_segs=3))
    P=[q for q in parts(shapely.intersection(PO(shapely.difference(c2,U([hard]+[q.buffer(.05) for q in G]),grid_size=.01)),T,grid_size=.01)) if q.area>8 and q.buffer(-.55).area>2]
    st['beds']+=sum(q.area for q in P);put('bd',k,P)
# 2 ---- crossings: what is drawn already, and the arms of the roundabouts in town
Z=[]
for g in json.load(open('/tmp/zeb.json')):
    x=sum(q[0] for q in g)/len(g);y=sum(q[1] for q in g)/len(g);a=g[0][2];n=(-math.sin(a),math.cos(a));o=[(q[0]-x)*n[0]+(q[1]-y)*n[1] for q in g];Z.append([x,y,a,max(o)-min(o)+.6,0])
print('drawn',len(Z))
E=[]
nbr=set(C['nb'])
for i,(a,b,c,o,p) in enumerate(C['edges']):
    if i in nbr or len(p)<4:continue
    E.append((LineString([(p[q]/10,p[q+1]/10) for q in range(0,len(p),2)]),c,o))
et=STRtree([e[0] for e in E])
def cross(x,y,a):          # width of the road across, through a point: (left, right) of the travel direction a
    n=(-math.sin(a),math.cos(a));r=[]
    for sg in(1,-1):
        d=0
        while d<14 and ir.has(x+n[0]*sg*(d+.25),y+n[1]*sg*(d+.25)):d+=.25
        r.append(d)
    return r
IND={'אזור תעשיה חדש','אזור תעשיה ישן','קיבוץ עינת',''}
new=[]
for x,y,r,*_ in C['rb']:
    if r<3 or hood(x,y) in IND:continue
    c=Point(x,y);arms=[]
    for i in et.query(c.buffer(40)):
        L,cl,ow=E[i]
        if cl<0:continue
        ds=[Point(q).distance(c) for q in L.coords]
        if min(ds)>r+14 or max(ds)<r+14:continue
        for q in range(int(L.length)+1):pass
        # the first place outward from the ring where the arm has its own width
        s=[L.interpolate(t*.5) for t in range(int(L.length*2)+1)]
        if s[0].distance(c)>s[-1].distance(c):s.reverse()
        best=None
        for t in range(1,len(s)-1):
            d=s[t].distance(c)
            if d<r+5.2 or d>r+17:continue
            a=math.atan2(s[t+1].y-s[t-1].y,s[t+1].x-s[t-1].x)
            if abs(math.cos(a-math.atan2(s[t].y-y,s[t].x-x)))<.8:continue
            w=cross(s[t].x,s[t].y,a)
            if 2.6<=sum(w)<=10.5 and min(w)>.8:best=(s[t].x,s[t].y,a,w);break
        if not best:continue
        X,Y,a,w=best;n=(-math.sin(a),math.cos(a));m=(w[0]-w[1])/2;X+=n[0]*m;Y+=n[1]*m
        # it has to lead from pavement to pavement
        ok=sum(iw.has(X+n[0]*sg*(sum(w)/2+dd),Y+n[1]*sg*(sum(w)/2+dd)) for sg in(1,-1) for dd in(.7,))
        if ok<1 or any(math.dist((X,Y),z[:2])<11 for z in Z) or any(math.dist((X,Y),z[:2])<6 for z in new):st['skip']+=1;continue
        new.append([X,Y,a,sum(w),1])
print('new zebras',len(new),st['skip'])
for X,Y,a,w,_ in new:
    n=(-math.sin(a),math.cos(a));c,s=math.cos(a)*1.9,math.sin(a)*1.9;m=int((w-.3)/1.0);u0=-(m-1)/2
    for q in range(m):
        px,py=X+n[0]*(u0+q),Y+n[1]*(u0+q);k=tile(px,py)
        if k in D:out[k]['z'].append(loc(k,px-c,py-s)+loc(k,px+c,py+s))
# 3 ---- stop lines and slabs
BP=[(p[0],p[1]) for p in C['bs']];LP=[(int(k.split('_')[0])*S+l[0]/10,int(k.split('_')[1])*S+l[1]/10) for k,d in D.items() for l in d['l']];lt=STRtree([Point(p) for p in LP])
for X,Y,a,w,nw in Z+new:
    k0=tile(X,Y)
    if k0 not in D:continue
    out[k0]['zc'].append(loc(k0,X,Y)+[round(a*100),round(w*10)])
    n=(-math.sin(a),math.cos(a));t=(math.cos(a),math.sin(a))
    i=et.query_nearest(Point(X,Y))[0];L,cl,ow=E[i];sg0=1
    q=L.project(Point(X,Y));e=L.interpolate(min(L.length,q+1)),L.interpolate(max(0,q-1));fw=(e[0].x-e[1].x)*t[0]+(e[0].y-e[1].y)*t[1]
    for sg in(1,-1):            # traffic that comes along sg*t keeps to its right
        if ow and fw*sg<0:continue
        px,py=X-t[0]*sg*3.3,Y-t[1]*sg*3.3
        r=(n[0]*-sg,n[1]*-sg)            # right-hand side of that traffic
        lo,hi=(.12,w/2-.2) if not ow else (-w/2+.2,w/2-.2)
        A=(px+r[0]*lo,py+r[1]*lo);B=(px+r[0]*hi,py+r[1]*hi)
        if hi-lo<1.6 or not(ir.has(*A) and ir.has(*B)):continue
        k=tile(px,py)
        if k in D:out[k]['sl'].append(loc(k,*A)+loc(k,*B));st['stop']+=1
    for sg in(1,-1):
        g=None
        for dd in(.45,.7,1.0,1.4):
            if iw.has(X+n[0]*sg*(w/2+dd),Y+n[1]*sg*(w/2+dd)):g=dd;break
        if g is None:continue
        px,py=X+n[0]*sg*(w/2+g+.25),Y+n[1]*sg*(w/2+g+.25);k=tile(px,py)
        if k in D and all(iw.has(px+t[0]*u,py+t[1]*u) for u in(-1.4,1.4)):out[k]['tc'].append(loc(k,px,py)+[round(a*100)]);st['slabs']+=1
        h=hood(X,Y)
        for u in(-2.5,-3.9,2.5,3.9):
            px,py=X+n[0]*sg*(w/2+g+.1)+t[0]*u,Y+n[1]*sg*(w/2+g+.1)+t[1]*u;k=tile(px,py)
            if k not in D or not iw.has(px,py) or not iw.has(px+n[0]*sg*1.4,py+n[1]*sg*1.4) or ir.has(px,py):continue
            if abs(u)>3 and h not in('שבזי','אביב'):continue
            if min(math.dist((px,py),p) for p in BP)<8 or Point(px,py).distance(Point(LP[lt.query_nearest(Point(px,py))[0]]))<.9:continue
            if any(q.distance(Point(px,py))<.5 for q in ib.near(Point(px,py).buffer(.6))+ifn.near(Point(px,py).buffer(.6))):continue
            out[k]['bo'].append(loc(k,px,py)+[1 if h in('שבזי','אביב') and abs(u)<3 else 0,round(a*100)]);st['bollards']+=1
# 4 ---- cycle paths
seen=set();cy=[]
for f in ['city.osm','map.osm','m1.osm','m2.osm','m3.osm','m4.osm']:
    r=ET.parse(R+f).getroot();N={e.get('id'):((float(e.get('lon'))-34.9621599)*94304,(float(e.get('lat'))-32.0961997)*110900) for e in r.iter('node')}
    for e in r.iter('way'):
        t={x.get('k'):x.get('v') for x in e.findall('tag')}
        if t.get('highway')!='cycleway' or e.get('id') in seen:continue
        p=[N[q.get('ref')] for q in e.findall('nd') if q.get('ref') in N]
        if len(p)<2:continue
        seen.add(e.get('id'));cy.append((LineString(p),t))
print('cycle ways',len(cy),int(sum(l.length for l,_ in cy)),collections.Counter((t.get('surface'),t.get('segregated'),t.get('foot')) for _,t in cy).most_common(8))
for L,t in cy:
    L=L.simplify(.12);n=max(1,round(L.length/4));P=[L.interpolate(i/n,normalized=True) for i in range(n+1)]
    run=[]
    for q0,(a,b) in enumerate(zip(P,P[1:])):
        x,y=(a.x+b.x)/2,(a.y+b.y)/2;k=tile(x,y)
        if k not in D:continue
        rd=ir.has(x,y)
        if ib.has(x,y):continue
        if t.get('cycleway')=='crossing' or rd:st['cy road']+=1;continue
        up=iw.has(a.x,a.y) and iw.has(b.x,b.y) and iw.has(x,y);0
        l=math.dist((a.x,a.y),(b.x,b.y)) or 1;nx,ny=-(b.y-a.y)/l,(b.x-a.x)/l;of=None
        for o in sorted((q*.25 for q in range(-7,8)),key=abs):
            good=True
            for px,py in((a.x,a.y),(x,y),(b.x,b.y)):
                for e in(-1.0,1.0):
                    X,Y=px+nx*(o+e),py+ny*(o+e)
                    if (up and not iw.has(X,Y)) or (not up and (ir.has(X,Y) or iw.has(X,Y))) or ib.has(X,Y):good=False
            if good:of=o;break
        if of is None:st['cy no room']+=1;continue
        if up and not any(iw.has(x+nx*(of+e),y+ny*(of+e)) for e in(1.9,-1.9)):continue
        run.append((q0,up,k,loc(k,a.x+nx*of,a.y+ny*of)+loc(k,b.x+nx*of,b.y+ny*of)+[1 if up else 0]))
    grp=[]
    for r in run:
        if grp and grp[-1][-1][0]==r[0]-1 and grp[-1][-1][1]==r[1]:grp[-1].append(r)
        else:grp.append([r])
    for g in grp:
        if len(g)<7:st['cy short']+=len(g);continue
        for r in g:out[r[2]]['cy'].append(r[3]);st['cy up' if r[1] else 'cy flat']+=1
# 5 ---- street signs
EN=json.load(open('/tmp/en.json'));EN.update(json.load(open('/tmp/en2.json')));FIX=json.load(open('/tmp/fix.json'))
ST=[]
for s in C['streets']:
    for l in s[1:]:
        if len(l)>=4:ST.append((s[0],LineString([(l[i]/10,l[i+1]/10) for i in range(0,len(l),2)])))
sx=STRtree([l for _,l in ST])
WHITE={'הרב שלום שבזי','זכריה משה','גולדה מאיר','יגאל אלון'};BOX={'מנחם בגין','דן'}
BLUE={'גבעת טל','מצפה אפק','הרקפות','פסגת טל','נווה אפק צבאית','נווה אפק אזרחית'}
ARCH={'גבעת הסלעים','שבזי','אביב','רמב"ם','צה"ל'}
def style(n,h):
    return 4 if n in WHITE else 3 if n in BOX else 2 if h in BLUE else 0 if h in ARCH else 1
miss=set()
for k,d in D.items():
    i,j=map(int,k.split('_'))
    for n,X,Y,a in d['n']:
        x,y=i*S+X/10,j*S+Y/10;n=FIX.get(n,n);h=hood(x,y);s=style(n,h);b=(17,None)
        for q in sx.query(Point(x,y).buffer(17)):
            m,l=ST[q]
            if m==n or re.search('[\u0600-\u06ff]|כביש',m):continue
            e=l.distance(Point(x,y))
            if e<b[0]:
                t=l.project(Point(x,y));p,r=l.interpolate(max(0,t-2)),l.interpolate(min(l.length,t+2));A=math.atan2(r.y-p.y,r.x-p.x)
                if abs(math.sin(A-a/100))<.42:continue
                b=(e,m,A)
        def tip(A,u=.75):
            f=lambda e:min([q.distance(Point(x+math.cos(A+e)*u,y+math.sin(A+e)*u)) for q in ib.near(Point(x,y).buffer(2))+ifn.near(Point(x,y).buffer(2))] or [9])>.3
            g=lambda e:sum(ir.has(x+math.cos(A+e)*v,y+math.sin(A+e)*v) for v in(.5,1.0))
            c=sorted([0,math.pi],key=lambda e:(not f(e),g(e)));return A+c[0]
        a=round(tip(a/100)*100)
        r=[n,X,Y,a,s]
        if b[1]:r+=[b[1],round(tip(b[2])*100)];st['two']+=1
        out[k]['n'].append(r);st['style%d'%s]+=1
        for m in (n,b[1]):
            if m and m not in EN:miss.add(m)
print('no english',miss);print(dict(st))
used={q for v in out.values() for r in v['n'] for q in (r[0],r[5] if len(r)>5 else r[0])}
res={'t':out,'en':{n:EN.get(n,'') for n in sorted(used)}}
print({q:len(json.dumps([v.get(q,[]) for v in out.values()],separators=(',',':')))//1024 for q in ['fw','fg','bd','z','zc','sl','tc','bo','cy','n']})
t=json.dumps(res,ensure_ascii=False,separators=(',',':'));open(R+'src2/str101.json','w').write(t);print(len(t)//1024,'KB')
