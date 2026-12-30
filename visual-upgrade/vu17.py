# 8.1 the look of Tapuach street in the whole of Givat Tal: wall and paving with depth, openings cut into the walls, tile ends and gutters, fuller trees, lamps that light what is round them.
# The light computed in Blender stays where it was computed; elsewhere the sky map of the city serves.
_K("at(x,z){return this.on&&x>this.x0&&z>this.z0&&x<this.x0+this.s&&z<this.z0+this.s}};","g:[-230,-580,840,990],P:CITY.hoods.find(h=>h[0]==='גבעת טל')?.[3]||[],at(x,z){const g=this.g;if(!this.on||x<g[0]||z<g[1]||x>g[2]||z>g[3])return false;const P=this.P,y=-z;let c=false;for(let i=0,j=P.length-2;i<P.length;j=i,i+=2)if((P[i+1]>y)!==(P[j+1]>y)&&x<(P[j]-P[i])*(y-P[i+1])/(P[j+1]-P[i+1])+P[i])c=!c;return c||x>this.x0&&z>this.z0&&x<this.x0+this.s&&z<this.z0+this.s}};")
_K("float heroS(vec2 p){vec2 t=(p-vec2(-150.,140.))/140.,e=smoothstep(vec2(0.),vec2(.03),t)*smoothstep(vec2(0.),vec2(.03),1.-t);return e.x*e.y*hK;}","float heroS(vec2 p){vec2 e=smoothstep(vec2(0.),vec2(12.),p-vec2(-230.,-580.))*smoothstep(vec2(0.),vec2(12.),vec2(840.,990.)-p);return e.x*e.y*hK;}")
_K("indirectDiffuse*=1.+hLn*.55*heroW(wp.xz)","indirectDiffuse*=1.+hLn*.55*heroS(wp.xz)")
_K("{vec2 q=instanceMatrix[3].xz-vec2('+TRY.x0+'.,'+TRY.z0+'.);if(q.x>0.&&q.y>0.&&q.x<'+TRY.s+'.&&q.y<'+TRY.s+'.)","{vec2 q=instanceMatrix[3].xz-vec2('+TRY.g[0]+'.,'+TRY.g[1]+'.);if(q.x>0.&&q.y>0.&&q.x<'+(TRY.g[2]-TRY.g[0])+'.&&q.y<'+(TRY.g[3]-TRY.g[1])+'.)",3)
_K("cx=TRY.x0+TRY.s/2,cz=TRY.z0+TRY.s/2,hd=","cx=(TRY.g[0]+TRY.g[2])/2,cz=(TRY.g[1]+TRY.g[3])/2,hd=")
_K("const h=TRY.s/2+28,dx=Math.max(0,Math.abs(pV.x-cx)-h),dz=Math.max(0,Math.abs(pV.z-cz)-h);","const dx=Math.max(0,Math.abs(pV.x-cx)-(TRY.g[2]-TRY.g[0])/2-28),dz=Math.max(0,Math.abs(pV.z-cz)-(TRY.g[3]-TRY.g[1])/2-28);")
_K("TRY.at(x,z)&&z>198)k=e","TRY.at(x,z))k=e")
_K("cap=weak||touch?46:90","cap=weak||touch?130:200")
