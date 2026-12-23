from cl import *
# every menu attitude for every rider, whole upper body
with sync_playwright() as p:
    b,pg=page(p,300,400,False,1.3);pg.add_style_tag(content='.scr{display:none!important}');k=[]
    for i in range(7):
        pg.evaluate("i=>{if(__g.p.c.id!=__g.CAST[i].id)__g.choose(i)}",i)
        for a in range(3):
            pg.evaluate("""([a])=>{const g=__g,L=g.p.look;const R=L.pose;L.pose=(r,dt,t)=>{const o=Object.create(r);o.pt=a*3.6+1;R.call(L,o,dt,t)};for(let k=0;k<100;k++)g.frame(1/60);delete L.pose;const m=g.RP.camera;L.root.rotation.y=.12;L.root.updateMatrixWorld(true);const v=m.position.clone().setFromMatrixPosition(L.body.B.chest.matrixWorld);m.clearViewOffset();m.fov=24;m.position.set(v.x-.1,v.y+.15,v.z-4.3);m.lookAt(v.x-.1,v.y+.12,v.z);m.updateProjectionMatrix();m.updateMatrixWorld()}""",[a]);n=f'hp{i}{a}';shot(pg,n);k.append(n)
    sheet(k,7,'/home/claude/v2/hp.jpg',.72)
