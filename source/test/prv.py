from t2 import *
exec(open('moonf.py').read().split('with sync')[0].split('import *')[1])
with sync_playwright() as p:
    b,pg=page(p,860,400,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(3);__g.auto(true)");pg.evaluate("__g.go(6,true)");pg.evaluate(STEP,[60,0]);k=[]
    def at(d):
        while pg.evaluate(STEP,[2,0])[2]<d:pass
    at(560);shot(pg,'v0');k.append('v0');pg.evaluate(C,[505,16,3,530,40,4,55]);pg.screenshot(path='/home/claude/v2/s_v1.jpg',type='jpeg',quality=88);k.append('v1')
    at(2700);pg.evaluate("__g.render()");shot(pg,'v2');k.append('v2');pg.evaluate(C,[2850,-10,7,2928,0,12,50]);pg.screenshot(path='/home/claude/v2/s_v3.jpg',type='jpeg',quality=88);k.append('v3');sheet(k,2,'/home/claude/v2/prv.jpg',1)
