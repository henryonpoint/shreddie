from t2 import *
# python3 lv.py level out d,u,h,back,look,lu,lh ...
i=int(sys.argv[1]);out=sys.argv[2];pts=[list(map(float,a.split(','))) for a in sys.argv[3:]]
with sync_playwright() as p:
    b,pg=page(p,640,400,False,1);pg.add_style_tag(content='.scr{display:none!important}');k=[]
    t=time.time();pg.evaluate(f"__g.go({i},true)");print('switch',round(time.time()-t,1),pg.evaluate("[__g.lvl,__g.LEN,__g.RAMPS.length,__g.RAILS.length,__g.NAT.length,__g.WORLD.length]"))
    pg.evaluate(STEP,[3,0]);pg.evaluate("__g.riv.forEach(r=>r.look.root.visible=false);__g.p.look.root.visible=false")
    for a in pts:
        pg.evaluate("a=>{__g.vis(a[0]);__g.shotAt(...a)}",a);n=f'L{i}{len(k)}';shot(pg,n);k.append(n)
    sheet(k,3,f'/home/claude/v2/{out}.jpg',1)
