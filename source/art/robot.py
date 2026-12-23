# Slappy: a wind-up toy robot built on the same skeleton as the other riders. x = his left, y = up, z = forward.
import json,sys,numpy as np
sys.path.insert(0,'/home/claude/art')
import hands as H
from hands import cap,su,ell,U,ss,b6
Q=json.load(open(H.SRC+'r_Queso.json'));J={k:np.array(v) for k,v in Q['joints'].items()};BN=Q['bones'];PT=Q['parts']+['screen','bulb','shell'];BI={k:i for i,k in enumerate(BN)}
A=np.array
def rbox(P,c,b,r):q=np.abs(P-A(c))-(A(b)-r);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
class B:
    def __init__(s,q):s.q=q;s.L=[]
    def add(s,m,part,w,cv=None,ao=230):
        v,t,n=m[:3];W=np.zeros((len(v),len(BN)));w=w(v) if callable(w) else w
        for k,x in w.items():W[:,BI[k]]+=x
        s.L.append((v,t,n,np.zeros(len(v)) if cv is None else cv,np.full(len(v),ao/255.) if np.isscalar(ao) else ao/255.,np.full(len(v),PT.index(part)),W))
    def sdf(s,f,lo,hi,n,st=.0075):
        n=max(24,int(n*s.q));g0=H.grad;H.grad=lambda f,v,e=.003:g0(f,v,e)
        try:return H.mesh(f,lo,hi,st,n)
        finally:H.grad=g0
    def lathe(s,prof,n,c=(0,0),sz=1,ax='y',rot=None):
        v,t,n_=H.lathe(prof,max(8,int(n*s.q**.6)));v=v.copy();n_=n_.copy();n_*=1 if ((v-v.mean(0))*n_).sum()>0 else -1;v[:,2]*=sz;n_[:,2]/=sz
        if rot is not None:v=v@rot.T;n_=n_@rot.T
        v+=A([c[0],0,c[1]]) if len(c)==2 else A(c);n_/=np.linalg.norm(n_,axis=1,keepdims=True);return H.orient(v,t,n_)
    def ball(s,c,r,n=16,sy=1.,sz=1.):
        k=max(6,int(n*s.q**.6)//2+2);a=np.linspace(-1.53,1.53,k);return s.lathe([(r*np.cos(q),r*sy*np.sin(q)) for q in a],n,A(c),sz)
    def torus(s,c,R,r,n=28,m=7,sz=1,rot=None):
        m=max(5,int(m*s.q**.4));v,t=[],[];n=max(10,int(n*s.q**.6));nn=[]
        for i in range(n):
            for j in range(m):
                a,b=i/n*6.2832,j/m*6.2832;v.append([(R+r*np.cos(b))*np.cos(a),r*np.sin(b),(R+r*np.cos(b))*np.sin(a)*sz]);nn.append([np.cos(b)*np.cos(a),np.sin(b),np.cos(b)*np.sin(a)]);k=(i+1)%n*m;l=(j+1)%m;t+=[(i*m+j,k+j,i*m+l),(k+j,k+l,i*m+l)]
        v,nn=A(v),A(nn)
        if rot is not None:v,nn=v@rot.T,nn@rot.T
        return H.orient(v+A(c),A(t),nn)
    def hose(s,pts,r,amp,pitch,n=14):
        # corrugated hose along a softened polyline; returns mesh plus distance along it and groove depth
        p=A(pts,float);den=[]
        for i in range(len(p)-1):
            for q in np.linspace(0,1,40,endpoint=False):den.append(p[i]+(p[i+1]-p[i])*q)
        den=A(den+[p[-1]])
        for _ in range(60):den[1:-1]=.5*den[1:-1]+.25*(den[:-2]+den[2:])
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(den,axis=0),axis=1))];st=pitch/(4 if s.q>.8 else 2);k=max(4,int(d[-1]/st));u=np.linspace(0,d[-1],k+1);c=np.stack([np.interp(u,d,den[:,i]) for i in range(3)],1);n=max(6,int(n*s.q**.7));T=np.gradient(c,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)
        x=U(np.cross(T[0],[.31,.2,.93]));v,nn,cv=[],[],[];w=np.cos(u/pitch*2*np.pi)
        for i in range(k+1):
            x=U(x-T[i]*(x@T[i]));y=np.cross(T[i],x);R=r+amp*w[i];sl=np.sin(u[i]/pitch*2*np.pi)*.75
            for j in range(n):a=j/n*2*np.pi;e=x*np.cos(a)+y*np.sin(a);v.append(c[i]+e*R);nn.append(U(e+T[i]*sl));cv.append(-w[i]*.8)
        t=[];
        for i in range(k):
            for j in range(n):l=(j+1)%n;t+=[(i*n+j,i*n+l,i*n+n+j),(i*n+l,i*n+n+l,i*n+n+j)]
        m=H.orient(A(v),A(t),A(nn));return m,A(cv),np.repeat(u/d[-1],n)
RZ=lambda a:A([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);RX=lambda a:A([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])
HC=A([0,1.892,.055]);EYES=((1,.058,A([.0585,1.934,.158])),(-1,.044,A([-.056,1.926,.163])))
def head(P):return su(rbox(P,HC,(.142,.108,.118),.072),ell(P,(0,1.975,.045),(.10,.045,.085)),.03)
def rr2(P,c,b,r):q=np.abs(P[...,:2]-A(c)[:2])-(A(b)-r);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
HS_=1.24
def level(q):
    b=B(q);w=lambda **k:k
    # barrel body
    pr=[(.02,1.612),(.07,1.61),(.125,1.60),(.168,1.572),(.193,1.525),(.205,1.46),(.211,1.38),(.209,1.30),(.199,1.235),(.180,1.195),(.150,1.178),(.06,1.172)]
    if q<.5:pr=pr[1::2]
    b.add(b.lathe(pr[::-1],40,(0,-.004),.88),'jacket',w(chest=1.));
    for y,r in((1.222,.199),(1.545,.186)):b.add(b.torus((0,y,-.004),r,.0125,36,7,.88),'gold',w(chest=1.))
    m,cv,u=b.hose([(0,1.03,.004),(0,1.12,-.01),(0,1.20,-.006)],.125,.012,.034,26);y=m[0][:,1];k1=ss(1.05,1.12,y);k2=ss(1.12,1.18,y);b.add(m,'strap',w(hips=1-k1,spine=k1*(1-k2),chest=k1*k2),cv)
    b.add(b.lathe([(.03,.905),(.10,.915),(.155,.95),(.178,1.0),(.176,1.035),(.15,1.058),(.05,1.065)],30,(0,.004),.86),'pants',w(hips=1.));b.add(b.torus((0,1.045,.004),.168,.012,30,6,.86),'gold',w(hips=1.))
    # neck: a coil spring that lives inside the body and pops out with the head
    n0=J['head'];z=n0[2]-.012;tn=6;pts=[(.036*np.cos(a*2*np.pi)+0,1.585+(1.815-1.585)*a/tn,z+.036*np.sin(a*2*np.pi)) for a in np.linspace(0,tn,int(tn*(14 if q>.8 else 8)))]
    p=A(pts);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);v,nn,t=[],[],[];ns=6 if q>.8 else 4
    for i,c in enumerate(p):
        e=U(A([c[0],0,c[2]-z]));f=np.cross(T[i],e)
        for j in range(ns):a=j/ns*2*np.pi;d=e*np.cos(a)+f*np.sin(a);v.append(c+d*.0105);nn.append(d)
    for i in range(len(p)-1):
        for j in range(ns):l=(j+1)%ns;t+=[(i*ns+j,i*ns+l,i*ns+ns+j),(i*ns+l,i*ns+ns+l,i*ns+ns+j)]
    b.add(H.orient(A(v),A(t),A(nn)),'metal',w(neck=1.));b.add(b.lathe([(.018,1.585),(.018,1.81)],8,(0,z)),'strap',w(neck=1.))
    b.add(b.lathe([(.045,1.63),(.062,1.648),(.082,1.640),(.092,1.615),(.092,1.59)],24,(0,z)),'gold',w(chest=1.))
    # head
    i0=len(b.L)
    m=b.sdf(head,(-.18,1.75,-.1),(.18,2.05,.21),2300);b.add(m,'shell',w(head=1.),np.clip(-H.curv(head,m[0],.012)*.0,-1,1))
    pan=lambda P:np.maximum(np.maximum(head(P)-.004,rr2(P,(0,1.880),(.118,.080),.05)),.11-P[...,2]);fr=lambda P:np.maximum(np.maximum(head(P)-.014,rr2(P,(0,1.880),(.133,.095),.062)),np.maximum(-rr2(P,(0,1.880),(.115,.077),.048),.085-P[...,2]))
    b.add(b.sdf(pan,(-.15,1.77,.09),(.15,2.0,.21),500,.006),'screen',w(head=1.));b.add(b.sdf(fr,(-.17,1.76,.07),(.17,2.01,.22),1500,.0055),'trim',w(head=1.))
    for s,r,c in EYES:
        a=np.linspace(-.35,1.53,max(5,int(11*q**.6)));b.add(b.lathe([(r*np.cos(k),r*np.sin(k)) for k in a],26,c,1,rot=RX(np.pi/2)),'bulb',w(head=1.));b.add(b.torus(c-A([0,0,.004]),r*1.03,.0095,26,7,1,RX(np.pi/2)),'trim',w(head=1.))
    for s in(1,-1):
        R=RZ(-s*np.pi/2);b.add(b.lathe([(.062,-.03),(.062,.004),(.052,.014),(.03,.017),(.028,.034),(.02,.042),(.004,.044)],22,HC+A([s*.146,-.004,-.012]),1,rot=R),'gold',w(head=1.))
    O=A([0,1.78,.045])
    for i in range(i0,len(b.L)):m=b.L[i];b.L[i]=(O+(m[0]-O)*HS_,)+m[1:]
    # arms and legs
    for S,s in(('L',1),('R',-1)):
        sh,el,wr=J['uarm'+S],J['larm'+S],J['hand'+S];b.add(b.ball(sh+A([-s*.012,-.004,0]),.088,22),'pad',{'clav'+S:.45,'uarm'+S:.55});ax=U(wr-el)
        m,cv,u=b.hose([sh,el,wr-ax*.03],.047,.0085,.026);l1=np.linalg.norm(el-sh);l2=np.linalg.norm(wr-el);f=l1/(l1+l2);k=ss(f-.13,f+.13,u);b.add(m,'strap',{'uarm'+S:1-k,'larm'+S:k},cv)
        b.add(b.torus(sh+(el-sh)*.36,.058,.014,18,6,1,rot=np.stack([U(np.cross(el-sh,[0,0,1])),U(el-sh),U(np.cross(np.cross(el-sh,[0,0,1]),el-sh))],1)),'gold',{'uarm'+S:1.})
        th,kn,ft=J['thigh'+S],J['shin'+S],J['foot'+S];b.add(b.ball(th+A([s*.004,-.01,0]),.082,20),'pad',{'hips'+'':1.})
        m,cv,u=b.hose([th,kn,ft+A([0,.03,0])],.054,.0095,.030);l1=np.linalg.norm(kn-th);l2=np.linalg.norm(ft-kn);f=l1/(l1+l2);k=ss(f-.1,f+.1,u);b.add(m,'strap',{'thigh'+S:1-k,'shin'+S:k},cv)
        b.add(b.ball(kn+A([0,.004,.012]),.082,20,1.06,.95),'pad',{'thigh'+S:.5,'shin'+S:.5});b.add(b.lathe([(.036,-.004),(.034,.008),(.02,.014),(.003,.016)],14,kn+A([0,.004,.086]),1,rot=RX(np.pi/2)),'gold',{'thigh'+S:.5,'shin'+S:.5})
        x=ft[0];boot=lambda P:np.maximum(su(su(ell(P,(x,.045,.135),(.092,.082,.112)),ell(P,(x,.05,.0),(.080,.085,.088)),.06),cap(P,A([x,.05,.006]),A([x,.150,.008]),.076,.070),.04),.004-P[...,1])
        so=lambda P:np.maximum(su(ell(P*A([1,0,1]),(x,0,.135),(.101,1,.121)),ell(P*A([1,0,1]),(x,0,.0),(.089,1,.097)),.08),np.abs(P[...,1]+.010)-.018)
        b.add(b.sdf(boot,(x-.13,-.02,-.12),(x+.13,.25,.28),1000,.008),'pack',{'foot'+S:1.});b.add(b.sdf(so,(x-.13,-.05,-.13),(x+.13,.03,.28),420,.007),'sole',{'foot'+S:1.});b.add(b.torus((x,.212,.008),.066,.016,22,7),'trim',{'foot'+S:.7,'shin'+S:.3});b.add(b.torus((x,.10,.012),.083,.009,24,6),'gold',{'foot'+S:1.}) if q>.5 else 0
    return b.L
def main():
    P=[];N=[];CV=[];AO=[];PA=[];W=[];ix=[];o=0
    for q in(1,.42,.16):
        T=[]
        for v,t,n,cv,ao,pa,w in level(q):T.append(t+o);o+=len(v);P.append(v);N.append(n);CV.append(cv);AO.append(ao);PA.append(pa);W.append(w)
        ix.append(np.concatenate(T))
    P,N,CV,AO,PA,W=[np.concatenate(a) for a in(P,N,CV,AO,PA,W)];top=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,top,1);w/=w.sum(1,keepdims=True);wi=np.floor(w*255+.5).astype(int);wi[:,0]+=255-wi.sum(1);mn,mx=P.min(0),P.max(0)
    d=dict(Q);L=dict(Q['land']);L.update(ey=1.78+(1.93-1.78)*HS_,mouth=[0,1.845,.17],hf=1.,hw=.0944,top=2.0);d.update(id='Slappy',parts=PT,land=L,n=len(P),min=mn.tolist(),max=mx.tolist(),pos=b6(np.round((P-mn)/(mx-mn)*65535).astype('<u2')),nor=b6(np.round(N*127).astype('i1')),part=b6(PA.astype('u1')),ao=b6(np.clip(AO*255,0,255).astype('u1')),cv=b6(np.clip(128+CV*127,0,255).astype('u1')),head=b6(np.zeros(len(P),'u1')),w=b6(wi.astype('u1')),j=b6(top.astype('u1')),idx=b6(ix[0].astype('<u2')),lod=[b6(i.astype('<u2')) for i in ix[1:]])
    json.dump(d,open(H.SRC+'r_Slappy.json','w'));print('base',len(P),[len(i) for i in ix]);H.SCL['Slappy']=1.42;H.fit('Slappy')
main()
