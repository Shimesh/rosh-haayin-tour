import numpy as np,math
# a tip-up seat of blue plastic on a steel foot, as in the stand of the sports hall
P=[];K=[];U=[];T=[]
def grid(f,nu,nv,k,flip=0,us=.5):
    o=len(P)
    for j in range(nv+1):
        for i in range(nu+1): u,v=i/nu,j/nv; P.append(f(u,v));K.append(k);U.append((u*us,v*us))
    for j in range(nv):
        for i in range(nu): a=o+j*(nu+1)+i; q=[(a,a+1,a+nu+2),(a,a+nu+2,a+nu+1)]; T.extend([x[::-1] for x in q] if flip else q)
B=lambda u,v,d:((u-.5)*.45,.50+.30*v,.19+.07*v+.03*(1-(2*u-1)**2)+d)
grid(lambda u,v:B(u,v,.022),5,2,1); grid(lambda u,v:B(u,v,0),5,2,1,1)
grid(lambda u,v:B(u,1,.022*(1-v)),5,1,1)
for s in(0,1): grid(lambda u,v:B(s,v,.022*(1-u)),1,2,1,1-s)
S=lambda u,v,y=0:((u-.5)*.44,.445-.02*(1-v)**3-.014*(1-(2*u-1)**2)+y,-.22+.42*(1-v))
grid(lambda u,v:S(u,1-v),4,3,1,1); grid(lambda u,v:S(u,1-v,-.03),4,3,1); grid(lambda u,v:S(u,1,-.03*(1-v)),4,1,1,0) 
def box(c,d,k):
    for ax in range(3):
        for s in(-1,1):
            a,b=[i for i in range(3) if i!=ax]
            def f(u,v): p=[0]*3; p[ax]=c[ax]+s*d[ax]/2; p[a]=c[a]+(u-.5)*d[a]; p[b]=c[b]+(v-.5)*d[b]; return tuple(p)
            grid(f,1,1,k,(s>0)^(ax!=1),max(d[a],d[b]))
box((0,.22,.16),(.05,.44,.05),2); box((0,.40,.0),(.05,.04,.34),2)
P=np.array(P,float);U=np.array(U,float);T=np.array(T);K=np.array(K)
