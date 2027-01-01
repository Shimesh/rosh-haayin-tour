import sys,json,os
from playwright.sync_api import sync_playwright
import cv2,numpy as np
W,H=int(os.environ.get('W',1200)),int(os.environ.get('H',760)); T='/home/claude/gt/node_modules/three/build/'; MT={'js':'text/javascript','html':'text/html','bin':'application/octet-stream','webp':'image/webp'}
def route(r):
    u=r.request.url
    if u.startswith('http://t.test/'):
        n=u[14:].split('?')[0] or 'i.html'
        if n=='i.html': return r.fulfill(body='<!doctype html><meta charset=utf8><body style="margin:0">',content_type='text/html')
        p='t/web/hall.js' if n=='hall.js' else T+n if n.startswith('three') else 't/web/'+n
        return r.fulfill(path=p,content_type=MT.get(n.split('.')[-1],'application/octet-stream')) if os.path.exists(p) else r.abort()
    return r.abort()
J=json.loads(sys.argv[1])   # [name, js]
with sync_playwright() as p:
    p_=0;b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    g=b.new_page(viewport=dict(width=W,height=H)); g.on('console',lambda m:print('C',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); g.on('pageerror',lambda e:print('E',e,(e.stack or '')[:500]))
    g.route('**/*',route); g.add_init_script('window.__hold=1'); g.goto('http://t.test/')
    g.evaluate("async w=>{const THREE=await import('/three.module.min.js');const m=await import('/hall.js');window.A=await m.openHall({THREE,base:'/',weak:w,touch:false,v:'symph'});}",bool(int(os.environ.get('WEAK','0'))))
    g.set_default_timeout(600000)
    for n,js in J:
        t=g.evaluate("async js=>{const t=performance.now();const r=eval(js);A.frame(.05);const u=document.querySelector('#hall canvas').toDataURL('image/jpeg',.93);return [u,r,Math.round(performance.now()-t),A.ren.info.render.triangles]}",js); print(n,t[1:]); open(f'/tmp/h_{n}.png','wb').write(__import__('base64').b64decode(t[0].split(',')[1]))
    b.close()
I=[cv2.imread(f'/tmp/h_{n}.png') for n,_ in J]
while len(I)%2 and len(I)>1: I.append(I[0]*0)
cv2.imwrite('/tmp/h.png',np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]) if len(I)>1 else I[0])
