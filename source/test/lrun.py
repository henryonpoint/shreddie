from t2 import *
# full bot run on a level: score, falls, time, budget
i=int(sys.argv[1])
with sync_playwright() as p:
    b,pg=page(p,412,800,True,1);pg.evaluate(f"__g.choose({sys.argv[2] if len(sys.argv)>2 else 0});__g.auto(true)");pg.evaluate(f"__g.go({i},true)");pg.evaluate(STEP,[230,0]);n0=pg.evaluate("__g.R.info.programs.length")
    at_=0;f0=0;log=[];mx=[0,0]
    while True:
        r=pg.evaluate(STEP,[60,0])
        if r[6]!=f0:log.append(r[2]);f0=r[6]
        if int(float(r[1]))%6==0:
            c=pg.evaluate("(()=>{__g.R.info.autoReset=false;__g.R.info.reset();__g.render();return [__g.R.info.render.calls,__g.R.info.render.triangles]})()");at_=r[2] if c[1]>mx[1] else at_;mx=[max(mx[0],c[0]),max(mx[1],c[1])]
        if r[0]!='run':break
        if float(r[1])>220:print('STUCK',r);break
    print('L',i,r,'falls at',log,'max calls/tris',mx,'at',at_,'programs',n0,pg.evaluate("[__g.R.info.programs.length,__g.R.info.memory.textures,__g.R.info.memory.geometries]"))
    pg.evaluate(STEP,[270,0]);print(pg.evaluate("[__g.st,document.getElementById('rl').textContent]"))
    if len(sys.argv)>3:
        for j in (0,1,2,3,0):pg.evaluate(f"__g.go({j},true)");print(j,pg.evaluate("[__g.R.info.programs.length,__g.R.info.memory.textures,__g.R.info.memory.geometries,__g.WORLD.length]"))
