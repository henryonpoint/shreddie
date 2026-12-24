from t2 import *
from PIL import Image
# hero shots for the mountain cards
W="""([d,u,yaw,dist,h,air,spin])=>{const g=__g,p=g.p;p.d=d;g.setU(u);p.v=42;p.H=Math.atan(g.cxs(d));p.crash=0;p.rail=null;p.sw=0;p.air=true;p.airT=1;p.vy=3;p.y=g.ground(d,u,1e9)+air;p.spin=spin;p.flip=0;p.ws=p.wf=0;p.grab={i:0,sig:false,t:.6};g.camReset()}"""
C="""([d,yaw,dist,h,ly,fov])=>{const g=__g,p=g.p,m=g.cam,a=Math.atan(g.cxs(p.d))+yaw;m.position.set(p.x-Math.sin(a)*dist,p.y+h,-p.d+Math.cos(a)*dist);m.up.set(0,1,0);m.lookAt(p.x+Math.sin(a)*8,p.y+ly,-p.d-Math.cos(a)*8);m.fov=fov;m.aspect=innerWidth/innerHeight;m.updateProjectionMatrix()}"""
ids=['neon','japan','swiss','himal','aspen','moon','park','loco']
J={0:(3330,-3,.10,5.6,.6,7,0),1:(1965,-4,.10,5.6,.4,8,0),2:(1215,-4,.0,5.6,.6,7,0),3:(905,-4,.05,5.6,.5,8,0),4:(2925,-5,.12,5.8,.7,5,0),5:(840,-3,.04,4.3,-.3,7,.5),6:(648,-4,.1,5.2,.3,6,0),7:(600,-3,-.02,5.2,2.4,9,.4)}
R=[5,0,2,4,3,7,1,0]
with sync_playwright() as p:
    b,pg=page(p,880,500,False,1);pg.add_style_tag(content='.scr{display:none!important}');k=[]
    for i in map(int,(sys.argv[1] if len(sys.argv)>1 else '0123')):
        d,u,yaw,dist,h,air,sp=J[i];pg.evaluate(f"__g.choose({R[i]});__g.go({i},true)");pg.evaluate(STEP,[250,0])
        for q in range(16):pg.evaluate(W,[d,u,yaw,dist,h,air,sp]);pg.evaluate("__g.p.look.pose(__g.p,1/30,1)");pg.evaluate(STEP,[1,.004])
        pg.evaluate("__g.riv.forEach(r=>r.look.root.visible=false)");pg.evaluate(C,[d,yaw,dist,h,1.0,58]);pg.evaluate("__g.S.traverse(o=>{if(o.isMesh&&o.geometry.attributes.col?.itemSize==4)o.visible=false})");pg.evaluate('__g.render()');f=f'/home/claude/v2/s_th{i}.png';pg.screenshot(path=f);Image.open(f).convert('RGB').save(f'/home/claude/v2/lv_{ids[i]}.webp',quality=80,method=6);Image.open(f).convert('RGB').save(f'/home/claude/v2/s_th{i}.jpg');k.append(f'th{i}')
    sheet(k,2,'/home/claude/v2/th.jpg',1)
