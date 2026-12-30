# 7.1: aircraft are followed anywhere over the middle of the country; clearer far aircraft; the small map goes on beyond the city; embankments are solid
_K("function fogRange(){","function fogRange(){if(SKYG.up&&FOL?.hex){const k=1-WX.fog*.8;scene.fog.near=9000*k;scene.fog.far=46000*k;return}")
_K("if(D>30000||s>45||","if(Math.hypot(a.x,a.z)>40000||s>45||")
_K("let sc=(a.hl?Math.max(1,D/900):a.big*Math.max(1,D/2200))*near/D;","let sc=(a.hl?Math.max(1,D/900):a.big*Math.max(1,D/1500))*near/D;")
_K("const f=.25+nt*.75;","const f=(.25+nt*.75)*Math.max(sstep(.25,.6,nt),1-sstep(250,900,D));")
_K("mg.fillStyle='#8f8468';mg.fillRect(0,0,380,380);","mg.fillStyle='#8f8468';mg.fillRect(0,0,380,380);if(st.x-s/2<X0||st.x+s/2>X1||st.z-s/2<-Y1||st.z+s/2>-Y0){const k=WLC.width/16000;mg.drawImage(WLC,(st.x-s/2+8000)*k,(st.z-s/2+8000)*k,s*k,s*k,0,0,380,380)}")
_K("airV.set(a.x,a.y,a.z).sub(cam.position);","const CP=FOL?.hex&&SKYG.up&&FOL.cp||cam.position;airV.set(a.x,a.y,a.z).sub(CP);")
_K("airV.multiplyScalar(near/D).add(cam.position);","airV.multiplyScalar(near/D).add(CP);")
# 7.2: the picture of the country is let go once it is on the chip; the small map draws from its own copy
_K("g.drawImage(iWide,0,0,n,n);return g.getImageData(0,0,n,n).data})();","g.drawImage(iWide,0,0,n,n);WLC=c;return g.getImageData(0,0,n,n).data})();");_K("const WLD=(()=>{","let WLC=null;const WLD=(()=>{")
# one fault in one frame no longer stops the whole city
_K("function frame(t){const raw=","let badF=0;function frame(t){try{frame1(t)}catch(e){if(badF++<5)console.error('frame',e)}if(!window.__hold&&!HALL.on)requestAnimationFrame(frame)}\nfunction frame1(t){const raw=")
_K(" if(!window.__hold&&!HALL.on)requestAnimationFrame(frame);hallNear()}"," hallNear()}")
