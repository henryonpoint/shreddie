from t2 import *
with sync_playwright() as p:
    for tag,w,h,t in(('ph',390,760,True),('ld',780,360,True),('dk',1280,720,False)):
        b,pg=page(p,w,h,t,1);tap=(lambda q:q.tap()) if t else (lambda q:q.click())
        pg.evaluate("localStorage.setItem('steep_best_japan','{\"Shredder\":864810}')")
        tap(pg.locator('#go'));pg.wait_for_timeout(300);shot(pg,'pk_'+tag);print(tag,pg.evaluate("[...document.querySelectorAll('#cards b')].map(e=>e.textContent)"))
        if tag=='ph':
            tap(pg.locator('#lback'));print('back',pg.evaluate("document.getElementById('lvls').classList.contains('hide')"));tap(pg.locator('#go'))
            pg.evaluate("window.__pl=0");tap(pg.locator('#cards button').nth(1));pg.wait_for_timeout(1200);pg.screenshot(path='/home/claude/v2/s_pk_fly.jpg',type='jpeg');pg.wait_for_function("__g.lvl==1&&__g.st=='count'",timeout=90000)
            pg.evaluate("__g.auto(true)");print(pg.evaluate(STEP,[300,0]));shot(pg,'pk_run')
            while pg.evaluate(STEP,[60,0])[0]!='fin':pass
            pg.evaluate(STEP,[280,0]);shot(pg,'pk_res');tap(pg.locator('#mtn'));pg.wait_for_timeout(200);print('mtn',pg.evaluate("[__g.st,document.getElementById('lvls').classList.contains('hide')]"))
            tap(pg.locator('#cards button').nth(1));print('same level restarts',pg.evaluate("__g.st"))
        b.close()
