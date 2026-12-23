from t2 import *
with sync_playwright() as p:
    b,pg=page(p,800,500,False,1);pg.add_style_tag(content='.scr{display:none!important}');pg.evaluate("__g.go(4,true)");pg.evaluate(STEP,[3,0]);pg.evaluate("__g.riv.forEach(r=>r.look.root.visible=false);__g.p.look.root.visible=false");k=[]
    V="""([d,s,b,h,back])=>{const g=__g,w=g.halfW(d),c=g.cam;g.vis(d);g.shotAt(d,0,3,9,40);const X=x=>0;const u=s*(w+b),q=g.xz(d-back,s*(w-6)),t=g.xz(d,u);c.position.set(q.x,g.terr(d-back,s*(w-6))+h,q.z);c.lookAt(t.x,g.terr(d,u)+1.8,t.z);c.fov=50;c.updateProjectionMatrix();c.updateMatrixWorld()}"""
    for a in([2700,1,9,3,14],[2716,-1,9,3,14],[2900,1,8,3,12],[3000,-1,9,3,12],[150,1,9,3,14],[4300,-1,8,3,12]):
        pg.evaluate(V,a);n=f'c{len(k)}';shot(pg,n);k.append(n)
    pg.evaluate("a=>{__g.vis(a[0]);__g.shotAt(...a)}",[4440,0,5,9,80,0,9]);shot(pg,'c6');pg.evaluate("a=>{__g.vis(a[0]);__g.shotAt(...a)}",[1475,8,4,9,40,22,8]);shot(pg,'c7')
    sheet(k+['c6','c7'],2,'/home/claude/v2/as2.jpg',1)
