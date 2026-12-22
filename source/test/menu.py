from t2 import *
with sync_playwright() as p:
    k=[]
    b,pg=page(p,390,760,True,1.2)
    for i in (0,1,4,5):
        pg.evaluate("i=>__g.choose(i)",i);pg.evaluate("()=>{for(let k=0;k<100;k++)__g.frame(1/60)}");shot(pg,f'm{i}');k.append(f'm{i}')
    sheet(k,4,'/home/claude/v2/menu.jpg',.8);b.close()
    b,pg=page(p,1100,620,False,1);k=[]
    for i in (1,5):
        pg.evaluate("i=>__g.choose(i)",i);pg.evaluate("()=>{for(let k=0;k<100;k++)__g.frame(1/60)}");shot(pg,f'l{i}');k.append(f'l{i}')
    sheet(k,2,'/home/claude/v2/menul.jpg',.8)
