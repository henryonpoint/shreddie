from t2 import *
from PIL import Image
with sync_playwright() as p:
    b,pg=page(p,390,760,True,1);k=[]
    for w,h,i in((390,844,1),(390,760,0),(390,664,4),(375,550,6),(780,360,3),(900,560,5),(1440,820,2)):
        pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(150);pg.evaluate(f"__g.choose({i})");pg.evaluate(STEP,[60,0]);pg.wait_for_timeout(600);shot(pg,f'fq{len(k)}');k.append(Image.open(f'/home/claude/v2/s_fq{len(k)}.jpg'))
    W=Image.new('RGB',(2370,850));x=0
    for im in k[:4]:W.paste(im,(x,0));x+=395
    W=W.resize((2370,1400));W.paste((0,0,0),(0,0,2370,1400));x=0
    for im in k[:4]:W.paste(im,(x,0));x+=395
    W.paste(k[4],(1585,0));W.paste(k[5],(0,850));W.paste(k[6].resize((950,541)),(910,850));W.save('/home/claude/v2/fr.jpg',quality=88)
