import json,glob
o=json.load(open('/tmp/shops_o.json'));names=sorted(set(x[2] for x in o)|{'פיצה אולימפיה'})
S={};gone=[]
for f in sorted(glob.glob('/home/claude/gt/research/shops*.txt')):
    for l in open(f):
        l=l.strip()
        if not l or l[0]=='#': continue
        if l[0]=='!': gone.append(l[1:].split('|')[0]);continue
        p=l.split('|')
        if len(p)<6: print('BAD',l);continue
        S[p[0]]=p
out={};used=set()
for n in names:
    if any(g in n for g in gone): out[n]=0;continue
    c=[k for k in S if k in n or n in k]
    if not c: continue
    k=max(c,key=lambda k:(k==n,len(k)));used.add(k);p=S[k]
    b='brand only' in p[5] or 'not in a pic' in p[5] or 'no clear' in p[5]
    e={}
    for t in filter(None,p[4].split(',')):
        a,_,v=t.partition(':');e[a]=v or 1
    if b: e={a:v for a,v in e.items() if a in('text','side','stripe','dark')}
    r=dict(b=p[1],f=p[2],k=p[3],**e)
    if b: r['q']=1
    out[n]=r
json.dump(out,open('/home/claude/gt/src2/shops100.json','w'),ensure_ascii=False,separators=(',',':'))
print('unused',[k for k in S if k not in used]);print('front',sum(1 for v in out.values() if v and 'q' not in v),'brand',sum(1 for v in out.values() if v and 'q' in v),'names',len(names))
print([n for n in names if n not in out])
