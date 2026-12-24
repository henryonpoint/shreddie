
# ---- hair peeking out, then the hard helmet with its own ear flaps
cap(.008,ey+.052,-.62,'hr','hair',5)
for s in(-1,1):
    for q in range(6):lock([ell(s*(1.02+q*.09),1.0,ey+.075),ell(s*(1.05+q*.09),1.07,ey+.03),ell(s*(1.03+q*.09),1.02,ey-.03-.006*(q%3))],.016,'hair',.55,8,6)
HT=top+.078;YE=ey+.035;KH=1.23
def sm_(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def ylo(a):
    a=abs(a);return ey+.055-.135*sm_(.84,1.16,a)+.028*sm_(1.75,2.5,a)
def hk(y):
    if y>=YE:t=(y-YE)/(HT-YE);return KH*math.sqrt(max(0.,1-t**2.05))
    return KH*(1-.05*((YE-y)/.1)**1.6)
def shell(name,part,dk,n=84,m=15,lo=lambda a:ylo(a)):
    P=[];Fa=[]
    for i in range(n):
        a=-math.pi+TAU*i/n
        for j in range(m+1):
            t=j/m;y0=lo(a);y=y0+(HT-.0006-y0)*math.sin(t*math.pi/2)**.94;P.append(ell(a,max(.02,hk(y)+dk),y+dk*.09*t))
    for i in range(n):
        for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1])
    Fa.append([i*(m+1)+m for i in range(n)]);o=fixn(g.mk(name,np.array(P),Fa))
    v=g.co(o);nn=g.nor(o)
    if ((v-np.array((0,-czh,ey+.05)))*nn).sum()<0:o.data.flip_normals()
    return add(o,part)
shell('b','hat',0)
# orange piping round the opening
n=96;tape([ell(a,hk(ylo(a))+.012,ylo(a)) for a in np.linspace(-math.pi,math.pi,n,endpoint=False)],[(math.sin(a),-math.cos(a),-.55) for a in np.linspace(-math.pi,math.pi,n,endpoint=False)],.017,.011,'gold',closed=True,name='band')
# dark padding inside the opening
tape([ell(a,hk(ylo(a))-.07,ylo(a)+.006) for a in np.linspace(-math.pi,math.pi,n,endpoint=False)],[(math.sin(a),-math.cos(a),-.9) for a in np.linspace(-math.pi,math.pi,n,endpoint=False)],.05,.012,'strap',closed=True,name='band')
# soft round ear pads
for s in(-1,1):plate(np.array(ell(s*1.5,hk(ey-.02)-.01,ey-.022)),(s,-.08,0),.074,.088,.022,'strap','disc',bev=.25)
# crown vents
for s in(-1,1):
    for k in range(2):
        a=s*(.95+k*.95);y=ey+.172;p=np.array(ell(a,hk(y)+.004,y));plate(p,(math.sin(a)*.8,-math.cos(a)*.8,.62),.022,.058,.006,'strap','disc',rot=0)
# goggles parked on the forehead, strap right round the shell
goggles(ey+.105,1.285,.036,w=.98)
band(ey+.078,ey+.114,hk(ey+.078)+.022,hk(ey+.114)+.022,'gold',a0=.92,a1=TAU-.92,th=.012,rows=5)
# chin strap
for s in(-1,1):
    lock([ell(s*1.28,1.1,ey-.072),ell(s*1.1,1.02,ey-.115),ell(s*.7,.96,ey-.150),Vector((0,-(hf-.045),ey-.156))],.0068,'strap',.6,14,6,tip=1.)
# ---- orange zip, wrist bands, hem
for s in'LR':
    h_=J['hand'+s];l=J['larm'+s];d=(l-h_)/np.linalg.norm(l-h_);b_=bvh_of(['jacket']);ring(b_,h_+d*.115,.024,'gold',th=.008,off=.004,ax=d,r=.13,n=30)
strap(BV,[(0,nk+.045,.13),(0,nk-.02,.17),(0,nk-.14,.2),(0,nk-.28,.2),(0,nk-.42,.2),(0,hy+.03,.2),(0,hy-.045,.2)],.021,'gold',n=8,th=.008,off=.002)
bootstraps([fy+.03,fy+.085],'strap','strap',.02)

# stand-up collar
C=[];N=[]
for i in range(60):
    a=i/60*TAU;c=np.array((0,nk+.042,J['neck'][2]+.004));C.append(hz((math.sin(a)*.099,nk+.040-.02*math.cos(a),c[2]+.098*math.cos(a))));N.append(hz((math.sin(a),-.22,math.cos(a))))
tape(C,N,.082,.02,'trim',closed=True,name='strap')
strap(bvh_of(['strap']),[(0,nk+.058,.14),(0,nk+.03,.14),(0,nk-.02,.16)],.021,'gold',n=5,th=.008,off=.003)
