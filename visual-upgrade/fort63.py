# the fortress stands on a levelled hilltop, as it was modelled: the ground round it is brought to its floor
import json,numpy as np
p='/home/claude/gt/base25/height1.json';d=json.load(open(p))
if not d.get('fort'):
    z=np.array(d['d'],float).reshape(d['h'],d['w']);z[1:,0]=np.cumsum(z[:,0])[1:];z=np.cumsum(z,1)
    X=d['x0']+np.arange(d['w'])*d['g'];Y=(d['y0']+np.arange(d['h'])*d['g'])[:,None];r=np.hypot(X+484,Y+1704);k=np.clip((r-36)/42,0,1);k=k*k*(3-2*k);z=np.round(1240*(1-k)+z*k).astype(int)
    q=z.copy();q[:,1:]-=z[:,:-1];q[1:,0]-=z[:-1,0];d['d']=q.ravel().tolist();d['fort']=1;json.dump(d,open(p,'w'),separators=(',',':'))
