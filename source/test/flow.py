from t2 import *
with sync_playwright() as p:
    b,pg=page(p,390,760,True,2);k=[]
    def S(n):shot(pg,n);k.append(n)
    pg.locator('#chips button').nth(6).tap();pg.evaluate(STEP,[70,0]);S('f0');pg.locator('#chips button').nth(3).tap();pg.evaluate(STEP,[70,0]);S('f1')
    pg.locator('#chips button').nth(0).tap();pg.locator('#go').tap();pg.locator('#cards button').nth(0).tap();pg.evaluate(STEP,[45,0]);S('f2');pg.evaluate(STEP,[240,0]);print(pg.evaluate('__g.st'))
    pg.evaluate("document.getElementById('pz').click()");print('pause',pg.evaluate("!document.getElementById('pau').classList.contains('hide')"));pg.locator('#resume').tap()
    bb=pg.locator('#bj').bounding_box();cd=pg.context.new_cdp_session(pg);P=lambda t,x:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':x})
    P('touchStart',[{'x':80,'y':640,'id':1},{'x':bb['x']+50,'y':bb['y']+50,'id':2}]);P('touchMove',[{'x':120,'y':640,'id':1},{'x':bb['x']+50,'y':bb['y']+50,'id':2}]);pg.evaluate(STEP,[3,0]);print('touch',pg.evaluate("[__g.I.x,__g.I.jump]"));P('touchEnd',[]);pg.evaluate(STEP,[3,0]);print(pg.evaluate("[__g.I.x,__g.I.jump,__g.p.air]"))
    pg.evaluate("__g.auto(true)")
    while pg.evaluate(STEP,[30,0])[0]!='fin':pass
    pg.evaluate(STEP,[150,0]);S('f3');pg.evaluate(STEP,[120,0]);print(pg.evaluate('__g.st'));S('f4');pg.locator('#again').tap();print('again',pg.evaluate(STEP,[300,0]));pg.evaluate("document.getElementById('pz').click()");pg.locator('#quit').tap();print('quit',pg.evaluate(STEP,[30,0]));S('f5')
    sheet(k,6,'/home/claude/v2/fsheet.jpg',.55)
