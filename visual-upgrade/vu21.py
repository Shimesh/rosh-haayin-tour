# 8.2: the market and the yard of the food trucks, each with a tour of its own
_mk=open('src2/market.js').read()
_i=s.index('\nfunction H(x,z){'); _j=s.index('\n',_i+1); s=s[:_j]+'\n'+_mk.rstrip('\n')+s[_j:]
_K("for(const T of all)T.D=await pack(T);","for(const T of all){T.D=await pack(T);MKT.data(T)}")
_K(" // ---- the coffee carts of the city, by Google Maps"," MKT.make();\n // ---- the coffee carts of the city, by Google Maps")
_K("last.set(1e9,0,0);return PLC})()","MKT.join(PLC);last.set(1e9,0,0);return PLC})()")
_K("TOURS.forEach((T,i)=>{T.bike=i>=8;T.name=T.name.replace('אופניים: ','')});","TOURS.forEach((T,i)=>{T.bike=i>=8;T.name=T.name.replace('אופניים: ','')});TOURS.push(...MKT.tours());for(const T of TOURS.slice(-2))$('which').add(new Option(T.name,TOURS.indexOf(T)));")
_K("for(const T of TOURS){const L=[];for(const p of STP)","for(const T of TOURS){if(T.mk)continue;const L=[];for(const p of STP)")
_K("k=Math.max(.16,Math.min(1,(d+2)/(26*Math.sqrt(speed))));","k=Math.max(.16,Math.min(1,(d+2)/((tour.v?5:26)*Math.sqrt(speed))));")
_K("tour.s+=dt*8*speed*k*","tour.s+=dt*(tour.v||8)*(tour.v?1+(speed-1)*.6:speed)*k*")
_K("n=on(tour.s+11);st.x=p[0]","n=on(tour.s+(tour.v?5:11));st.x=p[0]")
_K("tour.s=Math.max(tour.s,q.s-45)","tour.s=Math.max(tour.s,q.s-(tour.v?5:45))")
_K("function tourMode(m,was){if(m==='tour'){","function tourMode(m,was){if(m==='tour'){if(tour.mk){MKT.held=true;MKT.setOpen(true);if(Math.abs(clockH-tour.hr)>.6)setTime(tour.hr);if(!LITE)placesLoad()}")
_K("EXP?.step(dt);SHW?.step(dt);","EXP?.step(dt);SHW?.step(dt);MKT.step(dt,drone);")
_K("lamps.push([X,H(X,Z)+(b===2?3.6:6.1),Z])}}","lamps.push([X,H(X,Z)+(b===2?3.6:6.1),Z])}lamps.push(...MKT.lamps())}")
_K("b.hidden=(i>=8?1:0)!==WAY;","b.hidden=(t.bike?1:0)!==WAY;")
_K("(t.p.length/1000).toFixed(0)+' ק״מ · '","(t.mk?(t.mk===1?'שוק מקורה, יום שישי בבוקר':'ערב בחוץ, אוכל ובר')+' · ':(t.p.length/1000).toFixed(0)+' ק״מ · ')")
_K("$('in-lake').onclick=()=>show('lake');","$('in-lake').onclick=()=>show('lake');for(const [k,i] of [['in-mkt',1],['in-ftr',2]]){const b=$(k);if(b)b.onclick=()=>{const T=TOURS.find(t=>t.mk===i);if(T.s>=T.p.length-6||T.s<25){T.s=0;DONE.get(T).clear()}tour=T;$('which').value=TOURS.indexOf(T);menuTo(null);begin('tour');hint(i===1?'יום שישי בבוקר בשוק. גררו כדי להביט סביב':'ערב במתחם הפודטראקים. גררו כדי להביט סביב')}};")
_K("window.__t={TIDY,","window.__t={MKT,placesLoad,TIDY,")
s=s.replace("visit,placesLoad,","visit,",1) if "visit,placesLoad," in s else s
_K("EXP?.S.lt||PLC?.inside?.()||","EXP?.S.lt||PLC?.inside?.()&&PLC.inside().kind!=='mkt'||MKT.in||")
_K("SND.road=ch('lowpass',190,.4)}","SND.road=ch('lowpass',190,.4);SND.mkt=ch('bandpass',560,.8);SND.mk2=ch('bandpass',1250,1.1)}")
_K("set(SND.wind,","if(SND.mkt){const m=(MKT.hush||0)*(1-al),v=U.time.value;set(SND.mkt,m*(.34+.1*Math.sin(v*1.3)*Math.sin(v*.37)));set(SND.mk2,m*(.13+.07*Math.sin(v*2.1)*Math.sin(v*.71)));SND.mkt.F.frequency.setTargetAtTime(520+120*Math.sin(v*.9),t,.3)}set(SND.wind,")
# light that comes through the cloth of the market, and of the lamps over the yard, on whatever stands there
_K(".replace('#include <emissivemap_fragment>','if(L>11.5&&L<13.5){",".replace('#include <emissivemap_fragment>',(!LITE?'if(mkF.x+mkF.y>.01){vec2 mq=vHw.xz-vec2(-1735.,-862.);if(dot(mq,mq)<7200.){float a=smoothstep(25.,15.,length(vHw.xz-vec2(-1754.,-900.5)));vec2 r=vHw.xz-vec2(-1777.1,-868.);vec2 g=vec2(dot(r,vec2(.9932,-.1163)),dot(r,vec2(.1163,.9932)));float b=step(0.,g.x)*step(g.x,84.3)*step(0.,g.y)*step(g.y,g.x<21.?64.:104.4);totalEmissiveRadiance+=diffuseColor.rgb*(vec3(1.,.70,.40)*mkF.x*a+vec3(1.,.95,.84)*mkF.y*b);}}':'')+'if(L>11.5&&L<13.5){")
_K("(HERO.on?'uniform sampler2DArray hC,hN;varying vec3 vHw;","(LITE?'':'uniform vec2 mkF;varying vec3 vHw;')+(HERO.on?'uniform sampler2DArray hC,hN;")
_K("if(HERO.on){s.uniforms.hC=HERO.c;s.uniforms.hN=HERO.n}\n s.vertexShader='attribute vec3 tx;","s.uniforms.mkF=MKT.F;if(HERO.on){s.uniforms.hC=HERO.c;s.uniforms.hN=HERO.n}\n s.vertexShader='attribute vec3 tx;")

# what flies above is not written on the roof; the name of the place on the street sign; a view from above the roof
_K("show=foot?LIVE.tags.length>0:","show=foot?LIVE.tags.length>0&&!MKT.in:")
_K("function whereAmI(){","function whereAmI(){{const m=!drone&&MKT.where();if(m)return{t:m,s:'יהושע בן נון 101'}}")
_K("ty=me?g+(me.h-g)*.6:g+(/מגדל/","ty=q.ty?g+q.ty:me?g+(me.h-g)*.6:g+(/מגדל/")
_K("cutTo=through()||!!tour.bike;","cutTo=through()||!!tour.bike||!!q.cut;")
