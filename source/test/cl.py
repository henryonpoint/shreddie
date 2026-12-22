import sys
from t2 import *
# close ups from the real menu: head and hands
CL='''([i,what,yaw])=>{const g=__g;if(g.p.c.id!=g.CAST[i].id)g.choose(i);for(let k=0;k<50;k++)g.frame(1/60);const m=g.RP.camera,b=g.p.look.body,r=g.p.look.root;const n={head:'head',hL:'handL',hR:'handR'}[what];r.rotation.y=yaw;r.updateMatrixWorld(true);const v=m.position.clone().setFromMatrixPosition(b.B[n].matrixWorld);if(what=='head')v.y+=.11;m.clearViewOffset();const d=what=='head'?1.5:1.0;m.fov=20;m.position.set(v.x,v.y+.05,v.z-d*1.35);m.lookAt(v);m.updateProjectionMatrix();m.updateMatrixWorld();}'''
def closeups(out,ids=range(7),what=('head','hL','hR'),yaws=(.15,)):
  with sync_playwright() as p:
    b,pg=page(p,340,340,False,1);pg.add_style_tag(content='.scr{display:none!important}');k=[]
    for i in ids:
      for w in what:
        for y in yaws:
          pg.evaluate(CL,[i,w,y]);n=f'c{i}{w}{y}';shot(pg,n);k.append(n)
    sheet(k,7 if len(what)*len(yaws)==1 else len(what)*len(yaws)*2,out)
if __name__=='__main__':closeups('/home/claude/v2/cl.jpg')
