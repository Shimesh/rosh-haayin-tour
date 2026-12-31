import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
import wave
SR=48000;D=33.0;N=int(SR*D);rng=np.random.default_rng(7);B=.5
L=np.zeros(N);R=np.zeros(N);SL=np.zeros(N);SRv=np.zeros(N);DL=np.zeros(N);DR=np.zeros(N)
def f(m):return 440*2**((m-69)/12)
def flt(x,k,fc,o=2):return sosfilt(butter(o,np.array(fc)/(SR/2),k,output='sos'),x)
def put(x,t,g=1,pan=0,rev=0,bus='m'):
    i=int(t*SR);n=min(len(x),N-i)
    if n<=0 or i<0:return
    a,b=np.cos((pan+1)*np.pi/4)*1.414,np.sin((pan+1)*np.pi/4)*1.414;l,r=(L,R) if bus=='m' else (DL,DR)
    l[i:i+n]+=x[:n]*g*a;r[i:i+n]+=x[:n]*g*b;SL[i:i+n]+=x[:n]*g*rev*a;SRv[i:i+n]+=x[:n]*g*rev*b
tt=lambda d:np.arange(int(d*SR))/SR
def kick():t=tt(.42);return np.sin(2*np.pi*(46*t+ (150/28)*(1-np.exp(-28*t))))*np.exp(-t*7.5)+.25*flt(rng.standard_normal(len(t)),'high',2500)*np.exp(-t*160)
def dum():t=tt(.35);return np.sin(2*np.pi*(88*t+(70/30)*(1-np.exp(-30*t))))*np.exp(-t*11)+.12*flt(rng.standard_normal(len(t)),'band',(250,900))*np.exp(-t*40)
def tek(v=0):
    t=tt(.16);x=flt(rng.standard_normal(len(t)),'band',(1800+300*v,6200))*np.exp(-t*48);return x+.35*np.sin(2*np.pi*(540+40*v)*t)*np.exp(-t*60)
def tin(v=0):      # the tin can that Yemenite singers keep time on
    t=tt(.3);return sum(a*np.sin(2*np.pi*fr*(1+.01*v)*t)*np.exp(-t*d) for fr,a,d in((612,.5,22),(1093,.6,26),(1741,.45,30),(2690,.35,36),(4210,.2,44)))+.3*flt(rng.standard_normal(len(t)),'high',3500)*np.exp(-t*70)
def hat(o=0):t=tt(.3 if o else .07);return flt(rng.standard_normal(len(t)),'high',7500)*np.exp(-t*(16 if o else 70))
def clap():
    t=tt(.3);x=flt(rng.standard_normal(len(t)),'band',(900,4200));e=sum(np.where(t>=q,np.exp(-(t-q)*(90 if q<.025 else 17)),0) for q in(0,.012,.025));return x*e*.6
def pluck(m,d=1.1,br=.5):      # a string, like a qanun: two strings a hair apart
    t=tt(d);y=np.zeros(len(t));F=f(m)
    for k in range(1,22):
        q=F*k*np.sqrt(1+.00018*k*k)
        if q>13000:break
        a=abs(np.sin(np.pi*k*.13))/k**1.05*np.exp(-t*(2.2+.55*k+F/900));y+=a*(np.sin(2*np.pi*q*t+k)+.8*np.sin(2*np.pi*q*1.0011*t+2*k))
    y+=.10*flt(rng.standard_normal(len(t)),'band',(1500,7000))*np.exp(-t*120)
    n=len(t);y*=np.minimum(1,(n-np.arange(n))/(SR*.05))*np.minimum(1,np.arange(n)/40);return y/np.max(np.abs(y))
def saw(fr,d,det=.006,v=5):
    t=tt(d);o=[np.zeros(len(t)),np.zeros(len(t))]
    for i in range(v):
        q=fr*(1+det*(i-(v-1)/2)/(v/2));ph=(q*t+rng.random())%1;x=2*ph-1;dt=q/SR;m=ph<dt;z=ph/dt;x=x-np.where(m,2*z-z*z-1,0);m=ph>1-dt;z=(ph-1)/dt;x=x-np.where(m,z*z+2*z+1,0);o[i%2]+=x
    return o[0]/v*2,o[1]/v*2
def env(n,a,r):e=np.ones(n);A=int(a*SR);Rr=int(r*SR);e[:A]=np.linspace(0,1,A);e[-Rr:]*=np.linspace(1,0,Rr)**1.5;return e
def chord(ns,t,d,g,fc=2400,a=.04,rl=.25,bus='d',rev=.35):
    for m in ns:
        l,r=saw(f(m),d);e=env(len(l),a,rl)
        for x,p in((l,-.75),(r,.75)):put(flt(x,'low',fc)*e,t,g,p,rev,bus)
def bass(m,t,d,g):
    x=tt(d);y=np.sin(2*np.pi*f(m)*x)+.35*np.tanh(3*np.sin(2*np.pi*f(m)*x))+.12*flt(saw(f(m),d)[0],'low',700);put(y*env(len(x),.006,.05),t,g,0,0,'d')
def riser(t0,d,g):
    n=int(d*SR);x=rng.standard_normal(n);k=np.linspace(0,1,n);a=flt(x,'band',(400,1500));b=flt(x,'band',(1500,5000));c=flt(x,'high',5000);y=(a*(1-k)+b*4*k*(1-k)+c*k)*k**2.2
    put(y,t0,g,-.3,.3);put(np.roll(y,900),t0,g,.3,.3);t=tt(d);put(np.sin(2*np.pi*np.cumsum(180*2**(2.3*(t/d)**1.5))/SR)*k**2*.3,t0,g,0,.4)
def boom(t,g):x=tt(2.6);put(np.sin(2*np.pi*(38*x+(60/9)*(1-np.exp(-9*x))))*np.exp(-x*1.7),t,g,0,.15);c=flt(rng.standard_normal(int(2.4*SR)),'high',3000)*np.exp(-tt(2.4)*2.1);put(c,t,g*.13,-.5,.4);put(c[::-1].copy()[::-1]*.9,t+.004,g*.13,.5,.4)
# D hijaz: D Eb F# G A Bb C
# 0-4 the name rises
boom(0,.9)
for m in(38,45,50):
    l,r=saw(f(m),4.0,.004);e=np.linspace(.25,1,len(l))**1.6*env(len(l),.4,.06);put(flt(l,'low',520)*e,0,.2,-.6,.4);put(flt(r,'low',520)*e,0,.2,.6,.4)
for i,(t,m) in enumerate([(0.5,74),(1,75),(1.25,78),(1.5,79),(2,78),(2.25,75),(2.5,74),(3,81),(3.25,79),(3.5,78),(3.75,75)]):put(pluck(m,1.4),t,.34,(-1)**i*.3,.55)
for i in range(16):
    t=2+i*.125
    if i%4==0 or i%8 in(3,6) or i>11:put(tin(i%3),t,.10+.012*i,(-1)**i*.4,.25)
riser(1.6,2.4,.30)
# groove: maqsum on the drum, a floor under it
def groove(t0,bars,full=1,kickon=1,cl=1):
    for b in range(bars):
        o=t0+b*2
        for h in range(2):       # maqsum is one 4/4 bar: D T - T D - T -
            q=o+h*0
        for s,(k,v) in {0:('D',1),1:('T',.8),3:('T',.9),4:('D',.9),6:('T',.85)}.items():put(dum() if k=='D' else tek(b%3),o+s*.25,.55*v if k=='D' else .42*v,.12,.12)
        for s in(5,7,15) if 0 else (2,5,7):put(tek(2),o+s*.25+.125*(s==7),.16,-.25,.12)
        for s in range(16):
            if s%2==1 or full>1:put(hat(),o+s*.125,.07 if s%2 else .045,.35 if s%4==1 else -.35,.05)
        for s in(2,6,10,14):put(hat(1),o+s*.125,.055,.2,.08)
        for s in(3,6,11,14):put(tin(s),o+s*.125,.10*full,-.45 if s%2 else .45,.2)
        if kickon:
            for s in range(4):put(kick(),o+s*.5,.72)
        if cl:
            for s in(1,3):put(clap(),o+s*.5,.34,0,.2)
def bassl(t0,roots):
    for b,r in enumerate(roots):
        for s,d in((0,.23),(3,.2),(4,.23),(6,.2),(7,.2),(10,.23),(11,.2),(14,.22)):bass(r+(12 if s in(7,14) else 0),t0+b*2+s*.125,d,.30)
Cd={'D':[50,57,62,66],'E':[51,58,63,67],'G':[50,55,62,67],'A':[48,55,60,63],'g':[55,58,62,67],'c':[48,55,60,63]}
rt={'D':38,'E':39,'G':43,'g':43,'c':36}
def stabs(t0,seq,g=.055,fc=2100):
    for b,k in enumerate(seq):
        for s in(0,3,6,8,11,14):chord([m+12 for m in Cd[k]],t0+b*2+s*.125,.2,g,fc,.004,.08)
boom(4,.8);groove(4,2,1);bassl(4,[38,38]);chord([m+0 for m in Cd['D']]+[38+24],4,4,.05,1500,.02,.4)
def lead(t0,seq,g=.42,dbl=False):
    for i,(t,m) in enumerate(seq):
        put(pluck(m,1.2),t0+t,g,.15*(-1)**i,.35)
        if dbl:put(pluck(m+12,.9),t0+t+.004,g*.45,-.3,.4);put(pluck(m-12,1.),t0+t,g*.4,.3,.2)
A=[(0,74),(.25,75),(.5,78),(.75,79),(1,81),(1.375,79),(1.5,78),(1.75,75),(2,78),(2.375,75),(2.5,74),(3,74),(3.25,72),(3.5,74)]
A2=[(0,81),(.25,82),(.5,81),(.75,79),(1,78),(1.375,79),(1.5,81),(2,84),(2.25,82),(2.5,81),(2.75,79),(3,78),(3.25,75),(3.5,78),(3.75,79)]
lead(4,A,.36)
groove(8,6,1);bassl(8,[38,39,43,36,38,39]);stabs(8,['D','E','g','c','D','E'])
lead(8,A,.42,True);lead(12,A2,.42,True);lead(16,A,.42,True)
for t in(8,10,12,14,16,18):
    c=flt(rng.standard_normal(int(1.0*SR)),'high',5000)*np.exp(-tt(1.0)*4.5);put(c,t,.10,(-1)**int(t/2)*.4,.3)
riser(18.5,1.5,.26)
# 20-24 the concert
boom(20,.95);groove(20,2,1.25);bassl(20,[43,39])
for b,(k) in enumerate(['g','E']):chord([m+12 for m in Cd[k]]+Cd[k][:2],20+b*2,2.0,.085,4200,.01,.12,rev=.45)
stabs(20,['g','E'],.05,4500);lead(20,[(t,m+0) for t,m in A2],.42,True)
# 24-28 a day in four seconds
for b,(k) in enumerate(['c','E']):chord([m+12 for m in Cd[k]],24+b*2,2.05,.06,900+900*b,.05,.2,'m',.5)
for i in range(32):
    t=24+i*.125;put(pluck([74,78,81,86,84,81,78,75][i%8],.6),t,.16+.004*i,(-1)**i*.5,.45)
for i in range(16):put(tek(1) if i<8 else clap(),24+i*.25 if i<8 else 26+(i-8)*.25,.18+.012*i,0,.15)
for i in range(8):put(clap(),27+i*.125,.12+.02*i,0,.2)
for s in(0,1,2,3):put(kick(),24+s*.5,.6)
bass(36,24,1.9,.26);bass(39,26,1.6,.26);riser(25.4,2.5,.36)
# 28 the name again
boom(28,1.05);chord([m+12 for m in Cd['D']]+[38,50,57],28,4.6,.075,2600,.01,3.2,'m',.55);bass(38,28,3.2,.30)
for i,(t,m) in enumerate([(0,86),(0,74),(.5,81),(.75,79),(1,78),(1.5,75),(2,74),(2,62),(2,86)]):put(pluck(m,2.4),28+t,.40,(-1)**i*.3,.6)
for t in(28,28.75,29.5,30):put(tin(1),t,.13,.3,.4);put(dum(),t,.45,0,.2)
# room, side-chain, master
def ir(s):
    r=np.random.default_rng(s);t=tt(2.0);x=flt(r.standard_normal(len(t)),'band',(260,6500))*np.exp(-t*3.4);x[:int(.012*SR)]=0;return x/np.sqrt(np.sum(x**2))
wl,wr=fftconvolve(SL,ir(1))[:N],fftconvolve(SRv,ir(2))[:N]
sc=np.ones(N)
for t in np.arange(4,26,.5):
    if 25.9>t:i=int(t*SR);k=tt(.4);sc[i:i+len(k)]=np.minimum(sc[i:i+len(k)],.3+.7*np.clip(k/.3,0,1)**1.4)
l=L+DL*sc+wl*.5;r=R+DR*sc+wr*.5
x=np.stack([l,r]);x=np.stack([flt(c,'high',28) for c in x]);x/=np.percentile(np.abs(x),99.7);x=np.tanh(x*1.05)*.9
x[:,-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))**1.3;x*=.89/np.abs(x).max()
w=wave.open('/home/claude/gt/film/music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x.T*32767).astype('<i2').tobytes());w.close()
for a in range(0,33,2):s=x[:,a*SR:(a+2)*SR];print(a,round(20*np.log10(np.sqrt((s**2).mean())+1e-9),1),end=' | ')
