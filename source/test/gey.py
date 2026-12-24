from t2 import *
with sync_playwright() as p:
    b,pg=page(p,420,760,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(4);__g.auto(true)");pg.evaluate("__g.go(7,true)");pg.evaluate(STEP,[240,0]);k=[]
    pg.evaluate("(()=>{const p=__g.p;p.reset(1560,8);p.mode='';p.v=38;__g.camReset()})()")
    for i in range(34):
        pg.evaluate("(()=>{const p=__g.p;if(p.d<1628)__g.setU(8)})()");r=pg.evaluate(STEP,[6,0]);print(r[2],pg.evaluate("[__g.p.air,+__g.p.vy.toFixed(1),+__g.p.airT.toFixed(2)]"))
        if r[2]>1600 and len(k)<8:shot(pg,f'g{i}');k.append(f'g{i}')
    sheet(k,4,'/home/claude/v2/gey.jpg',1)
