from b import *
import subprocess
def make2():
    a=word('leckerli-one','Stupid',222,1.42,-.008,4);b=word('leckerli-one','Steep',290,1.3,-.004,3.5)
    a=A.translate(a,-a.bounds[0],0);b=A.translate(b,-b.bounds[0],0)
    a=A.translate(a,0,-14);b=A.translate(b,84,246);W=max(a.bounds[2],b.bounds[2])
    def fn_(x,y):
        t=x/W;k=.88+.3*t**1.4;return(x-.12*(y-110),(y-120)*k+120-165*t-34*math.sin(t*math.pi))
    a=smooth(warp(a,fn_),2.2);b=smooth(warp(b,fn_),2.6)
    P=np.array([c for g in geoms(b) for c in g.exterior.coords]);P=P[P[:,0]>b.bounds[0]+.6*(b.bounds[2]-b.bounds[0])];e=P[np.argmax(P[:,1])];st=e+np.array([3,-58]);x0=b.bounds[0]
    m=np.array([x0+40,st[1]+196])
    K=[(st,st+[-9,58],st+[-46,100],st+[-170,114]),(st+[-170,114],st+[-330,132],m+[150,2],m),(m,m+[-130,-2],m+[-215,-34],m+[-262,-112])]
    w=lambda t:(21+31*math.sin(min(1,t*1.18)*math.pi)**.85)*(1-t**4.5)+.15
    return a,b,K,w
def make3():
    from shapely.geometry import Point
    b=word('leckerli-one','Shreddie',250,1.5,.006,4.6);b=A.translate(b,-b.bounds[0],0);W=b.bounds[2]
    def fn_(x,y):
        t=x/W;k=1.0+.22*(1-t)**2*0+.24*t**1.5;return(x-.13*(y-110),(y-120)*k+120-210*t-46*math.sin(t*math.pi))
    b=smooth(warp(b,fn_),2.6);x0,y0,x1,y1=b.bounds
    P=np.array([c for g in geoms(b) for c in g.exterior.coords]);R=P[P[:,0]>x1-40];e=R[np.argmax(R[:,0])]
    st=e+np.array([-26,-6]);m=np.array([x0+150,y1+92])
    K=[(st,st+[62,-22],st+[104,44],st+[40,98]),(st+[40,98],st+[-60,182],m+[430,-52],m),(m,m+[-150,18],m+[-250,2],m+[-318,-84])]
    w=lambda t:(13+34*math.sin(min(1,max(0,t-.06)*1.2)*math.pi)**.9)*(1-t**10)+.15
    return None,b,K,w
def tailshape(K,w,dx=0,dy=0,n=160,lo=-1,hi=.92):
    pts,N,s=ribbon(K,None,n);W=np.array([w(t) for t in s]);k=(1-s**5)[:,None];pts=pts+k*np.array([dx,dy]);q=[]
    a=pts+N*(W*lo)[:,None];b=pts+N*(W*hi)[:,None]
    for i in range(len(a)-1):
        p=Polygon([a[i],a[i+1],b[i+1],b[i]]);q.append((p if p.is_valid else p.buffer(0)).buffer(.06))
    return smooth(unary_union(q),.6)
a,b,K,w=make3()
INK='#130920';steps=[('#ff7a1a',9,11),('#ff2566',18,22),('#6d28f0',27,33)]
tail=tailshape(K,w);B=smooth(unary_union([b,tail]),1.4)
pts,N,s=ribbon(K,None);W_=np.array([w(t) for t in s])
def cut(o):
    i=(s>.2);th=2.7*np.array([ss(.2,.42,t)*(1-ss(.9,1,t)*.6) for t in s]);A1=pts+N*(W_*o-th)[:,None];B1=pts+N*(W_*o+th)[:,None];ix=np.nonzero(i)[0][:-1];return unary_union([Polygon([A1[j],A1[j+1],B1[j+1],B1[j]]).buffer(.05) for j in ix])
cuts=unary_union([cut(-.36),cut(.3)])
def shB(dx,dy):return unary_union([ext(b,dx,dy)]+[tailshape(K,w,dx*i/7,dy*i/7,90) for i in range(8)])
LB=[(c,shB(dx,dy)) for c,dx,dy in reversed(steps)];
d=lambda c,p,e='':f'<path fill="{c}" d="{path(p)}" {e}/>'
def gloss(P,r=7,o=5):
    i=P.buffer(-r);g=i.difference(A.translate(i,o*.8,o));return g.buffer(-.8).buffer(.8)
def face(P,fill,key,c=None):
    f=P if c is None else P.difference(c);return[d(INK,P.buffer(6,resolution=14)),d(fill,f),d(key,gloss(P))]
def star(x,y,r):
    p=[];
    for k in range(4):
        t=k*math.pi/2;p.append((x+r*math.sin(t),y-r*math.cos(t)));t+=math.pi/4;p.append((x+r*.2*math.sin(t),y-r*.2*math.cos(t)))
    return Polygon(p)
base=unary_union([LB[0][1].buffer(17,resolution=18),tail.buffer(15)]);base=base.buffer(9).buffer(-9)
# close little pinholes in the backing
base=unary_union([Polygon(g.exterior,[h for h in g.interiors if Polygon(h).area>2600]) for g in geoms(base)])
S1=star(b.bounds[2]-150,b.bounds[1]+34,50);S2=star(b.bounds[2]+24,b.bounds[1]+250,34)
def out(name,bg=None):
    x0,y0,x1,y1=unary_union([base,S1.buffer(6)]).bounds;css='''<style>.lg-a,.lg-b,.lg-t,.lg-s{transform-box:fill-box;transform-origin:20% 90%}
.lg-base{animation:lgf .3s .05s both}.lg-a{animation:lga .55s cubic-bezier(.2,1.5,.4,1) both}.lg-b{animation:lga .6s .14s cubic-bezier(.2,1.5,.4,1) both}
.lg-s{transform-origin:50% 50%;animation:lgs 3.6s 1s ease-in-out infinite both}.lg-s+.lg-s{animation-delay:2.4s}
.lg-m{animation:lgm 4.8s 1.3s ease-in-out infinite both}
@keyframes lgf{from{opacity:0}}@keyframes lga{0%{opacity:0;transform:translate(-90px,40px) rotate(-7deg) scale(.7)}45%{opacity:1}100%{transform:none}}
@keyframes lgs{0%,60%,100%{transform:scale(0) rotate(-40deg)}22%{transform:scale(1.05) rotate(0)}34%{transform:scale(.9) rotate(6deg)}}
@keyframes lgm{0%,55%{transform:translateX(-500px)}85%,100%{transform:translateX(1500px)}}
@media(prefers-reduced-motion:reduce){.lg-a,.lg-b,.lg-s,.lg-m,.lg-base{animation:none}.lg-m{opacity:0}}</style>'''
    defs='<defs><linearGradient id="lgga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#fff6e0"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient><linearGradient id="lggb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe6"/><stop offset=".3" stop-color="#fff05a"/><stop offset=".62" stop-color="#ffc814"/><stop offset="1" stop-color="#ff8a0c"/></linearGradient><linearGradient id="lggs"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="lgc"><path d="'+path(B.difference(cuts),.4)+'"/></clipPath></defs>'
    o=[d(INK,base,'class="lg-base"'),'<g class="lg-b">',d(INK,unary_union([b,tail]).buffer(13,resolution=16))]+[d(c,p) for c,p in LB]+face(B,'url(#lggb)','#fffbd6',cuts)+['</g>',f'<g clip-path="url(#lgc)"><path class="lg-m" fill="url(#lggs)" d="M{x0:.0f},{y0:.0f}h150l-160,{y1-y0:.0f}h-150z"/></g>']+[d('#fff',s_,'class="lg-s"') for s_ in(S1,S2)]
    r=f'<rect x="-2000" y="-2000" width="6000" height="6000" fill="{bg}"/>' if bg else ''
    q=8;open(name,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-q:.0f} {y0-q:.0f} {x1-x0+2*q:.0f} {y1-y0+2*q:.0f}" role="img" aria-label="Shreddie">{"" if bg else css}{defs}{r}{"".join(o)}</svg>')
    return (x1-x0)/(y1-y0)
print(out('/home/claude/art/out/logo4.svg'))
from PIL import Image
I=[]
for i,bg in enumerate(['#12716c','#d6256a','#12091f','#e8f2ff']):
    out(f'e{i}.svg',bg)
    s_=open(f'e{i}.svg').read().replace('class="lg-m"','opacity="0"');open(f'e{i}.svg','w').write(s_)
    subprocess.run(['rsvg-convert','-w','900' if i<1 else '450',f'e{i}.svg','-o',f'e{i}.png']);I.append(Image.open(f'e{i}.png').convert('RGB'))
S=Image.new('RGB',(1350,max(I[0].height,I[1].height*3)));S.paste(I[0],(0,0));[S.paste(I[k],(900,(k-1)*I[1].height)) for k in(1,2,3)];S.save('s4.jpg')
