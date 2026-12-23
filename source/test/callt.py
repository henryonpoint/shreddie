from t2 import *
with sync_playwright() as p:
    b,pg=page(p,390,760,True,1);pg.evaluate("localStorage.setItem('steep_how1','1')")
    pg.evaluate("__g.go(0,true)");pg.evaluate(STEP,[260,0])
    w=pg.evaluate("""()=>{const o=[];for(const t in __g.VJ.m){__g.say(t,3);const e=document.getElementById('call'),r=e.getBoundingClientRect();o.push([t,Math.round(r.left),Math.round(r.right),e.scrollWidth>e.clientWidth+1,getComputedStyle(e).opacity])}return o}""")
    print(len(w),'off screen:',[x for x in w if x[1]<0 or x[2]>390 or x[3]]);print(w[:3])
    pg.evaluate("__g.say('Ten out of ten for the faceplant!',3)");pg.evaluate(STEP,[12,0]);shot(pg,'long')
