from strip import *
# what the player sees: game camera, quick left-right carving, plus numbers
with sync_playwright() as p:
    b,pg=page(p,412,800,True,1);pg.add_style_tag(content='.scr{display:none!important}');K=pg.keyboard;k=[];i=int(sys.argv[1])
    pg.evaluate(f"__g.choose({i});__g.start()");pg.evaluate(STEP,[250,0]);pg.evaluate(TP,[130,0,40]);pg.evaluate(STEP,[40,0]);R=[];cur=''
    for f in range(16):
        w='' if f<2 else 'ArrowRight' if f<7 else 'ArrowLeft' if f<13 else 'ArrowRight' if f<16 else ''
        if w!=cur:
            if cur:K.up(cur)
            cur=w
            if w:K.down(w)
        for q in range(4):
            pg.evaluate(STEP,[1,0]);R.append(pg.evaluate("()=>{const p=__g.p,P=p.look.P;return [P[1],P[0],P[3],P[4],p.roll,p.steer,p.pp,p.hipT,P[7],P[10],p.look.body.headP.y].map(v=>+(+v).toFixed(3))}"))
        n=f'k{f}';shot(pg,n);k.append(n)
    if cur:K.up(cur)
    sheet(k,8,'/home/claude/v2/gamep.jpg',.62)
    print('hipy hipx fwd sd roll steer pp hipT hLy hRy heady')
    for r in R[::3]:print(*r)
