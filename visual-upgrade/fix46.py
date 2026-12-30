
# 4.6: looking round follows the finger; islands of the roundabouts carry whoever walks on them; the edge of the map
R("if(st.mode==='tour')look+=X;else st.yaw+=X;if(Y)st.pitch=lim(st.pitch+Y,","if(st.mode==='tour')look-=X;else st.yaw-=X;if(Y)st.pitch=lim(st.pitch-Y,")
R("const lift=(x,z)=>{","""const RBS=(CITY.rb||[]).map(([x,y,r])=>{const big=r>4.2,ri=r-(big?Math.min(1.7,r*.2):0);return[x,-y,r,ri,big?.75:.3]}),RNG=CITY.water?.ring;
const lift=(x,z)=>{for(const [a,b,r,ri,m] of RBS){const X=x-a,Z=z-b;if(X<r&&X>-r&&Z<r&&Z>-r){const d=Math.hypot(X,Z);if(d>=r)continue;if(d>ri)return .11;if(d>ri-.24)return .32;const t=d/(ri-.24);return .24+m*(1-t*t)}}
 if(RNG){const X=x-RNG[0],Z=z+RNG[1],d=Math.hypot(X,Z);if(d<RNG[2]+.16)return Math.max(0,H(RNG[0],-RNG[1])+.12+(d>RNG[2]?.16:d>RNG[2]-1.1?.03:d>RNG[2]-2.1?.05+.25*(RNG[2]-1.1-d):.1)-H(x,z))}
 """)
R("st.x=Math.max(X0,Math.min(X1,st.x));st.z=Math.max(-Y1,Math.min(-Y0,st.z));st.bob","{const m=drone?-40:0;st.x=Math.max(X0+45+m,Math.min(X1-150-m,st.x));st.z=Math.max(-Y1+400+m*4,Math.min(-Y0-110-m,st.z))}st.bob")
R("k=Math.min(1,900/l);return[lim(st.x+a[0]*k,X0,X1),lim(st.z+a[1]*k,-Y1,-Y0)]}","m=Math.max(260,st.h*2.6),k=Math.min(1,m/l);return[lim(st.x+a[0]*k,X0+45,X1-150),lim(st.z+a[1]*k,-Y1+400,-Y0-110),l>m*1.05]}")
R("const sh=on&&drone&&st.h<430&&!FOL&&!ORB;","const sh=on&&drone&&st.h<430&&!FOL&&!ORB&&!aimAt()[2];")
R("window.__t={AT:","window.__t={insideAt,lift,AIR:()=>AIR,feedAir,planes,AT:")
# the night sky: the stars of the photographed sky were smeared blocks; they are taken out and sharp ones are drawn
R("dy:{value:0}},vertexShader:'varying vec3 d;","dy:{value:0},nt:U.night},vertexShader:'varying vec3 d;")
R("uniform float g,g2,k,r1,r2,cl,fg,dy;void main(){","uniform float g,g2,k,r1,r2,cl,fg,dy,nt;vec3 calm(sampler2D t,vec2 u){vec2 e=2.2/vec2(textureSize(t,0));vec3 a=vec3(0.),lo=vec3(9.);for(int i=0;i<12;i++){float f=float(i)*2.4,r=sqrt(float(i)+.5);vec3 s=textureLod(t,u+vec2(cos(f),sin(f))*r*e,0.).rgb;a+=min(s,vec3(4.));lo=min(lo,s);}return min(a/12.,lo*1.6+.004);}float star(vec3 v,float pw){vec3 a=abs(v);vec2 p;float o;if(a.x>a.y&&a.x>a.z){p=v.yz/a.x;o=v.x>0.?1.:2.;}else if(a.y>a.z){p=v.xz/a.y;o=3.;}else{p=v.xy/a.z;o=v.z>0.?4.:5.;}float s=0.;for(int i=0;i<2;i++){float n=i==0?26.:47.;vec2 q=p*n+o*17.,c=floor(q),f=fract(q)-.5;vec3 h=fract(sin(vec3(dot(c,vec2(127.1,311.7)),dot(c,vec2(269.5,183.3)),dot(c,vec2(419.2,371.9)))+o)*43758.5453);if(h.z>.9){float w=min(pw*n*1.25,.2),dd=length(f-(h.xy-.5)*.7);s+=(1.-smoothstep(w*.35,w*1.25,dd))*(.25+.75*pow(fract(h.z*37.),3.))*(i==0?1.:.55);}}return s;}void main(){")
R("q=mix(q,b*1.02,(k>.001?k:0.)*.86*dy);}","q=mix(q,b*1.02,(k>.001?k:0.)*.86*dy);}{float pw_=length(fwidth(v));if(nt>.02){vec3 c=vec3(0.);if(k<.999)c+=calm(m,u+vec2(r1,0.))*g*(1.-k);if(k>.001)c+=calm(m2,u+vec2(r2,0.))*g2*k;float l=dot(c,vec3(.33));q=mix(q,c+vec3(.95,.97,1.)*star(v,pw_)*smoothstep(.03,.3,v.y)*(1.-smoothstep(.10,.45,l))*.55*nt,smoothstep(.02,.5,nt));}}")
R("mg.fillStyle='#eee9de';mg.fillRect(0,0,380,380)","mg.fillStyle='#8f8468';mg.fillRect(0,0,380,380)")
