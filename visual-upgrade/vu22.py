# 8.3: the musical fountain of Lev HaIr park, its paths and a tour
_fn=open('src2/fount.js').read()
_K("\nMKT.level();","\n"+_fn.rstrip('\n')+"\nMKT.level();")
_K(" MKT.make();\n"," MKT.make();FNT.make();\n")
_K("MKT.join(PLC);","MKT.join(PLC);FNT.join(PLC);")
_K("TOURS.push(...MKT.tours());for(const T of TOURS.slice(-2))","TOURS.push(...MKT.stops([...MKT.tours(),FNT.tour(),FNT.tour2()]));for(const T of TOURS.slice(-4))")
_K("if(tour.mk){MKT.held=true;MKT.setOpen(true);","if(tour.mk){if(tour.mk===4);else if(tour.mk===3)FNT.held=true;else{MKT.held=true;MKT.setOpen(true)}")
_K("MKT.step(dt,drone);","MKT.step(dt,drone);FNT.step(dt,drone);")
_K("(t.mk===1?'שוק מקורה, יום שישי בבוקר':'ערב בחוץ, אוכל ובר')","(t.mk===1?'שוק מקורה, יום שישי בבוקר':t.mk===2?'ערב בחוץ, אוכל ובר':t.mk===3?'ערב, מים ואורות':'גן משחקים, בוקר')")
_K("[['in-mkt',1],['in-ftr',2]]","[['in-mkt',1],['in-ftr',2],['in-fnt',3]]")
_K("hint(i===1?'יום שישי בבוקר בשוק. גררו כדי להביט סביב':'ערב","hint(i===1?'יום שישי בבוקר בשוק. גררו כדי להביט סביב':i===3?'ערב בגן לב העיר. בסוף מחכה מופע המזרקה':'ערב")
_K("const m=!drone&&MKT.where();if(m)return{t:m,s:'יהושע בן נון 101'}","const m=!drone&&MKT.where();if(m)return{t:m,s:'יהושע בן נון 101'};const f=!drone&&FNT.where();if(f)return{t:f,s:'ליד היכל התרבות'}")
_K("SND.mkt=ch(","SND.fn=ch('highpass',1500,.4);SND.mkt=ch(")
_K("window.__t={MKT,","window.__t={MKT,FNT,")
# the ways between the parts of the park
_K("  done();spot('גן לב העיר',-1406,207","""  {const W_=(L,w,c,l=BRICKS,s=2.2)=>path(curve(L.map(p=>f.at(...p)),5),w,c,l,s,.082);for(const [L,w,c] of FNT.way)W_(L,w,c)}
  done();spot('גן לב העיר',-1406,207""")

_K("MKT.data(T)}","MKT.data(T);FNT.data(T)}")
# the net bridge from the climbing tower, as in the municipality's photograph
_K("   // the tube slide\n","""   {const q=f.at(c[0]+10.5,c[1]-3.2),X=[1,0],Zz=[0,1],eq=H(...q);for(const [a,b] of [[-1,-1],[1,-1],[1,1],[-1,1]])g.box([q[0]+a,q[1]+b],X,Zz,.13,.13,eq-.2,eq+4.6,'#1f3f8f');for(const h of [1.9,4.4])for(const [a,b,c2,d] of [[-1,-1,1,-1],[1,-1,1,1],[1,1,-1,1],[-1,1,-1,-1]])bm([q[0]+a,q[1]+b],[q[0]+c2,q[1]+d],.1,eq+h,eq+h+.1,'#1f3f8f');g.box([q[0],q[1]-1],X,Zz,2,2,eq+1.84,eq+1.92,'#8a5a3c');
    const a0=[p[0]+1.9,p[1]+.6],b0=[q[0]-1,q[1]],n0=[-(b0[1]-a0[1]),b0[0]-a0[0]],l0=Math.hypot(...n0),N0=[n0[0]/l0*.7,n0[1]/l0*.7],M0=9,pt=(t,s,h)=>[a0[0]+(b0[0]-a0[0])*t+N0[0]*s,(e+2)*(1-t)+(eq+1.9)*t-1.1*Math.sin(Math.PI*t)+h,a0[1]+(b0[1]-a0[1])*t+N0[1]*s];for(let i=0;i<M0;i++){const t0=i/M0,t1=(i+1)/M0;for(const s of [-1,-.33,.33,1])for(const h of Math.abs(s)===1?[0,.4,.8]:[0]){const A_=pt(t0,s,h),B_=pt(t1,s,h),y=.035;g.quad(A_,B_,[B_[0],B_[1]+y,B_[2]],[A_[0],A_[1]+y,A_[2]],'#33383c');g.quad(B_,A_,[A_[0],A_[1]+y,A_[2]],[B_[0],B_[1]+y,B_[2]],'#33383c')}const P0=pt(t0,-1,0),P1=pt(t0,1,0);bm([P0[0],P0[2]],[P1[0],P1[2]],.04,P0[1],P0[1]+.035,'#33383c')}
    // the thick blue tube that curls down to the lawn
    const S_=[];for(let i=0;i<=12;i++){const t=i/12;S_.push([p[0]-1.4-5.2*t,e+.55+2.6*(1-t*t*(3-2*t)),p[1]+2.2+1.2*Math.sin(t*3.1)])}for(let i=1;i<13;i++){const A_=S_[i-1],B_=S_[i];for(const [w,h] of [[.2,.0],[0,.2]]){const u=[-(B_[2]-A_[2]),B_[0]-A_[0]],l=Math.hypot(...u)||1,o=[u[0]/l*w/2,u[1]/l*w/2],z=[A_,B_].map(k=>[k[0]-o[0],k[1]-h/2,k[2]-o[1]]),z2=[A_,B_].map(k=>[k[0]+o[0],k[1]+h/2,k[2]+o[1]]);g.quad(z[0],z[1],z2[1],z2[0],'#2450a8');g.quad(z[1],z[0],z2[0],z2[1],'#2450a8')}}for(const i of [4,9]){const k=S_[i],h=H(k[0],k[2]);g.box([k[0],k[2]],X,Zz,.12,.12,h-.2,k[1],'#1f3f8f')}}
   // the tube slide
""")
# ninja: rings, a rope wall, balance steps and hanging bags between the frames
_K("const q=f.at(...b(9.4,-3.4)),e=H(...q);for(let i=0;i<7;i++)","for(const [u0,ty] of [[-8,0],[-3,1],[2,2]]){for(let i=0;i<5;i++){const o=f.at(...b(u0+.8+i*.85,.4)),e=H(...o),X=[1,0],Z=[0,1];if(ty===0){for(const v of [-.8,.8]){g.box([o[0],o[1]+v],X,Z,.02,.02,e+1.9,e+2.8,'#2b2f33');for(const [a,h] of [[-.11,.1],[.11,.1],[0,0],[0,.2]])g.box([o[0]+a,o[1]+v],X,Z,h===.1?.035:.24,.035,e+1.7+h,e+1.735+h+(h===.1?.0:0)+(a?.1:0),'#e9c92c')}}else if(ty===1){g.box([o[0],o[1]],X,Z,.025,.025,e+1.75,e+2.8,'#2b2f33');cyl(o[0],o[1],.16,e+.85,e+1.75,i%2?'#d5262c':'#22388c',WHITE,1,8,.1)}else{const h=.28+.16*(i%3);cyl(o[0],o[1]+(i%2?.5:-.5),.3,e-.1,e+h,['#e9c92c','#2f86c8','#d5262c'][i%3],WHITE,1,10)}}const o1=f.at(...b(u0,.4)),o2=f.at(...b(u0+5,.4)),e=H(...o1);if(ty<2)for(const v of [-1.2,1.2])bm([o1[0],o1[1]+v],[o2[0],o2[1]+v],.1,e+2.8,e+2.9,'#9a7f72')}{const o=f.at(...b(-9.6,-4.4)),e=H(...o);for(let i=0;i<=8;i++){g.box([o[0]-2+i*.5,o[1]],[1,0],[0,1],.03,.03,e,e+2.6,'#33383c');if(i<6)g.box([o[0],o[1]],[1,0],[0,1],4,.03,e+.4+i*.43,e+.43+i*.43,'#33383c')}for(const s of [-2.1,2.1])g.box([o[0]+s,o[1]],[1,0],[0,1],.14,.14,e-.2,e+2.8,'#8d9499');g.box([o[0],o[1]],[1,0],[0,1],4.3,.14,e+2.66,e+2.8,'#8d9499')}const q=f.at(...b(9.4,-3.4)),e=H(...q);for(let i=0;i<7;i++)")

# the map has the park twice, once misspelt
_K("for(const [n,x,y,t] of CITY.places)TAGS.push(","for(const [n,x,y,t] of CITY.places)if(n!=='פרק לב העיר')TAGS.push(")

# Nofarim park: the two playgrounds that are really there
_nf=open('src2/nofar.js').read()
_K(" {const m=new THREE.Mesh(sails.geo(),new THREE.MeshStandardMaterial(",_nf+" {const m=new THREE.Mesh(sails.geo(),new THREE.MeshStandardMaterial(")
_K("for(const [k,x,y,w,d,deg,c] of CITY.extra||[]){","for(const [k,x,y,w,d,deg,c] of CITY.extra||[]){if(k==='shade'&&FNT.own(x,y))continue;")
