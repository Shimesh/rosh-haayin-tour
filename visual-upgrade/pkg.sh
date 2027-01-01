# the version of the tour: android:versionName="10.4"
cd /home/claude/gt; set -e
python3 - <<'P'
import re,json,hashlib,shutil,os
import time
A='pages/app/'; t=open('src2/sw.tpl.js').read(); s=open(A+'sw.js').read(); m=re.search(r'F=(\[.*?\]|\{.*?\})',s); names=json.loads(m.group(1)); import glob as G; names=sorted(set(names)|{os.path.relpath(p,A) for p in G.glob(A+'hall/*')+G.glob(A+'real/*')+G.glob(A+'venues/*')+G.glob(A+'m[0-9]*.json')+G.glob(A+'w*.webp')}); names=[n for n in names if os.path.exists(A+n)]
F={f:hashlib.sha256(open(A+f,'rb').read()).hexdigest() for f in names}; V='rosh-'+hashlib.sha1(json.dumps(F).encode()).hexdigest()[:10]
open(A+'sw.js','w').write(t.replace('@V@',V).replace('@F@',json.dumps({k:v[:16] for k,v in F.items()})))
# the list that the apps already installed on Android and Windows go on updating themselves by
json.dump(dict(v=V,b=int(time.time()),files=F),open(A+'files.json','w')); print(V)
import glob
files=[os.path.relpath(p,A) for p in glob.glob(A+'**',recursive=True) if os.path.isfile(p)]
for d in():
    n=0
    for f in files:
        if f!='sw.js' and not f.endswith('.webmanifest'): os.makedirs(os.path.dirname(d+f) or '.',exist_ok=True); shutil.copy(A+f,d+f); n+=1
    print(d,n)
for f in files:
    if os.path.exists('site5/'+f) and f not in('index.html','app.js','sw.js'): shutil.copy(A+f,'site5/'+f)
j=open(A+'app.js').read(); q=re.sub(r"from\s*(['\"])[^'\"]*three\.module\.min\.js\1","from 'https://cdn.jsdelivr.net/npm/three@0.180.0/build/three.module.min.js'",j); assert q!=j; open('site5/app.js','w').write(q)
P
mkdir -p site5/hall; cp pages/app/hall/* site5/hall/; mkdir -p site5/real; cp pages/app/real/* site5/real/; rm -rf site5/venues; mkdir -p site5/venues; cp pages/app/venues/* site5/venues/
ls site5

python3 -c "
import re
v='10.0';h=open('pages/index.html').read();open('pages/index.html','w').write(re.sub(r'(שמורות\. גרסה )[0-9.]*',lambda m:m[1]+v,h))" #byline
