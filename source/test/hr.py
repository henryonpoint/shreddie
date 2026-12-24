import sys
from t2 import *
# riders in every pose from a free camera: [mode,setup]
P=[('ride',"p.steer=0"),('right',"I.x=.9"),('left',"I.x=-.9"),('air',"A"),('spin',"p.ws=5;A"),('flip',"p.wf=5;A"),('grab0',"G0"),('grab2',"G2"),('rail',"R"),('boost',"p.boosting=true")]
JS='''([mode,yaw])=>{const g=__g,p=g.p,o=Object.create(p);const L=p.look;p.d=60;g.setU(0);p.H=0;const q={mode:'',steer:0,edge:0,hipT:0,shT:0,armT:0,air:false,airT:0,vy:0,ws:0,wf:0,flip:0,spin:0,sw:0,grab:null,rail:null,crash:0,charge:0,v:36,boosting:false,un:0,inf:false,atk:0,tuck:false,prep:0,sketch:0,deep:0,squash:0,absorb:0,me:true};
if(mode=='right'||mode=='left'){const s=mode=='right'?1:-1;q.steer=.95*s;q.edge=.8*s;q.hipT=.8*s;q.shT=.8*s;q.armT=.8*s}
if(['air','spin','flip','grab0','grab2'].includes(mode)){q.air=true;q.airT=1;q.vy=2;q.tl=2}if(mode=='spin')q.ws=5.5;if(mode=='flip')q.wf=5.5;if(mode=='grab0')q.grab={i:0,sig:false,t:.6};if(mode=='grab2')q.grab={i:2,sig:false,t:.6};if(mode=='rail'){q.rail={};q.style=0}if(mode=='boost')q.boosting=true;if(mode=='crouch')q.charge=.8;if(mode=='win')q.mode='win';
Object.assign(o,q);for(const k of['crash','air','rail'])Object.defineProperty(o,k,{value:q[k],writable:true});for(let i=0;i<70;i++)L.pose(o,1/60,4+i/60);L.piv.rotation.set(0,0,0);L.root.rotation.set(0,0,0);L.root.position.set(p.x,g.ground(60,0)+1.2,-60);L.root.visible=true;L.root.updateMatrixWorld(true);g.riv.forEach(r=>r.look.root.visible=false);const m=g.cam,c=m.position.clone().setFromMatrixPosition(L.body.B.chest.matrixWorld);m.position.set(c.x+Math.sin(yaw)*3.9,c.y+.45,c.z+Math.cos(yaw)*3.9);m.up.set(0,1,0);m.lookAt(c.x,c.y-.25,c.z);m.fov=36;m.aspect=innerWidth/innerHeight;m.updateProjectionMatrix();g.render()}'''
with sync_playwright() as p:
    b,pg=page(p,250,280,False,1.2);pg.add_style_tag(content='.scr{display:none!important}');pg.evaluate("localStorage.setItem('steep_how1','1')");k=[]
    for r in map(int,sys.argv[1].split(',')):
        pg.evaluate(f"__g.choose({r});__g.go(0,true)");pg.evaluate(STEP,[300,0])
        for yaw in (.5,2.6):
            for m in ('ride','right','left','boost','air','spin','flip','grab0','grab2','rail'):
                pg.evaluate(JS,[m,yaw]);n=f'hr{r}{m}{int(yaw)}';pg.screenshot(path=f'/home/claude/v2/s_{n}.jpg',type='jpeg');k.append(n)
    sheet(k,10,sys.argv[2],.8)
