from t2 import *
import sys
# teleport checks: shortcuts, sheds, rails, naturals, tricks, carve
TP="([d,u,v,H])=>{const p=__g.p;p.d=d;__g.setU(u);p.v=v;p.H=Math.atan(__g.cxs(d))+(H||0);p.air=false;p.rail=null;p.crash=0;p.y=__g.ground(d,u,1e9);p.lag=-.31*v;p.flip=p.spin=0;p.inv=2;p.charge=0;__g.camReset()}"
with sync_playwright() as p:
    pre=sys.argv[1];w,h,tc=(412,800,True) if pre=='p' else (900,560,False)
    b,pg=page(p,w,h,tc,1.3);k=[]
    def S(n):shot(pg,pre+n);k.append(pre+n)
    K=pg.keyboard;st=lambda n:pg.evaluate(STEP,[n,0]);info=lambda:pg.evaluate("[__g.p.air,!!__g.p.rail,+__g.p.u.toFixed(1),__g.p.v|0,__g.p.crash>0,__g.p.names.join('|'),!!__g.p.chute,+__g.p.airT.toFixed(2),__g.p.d|0,__g.st,+__g.t.toFixed(1)]")
    st(60);S('menu');pg.evaluate("__g.start()");st(250);pg.evaluate("window.speechSynthesis&&speechSynthesis.cancel()")
    K.down('ArrowRight');st(40);S('carveR');K.up('ArrowRight');K.down('ArrowLeft');st(48);S('carveL');K.up('ArrowLeft')
    pg.evaluate(TP,[318,-15,40]);st(16);print('rail',info());S('rail0');K.down('ArrowRight');st(22);S('rail1');K.up('ArrowRight');K.down('ArrowDown');st(20);S('rail2');K.up('ArrowDown');st(40);print('after rail',info())
    pg.evaluate(TP,[518,16,44]);st(40);print('shed',info());S('shed');st(60);S('shed2');print(info())
    pg.evaluate(TP,[790,-20,44]);
    pg.evaluate("__g.auto(false)");K.down('ArrowLeft');st(14);K.up('ArrowLeft');st(60);print('goat',info());S('goat1');st(150);S('goat2');print(info());st(110);S('goat3');print(info())
    n=pg.evaluate("__g.NAT.filter(q=>!q.m&&q.d>1000&&q.d<1300).map(q=>[q.d,q.u,q.l])");print(len(pg.evaluate("__g.NAT")),n)
    d,u,l=n[0];pg.evaluate(TP,[d-l-22,u,42]);S('nat0');K.down('Space');st(int((l+21)/42*60));K.up('Space');st(3);print('nat',info());K.down('ArrowDown');st(26);S('flip');K.up('ArrowDown');st(40);S('land');print(info())
    for key,ar,nm in(('KeyJ',None,'g0'),('KeyJ','ArrowRight','g1'),('KeyK',None,'g3'),('KeyJ','ArrowUp','g2')):
        pg.evaluate(TP,[1630,0,46]);K.down('Space');st(26);K.up('Space');st(24)
        if ar:K.down(ar)
        K.down(key);st(34);S(nm);K.up(key)
        if ar:K.up(ar)
        print(nm,info())
    pg.evaluate(TP,[2180,24,46]);st(70);S('pipe');print('pipe',info());pg.evaluate(TP,[3425,-16,46]);st(30);S('shedN');print('shedN',info())
    sheet(k,7 if pre=='p' else 4,f'/home/claude/v2/{pre}g.jpg',.62 if pre=='p' else .55)
