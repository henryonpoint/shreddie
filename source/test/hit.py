from t2 import *
with sync_playwright() as p:
    b,pg=page(p,900,560,False,1);k=[]
    print(pg.evaluate("__g.snd.dbg"));pg.locator('#go').click();pg.wait_for_timeout(300);print('how shows',pg.evaluate("!document.getElementById('how').classList.contains('hide')"));shot(pg,'h_how');pg.locator('#howok').click();pg.wait_for_timeout(1500);print(pg.evaluate("[__g.st,__g.snd.dbg]"))
    pg.evaluate(STEP,[250,0]);shot(pg,'h_kb')
    # put a rival beside, press H
    for side in(1,-1):
        pg.evaluate("s=>{const p=__g.p,q=__g.riv[0];p.d=170;__g.setU(-s*1.5);p.v=36;p.air=false;p.crash=0;p.atkCd=0;p.inv=0;p.y=__g.ground(170,p.u,1e9);q.d=170.8;q.x=p.x+s*2.6;q.u=q.x-(p.x-p.u);q.v=36;q.air=false;q.crash=0;q.inv=0;q.y=__g.ground(q.d,q.u,1e9);q.H=p.H;__g.camReset()}",side);pg.evaluate(STEP,[6,0]);pg.keyboard.down('h')
        for f in range(6):
            pg.evaluate(STEP,[5,0]);n=f'h{side}{f}';shot(pg,n);k.append(n)
        pg.keyboard.up('h');print(side,pg.evaluate("[__g.p.kos,__g.riv[0].crash.toFixed(2),__g.p.names,__g.p.pot,__g.p.crash]"));pg.evaluate(STEP,[90,0])
    sheet(k,3,'/home/claude/v2/hit.jpg',.7)
    pg.evaluate("__g.auto(true)");kd=0
    while pg.evaluate(STEP,[60,0])[0]!='fin':pass
    print('run',pg.evaluate("[__g.p.score,__g.p.kos,__g.p.falls,__g.riv.map(r=>[r.c.id,Math.round(r.score),r.falls,r.kos])]"))
    t=time.time();pg.evaluate(STEP,[225,0]);print('to results',round(time.time()-t,2));pg.evaluate(STEP,[5,0]);shot(pg,'h_res');print(pg.evaluate("document.getElementById('stand').innerText.replace(/\\n+/g,' ')+' | '+document.getElementById('wr').textContent+' | '+document.getElementById('wt').textContent"))
