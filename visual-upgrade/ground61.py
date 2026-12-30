import sys;sys.path.insert(0,'/tmp')
import numpy as np,pickle,json,cv2
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.ndimage import map_coordinates,gaussian_filter,distance_transform_edt
h0=json.load(open('/home/claude/gt/base25/height0.json'));w,h=h0['w'],h0['h'];d=np.array(h0['d'],float).reshape(h,w);d[1:,0]=np.cumsum(d[:,0])[1:];Z0=np.cumsum(d,1)/10
b=np.load('/home/claude/gt/dem/h20.npy')
G=10;nx=(w-1)*2+1;ny=(h-1)*2+1
P=[];KS='A E S SE NE NW z11 SW SW2 W1 W3'.split()
for k in KS:
    D,lev,bad=pickle.load(open(f'/tmp/m_{k}.pkl','rb'));l=lev[D['lab'][D['ys'],D['xs']]-1];drop=set()
    xs,ys=D['xs'],D['ys'];ok=(xs>12)&(xs<1357)&(ys>94)&(ys<846)
    if k in('E','S','SE','NE'): ok&=D['X']>188
    fix=map_coordinates(b,[(D['Y']+2560)/20,(D['X']+2560)/20],order=1,mode='nearest')
    P.append(np.c_[D['X'],D['Y'],l,np.full(len(l),1. if k!='z11' else 1.6),D['lab'][D['ys'],D['xs']]+1000*KS.index(k)][ok])
P=np.vstack(P);u=(P[:,0]+2560)/G;v=(P[:,1]+2560)/G;o=(u>=0)&(u<nx-1)&(v>=0)&(v<ny-1);P,u,v=P[o],u[o],v[o]
yy,xx=np.mgrid[:ny,:nx];old=map_coordinates(b,[yy/2,xx/2],order=1)
# where there are no lines to read, the old ground stays
X=-2560+xx*G;Y=-2560+yy*G;un=(X<-2430)&(Y<-520)&(Y>-700);din=distance_transform_edt(un)*G;uw=np.where(un,.05*np.clip(din/320,0,1)**2,0);eb=np.minimum(np.minimum(xx,nx-1-xx),np.minimum(yy,ny-1-yy))*G;uw=np.maximum(uw,.3*np.clip(1-eb/50,0,1)**2)
N=nx*ny;id_=yy*nx+xx
def lap():
    R=[];C=[];V=[];r=0
    for dy,dx in ((0,1),(1,0)):
        a=id_[dy:ny-dy or None,dx:nx-dx or None].ravel();
        for off,c in ((0,-2.),(dy*nx+dx,1.),(-dy*nx-dx,1.)): R.append(np.arange(len(a))+r);C.append(a+off);V.append(np.full(len(a),c))
        r+=len(a)
    a=id_[:-1,:-1].ravel()
    for off,c in ((0,1.),(1,-1.),(nx,-1.),(nx+1,1.)): R.append(np.arange(len(a))+r);C.append(a+off);V.append(np.full(len(a),c*1.4))
    r+=len(a)
    return sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),(r,N))
L=lap();Q=L.T@L
def A_(u,v):
    i=u.astype(int);j=v.astype(int);a=u-i;b_=v-j;n=len(u);r=np.arange(n)
    return sp.csr_matrix((np.concatenate([(1-a)*(1-b_),a*(1-b_),(1-a)*b_,a*b_]),(np.tile(r,4),np.concatenate([j*nx+i,j*nx+i+1,(j+1)*nx+i,(j+1)*nx+i+1]))),(n,N))
M=A_(u,v);W=P[:,3]*.35;keep=np.ones(len(P))
for it in range(4):
    K=M.T@sp.diags(W*keep)@M+Q*.6+sp.diags((uw+1e-5).ravel());z=spsolve(K.tocsc(),M.T@(W*keep*P[:,2])+((uw+1e-5)*old).ravel());e=M@z-P[:,2]
    print(it,'rms',np.sqrt((e**2*keep).sum()/keep.sum()).round(2),'far off',(abs(e)>2.5).sum(),len(e));
    keep=1/(1+(e/1.0)**4)
    for i in np.unique(P[:,4]):
        s=P[:,4]==i
        if np.median(abs(e[s]))>1.6: keep[s]=0
bad=abs(e)>2.5;print('off at',[ (int(a),int(c),n_) for (a,c),n_ in __import__('collections').Counter(map(tuple,(P[bad][:,:2]//100*100))).most_common(12)])
z=z.reshape(ny,nx);np.save('/tmp/z10.npy',z)
z20=gaussian_filter(z,.7)[::2,::2]
print('H house',z20[int((2560-168)/20),int((2560-97)/20)],'range',z20.min(),z20.max(),'old',b.min(),b.max(),'diff rms',np.sqrt(((z20-b)**2).mean()).round(2),'max',abs(z20-b).max().round(1))

from shapely.geometry import Polygon,Point
# no street climbs like a stair: where one would, the ground there is eased
C=json.load(open('/home/claude/gt/site5/city.json'))
for it in range(14):
    M_=np.zeros_like(z20);nb=0
    for e_ in C['edges']:
        q=[v for v in e_ if isinstance(v,list)]
        if not q: continue
        p=np.array(q[0],float).reshape(-1,2)/10
        for a_,b_ in zip(p[:-1],p[1:]):
            l=np.hypot(*(b_-a_))
            if l<4: continue
            n=int(l//12)+1;R=a_+(b_-a_)*np.linspace(0,1,n+1)[:,None];y_=map_coordinates(z20,[(R[:,1]+2560)/20,(R[:,0]+2560)/20],order=1,mode='nearest')
            for s_ in np.nonzero(abs(np.diff(y_))/(l/n)>.14)[0]: M_[int(np.clip(round((R[s_,1]+2560)/20),0,h-1)),int(np.clip(round((R[s_,0]+2560)/20),0,w-1))]=1;nb+=1
    if it in(0,13): print('steep street pieces',nb)
    m_=np.clip(gaussian_filter(M_,1.3)*7,0,1);z20=z20*(1-m_)+gaussian_filter(z20,1.2)*m_
C=json.load(open('/home/claude/gt/site5/city.json'));XX=-2560+20*np.arange(w);YY=-2560+20*np.arange(h);LV=[]
for k,q in enumerate(C['water']['lake']):
    g=Polygon(np.array(q[1:]).reshape(-1,2)).buffer(0);fr=75 if k==0 else 60;c=[(r,s,g.distance(Point(XX[s],YY[r]))) for r in range(h) for s in range(w) if abs(XX[s]-g.centroid.x)<400 and abs(YY[r]-g.centroid.y)<400];near=[z20[r,s] for r,s,d_ in c if d_<14];Lq=q[0]
    for r,s,d_ in c:
        if d_<fr: m_=0 if d_<29 else (d_-29)/(fr-29);m_=m_*m_*(3-2*m_);z20[r,s]=Lq*(1-m_)+z20[r,s]*m_
    LV.append(round(Lq,1))
print('water',[q[0] for q in C['water']['lake']],LV)
hi=np.round(z20*10).astype(int);dd=hi.copy();dd[:,1:]-=hi[:,:-1];dd[1:,0]-=hi[:-1,0];o_=dict(h0);o_['d']=dd.ravel().tolist();fz=np.load('/home/claude/gt/dem/far250.npy');o_['far']=dict(o=-8000,g=250,n=65,z=np.round(gaussian_filter(fz,.6)).astype(int).ravel().tolist());json.dump(o_,open('/home/claude/gt/base25/height1.json','w'),separators=(',',':'));json.dump(LV,open('/home/claude/gt/src2/lakes61.json','w'));np.save('/tmp/z20.npy',z20)
q=lambda a:cv2.applyColorMap(np.clip((a-20)*1.6,0,255).astype(np.uint8),cv2.COLORMAP_TURBO)
def sh(a):
    gy,gx=np.gradient(a,20);s=np.clip(.75+(-gx+gy)*1.6,.3,1.3);return np.clip(q(a)*s[...,None],0,255).astype(np.uint8)[::-1]
cv2.imwrite('/tmp/c.png',cv2.resize(np.hstack([sh(b),sh(z20)]),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC))
