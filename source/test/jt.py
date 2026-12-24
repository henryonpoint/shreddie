from t2 import *
with sync_playwright() as p:
    k=[]
    for i,(w,h) in enumerate([(375,600),(390,760),(780,360),(1280,720)]):
        b,pg=page(p,w,h,w<800,1);pg.locator('#chips button').nth(8).click();pg.wait_for_timeout(200);pg.evaluate(STEP,[60,0]);pg.evaluate("__g.render()");pg.screenshot(path=f'/home/claude/v2/s_jt{i}.jpg',type='jpeg')
        print(w,h,pg.evaluate("[document.getElementById('nm').textContent,...[...document.querySelectorAll('#chips button')].slice(7).map(b=>{const r=b.getBoundingClientRect();return [r.width|0,r.height|0,r.right<=innerWidth]})]"))
        if i==1:
            pg.evaluate("__g.choose(0)");pg.evaluate("__g.auto(true)");pg.evaluate("localStorage.setItem('steep_how1','1');__g.go(5,true)");pg.evaluate("__g.riv[0]");pg.evaluate(STEP,[240,0])
            r=pg.evaluate("""()=>{const g=__g,L=g.p.look,m=g.cam;L.gear.updateMatrixWorld(true);const v=m.position.clone().setFromMatrixPosition(L.gear.matrixWorld);m.position.set(v.x,v.y+4.5,v.z+.5);m.up.set(0,0,-1);m.lookAt(v);m.fov=35;m.updateProjectionMatrix();L.body.root.visible=false;g.render()}""");pg.screenshot(path='/home/claude/v2/s_jt9.jpg',type='jpeg')
        b.close()
    from PIL import Image
    f=lambda n:Image.open(f'/home/claude/v2/s_jt{n}.jpg');W=Image.new('RGB',(2000,770));W.paste(f(0),(0,0));W.paste(f(1),(380,0));W.paste(f(9),(775,0));W.paste(f(2),(1172,0));W.paste(f(3).resize((710,400)),(1180,368));W.save('/home/claude/v2/jt.jpg',quality=88)
