import sys,subprocess,os,mimetypes
from playwright.sync_api import sync_playwright
A='/home/claude/gt/pages/app/';F='/home/claude/gt/film/';D=32.5
def rt(r):
    u=r.request.url.split('t.test/')[-1].split('?')[0];p=F+u[5:] if u.startswith('film/') else F+'cut.html' if u=='' else A+u
    r.fulfill(body=open(p,'rb').read(),content_type=mimetypes.guess_type(p)[0] or 'font/woff2') if os.path.exists(p) else r.abort()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_context(viewport=dict(width=1080,height=1920)).new_page();g.on('pageerror',lambda e:print(e));g.route('http://t.test/**',rt);g.goto('http://t.test/');g.evaluate("()=>document.fonts.load('100px Kar').then(()=>Promise.all([document.fonts.load('700 50px Rubik','אa'),document.fonts.load('500 50px Rubik','אa')]))")
    if sys.argv[1:]:
        for i,t in enumerate(sys.argv[1:]): g.evaluate("t=>at(t)",float(t));g.screenshot(path=f'/tmp/fi/c{i}.jpg',type='jpeg',quality=90)
    else:
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',F+'cut.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(round(D*30)): g.evaluate("t=>at(t)",i/30);ff.stdin.write(g.screenshot(type='jpeg',quality=94))
        ff.stdin.close();ff.wait() or os.rename(F+'cut.tmp.mp4',F+'cut.mp4')
    b.close()
