from lg import *
import json
def smooth(p,r):return p.buffer(r,resolution=16).buffer(-2*r,resolution=16).buffer(r,resolution=16)
def make(fn='leckerli-one',bold=(5,6),out='b',cap=(1.5,1.62),acc='#ffc21a',bg='#12716c',bare=False):
    a=word(fn,'Stupid',196,cap[0],-.012,bold[0]);b=word(fn,'Steep',262,cap[1],-.012,bold[1])
    a=A.translate(a,-a.bounds[0],0);b=A.translate(b,-b.bounds[0],0);wa=a.bounds[2];wb=b.bounds[2]
    a=A.translate(a,60,0);b=A.translate(b,20,212);W=max(wa+60,wb+20)
    def fn_(x,y):
        t=x/W;k=.9+.26*t**1.5;return(x-.10*(y-110),(y-120)*k+120-150*t-70*math.sin(t*math.pi)*.5)
    a=smooth(warp(a,fn_),2.2);b=smooth(warp(b,fn_),2.6)
    # ---- tail: the last p runs down, turns and carves back under the whole word
    P=np.array([c for g in geoms(b) for c in g.exterior.coords]);P=P[P[:,0]>b.bounds[0]+.6*(b.bounds[2]-b.bounds[0])];e=P[np.argmax(P[:,1])]
    st=e+np.array([4,-46]);x0=b.bounds[0]
    K=[(st,st+[-10,52],st+[-60,96],st+[-190,104]),(st+[-190,104],st+[-420,118],(x0+130,st[1]+60+92),(x0-120,st[1]+60+176))]
    w=lambda t:(20+30*math.sin(min(1,t*1.25)*math.pi)**.8)*(1-t**3.2)+.2
    tail=strip(K,lambda t:-w(t)*(1. if t<.15 else 1),lambda t:w(t)*.9)
    tail=smooth(unary_union([tail]),.8)
    cuts=unary_union([strip(K,lambda t,o=o:w(t)*o-2.6*ss(.3,.42,t)-.0,lambda t,o=o:w(t)*o+2.6*ss(.3,.42,t)) for o in(-.38,.3)])
    B=smooth(unary_union([b,tail]),1.5);tcol=tail.difference(b.buffer(3))
    return a,b,tail,B,cuts,K,w
def ss(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def ext(p,dx,dy,n=14):return unary_union([A.translate(p,dx*i/n,dy*i/n) for i in range(n+1)])
def svgout(R,out,bg):
    a,b,tail,B,cuts,K,w=R
    INK='#140a22'
    # stacked 70s drop: each step a new colour
    steps=[('#ff8a1f',9,11),('#ff2f6d',18,22),('#7a2cff',27,33)]
    d=lambda c,p,e='':f'<path fill="{c}" d="{path(p)}" {e}/>'
    o=[];front=B.difference(cuts)
    sh=lambda P:[(c,ext(P,dx,dy)) for c,dx,dy in reversed(steps)]
    allsh=unary_union([ext(a,27,33),ext(B,27,33)])
    o.append(d(INK,allsh.buffer(15,resolution=16)));o.append(d('#fff',allsh.buffer(21,resolution=16).difference(allsh.buffer(14,resolution=16)))) if 0 else None
    def lay(P,fill,key,cut=None):
        q=[]
        for c,s in sh(P):q.append(d(c,s))
        q.append(d(INK,P.buffer(5.5,resolution=12)));q.append(d(fill,P if cut is None else P.difference(cut)))
        # gloss: thin inner light along the upper left
        inn=P.buffer(-6.5);g=inn.difference(A.translate(inn,4.2,5.2)).buffer(-.7).buffer(.7);q.append(d(key,g,'opacity=".95"'));return q
    o+=[f'<g class="lg-a">']+lay(a,'url(#ga)','#ffffff')+['</g>']
    o+=[d(INK,ext(B,0,0).buffer(13,resolution=16)) ]+[f'<g class="lg-b">']+lay(B,'url(#gb)','#fff6c8',cuts)+['</g>']
    x0,y0,x1,y1=allsh.buffer(18).bounds
    defs='<defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fff4dc"/><stop offset="1" stop-color="#ffdca6"/></linearGradient><linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe94a"/><stop offset=".6" stop-color="#ffc414"/><stop offset="1" stop-color="#ff9a12"/></linearGradient></defs>'
    open(out+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-30:.0f} {y0-30:.0f} {x1-x0+60:.0f} {y1-y0+60:.0f}">{defs}<rect x="-900" y="-900" width="3000" height="3000" fill="{bg}"/>{"".join(o)}</svg>')
if __name__=='__main__':
    import subprocess
    for i,(f,bo,cp) in enumerate([('leckerli-one',(5,6),(1.5,1.62)),('oleo-script',(3,4),(1.4,1.5)),('kaushan-script',(9,11),(1.25,1.3)),('lily-script-one',(2,3),(1.35,1.45))]):
        svgout(make(f,bo,cap=cp),f'b{i}',['#12716c','#d6256a','#2a2f7a','#e86a12'][i]);subprocess.run(['rsvg-convert','-w','900',f'b{i}.svg','-o',f'b{i}.png'])
    from PIL import Image
    I=[Image.open(f'b{i}.png').convert('RGB') for i in range(4)];h=max(i.height for i in I);S=Image.new('RGB',(1800,h*2))
    for k,i in enumerate(I):S.paste(i,(k%2*900,k//2*h))
    S.save('s.jpg')
