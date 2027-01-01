import sys,json,base64; sys.path.insert(0,'/home/claude/gt'); import shot5
from playwright.sync_api import sync_playwright
import numpy as np
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    g=b.new_context(viewport=dict(width=500,height=400)).new_page(); g.on('pageerror',lambda e:print('PE',str(e)[:300]))
    g.route('**/*',shot5.route); g.add_init_script('window.__hold=1'); g.goto('http://t.test/'); g.wait_for_selector('#go:not([hidden])',timeout=120000)
    r=g.evaluate("""async()=>{const T=__t;for(let i=0;i<300&&!(T.T3[2]);i++)await new Promise(r=>setTimeout(r,100));T.setTime(12);Object.assign(T.WT_,{rain:0,cloud:0});T.draw();const THREE=await import('./three.module.min.js');
    const ren=T.ren,c=512,K=[0,1,2,3,4,5,6,7,8],rt=new THREE.WebGLRenderTarget(c,c,{samples:4}),s=new THREE.Scene,o=new THREE.OrthographicCamera(-1,1,1,-1,.1,90);s.add(new THREE.HemisphereLight(0xffffff,0xb4b4a8,15.6));const d=new THREE.DirectionalLight(0xffffff,5);d.position.set(1,3,2);s.add(d);
    const tm=ren.toneMapping;ren.toneMapping=THREE.NoToneMapping;ren.setClearColor(0,0);ren.shadowMap.autoUpdate=false;const out=[];
    for(const k of K){const P=T.pool[T.T3[k][0]],M=P.map((m,i)=>new THREE.Mesh(m.geometry,new THREE.MeshStandardMaterial({map:m.material.map,color:i?m.material.color:m.material.color.clone().multiply(new THREE.Color(.62,.72,.62)),vertexColors:true,alphaTest:i?0:.3,side:THREE.DoubleSide,roughness:1})));s.add(...M);
     for(let v=0;v<4;v++){const e=v*Math.PI/6,w=T.WID[k]/2,h=T.HGT[k],hh=(h*Math.cos(e)+T.WID[k]*Math.sin(e))/2;Object.assign(o,{left:-w,right:w,top:hh,bottom:-hh});o.up.set(0,v===3?0:1,v===3?-1:0);o.position.set(0,h/2+Math.sin(e)*40,Math.cos(e)*40);o.lookAt(0,h/2,0);o.updateProjectionMatrix();ren.setRenderTarget(rt);ren.clear();ren.render(s,o);const b=new Uint8Array(c*c*4);ren.readRenderTargetPixels(rt,0,0,c,c,b);let q='';for(let i=0;i<b.length;i+=8192)q+=String.fromCharCode(...b.subarray(i,i+8192));out.push(btoa(q))}s.remove(...M)}
    ren.setRenderTarget(null);ren.toneMapping=tm;return out}""")
    b.close()
from scipy.ndimage import distance_transform_edt
A=np.zeros((2048,2304,3),np.uint8);old=None
for n,q in enumerate(r):
    a=np.frombuffer(base64.b64decode(q),np.uint8).reshape(512,512,4).astype(np.float32);k,v=divmod(n,4)
    al=a[...,3:]/255;pm=a[...,:3]  # premultiplied by coverage after the resolve
    al=al.reshape(256,2,256,2,1).mean((1,3));pm=pm.reshape(256,2,256,2,3).mean((1,3));rgb=pm/np.maximum(al,.02)
    m=al[...,0]>.45;ix=distance_transform_edt(~m,return_distances=False,return_indices=True);f=rgb[ix[0],ix[1]]
    al=al[...,0].copy();al=np.clip(al*1.25,0,1);al[:,0]=al[:,-1]=0;al[-1]=0
    if v: al[0]=0
    A[v*256:v*256+256,k*256:k*256+256]=np.clip(f,0,255);A[1024+v*256:1024+v*256+256,k*256:k*256+256]=(al*255)[...,None]
    if v==0: print(k,rgb[m].mean(0).round(),m.mean().round(3))
np.save('/tmp/imp.npy',A);Image.fromarray(A).save('/home/claude/gt/vu_assets/real/imp3.webp',quality=90,method=6);v=(np.clip(A[:1024]/255.,0,1)**(1/2.2)*255).astype(np.uint8);v=np.where(A[1024:]>110,v,200);Image.fromarray(v[::-1].astype(np.uint8)).save('/tmp/h.jpg')
