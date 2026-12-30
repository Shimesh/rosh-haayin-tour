import json,subprocess,urllib.parse as U,sys
def get(u):
    r=subprocess.run(['curl','-sS','--retry','2','-m','90',u],capture_output=True,text=True); 
    try: return json.loads(r.stdout)
    except Exception: return {'error':(r.stdout[:200]+r.stderr[:200])}
B='https://services2.arcgis.com/LRSgLpRWTkMT0jqN/arcgis/rest/services/'
def layer(url,fields='*',page=1000):
    o=[];n=0
    while 1:
        d=get(url+'/query?'+U.urlencode(dict(where='1=1',outFields=fields,outSR=4326,geometryPrecision=7,resultOffset=n,resultRecordCount=page,f='geojson')))
        if 'features' not in d: print('ERR',str(d)[:200]); return o
        o+=d['features']; n+=len(d['features'])
        if len(d['features'])<page and not (d.get('properties')or{}).get('exceededTransferLimit') and not d.get('exceededTransferLimit'): return o
        if not d['features']: return o
if __name__=='__main__':
    # only public, impersonal fields
    for s,f in(('Parcels','Block_No,Parcel_no,Shape__Area'),('kindergarden_1','name,adress,zerem,level_,shcuna'),('school_1','tavit,schoolname,school_t_1,BLDG_NUM,STREET_COD,NUM_FLOORS'),('roads_ab','STR_NAME,STR_NAME1,ROAD_TYPE,RANK,shchuna,STREET_COD,label'),('shcunot_reka','*'),('playground_point','*'),('shimur_point','*'),('mercaz_mihzur','*'),('miklat_bh','*'),('toshav_point','teur,makom2,sug'),('toshav_line','*')):
        L=layer(B+s+'/FeatureServer/0',f); json.dump(L,open(s+'.json','w'),ensure_ascii=False); print(s,len(L),L[0]['geometry']['type'] if L and L[0]['geometry'] else '',str(L[0]['properties'])[:330] if L else '')
    d=get('https://www.arcgis.com/sharing/rest/content/items/de583be38c704a989f6ce938cdd48ffc/data?f=json'); print('tree map',[(l.get('title'),l.get('url')) for l in d.get('operationalLayers',[])] or str(d)[:200])
