# ================= GARY: iron hat, real horns, braids, wolf fur, round shield =================
def braid(pts,r,part,rings=(),n=None,tail=.05):
    D=spl([tuple(p) for p in pts],10);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(D,axis=0),axis=1))];n=n or max(4,int(L[-1]/(r*.78)));o_=Vector((0,-1,0))
    for i in range(n):
        t=(i+.5)/n*L[-1];p=Vector([np.interp(t,L,D[:,k]) for k in range(3)]);q=Vector([np.interp(min(t+.01,L[-1]),L,D[:,k]) for k in range(3)]);d=(q-p).normalized() if (q-p).length>1e-5 else Vector((0,0,-1));u=o_.cross(d).normalized();w=1-.38*(i/n);s=1 if i%2 else -1
        c=p+u*s*r*.40*w;lock([c-d*r*1.05*w-u*s*r*.35*w,c+u*s*r*.42*w,c+d*r*1.05*w-u*s*r*.55*w],r*.80*w,part,.85,6,7,tip=.35,up=o_)
    e=Vector(D[-1]);dn=Vector(D[-1]-D[-3]).normalized();plate(np.array(e-dn*r*.2),tuple(-dn),r*1.75,r*1.75,.001,'gold','disc') if 0 else None
    a=e-dn*.008;b=e+dn*.012;tube_(np.array([a,(a+b)/2,b]),r*.72,'gold');lock([b-dn*.004,b+dn*tail*.5+u*.006,b+dn*tail],r*.72,part,.9,7,7,tip=.05,up=o_)
def tube_(C,r,part,m=10,name='lock'):
    T=np.gradient(np.array(C),axis=0);P=[];Fa=[];up=Vector((.3,-.9,.1))
    for i in range(len(C)):
        d=Vector(T[i]).normalized();u=up.cross(d).normalized();w=d.cross(u);rr=r[i] if hasattr(r,'__len__') else r
        for j in range(m):b=j/m*TAU;P.append(Vector(C[i])+u*math.cos(b)*rr+w*math.sin(b)*rr)
    for i in range(len(C)-1):
        for j in range(m):Fa.append([i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j])
    Fa.append(list(range(m))[::-1]);Fa.append([(len(C)-1)*m+j for j in range(m)]);return add(fixn(g.mk(name,np.array(P),Fa)),part)
# ---- hair: a mane down the back so nobody sees a bald Viking again
cap(.012,ey+.05,-.62,'hr','hair',5)
for i in range(30):
    a=1.22+(i/29)*(TAU-2.44);k=1.06+.06*(i%2);L=.20+.05*rng.random();ph=i*1.3
    sweep([ell(a+.05*math.sin(ph+t*5)*t,k+.10*math.sin(t*2.4)+(.10*max(0,t-.6)/.4),ey+.075-L*t) for t in np.linspace(0,1,7)],.034,'hair' if i%3 else 'hair2',.45,out_(a))
# ---- the helmet: iron bowl, gold ridge and rim, rivets, nose guard
YE=ey+.060;HT=top+.062;KH=1.215
hk=lambda y:KH*math.sqrt(max(.0004,1-(max(0,y-YE)/(HT-YE))**1.95))
P=[];Fa=[];n,m=72,15
for i in range(n):
    a=-math.pi+TAU*i/n
    for j in range(m+1):y=YE+(HT-.0006-YE)*math.sin(j/m*math.pi/2);P.append(ell(a,hk(y),y))
for i in range(n):
    for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1])
Fa.append([i*(m+1)+m for i in range(n)]);add(fixn(g.mk('band',np.array(P),Fa)),'metal')
band(YE-.012,YE+.030,KH+.03,KH+.022,'gold',rows=5,th=.02,n=72)
def ridge(a0,w):
    C=[];N=[]
    for s,rg_ in((0,range(0,17)),(1,range(16,-1,-1))):
        for q in rg_:
            y=YE+.02+(HT-.0006-YE-.02)*math.sin(q/16*math.pi/2);p=ell(a0+math.pi*s,hk(y)+.012,y+.003);C.append(tuple(p));N.append((p.x*.9,(p.y+czh)*.9,max(.02,(y-YE)*1.6)))
    tape(C[:17]+C[18:],N[:17]+N[18:],w,.012,'gold',name='band')
ridge(0,.036);ridge(math.pi/2,.030)
ball((0,-czh,HT+.010),.018,'gold',2,None,(1,1,1.1))
lock([(0,-czh,HT+.012),(0,-czh,HT+.034),(0,-czh,HT+.060)],.012,'gold',1,6,8,tip=.1)
for i in range(16):
    a=(i+.5)/16*TAU;p=ell(a,KH+.075,YE+.009);ball(tuple(p),.0078,'metal',1)
for a0 in(0,math.pi/2,math.pi,-math.pi/2):
    for q in(.38,.66):y=YE+(HT-YE)*math.sin(q*math.pi/2);ball(tuple(ell(a0,hk(y)+.045,y+.004)),.0062,'metal',1)
q=np.array(ell(0,KH+.03,ey+.048));P=[];Fa=[]
for i in range(8):
    t=i/7;y=ey+.066-.082*t;w=.0095+.004*math.sin(t*math.pi)+(.003 if i>5 else 0);z=-(eyeL[2]+.050+.014*math.sin(t*1.7))
    for x,dz in((-w,.004),(-w*.6,-.004),(0,-.0075),(w*.6,-.004),(w,.004)):P.append((x,z+dz,y))
for i in range(7):
    for j in range(4):Fa.append([i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j])
o=fixn(g.mk('band',P,Fa));g.mod(o,'SOLIDIFY',thickness=.007,offset=0);add(o,'gold')
# ---- horns: thick at the root, out, forward, then up to a dark point
for s in(-1,1):
    y0=YE+.052;b0=np.array(ell(s*1.50,hk(y0)-.05,y0));C=[b0+np.array(v)*(s,1,1) for v in((0,0,0),(.055,-.004,.004),(.112,-.016,.022),(.150,-.030,.070),(.158,-.036,.130),(.136,-.030,.186),(.104,-.016,.222))]
    D=spl([tuple(p) for p in C],7);t=np.linspace(0,1,len(D));R_=.047*(1-t**1.55)+.0025;R_=R_*(1+.045*np.maximum(0,np.sin(t*46))*(t<.62));o=tube_(D,R_,'frame',14,'band');mm=len(D);parts[-1]=(o,['hair3' if 0 else ('strap' if f//14>=int(mm*.74) else 'frame') for f in range(len(o.data.polygons))])
    for r0,r1,q0,q1 in((.060,.056,0,.030),(.0565,.0535,.034,.046)):
        d=Vector((s,-.05,.05)).normalized();c0=Vector(b0)+d*q0;c1=Vector(b0)+d*q1;tube_(np.array([c0-d*.012,c0,c1,c1+d*.004]),[r0*.9,r0,r1,r1*.9],'gold',18,'band')
# ---- beard: thick, then three braids with gold rings
for i in range(110):
    a=(rng.random()*2-1)*1.25;t=rng.random();y=ey-.05-t*.07;p=ell(a,.98-.18*t,y);p.y-=.012*(1-abs(a)/1.25)
    if abs(a)<.28 and t<.42:continue
    lock([p,p+Vector((p.x*.22,-.02,-.03)),p+Vector((p.x*.06,-.010,-.065-.035*(1-abs(a))))],.018,'hair' if i%5 else 'hair2',.6,6,5)
for s in(-1,1):
    for q in range(4):lock([Vector((s*.006,-(hf+.030),ey-.055-q*.003)),Vector((s*(.032+q*.006),-(hf+.034),ey-.056-q*.005)),Vector((s*(.066+q*.006),-(hf+.004),ey-.092-q*.009))],.0125,'hair',.7,7,5)
bz=-(hf-.008)
braid([(0,bz-.012,ey-.145),(0,bz-.036,ey-.20),(0,bz-.040,ey-.262)],.027,'hair')
for s in(-1,1):braid([(s*.052,bz+.006,ey-.128),(s*.066,bz-.020,ey-.178),(s*.070,bz-.026,ey-.226)],.0215,'hair')
# two long side braids from under the rim
for s in(-1,1):braid([ell(s*1.02,1.14,ey+.045),ell(s*1.10,1.24,ey-.03),ell(s*1.06,1.30,ey-.115),ell(s*.92,1.36,ey-.205),ell(s*.84,1.42,ey-.27)],.0225,'hair')
# ---- wolf mantle over the shoulders
nz=J['neck'][2]
furband(lambda t:(np.array((.158*math.sin(t*TAU),-(nz-.012)-.135*math.cos(t*TAU),nk+.004-.066*max(0,math.cos(t*TAU))+.012*max(0,-math.cos(t*TAU)))),(math.sin(t*TAU),-math.cos(t*TAU),.3),1+.25*max(0,-math.cos(t*TAU))),'fur',96,12,.056,.46,24)
for s in'LR':
    a_=J['uarm'+s];sx=1 if a_[0]>0 else -1
    furband(lambda t:(np.array(hz((a_[0]*.93+sx*(.012+.045*math.sin(t*math.pi)),a_[1]+.075-.055*abs(t-.5)*2,a_[2]+.125*math.cos(t*math.pi)))),(sx*.8,0,.7),.55+.6*math.sin(t*math.pi)),'fur',40,11,.046,.5,26)
# brooches and chain
for s in(-1,1):q,nn=front(BV,s*.105,nk-.115);plate(q,nn,.056,.056,.02,'gold','disc',off=.012);plate(q+nn*.016,nn,.028,.028,.014,'metal','disc',off=.012)
chain(BV,[(-.105,nk-.125,.16),(-.05,nk-.165,.2),(0,nk-.175,.2),(.05,nk-.165,.2),(.105,nk-.125,.16)],'gold',.0095,12,1)
# ---- round shield on the back
zc=nk-.235;qb,nn=snap(BV,hz((0,zc,-.3)),hz((0,0,-1)),.25);c=Vector((0,qb[1]+.060,qb[2]));R0=.262;P=[tuple(c+Vector((0,.030,0)))];Fa=[];pl=[];S_=40;rings_=(.30,.62,.94,1.0)
for r in rings_:
    for i in range(S_):a=i/S_*TAU;P.append(tuple(c+Vector((math.sin(a)*R0*r,.030*(1-r*r),math.cos(a)*R0*r))))
for i in range(S_):Fa.append([0,1+i,1+(i+1)%S_]);pl.append('pack' if (i//5)%2 else 'hat')
for k in range(3):
    for i in range(S_):Fa.append([1+k*S_+i,1+(k+1)*S_+i,1+(k+1)*S_+(i+1)%S_,1+k*S_+(i+1)%S_]);pl.append('pack' if (i//5)%2 else 'hat')
o=g.mk('pack',P,Fa);add(o,pl)
P=[(c.x+math.sin(i/S_*TAU)*R0*.985,c.y-.012,c.z+math.cos(i/S_*TAU)*R0*.985) for i in range(S_)];Fa=[list(range(S_))];add(g.mk('pack',P,Fa),'strap')
tape([(c.x+math.sin(a)*R0,c.y-.002,c.z+math.cos(a)*R0) for a in np.linspace(0,TAU,56,endpoint=False)],[(math.sin(a),.35,math.cos(a)) for a in np.linspace(0,TAU,56,endpoint=False)],.034,.014,'metal',closed=True,name='pack')
def dome_(cc,r,h,part):
    P=[tuple(Vector(cc)+Vector((0,h,0)))];Fa=[];n_=22
    for q in(.35,.65,.88,1.):
        for i in range(n_):a=i/n_*TAU;P.append(tuple(Vector(cc)+Vector((math.sin(a)*r*q,h*math.sqrt(max(0,1-q*q)),math.cos(a)*r*q))))
    for i in range(n_):Fa.append([0,1+i,1+(i+1)%n_])
    for k in range(3):
        for i in range(n_):Fa.append([1+k*n_+i,1+(k+1)*n_+i,1+(k+1)*n_+(i+1)%n_,1+k*n_+(i+1)%n_])
    add(g.mk('pack',P,Fa),part)
dome_(c+Vector((0,.024,0)),.074,.050,'metal')
for i in range(8):a=(i+.5)/8*TAU*1.0;dome_(c+Vector((math.sin(a)*R0*.80,.012,math.cos(a)*R0*.80)),.0125,.010,'gold')
# ---- belt, bracers, knees, fur boots
belt(BV,hy-.025,.066,'strap','gold','disc',.125,.105);q,nn=front(BV,0,hy-.025);plate(q,(0,-1,.05),.055,.055,.028,'metal','star',off=.006)
for s in'LR':
    c_=J['foot'+s]+np.array((0,.17,0));furband(lambda t:(np.array(hz(c_+np.array((math.sin(t*TAU),0,math.cos(t*TAU)))*.1)),(math.sin(t*TAU),-math.cos(t*TAU),0),1),'fur',54,12,.046,.46,28);knee(BV,s,'pad',.09,.1,.028,.006)
    h_=J['hand'+s];l=J['larm'+s];d=(l-h_)/np.linalg.norm(l-h_)
    for k in range(3):ring(bvh_of(['jacket']),h_+d*(.12+.036*k),.030,'strap',th=.009,off=.004,ax=d,r=.14,n=28)
bootstraps([fy+.045])
