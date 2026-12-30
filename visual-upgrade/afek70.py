# 7.0: the Lev Afek centre is modelled whole in places70.js, so the plain blocks, guessed shop fronts and bushes on its ground go
from shapely.geometry import Polygon as _Pg,Point as _Pt
import math as _m
_uv=lambda u,v:(1058.5+u*_m.cos(_m.radians(46))-v*_m.sin(_m.radians(46)),-327+u*_m.sin(_m.radians(46))+v*_m.cos(_m.radians(46)))
_A7=_Pg([_uv(*p) for p in((-18,17),(-15,-9.5),(5,-12.5),(27,-9.5),(28,-14),(61,-12.6),(61,24.2),(30,24.2),(29,37),(0,39.5))])
_n70=[0,0,0]
for (i,j) in((3,-1),(3,-2)):
    d=T[i,j]
    def _in(x,y,g=0): return _A7.buffer(g).contains(_Pt(i*S+x/10,j*S+y/10))
    m=len(d['b']);d['b']=[b for b in d['b'] if not(b[0] in('mall','shed') and _in(sum(b[2][0::2])/(len(b[2])//2),sum(b[2][1::2])/(len(b[2])//2),6))];_n70[0]+=m-len(d['b'])
    m=len(d.get('o',[]));d['o']=[o for o in d.get('o',[]) if not _in(o[0],o[1],6)];_n70[1]+=m-len(d['o'])
    m=len(d['t']);d['t']=[t for t in d['t'] if not _in(t[0],t[1],1.2)];_n70[2]+=m-len(d['t'])
    if 'u' in d: d['u']=[u for u in d['u'] if not(isinstance(u[0],(int,float)) and _in(u[0],u[1],.5))]
C['more']=[m for m in C['more'] if m[0]!='רולדין' or abs(m[1]-1061)>5]
for m in C['more']:
    if m[0]=='תחנת לחם' and abs(m[1]-1047)<5: m[1],m[2]=1069,-326
print('7.0 Lev Afek: blocks, fronts, trees out',_n70)
