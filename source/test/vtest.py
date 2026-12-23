from t2 import *
with sync_playwright() as p:
    b,pg=page(p,390,780,True,1);pg.evaluate("__g.snd.init()");pg.wait_for_timeout(2500)
    print(pg.evaluate('''()=>{const g=__g,bad=[];for(const k in g.VJ.m){const a=g.snd.voice(k),b=g.snd.voice(k);if(!a||!b)bad.push(k)}return[Object.keys(g.VJ.m).length,Object.keys(g.VJ.a).length,bad]}'''))
