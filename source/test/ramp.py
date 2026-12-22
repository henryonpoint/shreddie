from strip import *
with sync_playwright() as p:
    b,pg=page(p,460,460,False,1.2);pg.add_style_tag(content='.scr{display:none!important}');k=[]
    pg.evaluate("__g.choose(0);__g.start()");pg.evaluate(STEP,[250,0])
    for j,(d,u) in enumerate([(245,-10),(762,3),(1652,0)]):
        pg.evaluate(TP,[d-26,u,38])
        for f in range(4):
            pg.evaluate(STEP,[9,0]);pg.evaluate(CAMJ,[1.1,4.2,1.0]);n=f'z{j}{f}';shot(pg,n);k.append(n)
    # rivals close
    pg.evaluate("__g.menu();__g.choose(1);__g.start()");pg.evaluate(STEP,[330,0]);
    for q in range(4):
        pg.evaluate(STEP,[40,0]);shot(pg,f'zz{q}');k.append(f'zz{q}')
    sheet(k,4,'/home/claude/v2/ramp.jpg',.9)
