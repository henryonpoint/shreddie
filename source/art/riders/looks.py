# hair, headgear and layered outfits, one block per rider
def two(o,m,cutat,A='hair',B='hair2'):
    k=[i for i,(q,_) in enumerate(parts) if q is o][0];n=len(o.data.polygons);parts[k]=(o,[B if (i//m)>=cutat and i<n-2 else A for i in range(n)]);return o
def scalp(a,h,k=1.):
    """point on the skull: a around, h 0 hairline..1 crown"""
    e=h*math.pi/2;c=math.cos(e);return Vector((hw*k*c*math.sin(a),-(czh-.004)-hd*k*c*math.cos(a),ey+.055+(top-ey-.05)*math.sin(e)*k))
def neckgog(dy,dz,k=.94,**kw):
    n0=len(parts);goggles(ey+.1,1.12,.034,**kw);a0=Vector((0,-czh,ey+.1));c1=Vector((0,-(J['neck'][2]+dz),nk+dy))
    for o,_ in parts[n0:]:
        o.name='ngog';v=g.co(o)-np.array(a0);v*=k;an=.5;y=v[:,1]*math.cos(an)-v[:,2]*math.sin(an);z=v[:,1]*math.sin(an)+v[:,2]*math.cos(an);v[:,1]=y;v[:,2]=z;g.setco(o,v+np.array(c1))
def beads(o,m,n,ks,r):
    c=g.co(o).reshape(n+1,m,3)
    for k in ks:ball(tuple(c[k].mean(0)),r,'gold',2,None,(1,1,.75))
OUT=['jacket','shirt','pants','btL','btR'];BV=bvh_of(OUT);BT=bvh_of(['btL','btR']) ;ky=J['shinL'][1];fy=J['footL'][1]
def bootstraps(ys,part='strap',buck='gold',w=.026):
    for s in'LR':
        for y in ys:legring(BT,s,y,w,part,buck,th=.008,side=1.0)
def cuffs(part,w=.05,dy=.06):
    for s in'LR':
        h_=J['hand'+s];l=J['larm'+s];d=(l-h_)/np.linalg.norm(l-h_);b_=bvh_of(['gl'+s,'shirt','jacket']);ring(b_,h_+d*dy,w,part,th=.008,off=.003,ax=d,r=.12,n=30)
if id_=='Shredder':
    cap(.012,ey+.05,-.15,'hr','hair',5)
    # wide bandana, knotted at the side
    band(ey+.05,ey+.108,1.1,1.07,'trim',tilt=.012,rows=6)
    for q in(0,1):lock([ell(-1.75,1.12,ey+.075),ell(-1.95,1.42,ey+.06-.03*q),ell(-2.05,1.55,ey-.02-.05*q)],.026,'trim',.25,8,7,tip=.5)
    N=66;knot=Vector((0,-(czh-.055),top+.055))
    for i in range(N):
        z=(i+.5)/N;a=i*2.39996;p=scalp(a,min(.98,z**.8),1.0);fr=math.cos(a);up=i%5<3 or fr>.35
        if up: # gathered up and spilling over the top
            b_=a*1.0+rng.normal()*.35;L=(.075 if math.cos(b_)>.1 else .16)+.07*rng.random();out=Vector((math.sin(b_),-math.cos(b_)*.8+.12,0));
            e1=knot+out*.05+Vector((0,0,.05+.05*rng.random()));e2=knot+out*(.115+.05*rng.random())+Vector((0,0,.055+.05*rng.random()));e3=e2+out*.035+Vector((0,0,-L))
            pts=[p,p+(knot-p)*.5+Vector((0,0,.02)),knot,e1,e2,e3];n_=20
        else:
            d=Vector((math.sin(a),-math.cos(a),0));out=ell(a,1.3+.14*rng.random(),ey+.02);L=.2+.1*rng.random();pts=[p,p+d*.03+Vector((0,0,.015)),out,out+d*.01+Vector((0,0,-L*.6)),out+Vector((rng.normal()*.015,rng.normal()*.015,-L))];n_=16
        o=lock(pts,.0135,'hair',1,n_,7,tip=.0);v=g.co(o);R_=np.array([1+.13*math.sin(k*1.9+i) for k in range(n_+1)]);c=v.reshape(n_+1,7,3);m=c.mean(1,keepdims=True);t=np.linspace(0,1,n_+1);rad=np.where(t<.93,1.,.72)[:,None,None]*R_[:,None,None];dv=c-m;ln_=np.linalg.norm(dv,axis=2,keepdims=True);g.setco(o,(m+dv/np.maximum(ln_,1e-6)*.0138*rad).reshape(-1,3))
        two(o,7,int(n_*.82) if i%3==0 else 99)
        if i%6==1:beads(o,7,n_,[int(n_*.72)],.0175)
    for s in(-1,1):hoop(s,.017)
    neckgog(.0,.03)
    shoulder_straps(BV,'strap',.046,.135);pack('pack')
    for k,(dy,dz,r) in enumerate([(-.115,.0,.0085)]):chain(bvh_of(['shirt']),[(-.075,nk-.005,.1),(-.06,nk-.07,.15),(0,nk+dy-.03,.18),(.06,nk-.07,.15),(.075,nk-.005,.1)],'gold',r,12,1)
    belt(BV,hy-.035,.05,'strap','gold','rect',.1,.066)
    for s in'LR':
        knee(BV,s,'pad',.085,.1,.03,.006);legring(BV,s,ky+.02,.03,'strap',None)
    legring(BV,'L',hy-.21,.042,'strap','gold');legring(BV,'L',hy-.3,.03,'strap','gold')
    bootstraps([fy+.045])
if id_=='Wanda':
    # one huge afro: springy coils over a soft cloud
    ball((0,-(czh-.02),top-.005),.215,'hair',6,curl(6.5,.13),(1.04,.95,.93));o=parts[-1][0];v=g.co(o);fr=(-v[:,1]>czh+hd*.5)&(v[:,2]<ey+.1);v[fr,1]=-(czh+hd*.42);g.setco(o,v)
    band(ey+.056,ey+.118,1.1,1.14,'trim',tilt=.01,rows=6,ribs=0);plate(np.array(ell(.62,1.2,ey+.09)),(math.sin(.62),-math.cos(.62),0),.062,.062,.014,'gold','star',rot=.2)
    for s in(-1,1):hoop(s,.041,th=.0046)
    B_=bvh_of(['shirt','jacket']);neckc=np.array((0,-J['neck'][2]+.01,0))
    def lap(t):
        # up the right edge, around the neck, down the left
        e=[Vector(x) for x in LE[-1]][::6]+[Vector((-.128,-.02,nk+.03)),Vector((-.1,.075,nk+.05)),Vector((0,.115,nk+.055)),Vector((.1,.075,nk+.05)),Vector((.128,-.02,nk+.03))]+[Vector(x) for x in LE[1]][::6][::-1]
        n=len(e)-1;q=min(int(t*n),n-1);f_=t*n-q;p=e[q].lerp(e[q+1],f_)
        return p,(p.x*1.2,p.y-.1 if p.y<0 else p.y,.12),1.
    PTS=[lap(i/220) for i in range(221)];C_=np.array([p[0] for p in PTS])
    for _ in range(26):C_[1:-1]=.5*C_[1:-1]+.25*(C_[:-2]+C_[2:])
    ks=lambda t:np.array([np.interp(t*220,range(221),C_[:,k]) for k in range(3)]);furband(lambda t:(ks(t),(ks(t)[0]*1.2,ks(t)[1]-.1 if ks(t)[1]<.03 else .3,.12),.62+.5*math.exp(-((t-.5)/.27)**4)+0*t),'fur',200,14,.047,.36,34)
    for s in'LR':
        h_=J['hand'+s];l=J['larm'+s];d=(l-h_)/np.linalg.norm(l-h_);u_=np.cross(d,(0,1,0));u_/=np.linalg.norm(u_);w_=np.cross(d,u_);c_=h_+d*.075;furband(lambda t:(np.array(hz(c_+(u_*math.cos(t*TAU)+w_*math.sin(t*TAU))*.05)),np.array(hz(u_*math.cos(t*TAU)+w_*math.sin(t*TAU))),1),'fur',44,10,.026,.4,44)
    belt(BV,hy-.01,.056,'strap','gold','disc',.115,.115)
    q,n=front(BV,0,hy-.01);plate(q,(0,-1,.05),.07,.07,.034,'trim','star',off=.006)
    chain(bvh_of(['shirt']),[(-.07,nk-.02,.1),(-.05,nk-.1,.15),(0,nk-.15,.17),(.05,nk-.1,.15),(.07,nk-.02,.1)],'gold',.0065,12,1);q,n=front(bvh_of(['shirt']),0,nk-.165);plate(q,n,.05,.05,.012,'gold','disc')
    bootstraps([fy+.045])
if id_=='Dex':
    # black undercut, electric sweep
    cap(.0135,ey+.066,-.66,'cap','hair2',5)
    for i in range(74):
        u_=rng.random();a=(rng.random()*2-1);p=scalp(a*2.6,.3+.66*u_);side=1;bk=max(0,-math.cos(a*2.2));L=.16+.09*rng.random()
        d=Vector((side*(.55+.35*rng.random()),-.55+1.1*bk,1.15-.25*rng.random()));d.normalize();e1=p+d*L*.65;e2=e1+Vector((side*.075,-.055+.09*bk,.035));e3=e2+Vector((side*.075,-.02+.05*bk,-.055-.04*rng.random()))
        o=lock([p-d*.015,p+d*L*.35,e1,e2,e3],.0275,'hair',.5,13,8);two(o,8,99)
    for i in range(7):# fringe falling over one brow
        a=-.35+i*.2;p=ell(a,.98,ey+.108);lock([p,p+Vector((.03,-.05,.045)),p+Vector((.075,-.06,.0)),ell(a+.42,1.13,ey+.04-.006*i)],.021,'hair',.45,11,7)
    for k in range(3):hoop(-1,.0095+.0*k,'gold',.0024) if k==0 else plate(np.array(ell(-1.56,1.05,ey+.0+.018*k)),(-1,0,0),.009,.009,.006,'gold','disc')
    # headphones round the neck
    B_=bvh_of(['jacket','shirt']);P=[(math.sin(a)*.118,nk+.045-.02*math.cos(a),J['neck'][2]-.0-.115*math.cos(a)) for a in np.linspace(-1.75,1.75,20)];C=[np.array(hz(p)) for p in P];N_=[np.array(hz((p[0],.35,p[2]-J['neck'][2]))) for p in P];tape(C,N_,.026,.01,'pad')
    for s in(-1,1):
        q=np.array(hz((s*.112,nk+.0,J['neck'][2]+.075)));nn=np.array(hz((s*.8,.25,.75)));plate(q,nn,.088,.088,.036,'pad','disc');plate(q+nn*.02,nn,.056,.056,.022,'trim','disc')
    strap(BV,[(-.17,nk-.08,.14),(-.08,nk-.2,.2),(.02,nk-.31,.2),(.12,nk-.42,.18),(.2,nk-.48,.05)],.034,'strap',n=9);
    for y_ in(-.2,):q,n=snap(BV,hz((-.08,nk+y_,.2)),hz((0,0,1)),.2);plate(q,n,.05,.04,.014,'gold',off=.01,hole=1,rot=.8)
    ys=J['uarmL'][1]
    for s in(-1,1):
        for k in range(4):
            for m_ in range(2):q,n=snap(BV,hz((s*(J['uarmL'][0]-.055+k*.028),ys+.07-k*.012,.028-m_*.05)),hz((s*.25*k,1,0)),.2);cone(q,n,.012,.026,'gold')
    belt(BV,hy-.02,.046,'strap','gold','rect',.075,.056,studs=20);ring(BV,(0,hy-.075,J['hips'][2]),.03,'trim',tilt=-.022,off=.007)
    for s in'LR':
        knee(BV,s,'pad',.074,.105,.034,.007);legring(BV,s,ky+.15,.03,'strap','gold');legring(BV,s,ky+.22,.03,'strap','gold')
    bootstraps([fy+.06,fy+.14,fy+.22],'trim')
if id_=='Roxy':
    # choppy lopsided bob: black underneath, red on top, long on one side
    cap(.012,ey+.085,-.55,'hr','hair',5)
    for i in range(26):
        a=1.3+(i/25)*(TAU-2.6);s=1 if a<math.pi else -1;dn=.1+.055*rng.random()+(0.03 if s>0 else -.03);p=ell(a,1.02,ey+.07);lock([p,ell(a,1.15,ey+.03),ell(a+rng.normal()*.06,1.2,ey-dn*.6),ell(a+rng.normal()*.12,1.08+.12*rng.random(),ey-dn-.03)],.025,'hair2',.45,10,7)
    part_=Vector((-.03,-(czh+hd*.35),top+.03))
    for i in range(62):
        a=(i/61*2-1)*2.95+.06;s=1 if a>-.25 else -1;lg=(.095 if s>0 else .03)+.045*rng.random();fr=math.cos(a)
        p=part_+Vector((rng.normal()*.008,.09*(1-fr)*.5+rng.normal()*.008,-.004));k=1.2+.1*rng.random();a2=a*(1.0 if fr<.6 else .95)+.0
        if fr>.4:
            b_=.98+.12*rng.random() if a>-.32 else -1.02-.1*rng.random();q_=abs(a)/1.16;e=[ell(a*.5,.72,top+.04),ell(a*.55+b_*.12,1.02,top+.004),ell(a*.6+b_*.35,1.2,ey+.105),ell(b_*.95,1.24,ey+.035),ell(b_*1.12,1.2,ey-lg*.5),ell(b_*1.02,1.1,ey-lg-.01)]
        else:e=[ell(a,.62,top+.036),ell(a,1.02,top-.012),ell(a,k+.02,ey+.06),ell(a+.03,k+.03,ey-lg*.3),ell(a+rng.normal()*.09,k-.1+.16*rng.random(),ey-lg-.02)]
        lock([p]+e,.0285,'hair',.42,14,8)
    for k in range(3):plate(np.array(ell(-1.53,1.06,ey-.02+.017*k)),(-1,-.2,0),.01,.01,.008,'gold','disc')
    hoop(-1,.013,th=.0026)
    for i in range(5):a=-.34+i*.13;lock([ell(a*.5,.9,top+.02),ell(a*.7-.1,1.15,ey+.112),ell(a-.16,1.1,ey+.066),ell(a-.34,1.06,ey+.036)],.017,'hair' if i!=2 else 'hair2',.42,9,7)
    # spiked choker
    B_=bvh_of(['shirt','head']);yc_=nk+.028;ring(B_,(0,yc_,J['neck'][2]+.004),.026,'strap',th=.006,off=.003,r=.16,tilt=-.012)
    for i in range(13):
        a=(i/12*2-1)*2.0;d=np.array((math.sin(a),0,math.cos(a)));h_=B_.ray_cast(Vector(hz(np.array((0,yc_-.012*math.cos(a),J['neck'][2]+.004))+d*.16)),Vector(-np.array(hz(d))),.16)
        if h_[0] is not None:cone(np.array(h_[0])+np.array(hz(d))*.008,hz(d),.0075,.02,'gold')
    ys=J['uarmL'][1]
    for s in(-1,1):
        for k in range(4):
            for m_ in range(3):q,n=snap(BV,hz((s*(J['uarmL'][0]-.035+k*.022),ys+.055-k*.012,.05-m_*.032)),hz((s*.3*k,1,0)),.2);cone(q,n,.0095,.02,'gold')
    # zips on the lapels
    for q in(-1,1):
        e=[Vector(x) for x in LE[q]][::5]
        if len(e)>4:tape([np.array(p)+np.array((0,-.004,0)) for p in e],[np.array((0,-1,0)) for _ in e],.013,.004,'gold')
    belt(BV,hy-.0,.036,'strap','gold','rect',.066,.05,studs=22);belt(BV,hy-.045,.036,'strap','gold','star',.075,.075,studs=22,tilt=-.028)
    chain(BV,[(.1,hy-.05,.12),(.13,hy-.13,.13),(.17,hy-.15,.06),(.17,hy-.06,-.03)],'gold',.0058,12,1)
    for s in'LR':knee(BV,s,'pad',.066,.09,.032,.007)
    legring(BV,'R',hy-.2,.034,'strap','gold');legring(BV,'R',hy-.26,.026,'strap','gold')
    bootstraps([fy+.055,fy+.12,fy+.19,fy+.255]);cuffs('strap',.036)
if id_=='Nana':
    cap(.02,ey+.028,-.12,'hr','hair',5)
    cap(.03,ey+.062,.12,'hat','hat',10);band(ey+.045,ey+.105,1.16,1.17,'trim',ribs=30,amp=.0035,tilt=.012);ball((0,-(czh-.02),top+.075),.062,'trim',5,curl(4,.2))
    for s in(-1,1):
        for q in range(4):lock([ell(s*(1.35+q*.22),1.06,ey+.055),ell(s*(1.45+q*.24),1.2,ey-.01),ell(s*(1.35+q*.25),1.14,ey-.055-.01*q)],.022,'hair',.7)
        c=eyeL if s>0 else eyeR;P=[];Fa=[];n=22
        for i in range(n):
            a=i/n*TAU
            for r in range(5):b2=r/5*TAU;rr=.0335+.0038*math.cos(b2);P.append(Vector((c[0]*1.02+rr*math.cos(a),-(c[2]+.043+.004*math.sin(b2)-max(0,math.cos(a)*(1 if s>0 else -1))*.014),c[1]-.004+rr*math.sin(a))))
        for i in range(n):
            for r in range(5):Fa.append([i*5+r,((i+1)%n)*5+r,((i+1)%n)*5+(r+1)%5,i*5+(r+1)%5])
        add(g.mk('gl',np.array(P),Fa),'frame');lock([Vector((c[0]*1.02+s*.037,-(c[2]+.031),c[1])),ell(s*1.25,1.06,ey+.005),ell(s*1.6,1.04,ey+.0)],.0042,'frame',1,tip=.9)
    lock([Vector((-.012,-(eyeL[2]+.045),ey)),Vector((0,-(eyeL[2]+.049),ey+.005)),Vector((.012,-(eyeL[2]+.045),ey))],.004,'frame',1,tip=.9)
    ys=J['uarmL'][1]
    belt(BV,hy-.02,.046,'strap','gold','disc',.095,.08,studs=16)
    for s in(-1,1):
        for k in range(3):
            for m_ in range(2):q,n=snap(BV,hz((s*(J['uarmL'][0]-.06+k*.026),ys+.07-k*.01,.03-m_*.045)),hz((s*.2*k,1,0)),.2);cone(q,n,.012,.022,'gold')
    for x,y,k,sh_,p_ in((.13,-.17,.052,'star','gold'),(.15,-.25,.044,'disc','trim'),(-.14,-.16,.05,'disc','gold'),(-.15,-.235,.036,'star','trim')):q,n=snap(BV,hz((x,nk+y,.2)),hz((x*.6,0,1)),.2);plate(q,n,k,k,.011,p_,sh_,rot=.2)
    for s in'LR':knee(BV,s,'pad',.075,.09,.028,.005)
    chain(bvh_of(['shirt']),[(-.07,nk-.03,.12),(-.04,nk-.12,.17),(0,nk-.15,.18),(.04,nk-.12,.17),(.07,nk-.03,.12)],'gold',.0085,12,1)
    furband(lambda t:(np.array((.112*math.sin(t*TAU),-(J['neck'][2]+.0)-.1*math.cos(t*TAU),nk+.012-.014*math.cos(t*TAU))),(math.sin(t*TAU),-math.cos(t*TAU),.2),1),'scarf',70,12,.03,.3,40)
    bootstraps([fy+.045])
if id_=='GaryOld':
    cap(.03,ey+.05,.05,'hat','hat',8);n0=0
    for i in range(170):
        z=rng.random();a=rng.random()*TAU;yy=ey+.05+z*(top-ey-.02);k=math.sqrt(max(.03,1-(z*.97)**2.4))
        if yy<ey+.075 or 1:
            p=ell(a,1.12*k,yy+.02);d=(p-Vector((0,-czh,hc[1]-.05))).normalized();lock([p-d*.01,p+d*.028,p+d*.036+Vector((0,.012,-.03))],.019,'hat',.6,5,5)
    for i in range(40):
        a=i/40*TAU;p=ell(a,1.13,ey+.052);d=Vector((p.x,p.y+czh,0)).normalized();lock([p,p+d*.03,p+d*.034+Vector((0,0,-.035))],.022,'trim',.6,5,5)
    for s in(-1,1):
        lock([ell(s*1.35,.95,top-.05),ell(s*1.4,1.75,top-.03),ell(s*1.3,1.75,top+.06),ell(s*1.0,1.5,top+.12)],.034,'metal',1,12,9)
        lock([ell(s*1.5,1.1,ey+.05),ell(s*1.5,1.3,ey-.01),ell(s*1.4,1.22,ey-.09)],.045,'hat',.45)
    for i in range(120):
        a=(rng.random()*2-1)*1.25;t=rng.random();y=ey-.05-t*.07;p=ell(a,.98-.18*t,y);p.y-=.012*(1-abs(a)/1.25)
        if abs(a)<.28 and t<.42:continue
        lock([p,p+Vector((p.x*.25,-.02,-.03)),p+Vector((p.x*.1,-.008,-.075-.05*(1-abs(a))))],.017,'hair',.6,6,5)
    for s in(-1,1):
        for q in range(4):lock([Vector((s*.006,-(hf+.028),ey-.055-q*.003)),Vector((s*(.03+q*.006),-(hf+.03),ey-.056-q*.005)),Vector((s*(.058+q*.006),-(hf-.002),ey-.085-q*.008))],.011,'hair',.7,7,5)
    goggles(ey+.1,1.26,.038)
    furband(lambda t:(np.array((.15*math.sin(t*TAU),-(J['neck'][2]-.005)-.125*math.cos(t*TAU),nk+.0-.055*max(0,math.cos(t*TAU)))),(math.sin(t*TAU),-math.cos(t*TAU),.3),1),'fur',90,12,.05,.42,26)
    shoulder_straps(BV,'strap',.05,.15);pack('pack',.3,.4,.14)
    belt(BV,hy-.03,.058,'strap','gold','disc',.12,.1)
    for s in'LR':
        c_=J['shin'+s]*.0+J['foot'+s]+np.array((0,.17,0));furband(lambda t:(np.array(hz(c_+np.array((math.sin(t*TAU),0,math.cos(t*TAU)))*.1)),(math.sin(t*TAU),-math.cos(t*TAU),0),1),'fur',54,12,.042,.42,28);knee(BV,s,'pad',.09,.1,.028,.006)
    bootstraps([fy+.045])
if id_=='Queso':
    g.smooth(parts[[i for i,(o,p) in enumerate(parts) if p=='skin'][0]][0],0)
    lock([Vector((0,-(hf-.01),ey+.09)),Vector((0,-(czh+.05),top+.05)),Vector((0,-(czh-.08),top+.05)),Vector((0,-(hb-.01),ey+.06))],.017,'trim',1.9,20,9,tip=1.)
    belt(BV,hy+.015,.085,'gold','gold','disc',.19,.15)
    q,n=front(BV,0,hy+.015);plate(q,(0,-1,.03),.12,.12,.036,'trim','star',off=.006)
    for s in(-1,1):q,n=snap(BV,hz((s*.13,hy+.015,.2)),hz((s*.6,0,1)),.2);plate(q,n,.075,.075,.016,'trim','disc',off=.01)
    for s in'LR':
        knee(BV,s,'pad',.082,.1,.03,.006);h_=J['hand'+s];l=J['larm'+s];d=(l-h_)/np.linalg.norm(l-h_)
        for k in range(4):ring(BV,h_+d*(.1+.032*k),.034,'strap',th=.005,off=.003,ax=d+np.array((0,0,.12*(-1)**k)),r=.13,n=26)
        for k in range(5):legring(BT,s,fy+.06+k*.05,.017,'strap',None,th=.005)
    # short cape hung from gold shoulder caps
    n,m=22,16;P=[];Fa=[];ys=J['uarmL'][1]
    for i in range(n+1):
        t=i/n
        for j in range(m*2+1):
            u_=j/m-1;x=u_*(J['uarmL'][0]*.98+.09*t+.03);y=ys+.075-.02*u_*u_-t*.6;b_=snap(BV,(x*.8,.4,max(y,hy-.2)),(0,1,0),.5)[0][1];P.append((x,max(b_,.05)+.02+.13*t**1.3+.02*math.sin(u_*9)*t-.05*(abs(u_)**4)*(1-t),y))
    w_=m*2+1
    for i in range(n):
        for j in range(m*2):Fa.append([i*w_+j,i*w_+j+1,(i+1)*w_+j+1,(i+1)*w_+j])
    o=fixn(g.mk('cape',P,Fa));g.mod(o,'SOLIDIFY',thickness=.008,offset=0);add(o,'fur')
    for s in(-1,1):pad(BV,np.array((s*(J['uarmL'][0]*.93),ys+.06,.0)),.085,.07,.03,'gold',(s*.75,.7,.0),.004)
    strap(BV,[(-.17,ys+.0,.12),(-.09,ys-.05,.18),(0,ys-.065,.2),(.09,ys-.05,.18),(.17,ys+.0,.12)],.022,'gold',n=9)
