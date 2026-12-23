from t2 import *
# win by a nose, come 3rd, come last: does every screen agree?
with sync_playwright() as p:
    b,pg=page(p,390,760,True,1);pg.evaluate("localStorage.setItem('steep_how1','1')");bad=0
    for who in(0,4,6,2):
        for ahead in(0,2,5):
            pg.evaluate(f"__g.menu();__g.choose({who});__g.go(0,true)");pg.evaluate(STEP,[260,0])
            pg.evaluate("""a=>{const L=__g.LEN,p=__g.p;const set=(r,d,u)=>{r.d=d;r.v=40;r.air=false;r.rail=null;r.crash=0;r.flip=r.spin=0;const c=r.x-r.u;r.x=r.x;};p.d=L-60;__g.setU(0);p.v=42;p.air=false;p.rail=null;p.crash=0;p.y=__g.ground(p.d,0,1e9);__g.riv.forEach((r,i)=>{r.d=i<a?L-30-i*3:L-72-i*5;const cx=p.x;r.u=(i-2)*6;r.x=cx+r.u;r.v=42;r.air=false;r.rail=null;r.crash=0;r.inv=9;r.y=__g.ground(r.d,r.u,1e9)});p.inv=9}""",ahead)
            pg.evaluate("__g.auto(true)");hud=None
            while pg.evaluate(STEP,[10,0])[0]!='fin':pass
            pg.evaluate(STEP,[3,0]);hud=pg.evaluate("document.getElementById('pos').textContent")
            while pg.evaluate(STEP,[10,0])[0]!='res':pass
            r=pg.evaluate("[document.querySelector('#stand .me').children[2].textContent,document.getElementById('wr').textContent,document.querySelector('#rl dd').textContent,new Set(__g.standings().map(e=>e.done)).size]")
            want=['1st','2nd','3rd','4th','5th','6th'][ahead];ok=hud==want and r[0]==want and r[2].startswith(want) and (r[1]=='You')==(ahead==0);bad+=not ok;print(who,'riders ahead',ahead,'hud',hud,r,'OK' if ok else 'WRONG')
    print('wrong:',bad)
    print('lines without a clip',pg.evaluate("""()=>{const m=__g.VJ.m,o=[];for(const k in __g.LINES)for(const t of __g.LINES[k])if(!m[t])o.push(t);for(const c of __g.CAST){if(!m[c.shout])o.push(c.shout);for(const t of __g.VJ.r[c.id])if(!m[t])o.push(t)}for(const l of __g.LEVELS){for(const z of l.zn)if(z&&!m[z])o.push(z);for(const s of l.shorts)if(!m[s.n+'!'])o.push(s.n)}for(const t of['SUPER MODE!','FULL SHRED!','WINNER!','YOU LIVED!','3','2','1','SEND IT!','Next land x2','Next land x3','Blocked!','Double knockdown!','Trick winner!','Double winner!','New challenger!','Choo choo, chumps!','Yeti spotted!','Off the wall!'])if(!m[t])o.push(t);return o}"""))
    pg.evaluate("__g.go(0,true)");pg.evaluate(STEP,[260,0]);pg.evaluate("__g.say('Ten out of ten for the faceplant!',3)");pg.wait_for_timeout(500);shot(pg,'long')
