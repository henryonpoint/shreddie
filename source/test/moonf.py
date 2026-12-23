from t2 import *
C="([d,u,h,D,U,H,f])=>{const g=__g,m=g.cam,a=g.xz(d,u),b=g.xz(D,U);g.p.look.root.visible=false;m.position.set(a.x,g.terr(d,u)+h,a.z);m.up.set(0,1,0);m.lookAt(b.x,g.terr(D,U)+H,b.z);m.fov=f;m.aspect=innerWidth/innerHeight;m.updateProjectionMatrix();g.render()}"
with sync_playwright() as p:
    b,pg=page(p,900,560,False,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(0);__g.auto(true)");pg.evaluate("__g.go(5,true)");pg.evaluate(STEP,[240,0]);k=[]
    def at(d):
        while pg.evaluate(STEP,[2,0])[2]<d:pass
    def cap(n):pg.screenshot(path=f'/home/claude/v2/s_{n}.jpg',type='jpeg',quality=88);k.append(n)
    at(1010);pg.add_style_tag(content='#hud,.kh{visibility:hidden!important}');pg.evaluate(C,[1040,6,3,1056,36,3,50]);cap('q0')
    at(2400);pg.evaluate(C,[2405,8,4,2445,40,18,55]);cap('q1')
    at(3500);pg.evaluate(C,[3500,0,4,3540,34,5,60]);cap('q2')
    while pg.evaluate(STEP,[5,0])[0]=='run':pass
    pg.evaluate(STEP,[20,0]);pg.evaluate("__g.render()");cap('q3');pg.evaluate(STEP,[110,0]);pg.evaluate("__g.render()");cap('q4');pg.evaluate(STEP,[70,0]);pg.evaluate("__g.render()");cap('q5');sheet(k,2,'/home/claude/v2/mf.jpg',1)
