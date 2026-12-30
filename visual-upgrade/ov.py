import pyarrow.parquet as pq,pyarrow.compute as pc,pyarrow as pa,fsspec,subprocess,re,json,sys,concurrent.futures as cf
from shapely import wkb
H='https://overturemaps-us-west-2.s3.us-west-2.amazonaws.com/'; REL='release/2026-12-16.0/'
bb=(34.925,32.066,35.0,32.125)
def ls(p):
    x=subprocess.run(['curl','-sS',H+'?list-type=2&prefix='+REL+p],capture_output=True,text=True).stdout; return re.findall(r'<Key>([^<]*parquet)<',x)
def scan(k,cols):
    fs=fsspec.filesystem('https',client_kwargs=dict(trust_env=True)); out=[]
    with fs.open(H+k,block_size=1<<20) as f:
        P=pq.ParquetFile(f); m=P.metadata; ix={m.row_group(0).column(i).path_in_schema:i for i in range(m.num_columns)}
        for g in range(m.num_row_groups):
            r=m.row_group(g); s={c:r.column(ix['bbox.'+c]).statistics for c in('xmin','xmax','ymin','ymax')}
            if s['xmin'].min>bb[2] or s['xmax'].max<bb[0] or s['ymin'].min>bb[3] or s['ymax'].max<bb[1]: continue
            t=P.read_row_group(g,columns=cols+['bbox','geometry']); b=t['bbox'].combine_chunks()
            q=pc.and_(pc.and_(pc.greater(b.field('xmin'),bb[0]),pc.less(b.field('xmax'),bb[2])),pc.and_(pc.greater(b.field('ymin'),bb[1]),pc.less(b.field('ymax'),bb[3])))
            out+=t.filter(q).to_pylist()
    return out
def grab(p,cols,name):
    K=ls(p); print(name,len(K),'files',flush=True); o=[]
    with cf.ThreadPoolExecutor(8) as ex:
        for r in ex.map(lambda k:scan(k,cols),K): o+=r
    for r in o: r['wkt']=wkb.loads(r.pop('geometry')).wkt; r.pop('bbox')
    json.dump(o,open(name+'.json','w'),ensure_ascii=False,default=str); print(name,len(o),str(o[0])[:500] if o else '',flush=True)
if sys.argv[1]=='p': grab('theme=places/type=place/',['id','names','basic_category','taxonomy','addresses','confidence','operating_status'],'places')
else: grab('theme=buildings/type=building/',['id','names','height','num_floors','subtype','class','sources','roof_shape'],'ovb')
