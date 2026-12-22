from strip import *
CJ="""([yaw,dist,h])=>{const p=__g.p,m=__g.cam;const a=Math.atan(__g.cxs(p.d))+yaw;m.position.set(p.x-Math.sin(a)*dist,p.y+h+Math.cos(yaw)*dist*.3,-p.d+Math.cos(a)*dist);m.up.set(0,1,0);m.lookAt(p.x,p.y+1,-p.d);m.fov=32;m.aspect=1;m.updateProjectionMatrix()}"""
with sync_playwright() as p:
    b,pg=page(p,300,300,False,1);pg.add_style_tag(content='.scr,#hud{display:none!important}');k=[];K=pg.keyboard
    ids=pg.evaluate("[0,1,2,3,4,5,6].map(i=>{__g.menu();__g.choose(i);__g.start();return [__g.p.c.id,!!__g.p.c.board]})");print(ids)
    bs=[i for i,x in enumerate(ids) if x[1]];sk=[i for i,x in enumerate(ids) if not x[1]]
    for i in bs[:2]:
        pg.evaluate(f"__g.menu();__g.choose({i});__g.start()");pg.evaluate(STEP,[250,0])
        for sw in(0,1):
            pg.evaluate(TP,[130,0,38]);pg.evaluate(f"__g.p.sw={sw}");pg.evaluate(STEP,[50,0])
            for key in('','ArrowRight','ArrowLeft'):
                if key:K.down(key);pg.evaluate(STEP,[28,0])
                for y in(0,2.2) if not key else (0,):
                    pg.evaluate(CJ,[y,4.8,1.1]);n=f'w{len(k)}';shot(pg,n);k.append(n)
                if key:K.up(key);pg.evaluate(STEP,[30,0])
            pg.evaluate(CJ,[1.57,4.8,1.1]);n=f'w{len(k)}';shot(pg,n);k.append(n)
    # real jump: 180 landing on board, then on skis
    for i in(bs[0],sk[0]):
        pg.evaluate(f"__g.menu();__g.choose({i});__g.start()");pg.evaluate(STEP,[250,0]);pg.evaluate(TP,[130,0,38]);pg.evaluate("{const p=__g.p;p.air=true;p.y+=2;p.vy=-14;p.airT=.5;p.ws=6;p.spin=1.6}")
        for f in range(10):
            pg.evaluate(STEP,[7,0]);pg.evaluate(CJ,[0,4.8,1.1]);n=f'w{len(k)}';shot(pg,n);k.append(n);print(i,f,pg.evaluate("[__g.p.air,__g.p.sw,+__g.p.spin.toFixed(2),+(__g.p.rv||0).toFixed(2),__g.p.crash]"))
    sheet(k,5,'/home/claude/v2/sw.jpg',1)
