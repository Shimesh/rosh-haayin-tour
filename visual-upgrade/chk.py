import json,re,collections,math,numpy as np
src=open('city6.py').read().split("print(len(B),collections.Counter")[0]; exec(src)
from shapely import wkt
P2=lambda lo,la:((lo-LO0)*kx,(la-LA0)*ky)
def G(f):
    g=f['geometry']; 
    if not g: return None
    q=shape(g); from shapely.ops import transform; return transform(lambda x,y,z=None:((x-LO0)*kx,(y-LA0)*ky),q)
par=[G(f) for f in json.load(open('src2/Parcels.json'))]; par=[p.buffer(0) for p in par if p and p.area>40]; print('parcels',len(par),'area pct',np.percentile([p.area for p in par],[5,25,50,75,95]).round())
pt=STRtree(par)
hs_=[b for b in B if b['ty']=='house']
def score(dx,dy):
    s=0;n=0
    for b in hs_[::9]:
        g=b['g']; c=g.centroid; from shapely.affinity import translate; g2=translate(g,dx,dy); j=[k for k in pt.query(g2.centroid,predicate='within')]
        if j and par[j[0]].area<3000: s+=par[j[0]].intersection(g2).area/g2.area; n+=1
    return round(s/max(n,1),4),n
print('alignment',{(dx,dy):score(dx,dy) for dx,dy in((0,0),(1.5,0),(-1.5,0),(0,1.5),(0,-1.5),(3,0),(-3,0),(0,3),(0,-3))})
pin=[sum(1 for _ in pt.query(b['g'].centroid,predicate='within')) for b in B]; print('buildings inside a parcel',sum(v>0 for v in pin),'of',len(B))
nb=collections.Counter(); 
for b in B:
    for j in pt.query(b['g'].centroid,predicate='within')[:1]: nb[j]+=1
print('buildings per parcel',collections.Counter(nb.values()).most_common(8))
# newest outlines
O=[]
for x in json.load(open('src2/ovb.json')):
    g=wkt.loads(x['wkt']); from shapely.ops import transform; g=transform(lambda a,b:((a-LO0)*kx,(b-LA0)*ky),g).buffer(0)
    if g.geom_type=='Polygon' and g.centroid.within(BOX): O.append((g,x['sources'][0]['dataset'][:4],x['class'],x['sources'][0].get('confidence')))
bt2=STRtree([b['g'] for b in B]); new=[o for o in O if o[0].area>30 and sum(B[j]['g'].intersection(o[0]).area for j in bt2.query(o[0]))<.05*o[0].area]
print('Overture in area',len(O),collections.Counter(o[1] for o in O),'not in the model',len(new),collections.Counter((o[1],o[2]) for o in new).most_common(6),'areas',np.percentile([o[0].area for o in new],[10,50,90]).round())
ot=STRtree([o[0] for o in O]); gone=[b for b in B if 'ms' in b and not any(O[j][0].intersection(b['g']).area>.2*b['g'].area for j in ot.query(b['g']))]; print('added earlier but absent from the 2026 outlines',len(gone),'of',sum('ms' in b for b in B))
sc=json.load(open('src2/shcunot_reka.json')); print('hoods',[(f['properties']['Name'],round(G(f).centroid.x),round(G(f).centroid.y),round(G(f).area/1e4)) for f in sc]); hood=unary_union([G(f).buffer(0) for f in sc]); print('hoods outside my map %',round(100*hood.difference(BOX).area/hood.area,1))
import pickle; pickle.dump(dict(new=new,gone=[b['g'].centroid.coords[0] for b in gone]),open('src2/new.pkl','wb'))
