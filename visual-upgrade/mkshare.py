import sys; sys.path.insert(0,'/home/claude/gt'); import shot5
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h,k,out,ui,s in[(1200,630,'s','share',0,1),(390,844,'n','sn',1,2),(1280,720,'s','sw',1,1)]:
        g=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=s).new_page()
        g.route('**/*',lambda r:r.abort() if r.request.url.endswith('app.js') else shot5.route(r));g.goto('http://t.test/?sky='+k);g.wait_for_timeout(500)
        g.evaluate("(ui)=>{const I=document.getElementById('intro');I.style.setProperty('--p',1);document.getElementById('load').hidden=true;document.getElementById('go').hidden=!ui;document.getElementById('iin').hidden=true;if(!ui){document.getElementById('ov').style.cssText='--c:62vw;--y:43vh;--f:29vw;--t0:3vh';document.getElementById('otop').style.display='none';document.getElementById('oink').style.top='64%';const q=document.createElement('div');q.textContent='סיור בתלת-ממד';q.style.cssText='position:absolute;left:0;right:0;bottom:34px;text-align:center;font:700 58px Rubik;color:#ffd45c;z-index:9;text-shadow:0 2px 16px #0a1222';I.append(q)}}",ui);g.wait_for_timeout(1700);g.screenshot(path=f'/tmp/oi/{out}.png')
    b.close()
Image.open('/tmp/oi/share.png').convert('RGB').save('/home/claude/gt/pages/share10.jpg',quality=88)
Image.open('/tmp/oi/sn.png').convert('RGB').save('/home/claude/gt/pages/app/real/shot_n.webp',quality=78)
Image.open('/tmp/oi/sw.png').convert('RGB').save('/home/claude/gt/pages/app/real/shot_w.webp',quality=78)
