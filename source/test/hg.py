from cl import *
Z='''([i,a,h])=>{const g=__g;if(g.p.c.id!=g.CAST[i].id)g.choose(i);const L=g.p.look,R=L.pose;L.pose=(r,dt,t)=>{const o=Object.create(r);o.pt=a*3.6+1;R.call(L,o,dt,t)};for(let k=0;k<100;k++)g.frame(1/60);delete L.pose;const m=g.RP.camera;L.root.rotation.y=.12;L.root.updateMatrixWorld(true);const v=m.position.clone().setFromMatrixPosition(L.body.B['f1a'+h].matrixWorld);m.clearViewOffset();m.fov=18;m.position.set(v.x,v.y+.05,v.z-1.75);m.lookAt(v);m.updateProjectionMatrix();m.updateMatrixWorld()}'''
G='''([i,st,h,sd])=>{const g=__g,p=g.p,L=p.look;const r=Object.create(p);Object.assign(r,{air:false,grab:null,crash:0,rail:null,atk:0,steer:0,hipT:0,edge:0,charge:0,v:40,ws:0,wf:0,vy:0,spin:0,sw:0,rv:0,sketch:0,deep:0,mode:'ride'},st);L.P=null;L.HC=null;L.body.HC=null;L.sww=0;for(let k=0;k<70;k++){L.pose(r,1/60,3+k/60)}L.root.updateMatrixWorld(true);const m=g.cam,v=m.position.clone().setFromMatrixPosition(L.body.B[h].matrixWorld),q=L.root.quaternion,o=m.position.clone().set(sd[0],sd[1],sd[2]).applyQuaternion(q);m.position.copy(v).add(o);m.fov=24;m.lookAt(v);m.updateProjectionMatrix();m.updateMatrixWorld()}'''
with sync_playwright() as p:
    b,pg=page(p,320,320,False,1.2);pg.add_style_tag(content='.scr,#hud,#ui,.hud{display:none!important}');k=[]
    for j,a in enumerate([(0,0,'R'),(0,1,'R'),(1,0,'R'),(2,1,'R'),(3,2,'R'),(4,1,'R'),(4,2,'R'),(5,2,'R')]):
        pg.evaluate(Z,list(a));shot(pg,f'g{j}');k.append(f'g{j}')
    n=8
    def go(i):
        pg.evaluate(f"__g.menu();__g.choose({i});__g.go(0,true)");pg.evaluate(STEP,[260,0]);pg.evaluate("__g.riv.forEach(r=>r.look.root.visible=false)")
    for i in(0,3):
        go(i)
        gr=[({'air':True,'grab':{'i':q,'t':1}},'fingers') for q in(0,1,2,3)]
        for st,h,sd in [({},'handL',[0,.5,2.2]),({'charge':1},'handR',[.6,.4,2.0])]+[({'air':True,'grab':{'i':q,'t':1}},'handR' if q in(0,2) else 'handL',[(1 if q in(0,2) else -1)*1.5,.4,1.3]) for q in(0,1,2)]+[({'mode':'win'},'handR',[0,.1,-2.2])]:
            pg.evaluate(G,[i,st,h,sd]);shot(pg,f'g{n}');k.append(f'g{n}');n+=1
    sheet(k,5,'/home/claude/v2/hg.jpg',1)
