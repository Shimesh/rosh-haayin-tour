import json,numpy as np
B={b['id']:b for b in json.load(open('/tmp/B.json'))}
P=[];M=[]
def add(p,m): P.append(p);M.append(m)
add((1316,2110),B[6520]['c'])
# ring 5: (735,263)(787,280)(797,335)(763,372)(703,357)(693,298)
r=np.mean([B[i]['c'] for i in(6402,6460,6461,6462,6478)],0); add((746,317+1232),r)
six=[b for b in B.values() if 2425<b['c'][0]<2490 and -1560<b['c'][1]<-1375 and b['ty']=='house']; six.sort(key=lambda b:-b['c'][1]);six=[b for b in six if b['c'][0]>2430+(-1386-b['c'][1])*.2-15]
print([(b['id'],[round(v) for v in b['c']]) for b in six])
for b,y in zip(six,(107,163,222,280,337,397)): add((1295,y+504),b['c'])
P=np.array(P,float);M=np.array(M)
def fit(P,M):
    p=np.c_[P[:,0],-P[:,1]];pc,mc=p.mean(0),M.mean(0);a=(p-pc)@[1,1j];b=(M-mc)@[1,1j];k=(np.conj(a)@b)/(np.conj(a)@a);return k,pc,mc
def ap(q,f): k,pc,mc=f;q=np.array(q,float);z=((q*[1,-1])-pc)@[1,1j]*k;return np.c_[z.real,z.imag]+mc
f=fit(P,M);print(abs(f[0]),1/abs(f[0]),np.degrees(np.angle(f[0])));print(np.round(np.hypot(*(ap(P,f)-M).T)))
