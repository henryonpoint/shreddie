from t2 import *
with sync_playwright() as p:
    b,pg=page(p,390,700,True,1);pg.evaluate("localStorage.setItem('steep_how1','1');__g.choose(7)");pg.evaluate("__g.go(1,true)");pg.evaluate(STEP,[300,0])
    print(pg.evaluate("()=>{const g=__g,q=g.riv[0],m=g.p;q.d=m.d+1;q.x=m.x+1.4;q.inv=0;q.un=0;q.inf=false;q.crash=0;q.atk=0;m.atk=.3;return [g.knock(m,q),m.kos]}"));pg.evaluate(STEP,[12,0]);shot(pg,'slap')
    print('clips missing',pg.evaluate("__g.CAST.flatMap(c=>[c.shout,...__g.VJ.r[c.id]]).filter(t=>!__g.VJ.m[t])"))
