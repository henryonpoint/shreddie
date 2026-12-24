from t2 import *
# rider's eye views, mid run
with sync_playwright() as p:
    b,pg=page(p,900,560,False,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(0);__g.auto(true)");pg.evaluate("__g.go(7,true)");pg.evaluate(STEP,[240,0]);k=[]
    for d in map(int,sys.argv[2:]):
        while pg.evaluate(STEP,[2,0])[2]<d:pass
        shot(pg,f'a{d}');k.append(f'a{d}')
    sheet(k,2,f'/home/claude/v2/{sys.argv[1]}.jpg',1)
