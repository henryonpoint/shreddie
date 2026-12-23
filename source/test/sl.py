from cl import *
G='''([st,sd,fr])=>{const g=__g,p=g.p,L=p.look;const r=Object.create(p);Object.assign(r,{air:false,grab:null,crash:0,rail:null,atk:0,steer:0,hipT:0,edge:0,charge:0,v:45,ws:0,wf:0,vy:0,spin:0,sw:0,rv:0,sketch:0,deep:0,mode:'ride'},st);L.P=null;L.body.HC=null;L.sww=0;for(let k=0;k<fr;k++)L.pose(r,1/60,3+k/60);L.root.updateMatrixWorld(true);const m=g.cam,v=m.position.clone().setFromMatrixPosition(L.body.B.chest.matrixWorld),o=m.position.clone().set(sd[0],sd[1],sd[2]).applyQuaternion(L.root.quaternion);v.y+=.25;m.position.copy(v).add(o);m.fov=30;m.lookAt(v);m.updateProjectionMatrix();m.updateMatrixWorld()}'''
with sync_playwright() as p:
    b,pg=page(p,400,420,False,1);pg.evaluate("localStorage.setItem('steep_how1','1')");k=[]
    for w,h in((390,760),(375,550),(780,360),(1280,720)):
        pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(150);pg.evaluate("__g.choose(7)");pg.evaluate(STEP,[60,0]);pg.wait_for_timeout(600);shot(pg,f'sf{w}');print(w,h,pg.evaluate("[document.documentElement.scrollHeight<=innerHeight,Math.round(document.querySelector('#chips button').getBoundingClientRect().width)]"))
    pg.set_viewport_size({'width':400,'height':420});pg.add_style_tag(content='.scr,#hud{display:none!important}')
    pg.evaluate("__g.go(0,true)");pg.evaluate(STEP,[260,0]);pg.evaluate("__g.riv.forEach(r=>r.look.root.visible=false)")
    for st,sd,fr in[({},[0,.6,5.6],60),({'steer':1,'hipT':.9,'edge':.8},[-1.2,.8,-5.4],60),({'air':True,'grab':{'i':1,'t':1}},[-4,.6,-3.6],60),({'crash':1},[1.4,.5,-5.2],44),({'air':True,'grab':{'i':0,'t':1,'sig':1}},[1,.2,-6],50),({'mode':'win'},[.6,.4,-5.6],66),({'atk':.32,'atkDir':1},[.5,.6,-5.6],9),({'charge':1},[3,.6,4.5],60)]:
        pg.evaluate(G,[st,sd,fr]);n=f'sg{len(k)}';shot(pg,n);k.append(n)
    sheet(k,4,'/home/claude/v2/sl.jpg',1)
    from PIL import Image
    f=lambda n:Image.open(f'/home/claude/v2/s_sf{n}.jpg');W=Image.new('RGB',(1580,770));W.paste(f(390),(0,0));W.paste(f(375),(395,0));W.paste(f(780),(775,0));W.paste(f(1280).resize((710,400)),(775,368));W.save('/home/claude/v2/sf.jpg')
