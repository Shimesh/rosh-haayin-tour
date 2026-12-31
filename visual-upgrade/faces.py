import json,math,sys
d=json.load(open('/home/claude/gt/src2/com101.json'));pre=open('/tmp/h98.js').read().split('await V(')[0];out=[]
F=[f for f in d['f'] if f['s']];k,n=int(sys.argv[1]),int(sys.argv[2])
for i,f in enumerate(F[k:k+n]):
    a,b=f['a'],f['b'];L=math.dist(a,b);t=((b[0]-a[0])/L,(b[1]-a[1])/L);nm=(t[1],-t[0]);s=f['s'];u=(s[0][0]+s[-1][1])/2;w=min(L,s[-1][1]-s[0][0])
    D=min(24,10+w*.45);X,Y=a[0]+t[0]*u,a[1]+t[1]*u;cx,cy=X+nm[0]*D+t[0]*D*.35,Y+nm[1]*D+t[1]*D*.35
    v=f"await V({cx:.1f},{cy:.1f},2.4,{X:.1f},{Y:.1f},3.2);/*SHOT*/";out.append((pre+v+'}') if i==0 else 'async()=>{'+v+'}');print(k+i,round(X),round(Y))
open('/tmp/svall.js','w').write('\n//---\n'.join(out))
