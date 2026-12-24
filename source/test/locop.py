from t2 import *
with sync_playwright() as p:
    b,pg=page(p,400,800,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(7);__g.auto(true)");pg.evaluate("__g.go(7,true)");pg.evaluate(STEP,[240,0]);k=[]
    for d in(530,600,1500,3700):
        while pg.evaluate(STEP,[2,0])[2]<d:pass
        shot(pg,f'p{d}');k.append(f'p{d}')
    while pg.evaluate(STEP,[5,0])[0]=='run':pass
    for i in range(9):pg.evaluate(STEP,[30,0]);shot(pg,f'pf{i}');k.append(f'pf{i}')
    sheet(k,5,'/home/claude/v2/mp.jpg',1)
