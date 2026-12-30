from ags import *
import collections,re
t=[]
for s in('survey123_eac6bb1e16a24a90b9b4bfa83faf2b69_results','survey123_87e9c3ca7a3d4805a4fc8d9be9be6e0b_results'):
    t+=layer(B+s+'/FeatureServer/0','street,house_num_yn,house_num,tree_type,tree_type_other,tree_hight,tree_diameter,tree_area',2000)
json.dump(t,open('trees.json','w'),ensure_ascii=False); print('trees',len(t),t[0])
P=[f['properties'] for f in t]; print('with house number',sum(bool(re.search(r'\d',str(p['house_num'] or ''))) for p in P)); print(collections.Counter(p['tree_type'] for p in P).most_common(30)); print(collections.Counter(p['tree_hight'] for p in P).most_common(12)); print(collections.Counter(p['tree_area'] for p in P).most_common(8)); print(collections.Counter(p['street'] for p in P).most_common(12))
def ds(rid,q,n=2000):
    o=[]
    while 1:
        d=get('https://data.gov.il/api/3/action/datastore_search?'+U.urlencode(dict(resource_id=rid,q=q,limit=n,offset=len(o)))); r=d.get('result',{}).get('records',[]); o+=r
        if len(r)<n: return o
for n,r in(('gov_schools','2055063b-93e8-4d6a-b2c5-c253d18c0cf6'),('gov_streets','bf185c7f-1a4e-4662-88c5-fa118a244bda'),('gov_daycare','0f67a263-d9f4-44d4-9816-c96e9dfbc7e5'),('gov_mikve','9a939c58-d149-4c07-b37f-77dbf0d50e35'),('gov_library','daea8017-f845-49db-ac7b-7823bf9a4135')):
    d=ds(r,'ראש העין'); json.dump(d,open(n+'.json','w'),ensure_ascii=False); print(n,len(d),str(d[0])[:420] if d else '')
