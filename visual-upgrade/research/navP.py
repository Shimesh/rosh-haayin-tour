import sys,json; sys.path.insert(0,'/home/claude/gt'); import shot5
from playwright.sync_api import sync_playwright
P=dict(x=1845,y=-1300,z=40,tx=1000,ty=-1492,th=26,fov=30);P.update(json.loads(sys.argv[2]) if len(sys.argv)>2 else {})
W,H=map(int,sys.argv[1].split('x'));V={'d':10.5,'s':16.72,'n':19.5}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    g=b.new_context(viewport=dict(width=W,height=H)).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]))
    g.route('**/*',shot5.route);g.add_init_script('window.__hold=1');g.goto('http://t.test/');g.wait_for_selector('#go:not([hidden])',timeout=280000)
    g.evaluate("""async(P)=>{const s=document.createElement('style');s.textContent='body>*:not(#gl){display:none!important}#gl{filter:none!important}';document.head.append(s);const T=__t,w=ms=>new Promise(r=>setTimeout(r,ms));T.begin('walk');T.setDrone(true);
      T.st.x=1300;T.st.z=1420;T.st.h=120;T.st.y=120;for(let i=0;i<1500;i++){T.plan();T.work(200);if(!T.busy())break;await w(5)}
      const SK=T.scene.children.find(o=>o.renderOrder===-200),m0=SK.material,mk=c=>new T.THREE.MeshBasicMaterial({color:c,side:2,depthWrite:false,depthTest:false,fog:false}),K=mk(0),Wm=mk(0xffffff);
      window.R=(hr,mode)=>{T.setTime(hr);T.U.wet.value=0;T.st.x=P.x;T.st.z=-P.y;T.nearTrees();T.nearCars();T.cam.fov=mode==='sky'?62:P.fov;T.cam.near=1;T.cam.updateProjectionMatrix();T.cam.position.set(P.x,T.H(P.x,-P.y)+P.z,-P.y);T.cam.lookAt(P.tx,T.H(P.tx,-P.ty)+P.th+(mode==='sky'?330:0),-P.ty);T.cam.updateMatrixWorld(true);
        SK.material=mode==='K'?K:mode==='W'?Wm:m0;const hid=[];for(const o of T.scene.children){if(o===SK||o.isLight)continue;const pt=o.isPoints||o.isSprite;if(o.visible&&(mode==='sky'?!pt:mode!=='n'&&pt&&o.renderOrder<-50)){o.visible=false;hid.push(o)}}
        T.ren.shadowMap.needsUpdate=true;T.draw();for(const o of hid)o.visible=true;SK.material=m0}}""",P)
    for k in (sys.argv[3] if len(sys.argv)>3 else 'dsn'):
        for m in ('n','K','W','sky'):
            g.evaluate("([h,m])=>R(h,m)",[V[k],m]);g.screenshot(path=f'/tmp/po/{k}_{m}.png')
        print(k,flush=True)
    print(E);b.close()
