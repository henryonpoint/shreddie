from t2 import *
with sync_playwright() as p:
    b,pg=page(p,412,800,True,1);pg.evaluate("__g.choose(0)");pg.evaluate("__g.auto(true);__g.start()");pg.evaluate(STEP,[60,0])
    print('programs',pg.evaluate("__g.R.info.programs.length"),'tex',pg.evaluate("__g.R.info.memory.textures"))
    J="""([n])=>{const T=[];for(let i=0;i<n;i++){const a=performance.now();__g.frame(1/60);T.push([performance.now()-a,__g.p.d|0,__g.p.look.body.fn])}return T}"""
    all=[]
    for d in range(26):
        r=pg.evaluate(J,[180]);all+=r
        pg.evaluate("__g.R.info.autoReset=false;__g.R.info.reset();__g.render()");i=pg.evaluate("[__g.p.d|0,__g.R.info.render.calls,__g.R.info.render.triangles,__g.R.info.programs.length,__g.R.info.memory.textures,__g.st]")
        t=sorted(x[0] for x in r);print(i,'js med %.2f p95 %.2f max %.1f'%(t[90],t[171],t[-1]))
        if i[5]!='run' and d>3:break
    print('spikes',[(round(x[0],1),x[1],x[2]) for x in all if x[0]>12][:40])
    # triangle budget by object at one spot
    print(pg.evaluate("""()=>{const o={};const add=(k,n)=>o[k]=(o[k]||0)+n;for(const r of [__g.p,...__g.riv]){const m=r.look.body.G.map(q=>q.index.count/3|0);o['rider '+r.c.id]=m}let q=0,n=0;__g.S.traverse(m=>{if(m.isMesh&&m.visible){const c=(m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count)/3*(m.isInstancedMesh?m.count:1);const k=(m.isInstancedMesh?'inst ':'')+(m.material.type||'')+' '+(m.geometry.type)+' '+(m.castShadow?'S':'');add(k,c|0)}});return JSON.stringify(o)}"""))
