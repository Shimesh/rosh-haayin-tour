# 7.1: every bridge comes down to the ground on an embankment of its own, after the aerial pictures; roads between cities lose the brick pavements they do not have
import xml.etree.ElementTree as _E7
from shapely.geometry import Polygon as _P7,LineString as _L7,Point as _Q7,box as _B7
from shapely.ops import unary_union as _u7
from shapely import constrained_delaunay_triangles as _c7
_r7=_E7.parse('city.osm').getroot();_n7={n.get('id'):((float(n.get('lon'))-34.9621599)*94304,(float(n.get('lat'))-32.0961997)*110900) for n in _r7.iter('node')}
_w7={};_t7={}
for w in _r7.iter('way'):
    t={a.get('k'):a.get('v') for a in w.iter('tag')}
    if 'highway' in t: _w7[w.get('id')]=[_n7[a.get('ref')] for a in w.iter('nd') if a.get('ref') in _n7];_t7[w.get('id')]=t
_h7=C['hw']
# two lanes each way on road 483: the 'lanes=4' of the map is both ways together (aerial picture)
for h in _h7:
    if h[5]=='483' and h[3]==4: h[3]=2;h[2]=86
    if h[6]=='גשר אבן העזר': h[2]=100;h[3]=3
    if h[6]=='מעבר חקלאי עינת': h[0]=3;h[2]=52;h[3]=1
def _dn(P,st=6):
    l=_L7(P);n=max(1,round(l.length/st));return [l.interpolate(i/n,normalized=True).coords[0] for i in range(n+1)]
_foot=[];_rampL=[]
def _ramp(P,z0,g,k,w,ln,one,ref,name,rev=False):
    D=_dn(P);S=[0]
    for a,b in zip(D,D[1:]): S.append(S[-1]+math.dist(a,b))
    G=[gz(*p) for p in D];Z=[];n=len(D)
    for i,s in enumerate(S):
        z=z0-g*max(0,s-6)
        if z<=G[i]+.06: n=i+2;break
        Z.append(z)
    n=min(n,len(D));Z+=[G[i]+.05 for i in range(len(Z),n)];Z=np.array(Z)
    for _ in range(8): Z[1:-1]=.5*Z[1:-1]+.25*(Z[:-2]+Z[2:])
    Z=np.maximum(Z,np.array(G[:n])+.05);D=D[:n]
    _foot.append(_u7([_L7([a,b]).buffer(w/2+.8+1.65*max(0,z-gz(*a))) for a,b,z in zip(D,D[1:],Z)]));_rampL.append(_L7(D))
    q=list(zip(D,Z))
    if rev: q=q[::-1]
    _h7.append([k,0,round(w*10),ln,one,ref,name,[round(v) for p,z in q for v in(p[0]*10,p[1]*10,z*100)]])
    print('  ramp',name or ref,'from',round(z0-G[0],1),'m, length',round(S[n-1]))
_e7=lambda x,y:next(((h[7][-3:] if e else h[7][:3]) for h in _h7 if h[1] for e in(0,1) if math.dist((h[7][-3]/10,h[7][-2]/10) if e else (h[7][0]/10,h[7][1]/10),(x,y))<11 and abs(h[7][2]-h[7][-1])<9e9))
def _from(P,q): p=(q[0]/10,q[1]/10);return [p]+[v for v in P if math.dist(v,p)>3]
_a=next(h for h in _h7 if h[1] and h[5]=='483' and abs(h[7][-3]+25528)<30)[7][-3:];_b=next(h for h in _h7 if h[1] and h[5]=='483' and abs(h[7][0]+25520)<90)
# the second carriageway was cut at the old edge of the map: its bridge goes on to its real end
_b0=_b[7][:3];_b[7][:0]=[-25441,118,_b0[2]+1]
_ramp(_from(_w7['116856896'],_a),_a[2]/100,.05,2,8.6,2,1,'483','ראש העין')
_ramp(_from(_w7['185463688'][::-1],_b[7][:3]),_b[7][2]/100,.05,2,8.6,2,1,'483','ראש העין',True)
_f=next(h for h in _h7 if h[6]=='מעבר חקלאי עינת')[7]
_ramp([(_f[0]/10,_f[1]/10),(-2643,-1143),(-2594,-1153),(-2523,-1142),(-2471,-1146)],_f[2]/100,.085,3,5.2,1,0,'','מעבר חקלאי עינת')
_ramp([(_f[-3]/10,_f[-2]/10),(-2806,-1133),(-2826,-1152),(-2846,-1174),(-2872,-1193),(-2905,-1215)],_f[-1]/100,.085,3,5.2,1,0,'','מעבר חקלאי עינת')
# Ben Gurion Boulevard over Nahal Raba: the southern half of the second deck was missing
_m=next(h for h in _h7 if h[1] and abs(h[7][0]-22362)<5 and abs(h[7][1]-3498)<5)[7];_s=next(h for h in _h7 if h[1] and abs(h[7][-3]-22390)<8 and abs(h[7][-2]-4918)<8)
_my=np.array(_m).reshape(-1,3);_D=_dn([(_s[7][-3]/10,_s[7][-2]/10),(2236,462),(2224,351)]);_dz=_s[7][-1]/100-float(np.interp(_s[7][-2],_my[:,1],_my[:,2]))/100
_new=[1 and 2,1,_s[2],_s[3],1,'',_s[6],[round(v) for i,p in enumerate(_D) for v in(p[0]*10,p[1]*10,float(np.interp(p[1]*10,_my[:,1],_my[:,2]))+100*_dz*max(0,1-i*6/138))]];_h7.append(_new)
_deck=_L7(_D).buffer(_s[2]/20+1.2);print('  Ben Gurion deck, step was',round(_dz,1),'m')
# roads between cities: where the speed is 90 there is a paved shoulder, not a brick pavement
_J=_u7([_Q7(*p).buffer(75) for p in((-2330,-130),(-2385,1500),(-2005,2210),(-1755,-680),(-1517,-922))])
_shz=_u7([_L7(P).buffer(9.5) for i,P in _w7.items() if len(P)>1 and (_t7[i].get('ref')=='444' and _t7[i].get('maxspeed')=='90')]).difference(_J)
_sh4=_u7([_L7(P).buffer(9.5) for i,P in _w7.items() if len(P)>1 and _t7[i].get('ref')=='483']).difference(_Q7(-2330,-130).buffer(75))
_shz=_u7([_shz,_sh4]);_ft=_u7(_foot+_NEWF);_c={}
def _put(d,kind,g,i,j):
    V=[];I=[];M={}
    for q in getattr(g,'geoms',[g]):
        if q.geom_type!='Polygon' or q.area<.05: continue
        for t in _c7(q).geoms:
            if t.area<.01: continue
            c=list(t.exterior.coords)[:3]
            if (c[1][0]-c[0][0])*(c[2][1]-c[0][1])-(c[2][0]-c[0][0])*(c[1][1]-c[0][1])<0: c=c[::-1]
            for p in c:
                k=(round((p[0]-i*S)*10),round((p[1]-j*S)*10))
                if k not in M: M[k]=len(V)//2;V+=k
                I.append(M[k])
    if I: d['g'].append([kind,V,I])
_zone=_u7([_ft,_deck,_shz])
_cl=_u7([_L7(P) for i,P in _w7.items() if len(P)>1 and _t7[i].get('ref') in('444','483')])
def _rdq(d,i,j,p):
    x,y=(p.x-i*S)*10,(p.y-j*S)*10
    for g in d['g']:
        if g[0] in('road','lane','laneb'):
            V=np.array(g[1],float).reshape(-1,2)[np.array(g[2]).reshape(-1,3)]-[x,y]
            c=np.stack([V[:,a,0]*V[:,b,1]-V[:,a,1]*V[:,b,0] for a,b in((0,1),(1,2),(2,0))],1)
            if ((c>=0).all(1)|(c<=0).all(1)).any(): return True
    return False
for (i,j),d in T.items():
    bx=_B7(i*S,j*S,i*S+S,j*S+S)
    if not _zone.intersects(bx): continue
    cut=_u7([_ft,_deck]).intersection(bx);sh=_shz.difference(_u7([_ft,_deck])).intersection(bx);wk=_u7([cut,sh]);G_=d['g'];d['g']=[]
    for g in G_:
        if g[0] not in('road','lane','laneb','walk','walkg','path','track'): d['g'].append(g);continue
        z_=wk if g[0] in('walk','walkg') else cut
        if z_.is_empty: d['g'].append(g);continue
        V=np.array(g[1],float).reshape(-1,2)/10+[i*S,j*S];keep=[];mv=[]
        for a in np.array(g[2]).reshape(-1,3):
            t=_P7(V[a])
            if not t.is_valid or t.area<.01: continue
            if t.intersects(z_):
                r_=t.difference(z_);keep+= [q for q in getattr(r_,'geoms',[r_]) if q.geom_type=='Polygon']
                if g[0] in('walk','walkg') and not sh.is_empty: r_=t.intersection(sh);mv+=[q for q in getattr(r_,'geoms',[r_]) if q.geom_type=='Polygon']
            else: keep.append(t)
        class _m0: geoms=keep
        _put(d,g[0],_m0,i,j)
        class _m1: geoms=mv
        _put(d,'road',_m1,i,j)
    xy=lambda q:_Q7(i*S+q[0]/10,j*S+q[1]/10)
    for k,z_ in(('t',_u7([cut.buffer(1.5)])),('l',cut),('c',cut),('r',cut),('u',cut)):
        m=len(d.get(k,[]));d[k]=[q for q in d.get(k,[]) if not(isinstance(q[0],(int,float)) and z_.contains(xy(q)))];_c[k]=_c.get(k,0)+m-len(d[k])
    # lamps and trees that stood on the brick strip step back from the wider asphalt
    if not sh.is_empty:
        for k in 'lt':
            o=[]
            for q in d[k]:
                p=xy(q)
                if _shz.contains(p):
                    n=_cl.interpolate(_cl.project(p));dd=max(.3,p.distance(n));f=10.4/dd;p2=_Q7(n.x+(p.x-n.x)*f,n.y+(p.y-n.y)*f);_c['moved']=_c.get('moved',0)+1
                    if _shz.contains(p2) or not (i*S<=p2.x<=i*S+S and j*S<=p2.y<=j*S+S) or _rdq(d,i,j,p2): continue
                    q=[round((p2.x-i*S)*10),round((p2.y-j*S)*10)]+q[2:]
                o.append(q)
            d[k]=o
    for k in 'dz':
        m=len(d[k]);d[k]=[q for q in d[k] if not cut.contains(_Q7((q[0]+q[2])/20+i*S,(q[1]+q[3])/20+j*S))];_c[k]=_c.get(k,0)+m-len(d[k])
    o=[]
    for ty,*l in d['k']:
        run=[]
        for a in range(0,len(l)-3,2):
            if wk.contains(_Q7((l[a]+l[a+2])/20+i*S,(l[a+1]+l[a+3])/20+j*S)):
                if len(run)>2: o.append([ty]+run)
                run=[];_c['k']=_c.get('k',0)+1
            else: run=run or l[a:a+2];run=run+l[a+2:a+4]
        if len(run)>2: o.append([ty]+run)
    d['k']=o
# city traffic on the ramps and the new deck
_al=_u7([_l.buffer(4) for _l in _rampL[:2]]+[_L7(_D).buffer(4)])
for q,e in enumerate(C['edges']):
    l=_L7([(e[4][a]/10,e[4][a+1]/10) for a in range(0,len(e[4]),2)])
    if q not in C['up'] and (l.intersection(_al).length>40 or q in(99,320)): C['up'].append(q)
print('7.1 roads: removed',_c,'edges on decks',C['up'])
