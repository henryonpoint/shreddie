# ================= CHAN: football jersey over a black base layer, gray joggers, retro high-tops, lone star cap =================
JO=[i for i,(o,p) in enumerate(parts) if o.name.split('.')[0]=='jacket'][0];oj,pj=parts[JO];vj=g.co(oj)
parts[JO]=(oj,['jacket' if (q=='trim' and vj[list(oj.data.polygons[i].vertices)][:,2].mean()<hy+.12 and abs(vj[list(oj.data.polygons[i].vertices)][:,0].mean())<.34) else ('shirt' if q=='trim' else q) for i,q in enumerate(pj)])
# shoulder pads under the jersey
a_=J['uarmL'];v=g.co(oj);nn_=g.nor(oj);k_=np.exp(-((np.abs(v[:,0])-abs(a_[0])*.92)/.085)**2-((v[:,2]-a_[1]-.05)/.075)**2);g.setco(oj,v+(nn_*.5+np.array((0,0,.75)))*(k_*.040)[:,None]+np.stack([np.sign(v[:,0])*k_*.016,0*k_,0*k_],1));g.smooth(oj,3,.4)
def relax(o,w,n,push=0):
    v0=g.co(o);g.smooth(o,n,.5);v1=g.co(o);g.setco(o,v0+(v1-v0)*w[:,None])
    if push:g.setco(o,g.co(o)+g.nor(o)*(push*w)[:,None])
_v=g.co(oj);_w=(1-np.clip(armW(oj)*2.5,0,1))*np.clip((hy+.22-_v[:,2])/.12,0,1);relax(oj,_w,45,.012)
n0=len(oj.data.polygons);ext(oj,lambda p:p.z<hy+.03 and abs(p.x)<.4,3,lambda k,p,c:Vector((c.x+(p.x-c.x)*1.01,c.y+(p.y-c.y)*1.012,p.z-.020)));pj=parts[JO][1];parts[JO]=(oj,list(pj)+['jacket']*(len(oj.data.polygons)-len(pj)))
_v=g.co(oj);relax(oj,(1-np.clip(armW(oj)*2.5,0,1))*np.clip((hy+.10-_v[:,2])/.05,0,1),16,.006)
PO=[o for o,p in parts if o.name.split('.')[0]=='pants'][0];_v=g.co(PO);relax(PO,np.clip((hy-.12-_v[:,2])/.1,0,1)*.85,14,.004)
BV=bvh_of(OUT);JV=bvh_of(['jacket'])
# white V at the neck
nz=J['neck'][2]
for s in(-1,1):
    C=[];N=[]
    for t in np.linspace(0,1,14):
        q,nn=front(JV,s*(.004+.094*t),nk-.105+.125*t**1.15);C.append(q+nn*.004);N.append(nn)
    tape(C,N,.026,.007,'trim')
# wide jersey sleeves with stripes, ending above the elbow
for s in'LR':
    a_=J['uarm'+s];l=J['larm'+s];d=(l-a_)/np.linalg.norm(l-a_);L=np.linalg.norm(l-a_)
    ring(JV,a_+d*L*.70,.052,'jacket',th=.020,off=.010,ax=d,r=.18,n=36);ring(JV,a_+d*L*.615,.017,'trim',th=.010,off=.010,ax=d,r=.18,n=36);ring(JV,a_+d*L*.535,.017,'trim',th=.007,off=.008,ax=d,r=.18,n=36)
# joggers: ribbed cuffs, drawstring
PV=bvh_of(['pants','btL','btR'])
for s in'LR':legring(PV,s,fy+.262,.056,'pants',None,th=.013,off=.003)
for s in(-1,1):
    P=[(s*.020,hy-.118),(s*.034,hy-.150),(s*.032,hy-.205)];C=[];N=[]
    for x,y in P:q,nn=front(PV,x,y);C.append(q+nn*.006);N.append(nn)
    tape(spl(C,5),np.repeat(np.array([[0,-1,.1]]),11,0),.011,.006,'trim');plate(C[-1]+np.array((0,0,-.006)),N[-1],.014,.022,.010,'strap','rect')
# high-tops: padded collar, ankle strap, wrapped toe
BT2=bvh_of(['btL','btR'])
for s in'LR':
    legring(BT2,s,fy+.196,.044,'glove',None,th=.014,off=.002);legring(BT2,s,fy+.132,.028,'strap','frame',th=.008,off=.004)
# watch
h_=J['handL'];l=J['larmL'];d=(l-h_)/np.linalg.norm(l-h_);w0=h_+d*.125;ring(JV,w0,.024,'strap',th=.009,off=.004,ax=d,r=.15,n=26);q,nn=snap(JV,hz(w0),hz((.55,.35,.75)),.15);plate(q,nn,.048,.048,.018,'gold','disc',off=.008);plate(q+nn*.012,nn,.036,.036,.013,'frame','disc',off=.008)
# ---- hair, short, black, a little of it loose at the temples
HB=bvh_of(['head'])
def hug(a,y,off):
    d=out_(a);q,nn=snap(HB,(d.x*.05,-czh+d.y*.05,y),d,.17);return Vector(q)+d*off
# hair under the cap: one smooth short layer that hugs the skull and tapers to nothing
HL_=[(1.10,.054),(1.22,.034),(1.34,.012),(1.48,.010),(1.60,.022),(1.80,.026),(2.02,.012),(2.3,-.020),(2.7,-.048),(math.pi,-.056)]
P=[];Fa=[];N_,M_=110,12
for i in range(N_+1):
    a=1.10+(TAU-2.20)*i/N_;b_=min(a,TAU-a);y1=ey+np.interp(b_,[q[0] for q in HL_],[q[1] for q in HL_]);y0=ey+.082
    for j in range(M_+1):t=j/M_;e_=min(1,(b_-1.10)/.06+.05);P.append(tuple(hug(a,y0+(y1-y0)*t,-.001+(.0085*(1-t**2.2))*e_)))
P=np.array(P).reshape(N_+1,M_+1,3)
for _ in range(3):P[1:-1]=.5*P[1:-1]+.25*(P[:-2]+P[2:])
for i in range(N_):
    for j in range(M_):Fa.append([i*(M_+1)+j,(i+1)*(M_+1)+j,(i+1)*(M_+1)+j+1,i*(M_+1)+j+1])
o=fixn(g.mk('band',P.reshape(-1,3),Fa));add(o,'hair')
# ---- ball cap: fitted crown with a tall front panel, rim lower at the back, and a real curved bill
NC0=len(parts)
rim=lambda a:ey+.063+.021*math.cos(a)
CT=top+.043;K0=1.10
def crown(a,t,off=0.):
    f=max(0,math.cos(a));y0=rim(a);y=y0+(CT-y0)*t;pw=2.15+.75*f**1.5;k=K0*(max(0.,1-t**pw))**(1/2.25)
    return ell(a,k+off/hw,y)
n,m=84,22;P=[];Fa=[]
for i in range(n):
    a=-math.pi+TAU*i/n
    for j in range(m+1):P.append(crown(a,min(.9995,math.sin(j/m*math.pi/2))))
for i in range(n):
    for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1])
Fa.append([i*(m+1)+m for i in range(n)]);o=fixn(g.mk('band',np.array(P),Fa));g.mod(o,'SOLIDIFY',thickness=.006,offset=-1);add(o,'hat')
W_=[-math.pi+TAU*i/100 for i in range(100)]
tape([tuple(ell(a,K0+.012,rim(a)+.008)) for a in W_],[(math.sin(a),-math.cos(a),0) for a in W_],.018,.0025,'hat',closed=True,name='band')
# six panels: fine seams from the button down
for q in range(6):
    a=math.pi/6+q*math.pi/3;C=[crown(a,t,.0008) for t in np.linspace(.12,.985,14)];N=[(math.sin(a)*(1-t),-math.cos(a)*(1-t),.2+t) for t in np.linspace(.12,.985,14)];tape([tuple(c) for c in C],N,.0045,.0014,'hat',name='band')
# bill: grows straight out of the front, sides curl down
P=[];Fa=[];n,m=34,12;A_=.86
for i in range(n+1):
    u=-1+2*i/n;a=u*A_;p0=ell(a,K0-.01,rim(a)+.004);ln=.108*(1-abs(u)**2.6)**.62
    for j in range(m+1):
        t=j/m;x=p0.x*(1+.05*t);P.append(Vector((x,p0.y-ln*t,p0.z-(.014*t*t+2.1*x*x*t**.8)*(ln/.108)+.006*math.sin(t*math.pi))))
for i in range(n):
    for j in range(m):Fa.append([i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j])
o=fixn(g.mk('band',np.array([tuple(p) for p in P]),Fa));g.mod(o,'SOLIDIFY',thickness=.007,offset=0);add(o,'scarf')
def decal(tc,R,off,part,th=.005):
    c=crown(0,tc);e=(crown(0,tc+.02)-crown(0,tc-.02)).length/.04
    L=[((R if i%2==0 else R*.40)*math.sin(i*math.pi/5),(R if i%2==0 else R*.40)*math.cos(i*math.pi/5)) for i in range(10)];L=[tuple(np.array(L[i])*(1-t)+np.array(L[(i+1)%10])*t) for i in range(10) for t in(0,.5)];M_=len(L);rad=abs(c.y+czh);P=[crown(0,tc,off)];Fa=[]
    for q in(.4,.75,1.):
        for x,y in L:P.append(crown(x*q/(hw*K0)*1.0,tc+y*q/e,off))
    for i in range(M_):Fa.append([0,1+i,1+(i+1)%M_])
    for l_ in range(2):
        for i in range(M_):Fa.append([1+l_*M_+i,1+(l_+1)*M_+i,1+(l_+1)*M_+(i+1)%M_,1+l_*M_+(i+1)%M_])
    o=fixn(g.mk('band',np.array([tuple(p) for p in P]),Fa));g.mod(o,'SOLIDIFY',thickness=th,offset=0);add(o,part)
decal(.46,.036,.003,'frame')
ball(tuple(ell(0,.0,CT+.001)),.009,'scarf',2,None,(1,1,.6));parts[-1][0].name='band'
import os
if os.environ.get('CH_BARE'):
    for o,p in parts[NC0:]:g.setco(o,g.co(o)*0+np.array((0,0,ey)))
G0_=len(parts)
# ---- sunglasses: flat classic frames that actually sit on the nose
EX_,EY_=eyeL[0]*1.06,ey-.0035
def wf(k):        # lens outline: flat brow line, lifted outer corner, round bottom. inner side = -x
    A=[(-.029,.0165),(-.012,.0195),(.010,.0205),(.0315,.0205),(.0345,.0165),(.0325,.002),(.0265,-.0135),(.013,-.0215),(-.004,-.0215),(-.0185,-.0165),(-.0275,-.004),(-.0305,.008)]
    P=spl(A+[A[0]],4)[:-1];return P*k*np.array((.93,.90))
prof_=lambda X:-.28*max(0,abs(X)-.012)**1.25*1.6
zb_=-9.
for x in np.linspace(-EX_-.039,EX_+.039,53):
    for y in np.linspace(EY_-.027,EY_+.026,14):
        h=HB.ray_cast(Vector((x,-1.,y)),Vector((0,1,0)),2.)
        if h[0] is not None:zb_=max(zb_,-h[0].y-prof_(x)-.34*max(0,EY_-y))
zb_+=.0042                                    # the bridge of the nose may just touch
def F3(X,Y,dz=0):return Vector((X,-(zb_+prof_(X)+dz+.34*max(0,-Y)),EY_+Y))
O_=wf(1.);cen=O_.mean(0);M_=len(O_)
for s in(-1,1):
    # lens, very slightly domed
    P=[F3(s*(EX_+cen[0]),cen[1],.0035)];Fa=[]
    for q in(.5,1.):
        for x,y in O_:P.append(F3(s*(EX_+cen[0]+(x-cen[0])*q),cen[1]+(y-cen[1])*q,.0035*(1-q*q)+.0005))
    for i in range(M_):Fa+=[[0,1+i,1+(i+1)%M_],[1+i,1+M_+i,1+M_+(i+1)%M_,1+(i+1)%M_]]
    add(fixn(g.mk('lens',np.array([tuple(p) for p in P]),Fa)),'pack')
    # frame: a flat band with a front face, thicker along the brow
    P=[];Fa=[]
    for i,(x,y) in enumerate(O_):
        t=O_[(i+1)%M_]-O_[i-1];nn=np.array((t[1],-t[0]));nn/=np.linalg.norm(nn)
        if nn.dot(O_[i]-cen)<0:nn=-nn
        w=.0036+.0030*max(0,nn[1])**2+.0012*max(0,nn[0]);a=O_[i]-nn*.0008;b_=O_[i]+nn*w
        for (u,dz) in((a,-.003),(a,.0040),(b_-nn*.0008,.0048),(b_,.0036),(b_,-.003)):P.append(F3(s*(EX_+u[0]),u[1],dz))
    for i in range(M_):
        for r in range(5):k=(i+1)%M_;Fa.append([i*5+r,k*5+r,k*5+(r+1)%5,i*5+(r+1)%5])
    add(fixn(g.mk('gl',np.array([tuple(p) for p in P]),Fa)),'strap')
    # arms: slim, hugging the temple, hooked over the ear
    h0=F3(s*(EX_+.0340),.0140,-.001);a0=math.atan2(abs(h0.x)/hw,-(h0.y+czh)/hd);C=[h0]+[hug(s*(a0+(1.50-a0)*t),EY_+.0140-.003*t,.0055) for t in(.3,.55,.8,1.)];C=spl([tuple(c) for c in C],5)
    tape(C,[(math.sin(s*(a0+(1.5-a0)*t)),-math.cos(a0+(1.5-a0)*t),0) for t in np.linspace(0,1,len(C))],.0085,.0028,'strap',name='band',taper=lambda t:1-.45*t)
# bridge
xi_=EX_-.0265;P=[];Fa=[];N_=9
for i in range(N_):
    t=i/(N_-1)*2-1;x=t*xi_;up=.0130-.0035*(1-t*t)
    for y,dz in((up+.0032,-.002),(up+.0032,.0044),(up-.0032,.0044),(up-.0032,-.002)):P.append(F3(x,y,dz))
for i in range(N_-1):
    for r in range(4):Fa.append([i*4+r,(i+1)*4+r,(i+1)*4+(r+1)%4,i*4+(r+1)%4])
add(fixn(g.mk('gl',np.array([tuple(p) for p in P]),Fa)),'strap')
import os
from mathutils import Euler as mathutils_E
def _ok(o):
    try:return bool(o.name)
    except ReferenceError:return False
if os.environ.get('CH_B'):   # off his face, hooked on the front of the collar
    GP_=[(k,o,p) for k,(o,p) in enumerate(parts) if k>=G0_];q,nn=front(JV,0,nk-.112);c0_=np.array((0,-zb_,EY_));R_=np.array(mathutils_E((-.30,0,.10)).to_matrix())
    for k,o,p in GP_:
        if o.name.startswith('band'):bpy.data.objects.remove(o)
        else:g.setco(o,(g.co(o)-c0_)@R_.T+np.array((0.0,q[1]-.022,nk-.118)));o.name='petal'
    parts[:]=[(o,p) for k,(o,p) in enumerate(parts) if k<G0_]+[(o,p) for k,o,p in GP_ if not (o is None or k in [k for k,o2,_ in GP_ if not _ok(o2)])]
bootstraps([fy+.045],'strap','frame',.018) if 0 else None
