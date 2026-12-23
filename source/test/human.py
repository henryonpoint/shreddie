from t2 import *
import t2,json
src=open('/home/claude/v2/index.html').read();a='auto?brain(r):read()';assert a in src;open('/tmp/hum.html','w').write(src.replace(a,'window.__pol?window.__pol(r):auto?brain(r):read()'))
def route(r):
    if r.request.url in('http://g/','http://g/index.html'):return r.fulfill(path='/tmp/hum.html',content_type='text/html')
    return t2.rt0(r)
t2.route=route
POL='''(k)=>{const g=__g;let t=0,x=0,tx=0,y=0,nt=0,g1=false,jp=false,ft=0;window.__pol=r=>{t+=1/90;const o={x:0,y:0,jump:false,g1:false,g2:false,boost:false,hit:false};if(k=='none')return o;
 if(t>nt){nt=t+.25+Math.random()*.35;const e=-r.u*.05+(Math.random()-.5)*(k=='bad'?1.6:.9);tx=Math.max(-1,Math.min(1,Math.abs(e)<.25?0:e));if(r.air){ft=Math.random()<.6?t+.3+Math.random()*(k=='bad'?1.3:.7):0;y=Math.random()<.5?1:-1;g1=Math.random()<.5}jp=Math.random()<.35}
 o.x=r.air?(ft>t?tx:0):tx;o.y=r.air?(ft>t?y:0):(k=='good'?1:0);o.g1=r.air&&g1&&ft>t;const rp=g.RAMPS.some(q=>q.d-r.d>0&&q.d-r.d<12&&Math.abs(q.u-r.u)<q.w/2);o.jump=!r.air&&(rp||jp)&&k!='slow';o.boost=k=='good'&&r.meter>30&&Math.random()<.9;return o}}'''
with sync_playwright() as p:
    b,pg=page(p,300,200,False,1);pg.evaluate("localStorage.setItem('steep_how1','1')")
    for lv in map(int,sys.argv[1].split(',')):
        for k in sys.argv[2].split(','):
            R=[]
            for n in range(int(sys.argv[3])):
                pg.evaluate(f"__g.choose({n*3%8})");pg.evaluate(POL,k);pg.evaluate(f"__g.go({lv},true)")
                q=pg.evaluate('''()=>{const g=__g;let n=0,tr=[],nx=600;while(n++<16000&&(g.st=='run'||g.st=='count')){g.frame(1/45);if(g.p.d>nx){tr.push(1+g.riv.filter(r=>r.d>g.p.d).length);nx+=900}}const F=g.standings(),m=F.find(e=>e.r.me);return[m.place+1,g.p.falls,g.t.toFixed(0),tr.join(''),g.riv.map(r=>(r.done?(r.done-g.p.done).toFixed(0):'+')).join(' ')]}''');R.append(q)
            print(lv,k,'places',[x[0] for x in R],R,flush=True)
