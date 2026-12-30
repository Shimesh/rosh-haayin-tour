# 7.0: glass lost its size and its light when the city was packed (5.4): lit windows, curtains and shop fronts at night come back
_K("T[v*4+2]=t[kp[v]*3+2]","T[v*4+2]=Math.round(t[kp[v]*3+2]*(m.userData.lit?100:1))")
_K("mGlass.onBeforeCompile=s=>{","mGlass.userData.tx=1;mGlass.userData.lit=1;mGlass.onBeforeCompile=s=>{")
_K("\\ngT=tx;gP=position;","\\ngT=tx/vec3(512.,512.,100.);gP=mat3(modelMatrix)*position;")
_K("cu*=step(ht,2.55);","cu*=step(ht,2.55)*(1.-step(.885,gT.z)*step(gT.z,.965));")
