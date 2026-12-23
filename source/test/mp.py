import sys;sys.path.insert(0,'/home/claude/v2')
import t2,os,time,json
from t2 import STEP,sheet
from playwright.sync_api import sync_playwright
from pv import route as rt0
def route(r):
    u=r.request.url.split('?')[0]
    if u in('http://g/','http://g/index.html'):return r.fulfill(path='/home/claude/v2/index.html',content_type='text/html')
    return rt0(r)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-timer-throttling','--disable-renderer-backgrounding'])
    c=b.new_context(viewport={'width':390,'height':760},has_touch=True,is_mobile=True);c.route('**/*',route);c.add_init_script('window.__stop=1;try{localStorage.setItem("steep_how1","1")}catch{}')
    def mk(q=''):
        g=c.new_page();g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') and 'GL Driver' not in m.text and 'ERR_FAILED' not in m.text else 0);g.on('pageerror',lambda e:print('ERR',e.stack[:600]));g.goto('http://g/?net=local'+q);g.wait_for_function('window.__ok',timeout=150000);g.wait_for_timeout(300);return g
    def shot(g,n):g.evaluate('__g.render()');g.screenshot(path=f'/home/claude/v2/s_{n}.jpg',type='jpeg',quality=85)
    A=mk();A.locator('#multi').tap();A.wait_for_timeout(200);shot(A,'m_out');A.locator('#mpn').fill('Max');A.locator('#mpc button').nth(2).tap();A.locator('#mpnew').tap();A.wait_for_function('__g.MP.room');code=A.evaluate('__g.MP.NET.code');print('room',code,A.evaluate('__g.MP.link()'))
    B=mk('&room='+code);shot(B,'m_join');B.locator('#mpn').fill('Leo');B.locator('#mpjoin').tap();B.wait_for_function('__g.MP.room',timeout=25000)
    B.locator('#mpc button').nth(4).tap();A.wait_for_timeout(600);A.locator('#mplvb').tap();A.wait_for_timeout(200);A.locator('#cards button').nth(1).tap();A.wait_for_timeout(700);shot(A,'m_a');shot(B,'m_b');print('B sees mountain',B.evaluate("document.getElementById('mplv').textContent"),'taken',B.evaluate("[...document.querySelectorAll('#mpc button')].map(b=>b.disabled)"))
    t=time.time();A.locator('#mpgo').tap();A.wait_for_function("__g.st=='count'",timeout=120000);B.wait_for_function("__g.st=='count'",timeout=30000);print('both loaded',round(time.time()-t,1))
    info="[__g.p.c.id,__g.p.nick,__g.lvl,__g.riv.map(r=>[r.c.id,r.nick,r.net,r.slot])]";print(A.evaluate(info));print(B.evaluate(info))
    for g in(A,B):g.evaluate('__g.auto(true)')
    errs=[]
    def both(n,chk=False):
        for i in range(n):
            for g in(A,B):g.evaluate(STEP,[4,0])
            A.wait_for_timeout(45)
            if chk and i%6==0:
                a=A.evaluate("[__g.p.d,__g.p.x,__g.p.y,__g.p.air,__g.riv.find(r=>r.nick=='Leo').d,__g.riv.find(r=>r.nick=='Leo').y]");bb=B.evaluate("[__g.p.d,__g.p.x,__g.p.y,__g.p.air,__g.riv.find(r=>r.nick=='Max').d,__g.riv.find(r=>r.nick=='Max').y]");errs.append((abs(a[4]-bb[0]),abs(bb[4]-a[0]),abs(a[5]-bb[2])))
    both(110,True);errs.sort();print('position gap m: median %.2f worst %.2f, height median %.2f'%(sorted(e[0] for e in errs)[len(errs)//2],max(e[0] for e in errs),sorted(e[2] for e in errs)[len(errs)//2]))
    # stand Max next to Leo and swing
    B.evaluate("__g.auto(false)");A.evaluate("__g.auto(false)");
    bd=B.evaluate("[__g.p.d,__g.p.u]");both(20)
    bd=B.evaluate("[__g.p.d,__g.p.u,__g.p.v]");A.evaluate("([d,u,v])=>{const p=__g.p;p.d=d;__g.setU(u-2.4);p.v=v;p.air=false;p.rail=null;p.crash=0;p.atkCd=0;p.y=__g.ground(d,u-2.4,1e9);__g.camReset()}",bd);B.evaluate("__g.p.inv=0;__g.p.un=0;__g.p.inf=false");both(3)
    A.keyboard.down('h');both(3);shot(A,'m_hit');A.keyboard.up('h');both(6);shot(B,'m_got');print('kos',A.evaluate('__g.p.kos'),'Leo falls',B.evaluate("[__g.p.falls,__g.p.crash>0,document.getElementById('toast').textContent]"))
    ok=0
    for q in range(5):
        both(34);B.evaluate("()=>{const p=__g.p;p.inv=0;p.un=0;p.inf=false;p.crash=0;p.atk=0}");f0=B.evaluate('__g.p.falls');r=A.evaluate("()=>{const v=__g.riv.find(r=>r.nick=='Leo');v.inv=0;v.un=0;v.inf=false;v.crash=0;v.atk=0;return __g.knock(__g.p,v)}");both(6);f1=B.evaluate('__g.p.falls');ok+=(r and f1>f0);print('hit',q,'landed',r,'Leo falls',f0,'->',f1)
    print('direct hits delivered',ok,'of 5')
    for g in(A,B):g.evaluate('__g.auto(true)')
    both(8);shot(A,'m_run')
    while A.evaluate('__g.st')!='res' or B.evaluate('__g.st')!='res':both(15)
    both(80);S="document.getElementById('stand').innerText.replace(/\\n+/g,' ')+' | '+document.getElementById('wr').textContent+' | '+document.getElementById('wt').textContent";print('A',A.evaluate(S));print('B',B.evaluate(S));shot(A,'m_res')
    A.locator('#mpre').tap();B.locator('#mpre').tap();A.wait_for_timeout(400);print('lobby',A.evaluate("[__g.st,__g.MP.on,__g.MP.NET.peers.size,__g.MP.NET.phase]"))
    # race again, host quits mid race: the other keeps going with the computer riders
    A.locator('#mpgo').tap();B.wait_for_function("__g.st=='count'",timeout=60000);A.wait_for_function("__g.st=='count'");[g.evaluate('__g.auto(true)') for g in(A,B)];both(80);A.close();t=time.time()
    for i in range(260):B.evaluate(STEP,[4,0]);B.wait_for_timeout(45)
    print('host left: B host?',B.evaluate("[__g.MP.NET.isHost,__g.st,__g.p.d|0,__g.riv.map(r=>[r.c.id,r.net,r.d|0,r.nick])]"))
