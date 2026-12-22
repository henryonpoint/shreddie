from t2 import *
import sys
# teleport checks: shortcuts, sheds, rails, naturals, tricks, carve
TP="([d,u,v,H])=>{const p=__g.p;p.d=d;__g.setU(u);p.v=v;p.H=Math.atan(__g.cxs(d))+(H||0);p.air=false;p.rail=null;p.crash=0;p.y=__g.ground(d,u,1e9);p.lag=-.31*v;p.flip=p.spin=0;p.inv=2;p.charge=0;__g.camReset()}"

from PIL import Image
CAMJ="""([yaw,dist,h])=>{const p=__g.p,m=__g.cam;const a=p.H*0+Math.atan(__g.cxs(p.d))+yaw;const y=p.y;m.position.set(p.x-Math.sin(a)*dist,y+h+Math.cos(yaw)*dist*.3,-p.d+Math.cos(a)*dist);m.up.set(0,1,0);m.lookAt(p.x,y+1.15,-p.d);m.fov=32;m.aspect=1;m.updateProjectionMatrix()}"""
def film(ids,out,yaw=0,frames=15,gap=5):
  with sync_playwright() as p:
    b,pg=page(p,300,300,False,1);pg.add_style_tag(content='.scr{display:none!important}');K=pg.keyboard;k=[]
    for i in ids:
      pg.evaluate(f"__g.menu();__g.choose({i});__g.start()");pg.evaluate(STEP,[250,0]);pg.evaluate(TP,[130,0,40]);pg.evaluate(STEP,[30,0])
      seq=['','','','','','ArrowRight','ArrowRight','ArrowRight','ArrowRight','ArrowLeft','ArrowLeft','ArrowLeft','ArrowLeft','ArrowLeft','']
      cur=''
      for f in range(frames):
        if seq[f]!=cur:
          if cur:K.up(cur)
          cur=seq[f]
          if cur:K.down(cur)
        pg.evaluate(STEP,[gap,0]);pg.evaluate(CAMJ,[yaw,4.8,1.1]);n=f'q{i}{f}';shot(pg,n);k.append(n)
      if cur:K.up(cur)
    sheet(k,5,out,1)
if __name__=='__main__':
  film([int(sys.argv[1])],'/home/claude/v2/film.jpg',float(sys.argv[2]))
