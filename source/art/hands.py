# Sculpts one chunky snow glove, fits it to every rider, and swaps out the old hands.
# hand space: x = thumb side, y = along the fingers, z = out of the palm. 1 = wrist to middle knuckle.
import json,base64,numpy as np
from skimage.measure import marching_cubes
import fast_simplification as FS
SRC='/home/claude/v2/hands0/';OUT='/home/claude/v2/'
rad=np.radians;U=lambda v:np.array(v,float)/np.linalg.norm(v)
FB=np.array([[.355,.93,0],[.12,1.0,-.02],[-.12,.965,-.015],[-.335,.855,0]]);FL=[.64,.70,.65,.53];FR=[.127,.131,.126,.114];SP=[11,3,-6,-16]
FD=[np.array([np.sin(rad(a)),np.cos(rad(a)),0.]) for a in SP];FS_=[.42,.32,.26]
TB=np.array([.25,.27,.10]);TD=U([.70,.66,.30]);TL=.78;TR=.136
def cap(P,a,b,r0,r1):
    d=b-a;h=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-h[...,None]*d,axis=-1)-(r0+(r1-r0)*h)
def su(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def ell(P,c,r):q=(P-np.array(c))/np.array(r);n=np.linalg.norm(q,axis=-1);return n*(n-1)/np.maximum(np.linalg.norm(q/np.array(r),axis=-1),1e-6)
def fing(P,i):
    f=cap(P,FB[i],FB[i]+FD[i]*(FL[i]-FR[i]*.9),FR[i],FR[i]*.95)
    s=(P-FB[i])@FD[i]
    for j in(FL[i]*.42,FL[i]*.74):f=f+.011*np.exp(-((s-j)/.035)**2)      # soft creases at the joints
    return f
def thumb(P):return su(cap(P,TB,TB+TD*(TL-TR*.9),TR*1.08,TR),cap(P,TB+TD*.3,TB+TD*.42,TR*1.02,TR),.05)
def palm(P):
    d=np.full(P.shape[:-1],9.)
    for x0,i in((.13,0),(.05,1),(-.05,2),(-.13,3)):d=su(d,cap(P,np.array([x0,.10,0]),FB[i]-FD[i]*.03,.205,.158),.13)
    d=su(d,ell(P,(.235,.40,.10),(.19,.29,.165)),.12);d=su(d,ell(P,(-.23,.40,.07),(.15,.30,.15)),.1)
    return su(d,cap(P,np.array([0,-.45,0]),np.array([0,.08,0]),.30,.285),.12)
def hand(P):
    f=fing(P,0)
    for i in(1,2,3):f=su(f,fing(P,i),.022)
    return su(su(palm(P),f,.075),thumb(P),.095)
def guard(P):   # padded panel over the back of the hand
    q=np.abs(P-np.array([.01,.66,-.2]))-np.array([.235,.125,.3]);b=np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.07
    a=hand(P)-.042;k=.05;h=np.clip(.5-.5*(b-a)/k,0,1);return b+(a-b)*h+k*h*(1-h)
def mesh(f,lo,hi,st,n):
    ax=[np.arange(a,b,st) for a,b in zip(lo,hi)];G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,t,_,_=marching_cubes(f(G),0,spacing=(st,)*3);v=v+np.array(lo)
    if len(t)>n:v,t=FS.simplify(v.astype('f4'),t.astype('i4'),target_count=n,agg=7);v=v.astype(float)
    for _ in range(3):v=v-f(v)[:,None]*grad(f,v)
    return orient(v,t,grad(f,v))
def grad(f,v,e=.006):
    g=np.stack([f(v+np.eye(3)[k]*e)-f(v-np.eye(3)[k]*e) for k in range(3)],-1);return g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-9)
def orient(v,t,n):
    c=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);bad=(c*n[t].mean(1)).sum(1)<0;t=t.copy();t[bad]=t[bad][:,::-1];return v,t,n
def curv(f,v,e=.05):return sum(f(v+np.eye(3)[k]*e*s) for k in range(3) for s in(1,-1))/e/e/6*e  # >0 bulges, <0 creases
def lathe(prof,n):   # prof: (radius,y) list, closed look from outside and just inside the rim
    p=np.array(prof,float);a=np.arange(n)/n*2*np.pi;v=np.array([[r*np.cos(q),y,r*np.sin(q)] for r,y in p for q in a]);t=[]
    for i in range(len(p)-1):
        for j in range(n):k=(j+1)%n;A,B,C,D=i*n+j,i*n+k,i*n+n+j,i*n+n+k;t+=[(A,C,B),(B,C,D)]
    d=np.gradient(p,axis=0);nr=np.stack([-d[:,1],d[:,0]],1);nr/=np.linalg.norm(nr,axis=1,keepdims=True);nn=np.array([[a_*np.cos(q),b_,a_*np.sin(q)] for a_,b_ in nr for q in a]);return orient(v,np.array(t),nn)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# local bones: 0 forearm, 1 hand, then index..pinky x3, thumb x2
def weights(v):
    W=np.zeros((len(v),16));dF=np.stack([fing(v,i) for i in range(4)],1);dT=thumb(v);w=np.exp(-(dF-dF.min(1,keepdims=True))/.022);w/=w.sum(1,keepdims=True)
    isT=ss(-.05,.05,np.minimum(dF.min(1),palm(v)+.02)-dT)*ss(-.02,.20,(v-TB)@TD);H=1-isT
    s=(v-TB)@TD;b=ss(TL*.50-.07,TL*.50+.07,s);W[:,14]+=isT*(1-b);W[:,15]+=isT*b
    for i in range(4):
        s=(v-FB[i])@FD[i];a=ss(-.10,.085,s);b=ss(FL[i]*.42-.06,FL[i]*.42+.06,s);c=ss(FL[i]*.74-.05,FL[i]*.74+.05,s);o=H*w[:,i]
        W[:,1]+=o*(1-a);W[:,2+i*3]+=o*a*(1-b);W[:,3+i*3]+=o*a*b*(1-c);W[:,4+i*3]+=o*a*b*c
    u=ss(-.32,.10,v[:,1]);W[:,0]=W[:,1]*(1-u);W[:,1]*=u;return W
def pack(L):   # list of (v,t,n,cv,ao,part,W) -> one
    o=0;T=[]
    for m in L:T.append(m[1]+o);o+=len(m[0])
    return [np.concatenate([m[0] for m in L]),np.concatenate(T)]+[np.concatenate([m[k] for m in L]) for k in range(2,7)]
def level(nh,ng,nl,abs_):
    v,t,n=mesh(hand,(-.75,-.36,-.42),(.95,1.85,.55),.02,nh);c=curv(hand,v);cr=np.clip(-c*.55,0,1);out=[(v,t,n,np.clip(-c*.5,-1,.8),1-.45*cr,np.zeros(len(v),int),weights(v))]
    keep=v[:,1]>-.34
    if ng:
        g,gt,gn=mesh(guard,(-.45,.3,-.45),(.45,1.05,.1),.018,ng);vis=hand(g)>-.02;gt=gt[vis[gt].any(1)];W=np.zeros((len(g),16));W[:,1]=1;out.append((g,gt,gn,np.full(len(g),-.1),np.ones(len(g)),np.full(len(g),1),W))
    r1,L1=abs_;a=lathe([(.315,.075),(.352,.065),(.368,.03),(.368,-.03),(.352,-.065),(.315,-.075)],nl);a[0][:,1]+=-.055;a[0][:,2]*=.93;W=np.zeros((len(a[0]),16));W[:,1]=.55;W[:,0]=.45;out.append((*a,np.zeros(len(a[0])),np.ones(len(a[0])),np.full(len(a[0]),1),W))
    m=lambda q:.35+(r1-.35)*q**.62
    c=lathe([(.30,-.10)]+[(m(q),-.12-(L1-.12)*q) for q in(0,.3,.62,.9)]+[(m(1)*1.055,-L1*.955),(m(1)*1.075,-L1),(m(1)*1.05,-L1*1.05),(m(1)*.97,-L1*1.055),(m(1)*.9,-L1*.98),(m(1)*.8,-L1*.8)],nl);k=len(c[0])//nl;ring=np.repeat(np.arange(k),nl);W=np.zeros((len(c[0]),16));W[:,1]=.35*ss(-.3,-.1,c[0][:,1]);W[:,0]=1-W[:,1]
    ao=np.where(ring>=k-2,.35,np.where(ring==0,.6,1.));cv=np.where((ring>=5)&(ring<k-2),-.35,np.where(ring==4,.55,0));out.append((*c,cv,ao,np.where(ring>=5,2,0),W));return pack(out)
b6=lambda a:base64.b64encode(a.tobytes()).decode()
GP={'Gary':'trim','Roxy':'trim'};SCL={'Gary':1.0}
def fit(id):
    d=json.load(open(f'{SRC}r_{id}.json'));n=d['n'];B=lambda k,t:np.frombuffer(base64.b64decode(d[k]),t).copy();mn,mx=np.array(d['min']),np.array(d['max']);P=mn+B('pos','<u2').reshape(-1,3)/65535*(mx-mn)
    N=B('nor','i1').reshape(-1,4) if len(B('nor','i1'))==4*n else B('nor','i1').reshape(-1,3);nc=N.shape[1];part=B('part','u1');ao=B('ao','u1');cv=B('cv','u1');hd=B('head','u1');W=B('w','u1').reshape(-1,4);Jn=B('j','u1').reshape(-1,4);idx=[B('idx','<u2').reshape(-1,3)]+[np.frombuffer(base64.b64decode(x),'<u2').reshape(-1,3).copy() for x in d['lod']]
    nm=d['parts'];J={k:np.array(v) for k,v in d['joints'].items()};kill=np.zeros(n,bool);bones=[k for k in d['bones'] if k[:2] not in('fA','fB','tA')];old=d['bones'];rm=np.array([bones.index(k) if k in bones else bones.index('hand'+k[-1]) for k in old]);Jn=rm[Jn].astype('u1')
    new=[];
    for s in'LR':
        h,l=J['hand'+s],J['larm'+s];ax=U(h-l);q=P-h;t=q@ax;r=np.linalg.norm(q-np.outer(t,ax),axis=1);side=P[:,0]*h[0]>0;kill|=side&(part==nm.index('glove'));kill|=side&(part==nm.index('trim'))&(t>-.088)&(t<-.02)&(r<.068)
        y=U(J['mid'+s]-h);a=J['k2'+s]-J['k5'+s];z=U(np.cross(y,a));z=z if z@(J['tT'+s]-h)>0 else -z;x=np.cross(y,z);x=x if x@a>0 else -x;M=np.stack([x,y,z],1);L=np.linalg.norm(J['mid'+s]-h)*SCL.get(id,1)
        # the cuff follows the forearm, the glove follows the hand
        yf=ax;zf=U(z-yf*(z@yf));xf=np.cross(yf,zf);xf=xf if xf@x>0 else -xf;Mf=np.stack([xf,yf,zf],1);flip=np.linalg.det(M)<0
        bn=['wr'+s,'hand'+s]+[f'f{i}{k}{s}' for i in range(4) for k in'abc']+['t1'+s,'t2'+s];w=lambda p:h+M@np.array(p)*L
        for i in range(4):
            for k,fr in zip('abc',(0,.42,.74)):J[f'f{i}{k}{s}']=w(FB[i]+FD[i]*FL[i]*fr)
            J[f'f{i}e{s}']=w(FB[i]+FD[i]*FL[i])
        J['t1'+s]=w(TB);J['t2'+s]=w(TB+TD*TL*.5);J['te'+s]=w(TB+TD*TL);J['hx'+s]=x;J['hy'+s]=y;J['hz'+s]=z;J['wr'+s]=h.copy();bones+=[bn[0]]+bn[2:];new.append((s,h,M,Mf,L,flip,bn))
    keep0=[i[~kill[i].any(1)] for i in idx];used=np.zeros(n,bool);
    for i in keep0:used[i]=True
    mp=np.cumsum(used)-1;keep0=[mp[i] for i in keep0];P=P[used];N=N[used];part=part[used];ao=ao[used];cv=cv[used];hd=hd[used];W=W[used];Jn=Jn[used];pg=[nm.index('glove'),nm.index(GP.get(id,'strap')),nm.index('trim')];cnt=[]
    for lv,(nh,ng,nl) in enumerate(((1500,170,20),(560,70,12),(230,0,8))):
        for s,h,M,Mf,L,flip,bn in new:
            v,t,nn,c,o,p,w=level(nh,ng,nl,(max(.47,.0645/L),max(.56,.082/L)));cuff=ss(.05,-.12,v[:,1])[:,None] if 0 else (1-ss(-.30,.02,v[:,1]))[:,None]
            X=h+((v@M.T)*(1-cuff)+(v@Mf.T)*cuff)*L;NN=(nn@M.T)*(1-cuff)+(nn@Mf.T)*cuff;NN/=np.linalg.norm(NN,axis=1,keepdims=True);t=t[:,::-1] if flip else t
            top=np.argsort(-w,1)[:,:4];ww=np.take_along_axis(w,top,1);ww/=ww.sum(1,keepdims=True);wi=np.floor(ww*255+.5).astype(int);wi[:,0]+=255-wi.sum(1);o0=len(P);n8=np.round(NN*127).astype('i1')
            P=np.concatenate([P,X]);N=np.concatenate([N,np.c_[n8,np.zeros(len(n8),'i1')] if nc==4 else n8]);part=np.concatenate([part,np.array(pg)[p]]);ao=np.concatenate([ao,np.clip(o*225,0,255)]);cv=np.concatenate([cv,np.clip(128+c*128,0,255)]);hd=np.concatenate([hd,np.zeros(len(X))]);W=np.concatenate([W,wi]);Jn=np.concatenate([Jn,np.array([bones.index(k) for k in bn])[top]]);keep0[lv]=np.concatenate([keep0[lv],t+o0]);cnt.append((len(X),len(t)))
    assert len(P)<65535;mn,mx=P.min(0),P.max(0);d.update(n=len(P),min=mn.tolist(),max=mx.tolist(),pos=b6(np.round((P-mn)/(mx-mn)*65535).astype('<u2')),nor=b6(N.astype('i1')),part=b6(part.astype('u1')),ao=b6(ao.astype('u1')),cv=b6(cv.astype('u1')),head=b6(hd.astype('u1')),w=b6(W.astype('u1')),j=b6(Jn.astype('u1')),idx=b6(keep0[0].astype('<u2')),lod=[b6(i.astype('<u2')) for i in keep0[1:]],bones=bones,joints={k:np.round(v,5).tolist() for k,v in J.items()})
    json.dump(d,open(f'{OUT}r_{id}.json','w'),separators=(',',':'));print(id,n,'->',len(P),'tris',[len(i) for i in idx],'->',[len(i) for i in keep0],cnt[::2],len(bones))
if __name__=='__main__':
    import sys
    for id in sys.argv[1:] or('Shredder','Wanda','Dex','Nana','Gary','Roxy','Queso'):fit(id)
