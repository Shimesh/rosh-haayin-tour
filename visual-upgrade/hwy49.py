R("EXP=null;\n","EXP=null,HWY=null,HWL=null,HWP=null;\n")
R("const dk=deckAt(x,z);if(dk!==null)return","const hw=HWY?.at(x,z,st.g??H(x,z));if(hw!=null)return hw-H(x,z);const dk=deckAt(x,z);if(dk!==null)return")
R("if(!drone&&WHOY.y<-1e8&&EXP?.LT.hit(x,z))return true;","if(!drone&&HWY?.hit(x,z,WHOY.y>-1e8?WHOY.y:st.g??H(x,z)))return true;if(!drone&&WHOY.y<-1e8&&EXP?.LT.hit(x,z))return true;")
R("WHOY=WHO;","WHOY=WHO;\n"+open('src2/hwy49.js').read())
R(" EXP?.step(dt);SHW"," HWY?.step(Math.min(dt,.1));EXP?.step(dt);SHW")
# cars of the city on a deck stand on the deck
R("return(M,x,z,a,s=1,dy=0,sw=s)=>{n.set(...Nor(x,z));","return(M,x,z,a,s=1,dy=0,sw=s)=>{const up=UPC?HWY?.at(x,z,1e4):null;if(up!=null)n.set(0,1,0);else n.set(...Nor(x,z));")
R("setPosition(x,H(x,z)+dy,z)}})();","setPosition(x,(up??H(x,z))+dy,z)}})();let UPC=false;")
R(" lie(M4a,c.x,c.z,c.a);m[lo]"," UPC=c.e.up;lie(M4a,c.x,c.z,c.a);UPC=false;m[lo]") if s.count(" lie(M4a,c.x,c.z,c.a);m[lo]")==1 else R(";lie(M4a,c.x,c.z,c.a);m[lo]",";UPC=c.e.up;lie(M4a,c.x,c.z,c.a);UPC=false;m[lo]")
R("moving.b.setMatrixAt(b++,lie(M4a,c.x,c.z,c.a,ln*1.16,.03,c.k===4?3.1:2.3))","{UPC=c.e.up;moving.b.setMatrixAt(b++,lie(M4a,c.x,c.z,c.a,ln*1.16,.03,c.k===4?3.1:2.3));UPC=false}")
R("for(const i of CITY.nb||[])EDGE[i].nb=1;","for(const i of CITY.nb||[])EDGE[i].nb=1;for(const i of CITY.up||[])EDGE[i].up=1;")
R("window.__t={","window.__t={HWY,")
# no rain and no snow under a roof
R("o.visible=k>.02&&st.mode!=='intro';","o.visible=k>.02&&st.mode!=='intro'&&!(!drone&&(EXP?.in||EXP?.S.lt||PLC?.inside?.()||HWY?.inM(st.x,st.z)&&(st.g??0)<HWY.top(st.x,st.z)-3));")
