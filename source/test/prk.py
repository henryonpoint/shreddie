from t2 import *
with sync_playwright() as p:
    b,pg=page(p,400,800,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(0);__g.auto(true)");pg.evaluate("__g.go(6,true)");pg.evaluate(STEP,[60,0]);k=[]
    T="(()=>[document.getElementById('lt1').textContent,[...document.querySelectorAll('#ldt i')].map(b=>+b.classList.contains('on')).join(''),__g.riv.length])()"
    for d in(60,330,640,900,1410,1790,2130,2440,2720):
        n=0
        while pg.evaluate(STEP,[2,0])[2]<d and n<900:n+=1
        shot(pg,f'k{d}');k.append(f'k{d}');print(d,pg.evaluate(STEP,[1,0]),pg.evaluate(T))
    for i in range(400):
        r=pg.evaluate(STEP,[4,0])
        if r[2]<500:break
    print('lap',r,pg.evaluate(T));pg.evaluate(STEP,[30,0]);shot(pg,'kl');k.append('kl')
    pg.evaluate(STEP,[400,0]);q=pg.evaluate("[__g.p.d,__g.p.score]");pg.locator('#rty').tap();print('retry',q,pg.evaluate("[__g.p.d,__g.p.score,__g.p.v]"));pg.evaluate(STEP,[20,0]);shot(pg,'kr');k.append('kr')
    pg.evaluate("__g.R.info.autoReset=false;__g.R.info.reset();__g.render()");print(pg.evaluate("[__g.R.info.render.calls,__g.R.info.render.triangles]"))
    pg.evaluate("__g.menu();__g.go(0,true)");pg.wait_for_function("__g.lvl==0&&__g.st=='count'",timeout=90000);pg.evaluate(STEP,[300,0]);print('neon',pg.evaluate("[__g.riv.length,document.body.className,__g.p.d]"));shot(pg,'kn');k.append('kn');sheet(k,6,'/home/claude/v2/prk.jpg',.8)
