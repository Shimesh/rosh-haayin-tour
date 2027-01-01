import numpy as np,math
# one seat: bent plywood back, dark upholstery, timber arms on a perforated side. x across, y up, z away from the stage. kind: 0 timber, 1 cloth, 2 metal, 3 perforated side
P=[];K=[];U=[];T=[]
def grid(f,nu,nv,k,flip=0,us=.6):
    o=len(P)
    for j in range(nv+1):
        for i in range(nu+1): u,v=i/nu,j/nv; p=f(u,v); P.append(p);K.append(k);U.append((u*us,v*us))
    for j in range(nv):
        for i in range(nu): a=o+j*(nu+1)+i; q=[(a,a+1,a+nu+2),(a,a+nu+2,a+nu+1)]; T.extend([x[::-1] for x in q] if flip else q)
B=lambda u,v,d:((u-.5)*.5*(1-.06*v*v), .36+.60*v, .20+.13*v+.055*(1-(2*u-1)**2)+d-(.02 if v>.99 else 0))
grid(lambda u,v:B(u,v,.045),5,3,0)                                   # timber seen from behind
grid(lambda u,v:(B(u,v,0)[0]*.97,B(u,v,0)[1]+.012*(v>.9),B(u,v,-.035-.025*math.sin(math.pi*min(1,max(0,v)))*(1-abs(2*u-1)**4))[2]),5,4,1,1)
grid(lambda u,v:(lambda a,b:tuple(a[i]*(1-v)+b[i]*v for i in range(3)))(B(u,1,.045),(B(u,1,0)[0]*.97,B(u,1,0)[1]+.012,B(u,1,-.035)[2])),5,1,1)
for s in(0,1): grid(lambda u,v:(lambda a,b:tuple(a[i]*(1-u)+b[i]*u for i in range(3)))(B(s,v,.045),(B(s,v,0)[0]*.97,B(s,v,0)[1],B(s,v,-.035)[2])),1,3,0,1-s)
S=lambda u,v:((u-.5)*.48,.445-.03*(1-v)**3-.012*abs(2*u-1)**3,-.24+.47*(1-v))
grid(lambda u,v:S(u,1-v),4,4,1,1)                                     # cushion
grid(lambda u,v:((u-.5)*.48,.40-.055*v,-.24-.0+.06*v),4,1,1,1); grid(lambda u,v:((u-.5)*.48,.345,-.18+.40*v),2,1,0)
for s in(-1,1): grid(lambda u,v:(s*.24,.345+.09*v,-.2+.42*u),1,1,1,0 if s<0 else 1)
def box(c,d,k):
    for ax in range(3):
        for s in(-1,1):
            a,b=[i for i in range(3) if i!=ax]
            def f(u,v): p=[0]*3; p[ax]=c[ax]+s*d[ax]/2; p[a]=c[a]+(u-.5)*d[a]; p[b]=c[b]+(v-.5)*d[b]; return tuple(p)
            grid(f,1,1,k,(s>0)^(ax!=1),max(d[a],d[b]))
box((-.28,.655,-.02),(.052,.03,.40),0); box((-.28,.37,.0),(.03,.54,.30),3); box((-.28,.05,.04),(.05,.1,.22),2)
P=np.array(P,float);U=np.array(U,float);T=np.array(T);K=np.array(K)
if __name__=='__main__': print(len(P),len(T))
