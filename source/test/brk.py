from t2 import *
with sync_playwright() as p:
    b,pg=page(p,412,800,True,1);pg.evaluate("__g.choose(0)");pg.evaluate("__g.auto(true);__g.start()")
    for D in (60,420):
        while pg.evaluate(STEP,[6,0])[2]<D:pass
        print(D,pg.evaluate("""()=>{const g=__g,R=g.R;const m=()=>{R.info.autoReset=false;R.info.reset();g.render();return [R.info.render.calls,R.info.render.triangles]};const o={all:m()};
        const hide=(n,l)=>{const v=l.map(x=>x.visible);l.forEach(x=>x.visible=false);const q=m();o[n]=[o.all[0]-q[0],o.all[1]-q[1]];l.forEach((x,i)=>x.visible=v[i])};
        hide('riders',[g.p,...g.riv].map(r=>r.look.root));hide('treesNear',g.LOD.map(l=>l.a));hide('treesFar',g.LOD.map(l=>l.b));hide('terrain',g.S.children.filter(x=>x.geometry?.attributes?.trk));hide('buckets',g.S.children.filter(x=>x.userData.r!==undefined&&x.userData.d!==undefined&&x.isGroup));hide('wide',g.S.children.filter(x=>x.isMesh&&!x.geometry.attributes.trk));o.lod=g.p.look.body.G.map(q=>q.index.count/3|0);
        const sh=R.shadowMap.enabled;g.S.traverse(x=>{if(x.isDirectionalLight)x.castShadow=false});const q=m();o.shadow=[o.all[0]-q[0],o.all[1]-q[1]];g.S.traverse(x=>{if(x.isDirectionalLight)x.castShadow=true});return JSON.stringify(o)}"""))
