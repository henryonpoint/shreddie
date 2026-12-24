import sys
from t2 import *
# put a rider on a rail in every grind and measure, vertex by vertex, how deep the board goes into the pipe
SET='''([ri,st])=>{const g=__g,p=g.p,w=g.RAILS[ri];p.reset(w.a+6,w.u(w.a+6));p.mode='';p.v=30;p.getOn(w,{x:0,y:0});p.y=w.y(p.d);p.ro=0;p.style=st;window.__pol=null;return[w.a,w.b]}'''
RUN='''([ri,st,n])=>{const g=__g,p=g.p,w=g.RAILS[ri],R=g.LC().wild?.34:.15;let worst=0,hov=9,sum=0,c=0;for(let i=0;i<n;i++){p.style=st;p.v=26;g.frame(1/60);p.style=st;if(p.rail!==w)break;if(i<20)continue;p.look.root.updateMatrixWorld(true);let mn=9;p.look.gear.children.slice(0,p.c.board?1:2).forEach(m=>{const a=m.geometry.attributes.position,v=g.cam.position.clone();for(let k=0;k<a.count;k+=2){v.fromBufferAttribute(a,k).applyMatrix4(m.matrixWorld);const d=-v.z;if(d<w.a||d>w.b)continue;const c0=g.xz(d,w.u(d)).x,dx=v.x-c0;if(Math.abs(dx)>R)continue;const top=w.y(d)+Math.sqrt(R*R-dx*dx);mn=Math.min(mn,v.y-top)}});worst=Math.min(worst,mn);hov=mn;sum+=mn;c++}return[+worst.toFixed(3),+(sum/c).toFixed(3),c,+p.d.toFixed(0)]}'''
with sync_playwright() as p:
    b,pg=page(p,300,380,False,1.4);pg.add_style_tag(content='.scr{display:none!important}');pg.evaluate("localStorage.setItem('steep_how1','1')");k=[]
    for lv,rd in((0,0),(0,5),(7,4)):
        pg.evaluate(f"__g.choose({rd});__g.go({lv},true)");pg.evaluate(STEP,[300,0]);n=pg.evaluate("__g.RAILS.length")
        for ri in(0,1,n-1):
            for st in range(5):
                L=pg.evaluate(SET,[ri,st]);r=pg.evaluate(RUN,[ri,st,46]);print('level',lv,'rider',rd,'rail',ri,'grind',st,'deepest',r[0],'average gap',r[1],r[2:])
                if ri==0:
                    pg.evaluate("""()=>{const g=__g,p=g.p,m=g.cam,y=p.look.root.position.y;g.riv.forEach(r=>r.look.root.visible=false);m.position.set(p.x+3.4,y+1.1,-p.d+1.6);m.up.set(0,1,0);m.lookAt(p.x,y+.75,-p.d);m.fov=42;m.updateProjectionMatrix();g.render()}""");nm=f'rl{lv}{rd}{st}';pg.screenshot(path=f'/home/claude/v2/s_{nm}.jpg',type='jpeg');k.append(nm)
    sheet(k,5,'/home/claude/v2/rl.jpg',.8)
