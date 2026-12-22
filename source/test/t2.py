import sys,time
from playwright.sync_api import sync_playwright
from pv import route as rt0
def route(r):
    if r.request.url in('http://g/','http://g/index.html'):return r.fulfill(path='/home/claude/v2/index.html',content_type='text/html')
    return rt0(r)
def page(p,w=412,h=800,touch=True,dpr=1.5):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=dpr);pg=c.new_page()
    pg.on('console',lambda m:print('C',m.text[:900]) if m.type in('error','warning') and 'GL Driver' not in m.text and 'ERR_FAILED' not in m.text else 0);pg.on('pageerror',lambda e:print('ERR',e.stack[:700]))
    pg.route('**/*',route);pg.add_init_script('window.__stop=1');pg.goto('http://g/');t=time.time()
    try:pg.wait_for_function('window.__ok',timeout=150000)
    except Exception as e:print('NOLOAD',pg.evaluate("document.getElementById('lt')?.textContent"));raise
    print('load',round(time.time()-t,1));pg.wait_for_timeout(500);return b,pg
STEP='''([n,dt])=>{for(let i=0;i<n;i++)__g.frame(dt||1/60);return [__g.st,__g.t.toFixed(1),__g.p.d|0,__g.p.v|0,__g.p.score,__g.p.let,__g.p.falls]}'''
def shot(pg,n):pg.evaluate('__g.render()');pg.screenshot(path=f'/home/claude/v2/s_{n}.jpg',type='jpeg',quality=85)
def sheet(k,n,out,sc=1):
    from PIL import Image
    im=[Image.open(f'/home/claude/v2/s_{x}.jpg') for x in k];w,h=im[0].size;w,h=int(w*sc),int(h*sc);W=Image.new('RGB',(w*n,h*-(-len(k)//n)))
    for i,x in enumerate(im):W.paste(x.resize((w,h)),((i%n)*w,(i//n)*h))
    W.save(out,quality=86)
if __name__=='__main__':
  with sync_playwright() as p:
    b,pg=page(p);pg.evaluate("__g.choose(0)");pg.evaluate(STEP,[60,0]);shot(pg,'m');pg.evaluate("__g.auto(true);__g.start()");pg.evaluate(STEP,[40,0]);shot(pg,'i');k=['m','i']
    for d in(110,330):
        while pg.evaluate(STEP,[4,0])[2]<d:pass
        shot(pg,str(d));k.append(str(d))
    pg.evaluate("__g.R.info.autoReset=false;__g.R.info.reset();__g.render()");print(pg.evaluate("[__g.R.info.render.calls,__g.R.info.render.triangles]"));sheet(k,4,'/home/claude/v2/sheet.jpg',.75)
