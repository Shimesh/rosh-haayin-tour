# films the tour itself: python3 film.py scene[,scene] [test]   -> clips/<scene>.mp4, or stills of the first, middle and last frame
import sys,json,subprocess,os,time; sys.path.insert(0,'/home/claude/gt'); import shot5
from playwright.sync_api import sync_playwright
shot5.S='/tmp/appsnap/'
W,H,FPS=1080,1920,30
S=open('/home/claude/gt/film/scenes.js').read()
names=sys.argv[1].split(',');test=len(sys.argv)>2
os.environ.setdefault('Z','1')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-sandbox'])
    g=b.new_context(viewport=dict(width=W,height=H)).new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)[:300]));g.on('console',lambda m:E.append(m.text[:200]) if m.type=='error' and 'ERR_' not in m.text and 'Failed to load' not in m.text else None)
    g.route('**/*',shot5.route);g.add_init_script('window.__hold=1');g.goto('http://t.test/');g.wait_for_selector('#go:not([hidden])',timeout=280000)
    g.evaluate("async()=>{"+S+"}")
    for n in names:
        t0=time.time();d=g.evaluate("n=>FILM.setup(n)",n);N=round(d*FPS)
        fr=[0,N//2,N-1] if test else range(N)
        ff=None if test else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',str(FPS),'-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),f'/home/claude/gt/film/clips/{n}.tmp.mp4'],stdin=subprocess.PIPE)
        for k,i in enumerate(fr):
            if test and i: g.evaluate("([a,b])=>FILM.skip(a,b)",[fr[k-1],i])
            g.evaluate("i=>FILM.frame(i)",i);J=g.screenshot(type='jpeg',quality=92)
            if test: open(f'/tmp/fi/{n}_{k}.jpg','wb').write(J)
            else: ff.stdin.write(J)
        if ff: ff.stdin.close();r=ff.wait();r or os.rename(f'/home/claude/gt/film/clips/{n}.tmp.mp4',f'/home/claude/gt/film/clips/{n}.mp4')
        print(n,N,round(time.time()-t0,1),'s',E[:3],flush=True)
    b.close()
