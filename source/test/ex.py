from cl import *
import sys
# expression sheet: ex.py "0:cocky,laugh;5:snarl,wink"
with sync_playwright() as p:
    b,pg=page(p,400,400,False,1.2);pg.add_style_tag(content='.scr{display:none!important}');k=[];n=0
    for part in sys.argv[1].split(';'):
        i,es=part.split(':');i=int(i);es=es.split(',')
        pg.evaluate("i=>{if(__g.p.c.id!=__g.CAST[i].id)__g.choose(i)}",i)
        for e in es:
            pg.evaluate("e=>{const b=__g.p.look.body;b._f=b._f||b.face;b.face=()=>b._f.call(b,e)}",e)
            pg.evaluate(CL,[i,'head',float(sys.argv[2]) if len(sys.argv)>2 else .0]);pg.evaluate("()=>{const m=__g.RP.camera;m.fov=14;m.updateProjectionMatrix()}");shot(pg,f'x{n}');k.append(f'x{n}');n+=1
    sheet(k,4,'/home/claude/v2/ex.jpg',.9)
