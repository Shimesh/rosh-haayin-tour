src=open('/tmp/reg2.py').read().split("if __name__")[0].replace("    R=18\n","")
src=src.replace("for dy in range(-R,R+1):\n        for dx in range(-R,R+1):\n            a=","for dy in range(-1,9):\n        for dx in range(-11,3):\n            a=")
exec(src)
import collections,random
VW=[('1798718086112-8io4lt-4220781e', 1360, -180), ('1798718169437-exspiy-6504292b', 1360, -660), ('1798718252476-aoee6u-0b4efac8', 80, -660), ('1798718335978-nerdt0-e7e2f205', 80, -180), ('1798718419123-segx3b-ba61493b', 80, 300), ('1798718586523-zmhyo1-3cd43fa8', -675.2, -660)]
F={};AL=collections.Counter();TI=[]
for f,cx,cy in VW:
    (e,r,dx,dy),_,_,_=reg2(D+f+'.jpg',cx,cy);dx=int(dx);dy=int(dy);print(f[:13],round(e,2),round(r,2),dx,dy)
    im=cv2.imread(D+f+'.jpg');s=560/792;h,w=im.shape[:2]
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(int);lap=cv2.GaussianBlur(np.abs(cv2.Laplacian(lab[:,:,0].astype(np.float32),cv2.CV_32F)),(0,0),12)
    G_=lab[:,:,0].astype(np.float32);G0=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);hi=cv2.GaussianBlur(np.abs(G0-cv2.GaussianBlur(G0,(0,0),1.0)),(0,0),8)
    RE=(lab[:,:,1]>142)&(lab[:,:,2]>136);GR=lab[:,:,1]<124;LT=lab[:,:,0]>150
    for b in B:
        if b[2][0] not in('house','apt'):continue
        P=np.array([[(X-cx)/s+w/2+dx,(cy-Y)/s+h/2+dy] for X,Y in b[3]]);x,y=P.mean(0).astype(int)
        if not(25<x<925 and 25<y<700) or y<80 and x>440 or hi[y,x]<8.5:continue
        m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32(P)],1);g=m>0
        if g.sum()<80:continue
        A=[]
        for ey in(-3,0,3):
            for ex in(-3,0,3):
                q=np.roll(np.roll(g,ey,0),ex,1);A.append((RE[q].mean(),LT[q].mean(),GR[q].mean()))
        A=np.array(A);t=len(b[2])>5 and b[2][5]==1;AL[t]+=1;c=A[4]
        if t and A[:,0].max()<.22 and c[1]>.35 and c[2]<.25:v=0
        elif not t and c[0]>.5 and A[:,0].min()>.3 and g.sum()>150:v=1
        else:continue
        F[(b[0],b[1])]=v;TI.append((f,x,y,v,P))
print(AL,collections.Counter(F.values()));json.dump([[k,i,v] for (k,i),v in F.items()],open('/tmp/F100.json','w'))
random.seed(2);S=random.sample(TI,min(48,len(TI)))
print(collections.Counter((t[0][:13],t[3]) for t in TI));o=np.zeros((6*160,8*200,3),np.uint8);C={}
for i,(f,x,y,v,P) in enumerate(S):
    im=C.setdefault(f,cv2.imread(D+f+'.jpg'));q=cv2.resize(cv2.copyMakeBorder(im,30,30,30,30,cv2.BORDER_CONSTANT)[y:y+60,x:x+75],(200,160),interpolation=cv2.INTER_CUBIC)
    k=160/60;cv2.polylines(q,[np.int32((P-[x-30,y-30])*[200/75,k])],True,(0,255,255),1);cv2.rectangle(q,(0,0),(14,14),(0,0,255) if v else (255,255,255),-1);o[i//8*160:i//8*160+160,i%8*200:i%8*200+200]=q
cv2.imwrite('/tmp/fl3.png',o)
