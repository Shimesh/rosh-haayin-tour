# the street cars, second cut (vu_src/cars2.py): openings cut in the shape, spoked wheels, a proper nose. LITE keeps the light files it had.
_K("fetch('real/cars.bin')","fetch(LITE?'real/cars.bin':'real/cars2.bin')")
_K(":['real/cars_c.webp','real/cars_k.webp'])",":['real/cars2_c.webp','real/cars2_k.webp'])")
_K("fetch('real/cars_far.bin')","fetch('real/cars2_far.bin')")
_K("fetch('real/cars_sky.bin')","fetch('real/cars2_sky.bin')")
_K(".load('real/cars_shadow.png')",".load('real/cars2_shadow.png')")
_K(".load('real/cars_h.webp')",".load('real/cars2_h.webp')")
# wet ground: a ray that meets the ground it left is no reflection (it drew fine stripes over near paving)
_K("vec3 yh=p+r*hi;float er=","vec3 hv=VP(t)-p;if(dot(hv,(vec4(0.,1.,0.,0.)*vi).xyz)<.05+.012*length(hv)){q*=1.28;continue;}vec3 yh=p+r*hi;float er=")
# bonnets and roofs are not wet ground
_K("s.uniforms.hH=HERO.car;","s.uniforms.hH=HERO.car;s.uniforms.sM=HERO.am;")
_K("s.fragmentShader='uniform sampler2D hH;varying float vHe;\\n'+s.fragmentShader.replace(","s.fragmentShader='uniform float sM;uniform sampler2D hH;varying float vHe;\\n'+s.fragmentShader.replace('#include <opaque_fragment>','#include <opaque_fragment>\\nif(sM>.5)gl_FragColor.a=.4;').replace(")
# the half-size shade pass read the depth between two pixels and placed the point half a pixel away: horizontal stripes on the ground at your feet
_K("vec3 P(vec2 c){vec4 v=ip*","vec3 P(vec2 c){vec2 S=vec2(textureSize(d,0));c=(floor(c*S+.01)+.5)/S;vec4 v=ip*")
