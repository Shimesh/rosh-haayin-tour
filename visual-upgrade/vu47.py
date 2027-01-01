# 10.3: the lamps of the whole city light what stands around them (until now only in Givat Tal), calmer whites by day
_K("if(!lamps){lamps=[];for(const T of TILES.values())for(const [x,y,,b] of T.D?.l||[]){const X=T.i*S+x/10,Z=-T.j*S-y/10;if(TRY.at(X,Z))lamps.push([X,H(X,Z)+(b===2?3.6:6.1),Z])}lamps.push(...MKT.lamps())}","{lamps=[];const cx=cam.position.x,cz=cam.position.z;for(const T of TILES.values()){if(!T.D?.l||T.d>S)continue;for(const [x,y,r_,b] of T.D.l){const X=T.i*S+x/10,Z=-T.j*S-y/10;if(Math.abs(X-cx)>62||Math.abs(Z-cz)>62)continue;const a=b===2?0:1.2,q=r_/100;lamps.push([X+Math.cos(q)*a,H(X,Z)+(b===2?3.6:6.1),Z-Math.sin(q)*a])}}for(const l of MKT.lamps())if(Math.abs(l[0]-cx)<62&&Math.abs(l[2]-cz)<62)lamps.push(l)}")
_K("reflectedLight.indirectDiffuse*=1.+hLn*.55*heroS(wp.xz);","reflectedLight.indirectDiffuse*=1.+hLn*.45;")
_K("pass(k.pre,k.rt,k.mip[0],ren.toneMappingExposure*.62)","pass(k.pre,k.rt,k.mip[0],ren.toneMappingExposure*(.62-.24*(1-U.night.value)))")
_K("window.__t={building,","window.__t={HERO,ZOH,building,")
# the painted pool stays only where the real light does not reach
_K("depthWrite:false,fog:false,polygonOffset:true,polygonOffsetFactor:-2}),mHead=","depthWrite:false,fog:false,polygonOffset:true,polygonOffsetFactor:-2,onBeforeCompile:s=>{if(HERO.on)s.fragmentShader=s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\\n diffuseColor.rgb*=smoothstep(24.,48.,1./gl_FragCoord.w);')}}),mHead=")
# after dark the surfaces around the walker know the lamps, in every neighbourhood
_K("if(far&&hd&&Math.hypot(","if(far&&HERO.ln.value>0&&Math.hypot(pV.x-cam.position.x,pV.z-cam.position.z)<r+44)far=false;if(far&&hd&&Math.hypot(")
# leaves against the sun keep their green
_K("(bk*.09+th*.13)*.8;}","(bk*.085+th*.055)*.8;}")
_K("window.__t={HERO,","window.__t={alive,HERO,")
# the kerb of a road on a bridge does not lie on the ground under the bridge
_K("if(ty===2){W(.022,'#b3afa4');continue}","{const bx=(x+X)/2,bz=(y+Y)/2,bh=HWY?.at(bx,bz,1e9);if(bh!=null&&bh>H(bx,bz)+2.4)continue}if(ty===2){W(.022,'#b3afa4');continue}")
_K("mixn(1.0,1.35,cw)*(1+w.fog)","mixn(1.0,1.35,cw)*(1+w.fog*w.fog*11)")
_K("*(1-cl*.9)*(1-w.fog*.6)","*(1-cl*.96)*(1-w.fog*.6)")
