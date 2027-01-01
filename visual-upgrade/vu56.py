# 11.0 large pictures are unpacked in the background first; only then, on a quiet moment, they go to the chip
_K("if(t)ren.initTexture(t);return!!t}","if(t){const im=t.image,big=im.width*im.height>25e4&&t.version===1&&(im instanceof HTMLCanvasElement||im instanceof HTMLImageElement)&&typeof createImageBitmap==='function';if(big&&t.userData.bm===undefined){t.userData.bm=1;createImageBitmap(im,{imageOrientation:t.flipY?'flipY':'none',premultiplyAlpha:'none',colorSpaceConversion:'none'}).then(b=>{if(ren.properties.get(t).__version===t.version)b.close();else{t.image=b;t.flipY=false}t.userData.bm=2},()=>{t.userData.bm=2});return false}ren.initTexture(t)}return!!t}")
_K("||ren.properties.get(x).__version===x.version)continue;","||ren.properties.get(x).__version===x.version||x.userData.bm===1)continue;")
# three public buildings of the centre, by the street photographs
_K("b[1]=3;b[8]=30}}","b[1]=3;b[8]=30}if(T.i===-5&&T.j===0)for(const b of D.b){const k={'קופת חולים כללית':41,'משטרת ראש העין':42,'מרכז תרבות ואומנות ע\"ש קימרלינג':43}[b[4]];if(k){b[7]=7;b[8]=k}}}")
_K("(spec===12||spec===30)","(spec===12||spec===30||spec>=41&&spec<=43)")
_K("(spec===12?'#f1efe9':'#ece4cf')","(spec===41?'#eeebe2':spec===42?'#d9bf7c':spec===43||spec===12?'#f1efe9':'#ece4cf')")
_K(" if(k===12){const WH='#f1efe9';",""" if(k>=41&&k<=43){const WH='#f0ede5',grid=(u,w,y0,y1)=>{if(!hi)return;for(let x=-w/2+.14;x<w/2;x+=.15)F(g,u+x,.02,y0,y1,.1,'#f4f2ec',WHITE);for(const y of [y0+.35,y1-.35])F(g,u,w,y,y+.03,.1,'#f4f2ec',WHITE)},bar=(u,w,y0,h)=>{Bx(u,w+.34,.07,y0-.17,y0+h+.17,WH,PLAST,2);win(u,w,y0,y0+h,u|0,'#f4f2ec',.06);if(hi)for(let x=-w/2+.14;x<w/2;x+=.15)F(g,u+x,.02,y0,y0+h,.16,'#f4f2ec',WHITE)};
  if(k===41){wall('#cdbda3',PLAST,2.6);if(l<3)return;const N=Math.max(1,Math.round(l/4.4)),c=l/N,T=l>20?N>>1:-1;for(let i=0;i<N;i++){const u=(i+.5)*c;if(i===T){Bx(u,c,.7,0,HB+.55,WH,PLAST,2.6);for(let s=0;s<fl;s++)F(gl,u+c*.2,.7,s*fh+1.5,s*fh+2.2,.73,GC[s%3],lit());continue}for(let s=0;s<fl;s++)bar(u,1.5,s*fh+1.15,1.15)}for(let i=0;i<=N;i++)Bx(Math.min(l-.2,Math.max(.2,i*c)),.4,.24,0,HB+.1,WH,PLAST,2.4);for(let s=1;s<=fl;s++)Bx(l/2,l,.16,s*fh-.22,s*fh+.12,WH,PLAST,2.4);return}
  if(k===42){wall('#d9bf7c',PLAST,2.8);Bx(l/2,l+.1,.3,HB-.16,HB+.1,WH,PLAST);F(g,l/2,l,0,.55,.015,'#a58a5a',PLAST,l/3,.3);if(l<3)return;const N=Math.max(1,Math.round(l/4.3)),c=l/N;for(let i=0;i<N;i++)for(let s=0;s<fl;s++){const u=(i+.5)*c;win(u,1.7,s*fh+1.1,s*fh+2.35,i+s,'#f4f2ec');grid(u,1.7,s*fh+1.1,s*fh+2.35);if(hi&&(i*3+s)%5===1)Bx(u+1.45,.8,.3,s*fh+2.1,s*fh+2.65,'#e6e5df',SLAT,.8)}return}
  wall(WH,PLAST,3);Bx(l/2,l,.14,HB-.12,HB+.12,'#dcd8ce',PLAST);const SW=n[1]>.5&&n[0]<-.3;if(SW&&l>8.5){const Y=2.75,V=(u,o,y)=>{const p=at(u,o);return[p[0],y,p[1]]},a0=.5,a1=l-.5,N=Math.round((a1-a0)/.42);Bx(l/2,l,1.5,Y-.35,Y,WH,PLAST,3);for(const u of [.2,l-.2]){const s=u<1?1:-1;Bx(u,.4,1.5,Y,Y+.7,WH,PLAST,3);g.quad(V(u-.2,1.5,Y),V(u+.2,1.5,Y),V(u+.2,.75,HB+.5),V(u-.2,.75,HB+.5),WH,PLAST,.2,3);for(const d of [-.2,.2])for(const f of [0,1]){const q=[V(u+d,0,Y),V(u+d,1.5,Y),V(u+d,.75,HB+.5),V(u+d,0,HB+.5)];f?g.quad(q[3],q[2],q[1],q[0],WH,PLAST):g.quad(...q,WH,PLAST)}}
   for(let i=0;i<N;i++){const u0=a0+(a1-a0)*i/N,u1=a0+(a1-a0)*(i+.86)/N;g.quad(V(u0,1.38,Y),V(u1,1.38,Y),V(u1,.66,HB+.3),V(u0,.66,HB+.3),i%2?'#8c9282':'#858b7c',PLAST,.3,3)}g.quad(V(a0,1.3,Y),V(a1,1.3,Y),V(a1,.58,HB+.3),V(a0,.58,HB+.3),'#5f6458',WHITE);Bx(l/2,l,.9,HB+.3,HB+.55,WH,PLAST,3);F(g,l*.3,l*.42,.9,2.2,.04,'#3d4042',WHITE);F(gl,l*.3,l*.4,.95,2.15,.06,GC[0],lit());F(g,l*.72,1.1,0,2.2,.04,'#55595a',WHITE);return}
  if(l>7){const N=Math.max(1,Math.round(l/5));for(let i=0;i<N;i++)win((i+.5)*l/N,1.1,1.2,2.5,i,'#8f9496')}return}
 if(k===12){const WH='#f1efe9';""")
# the culture hall, the railway station and the round cafe are not groceries either: a plain bright hall
_K("'#1a262d',i%3?.9:.5)","'#1a262d',i%3?.85:.5)")
_K("h*j+.04,'#5f7480',0,.07,gl,.9)","h*j+.04,'#5f7480',0,.07,gl,.85)")
_K("Y+2.2,'#5f7480',0,.08,gl,.9)","Y+2.2,'#5f7480',0,.08,gl,.85)")
_K("Z(.12,2.02,DK,gl,.9)","Z(.12,2.02,DK,gl,.85)")
_K("float lb=step(.775,gT.z)*step(gT.z,.825);","float lb=step(.775,gT.z)*step(gT.z,.865),lh=step(.835,gT.z);")
_K("if(ex<.70&&y<2.25)c=","if(lh>.5)ex=9.;if(ex<.70&&y<2.25)c=")
# the mall is unpacked in small steps and its walls go up in portions; a material asks the chip its questions before it is first seen
_K("for(const o of L)if(o.isMesh){await aFrame();toChip([o])}","for(const o of L)if(o.isMesh){await aFrame();toChip([o]);while(CHIP.q.length){await aFrame();portion()}}")
_K("if(CHIP.q.length){if(!jobs.length)portion();return}if(++SOW.n%12","if(CURT.on&&CURT.on<3&&++SOW.n%6===0)askAll();if(CHIP.q.length){if(!jobs.length)portion();return}if(++SOW.n%12")
_K("if(sowPic()){SOW.hot=1;return}","if(askAll()){SOW.hot=1;return}if(sowPic()){SOW.hot=1;return}")
# each first question waits for everything the chip has been given, so all the new materials ask together, and those of the opening ask behind the loading screen
_K("function sow(){","function askAll(){let n=0;for(const p of ren.info.programs)if(!p.sown){if(p.isReady&&!p.isReady())continue;p.sown=1;n++;try{p.getUniforms();p.getAttributes()}catch(e){}}return n}function sow(){")
_K("DLN.open=true;$('intro')","askAll();DLN.open=true;$('intro')")
