from cl import *
import sys
with sync_playwright() as p:
    b,pg=page(p,560,560,False,1.3);pg.add_style_tag(content='.scr{display:none!important}');k=[];n=0
    for part in sys.argv[1].split(';'):
        i,es=part.split(':');i=int(i)
        pg.evaluate("i=>{if(__g.p.c.id!=__g.CAST[i].id)__g.choose(i)}",i)
        for e in es.split(','):
            pg.evaluate("e=>{const b=__g.p.look.body;b._f=b._f||b.face;b.face=()=>b._f.call(b,e)}",e)
            pg.evaluate(CL,[i,'head',float(sys.argv[2])]);pg.evaluate("()=>{const m=__g.RP.camera;m.fov=11.5;m.updateProjectionMatrix()}");shot(pg,f'y{n}');k.append(f'y{n}');n+=1
    sheet(k,3,'/home/claude/v2/ex2.jpg',.92)
