# ---------- crowns that grow on branches: limbs, side branches, and a loose cloud of leaves at the end of each
R(" if(k===0)tree(2.1,[[.2,4.5,-.1,1.25,1.15],[1.35,3.7,.6,.95,.75],[-1.3,3.9,.4,1.05,.85],[.1,3.3,-1.35,.95,.7],[-.5,3.1,1.25,.85,.65],[.75,5.3,.4,.75,.7]],250,.98,6,[0,.18]);",
""" // h trunk, H height, R spread; the outline follows prof(height), every clump hangs on its own twig
 const grow=(h,Ht,Rd,nL,nS,cs,n,size,cell,alt,bk,w,prof,flat=.72)=>{const E=[],T0=[.05,h,.02];limb([0,0,0],T0,w,w*.72,bk);const lead=[(r()-.5)*Rd*.25,h+(Ht-h)*.62,(r()-.5)*Rd*.25];limb(T0,lead,w*.6,w*.22,bk);
  for(let i=0;i<nL;i++){const u=(i+.5)/nL,a=i*2.39996+(r()-.5)*.7,y0=h+(lead[1]-h)*u*.75,b0=[T0[0]+(lead[0]-T0[0])*u*.75,y0,T0[2]+(lead[2]-T0[2])*u*.75],v=.12+.62*u+(r()-.5)*.14,R1=Rd*prof(v)*(.58+.2*r()),e=[Math.cos(a)*R1,h+(Ht-h)*v,Math.sin(a)*R1];limb(b0,e,w*(.46-.18*u),w*.13,bk);
   for(let j=0;j<nS;j++){const a2=a+(j-(nS-1)/2)*.95+(r()-.5)*.5,v2=Math.min(.93,Math.max(.03,v+(r()-.35)*.30)),R2=Rd*prof(v2)*(.80+.24*r())-cs*.75,q=[Math.cos(a2)*R2,h+(Ht-h)*v2,Math.sin(a2)*R2],c=cs*(.72+.56*r());B.tube([e,q.map((t,k)=>(t+e[k])/2+(k===1?.08:0)),q],w*.14,.012,bk,4);E.push([q[0],q[1],q[2],c,c*flat])}
   if(i%2)E.push([e[0]*.55,e[1]+cs*.35,e[2]*.55,cs*.95,cs*flat])}
  for(let i=0;i<3;i++){const a=i*2.1+r();E.push([lead[0]+Math.cos(a)*Rd*.26,Ht-cs*(.62+.35*r()),lead[2]+Math.sin(a)*Rd*.26,cs*(.8+.3*r()),cs*flat])}
  crown(E,n,size,cell,alt)};
 const round=v=>Math.sqrt(Math.max(.05,1-Math.pow((v-.42)/.66,2))),umb=v=>v<.35?.55+v:Math.sqrt(Math.max(.08,1-Math.pow((v-.5)/.62,2)));
 if(k===0)grow(1.9,6.4,2.75,7,3,.68,430,.94,6,[0,.18],0,.15,round);""")
R(" if(k===3)tree(5.4,[[.2,6.9,0,1.8,.95],[1.6,6.2,.5,1.25,.75],[-1.25,6.3,.7,1.25,.75],[.4,6.1,-1.5,1.25,.75],[0,8,.2,1.1,.8]],330,.98,2,null,1,.2);"," if(k===3)grow(5.0,9.1,3.1,7,3,.74,400,1.0,2,null,1,.2,umb,.55);")
R(" if(k===4)tree(1.0,[[0,2.05,0,.95,.8],[.75,1.75,.35,.7,.6],[-.65,1.8,-.4,.7,.6],[.1,1.7,-.8,.6,.5]],150,.66,7,[1,.35],0,.1);"," if(k===4)grow(.85,3.25,1.65,5,3,.44,210,.62,7,[1,.35],0,.1,round);")
R(" if(k===8)tree(2.6,[[0,6.2,0,2.1,1.7],[2.1,5,.6,1.7,1.35],[-2,5.2,.8,1.7,1.4],[.3,4.7,-2.2,1.65,1.25],[-.6,4.5,2.1,1.5,1.2],[1.2,7.2,-.5,1.3,1.1]],330,1.5,0,[1,.3],0,.32);"," if(k===8)grow(2.3,8.7,4.2,9,3,1.0,560,1.36,0,[1,.3],0,.3,round);")
# leaves lie more loosely, lit between their own clump and the whole crown
R("q=.62+.38*Math.sqrt(r())","q=.45+.62*Math.sqrt(r())")
R("o=nm([c[0]-cx,(c[1]-cy)*.9+a*.35,c[2]])","o=nm([(c[0]-cx)/3+d[0]*.55+(r()-.5)*.3,(c[1]-cy)/3+d[1]*.55+.32,c[2]/3+d[2]*.55+(r()-.5)*.3])")
R("(.52+.48*q)*(.72+.28*(d[1]*.5+.5))*(.9+r()*.2)","Math.min(1,.40+.62*q)*(.66+.34*(d[1]*.5+.5))*Math.min(1,.62+.42*Math.min(1,Math.hypot(x-cx,z)/2.2+Math.max(0,y-cy)/2))*(.86+r()*.28)")
