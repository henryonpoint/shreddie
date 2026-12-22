from cl import *
import sys
# full body from the menu + face
BODY="""([i,yaw,T])=>{const g=__g;if(g.p.c.id!=g.CAST[i].id)g.choose(i);for(let k=0;k<30+T*60;k++)g.frame(1/60);const m=g.RP.camera,r=g.p.look.root;const v=r.position;m.clearViewOffset();m.fov=22;m.position.set(v.x,v.y+1.25,v.z-7);m.lookAt(v.x,v.y+1.2,v.z);m.updateProjectionMatrix();m.updateMatrixWorld()}"""
with sync_playwright() as p:
    b,pg=page(p,520,620,False,1.2);pg.add_style_tag(content='.scr{display:none!important}');k=[]
    for i in map(int,sys.argv[1].split(',')):
        for T in ([0,3.6,3.6] if len(sys.argv)>2 else [0]):
            pg.evaluate(BODY,[i,0,T]);n=f'b{i}{len(k)}';shot(pg,n);k.append(n)
        if len(sys.argv)<3 or sys.argv[2]!='p':
            pg.evaluate(CL,[i,'head',.12]);pg.evaluate("()=>{const m=__g.RP.camera;m.fov=13;m.updateProjectionMatrix()}");shot(pg,f'f{i}');k.append(f'f{i}')
    sheet(k,4,'/home/claude/v2/look.jpg',.8)
