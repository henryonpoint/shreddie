from t2 import *
url=sys.argv[1] if len(sys.argv)>1 else ''
if url:
    import t2;from pv import route as rt0
    def rt(r):
        if r.request.url in('http://g/','http://g/index.html'):return r.fulfill(path=url,content_type='text/html')
        return rt0(r)
    t2.route=rt
with sync_playwright() as p:
    b,pg=page(p,390,760,True,1);pg.evaluate("localStorage.setItem('steep_how1','1')");cd=pg.context.new_cdp_session(pg);P=lambda t,x:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':x})
    def tap(x,y,dx,dy):
        P('touchStart',[{'x':x,'y':y}])
        for k in(.4,.8,1):P('touchMove',[{'x':x+dx*k,'y':y+dy*k}])
        P('touchEnd',[]);pg.wait_for_timeout(60)
    for sl in(0,4,10,18,26):
        ok=0;n=0
        for i in(3,1,6,0,5,2,4,0):
            bb=pg.locator('#chips button').nth(i).bounding_box();tap(bb['x']+bb['width']/2,bb['y']+bb['height']/2,sl*.8,-sl*.6);n+=1;ok+=pg.evaluate("[...document.querySelectorAll('#chips button')].findIndex(b=>b.getAttribute('aria-pressed')=='true')")==i
        print('finger slides',sl,'px:',ok,'of',n)
    if url:sys.exit()
    shot(pg,'fr');k=['fr']
    def t(sel,n=0,dx=6):
        bb=pg.locator(sel).nth(n).bounding_box();tap(bb['x']+bb['width']/2,bb['y']+bb['height']/2,dx,4);pg.wait_for_timeout(700)
    vis="['menu','lvls','hud','res','pau'].filter(i=>!document.getElementById(i).classList.contains('hide')).join()+' '+__g.st+' lvl'+__g.lvl+' '+document.getElementById('lvn').textContent"
    t('#lv');print('open',pg.evaluate(vis));t('#cards button',3);print('pick',pg.evaluate(vis));shot(pg,'fr2');k.append('fr2')
    t('#lv');t('#lback');print('back',pg.evaluate(vis))
    t('#go');pg.wait_for_function("__g.st=='count'",timeout=90000);print('go',pg.evaluate(vis));pg.evaluate(STEP,[260,0]);bb=pg.locator('#bh').bounding_box();P('touchStart',[{'x':bb['x']+30,'y':bb['y']+30}]);pg.evaluate(STEP,[4,0]);print('touch hit swings',pg.evaluate('__g.p.atk'));P('touchEnd',[]);shot(pg,'tch');pg.evaluate("__g.auto(true)");pg.evaluate(STEP,[300,0]);t('#pz');print('pause',pg.evaluate(vis));t('#resume');print('resume',pg.evaluate(vis))
    while pg.evaluate(STEP,[60,0])[0]!='fin':pass
    pg.evaluate(STEP,[280,0]);t('#mtn');print('new mtn',pg.evaluate(vis));t('#cards button',3);print('rides',pg.evaluate(vis));t('#pz');pg.evaluate(STEP,[250,0]);t('#pz');t('#quit');print('quit',pg.evaluate(vis))
    pg.set_viewport_size({'width':375,'height':600});pg.wait_for_timeout(200);pg.evaluate(STEP,[3,0]);shot(pg,'fr3');pg.set_viewport_size({'width':780,'height':360});pg.wait_for_timeout(200);pg.evaluate(STEP,[3,0]);shot(pg,'fr4');pg.set_viewport_size({'width':1280,'height':720});pg.wait_for_timeout(200);pg.evaluate(STEP,[3,0]);shot(pg,'fr5')
    from PIL import Image
    f=lambda n:Image.open(f'/home/claude/v2/s_{n}.jpg');W=Image.new('RGB',(1960,770));x=0
    for n in('fr','fr2','fr3'):W.paste(f(n),(x,0));x+=395
    W.paste(f('fr4'),(1180,0));W.paste(f('fr5').resize((710,400)),(1180,368));W.save('/home/claude/v2/fr.jpg',quality=88)
