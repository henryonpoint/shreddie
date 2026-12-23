from t2 import *
with sync_playwright() as p:
    b,pg=page(p,390,760,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');localStorage.setItem('steep_best_aspen','{\"Shredder\":944110}')");k=[]
    for i,(w,h) in enumerate([(390,760),(375,600),(780,360),(1280,720)]):
        pg.set_viewport_size({'width':w,'height':h});pg.evaluate("__g.menu()");pg.evaluate("document.getElementById('lv').onclick()");pg.wait_for_timeout(250);pg.screenshot(path=f'/home/claude/v2/s_pp{i}.jpg',type='jpeg')
        print(w,h,pg.evaluate("[...document.querySelectorAll('#cards button')].map(b=>{const r=b.getBoundingClientRect(),s=b.querySelector('span');return [Math.round(r.height),s.scrollHeight>s.clientHeight+1,r.bottom<=innerHeight]})"))
    pg.set_viewport_size({'width':390,'height':760});pg.locator('#cards button').nth(4).tap();pg.wait_for_timeout(300);print(pg.evaluate("document.getElementById('lvn').textContent"));pg.locator('#go').tap();pg.wait_for_timeout(900);pg.screenshot(path='/home/claude/v2/s_pp4.jpg',type='jpeg');pg.wait_for_function("__g.lvl==4&&__g.st=='count'",timeout=90000);print('riding aspen')
    from PIL import Image
    f=lambda n:Image.open(f'/home/claude/v2/s_pp{n}.jpg');W=Image.new('RGB',(1960,770));W.paste(f(0),(0,0));W.paste(f(1),(395,0));W.paste(f(4),(775,0));W.paste(f(2),(1172,0));W.paste(f(3).resize((710,400)),(1180,368));W.save('/home/claude/v2/pk5.jpg',quality=88)
