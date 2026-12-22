from t2 import *
# what a player sees: bot rides, portrait phone
i=int(sys.argv[1])
with sync_playwright() as p:
    b,pg=page(p,320,600,True,1);pg.add_style_tag(content='.scr{display:none!important}');k=[];pg.evaluate(f"__g.choose({sys.argv[2]});__g.auto(true)");pg.evaluate(f"__g.go({i},true)");L=pg.evaluate("__g.LEN")
    for q in range(12):
        d=L*(.03+q*.083)
        while True:
            r=pg.evaluate(STEP,[4,0])
            if r[2]>=d or r[0]=='fin':break
        if q==11:pg.evaluate(STEP,[240,0])
        n=f'r{i}{q}';shot(pg,n);k.append(n)
    sheet(k,6,f'/home/claude/v2/real{i}.jpg',1)
