import xml.etree.ElementTree as E,math,heapq,json,sys
N={};W=[]
r=E.parse('/home/claude/gt/city.osm').getroot()
for n in r.iter('node'): N[n.get('id')]=((float(n.get('lon'))-34.9621599)*94304,(float(n.get('lat'))-32.0961997)*110900)
G={};KW={'path':1,'track':1.05,'footway':1.1,'cycleway':.9,'steps':1.6,'pedestrian':1,'residential':1.7,'living_street':1.5,'service':1.9,'unclassified':1.9,'tertiary':2.1,'secondary':3,'primary':5}
KB={'cycleway':.75,'path':1.05,'track':1,'footway':1.4,'steps':40,'pedestrian':1.2,'residential':1.1,'living_street':1.1,'service':1.6,'unclassified':1.2,'tertiary':1.3,'secondary':1.9,'primary':6}
for w in r.iter('way'):
    t={a.get('k'):a.get('v') for a in w.iter('tag')};h=t.get('highway')
    if h not in KW or t.get('access') in('private','no') : continue
    q=[a.get('ref') for a in w.iter('nd') if a.get('ref') in N]
    for a,b in zip(q,q[1:]):
        d=math.dist(N[a],N[b]);G.setdefault(a,[]).append((b,d,h));G.setdefault(b,[]).append((a,d,h))
# biggest component
seen={};best=[]
for s in G:
    if s in seen: continue
    st=[s];seen[s]=1;c=[s]
    while st:
        for b,_,_ in G[st.pop()]:
            if b not in seen: seen[b]=1;st.append(b);c.append(b)
    if len(c)>len(best): best=c
B=set(best);print(len(G),len(B),file=sys.stderr)
def near(p,lim=1e9): return min(B,key=lambda k:math.dist(N[k],p))
def route(P,K,used=1.0):
    out=[];U=set();kinds={}
    ks=[near(p) for p in P];print([round(math.dist(N[k],p)) for k,p in zip(ks,P)],file=sys.stderr)
    for a,b in zip(ks,ks[1:]):
        D={a:0};pr={};h=[(0,a)]
        while h:
            d,u=heapq.heappop(h)
            if u==b: break
            if d>D[u]: continue
            for v,l,t in G[u]:
                x=d+l*K[t]*(1.5 if (u,v) in U else 1)
                if x<D.get(v,1e18): D[v]=x;pr[v]=(u,t,l);heapq.heappush(h,(x,v))
        p=[b]
        while p[-1]!=a: u,t,l=pr[p[-1]];kinds[t]=kinds.get(t,0)+l;U.add((u,p[-1]));U.add((p[-1],u));p.append(u)
        p=p[::-1];out+=p if not out else p[1:]
    q=[N[k] for k in out];L=sum(math.dist(a,b) for a,b in zip(q,q[1:]));print(round(L),{k:round(v) for k,v in kinds.items()},file=sys.stderr);return q
R={}
R['יער ראש העין']=route([(654,546),(900,560),(1012,276),(1074,367),(1093,504),(1282,451),(1822,300),(1530,510),(862,568),(654,546)],KW)
R['שביל אבן העזר']=route([(-137,1150),(31,1030),(269,964),(353,895),(492,709),(596,581),(446,567),(339,546),(200,535),(147,381)],KW)
R['סובב מגדל צדק']=route([(-650,-1560),(-515,-1660),(-497,-1620),(-505,-1800),(-516,-1996),(-576,-1949),(-678,-1962),(-650,-1560)],KW)
R['אופניים: הטבעת הירוקה']=route([(169,455),(560,560),(950,360),(1282,451),(1822,300),(1700,-60),(700,-400),(338,-430),(254,-35),(169,455)],KB)
R['אופניים: מהמעברה למגדל צדק']=route([(-1576,-160),(-1690,20),(-1406,207),(-900,-330),(-420,-420),(-350,-1230),(-650,-1560),(-515,-1660),(-420,-1330),(-1576,-160)],KB)
json.dump(R,open('/home/claude/gt/src2/trails47.json','w'),ensure_ascii=False)
