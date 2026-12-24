from t2 import *
with sync_playwright() as p:
    b,pg=page(p,412,800,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(8)");k=[]
    pg.evaluate(STEP,[70,0]);shot(pg,'jm');k.append('jm')
    pg.evaluate("__g.auto(true);__g.go(0,true)");pg.evaluate(STEP,[240,0])
    for d in(90,330,520,900,1300):
        while pg.evaluate(STEP,[2,0])[2]<d:pass
        shot(pg,f'j{d}');k.append(f'j{d}')
    pg.evaluate("__g.p.un=12");pg.evaluate(STEP,[40,0]);shot(pg,'ju');k.append('ju')
    pg.evaluate("__g.p.wipe()");pg.evaluate(STEP,[20,0]);shot(pg,'jc');k.append('jc')
    sheet(k,4,'/home/claude/v2/jr.jpg',1)
