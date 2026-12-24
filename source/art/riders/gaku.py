# ---- short dark hair at the temples
cap(.009,ey+.045,-.55,'hr','hair',5)
def dome(y0,ht,kh,part,nm='band',p=2.15,n=64,m=13):
    P=[];Fa=[]
    for i in range(n):
        a=-math.pi+TAU*i/n
        for j in range(m+1):y=y0+(ht-.0008-y0)*math.sin(j/m*math.pi/2);P.append(ell(a,kh*math.sqrt(max(.0004,1-((y-y0)/(ht-y0))**p)),y))
    for i in range(n):
        for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1])
    Fa.append([i*(m+1)+m for i in range(n)]);return add(fixn(g.mk(nm,np.array(P),Fa)),part)
# ---- ball cap, bill to the front
dome(ey+.072,top+.036,1.15,'hat');band(ey+.066,ey+.088,1.158,1.158,'hat',rows=4,th=.012)
P=[];Fa=[];n,m=30,10;w_=.92
for i in range(n+1):
    u=-1+2*i/n;a=u*w_
    for j in range(m+1):
        t=j/m;ln=.80*math.sqrt(max(0,1-abs(u)**2.8));P.append(ell(a,1.13+ln*t,ey+.082-.012*t-.052*u*u*(.35+.65*t)))
for i in range(n):
    for j in range(m):Fa.append([i*(m+1)+j,i*(m+1)+j+1,(i+1)*(m+1)+j+1,(i+1)*(m+1)+j])
o=fixn(g.mk('band',np.array(P),Fa));g.mod(o,'SOLIDIFY',thickness=.010,offset=0);add(o,'hat')
# front patch: cream oval with a red cross bar
pc=np.array(ell(0,1.055,ey+.133));pn=(0,-1,.42)
plate(pc,pn,.086,.052,.008,'frame','disc',off=.004);plate(pc,pn,.036,.0115,.013,'pad','rect',off=.004);plate(pc,pn,.0115,.036,.013,'pad','rect',off=.004)
# ---- shades
for s in(-1,1):
    c=eyeL if s>0 else eyeR;cx,cy,cz=c[0]*1.04,c[1]-.003,c[2]+.047;W_,H_=.0375,.0295;n=28
    def pt(a,k,dz=0):
        ca,sa=math.cos(a),math.sin(a);x=W_*k*math.copysign(abs(ca)**.62,ca);y=H_*k*math.copysign(abs(sa)**.68,sa);y*=1-.10*(x*s/W_<0)*(y<0);X=cx+x;return Vector((X,-(cz+dz-max(0,abs(X)-.03)**1.0*.32),cy+y+.05*(x*s)*0+x*s*.05))
    P=[pt(0,0,.006)];Fa=[]
    for k in(.5,1.):
        for i in range(n):P.append(pt(i/n*TAU,k,.006*(1-k*k)))
    for i in range(n):Fa.append([0,1+i,1+(i+1)%n]);Fa.append([1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n])
    add(fixn(g.mk('lens',np.array(P),Fa)),'pack')
    P=[];Fa=[];R=6
    for i in range(n):
        p=pt(i/n*TAU,1.);q=pt(i/n*TAU,1.2);d=(q-p).normalized()
        for r in range(R):b=r/R*TAU;P.append(p+d*(math.cos(b)*.0029+.0004)+Vector((0,-1,0))*math.sin(b)*.0046)
    for i in range(n):
        for r in range(R):Fa.append([i*R+r,((i+1)%n)*R+r,((i+1)%n)*R+(r+1)%R,i*R+(r+1)%R])
    add(fixn(g.mk('gl',np.array(P),Fa)),'strap')
    lock([pt(0 if s>0 else math.pi,1.02)+Vector((s*.002,0,.006)),ell(s*1.18,1.10,ey+.008),ell(s*1.6,1.06,ey+.004)],.0048,'strap',1,10,6,tip=.9)
z_=-(eyeL[2]+.047);lock([Vector((-.0065,z_+.001,ey+.004)),Vector((0,z_-.002,ey+.0085)),Vector((.0065,z_+.001,ey+.004))],.0055,'strap',1,6,6,tip=.9)
# ---- sun hoodie hood, up over the cap
n,m=72,26;P=[];Fa=[];HT=top+.066;yb=nk+.012
for i in range(n):
    a=-math.pi+TAU*i/n
    for j in range(m+1):
        t=j/m;y=yb+(HT-.001-yb)*(t if t<.0 else math.sin(t*math.pi/2)**1.05);yk=ey+.03
        if y>yk:k=1.33*math.sqrt(max(.0004,1-((y-yk)/(HT-yk))**2.2))
        else:u=(yk-y)/(yk-yb);k=1.33-.10*u+.16*max(0,u-.72)/.28
        k+=.020*math.sin(a*5+y*30)*(1-t)*(abs(a)>1);bk=max(0,-math.cos(a));p=ell(a,k,y);p.y+=.030*bk*math.exp(-((y-ey-.03)/.09)**2);P.append(p)
for i in range(n):
    for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1])
Fa.append([i*(m+1)+m for i in range(n)]);o=fixn(g.mk('b',np.array(P),Fa))
yc_=-(czh+hd*.40);pl=Vector((0,yc_,ey));pn_=Vector((0,-1,-.16)).normalized()
bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=pl,plane_no=pn_,clear_outer=True)
E_=[(v.co.copy()) for v in bm.verts if abs((v.co-pl).dot(pn_))<1e-4];bm.to_mesh(o.data);bm.free();g.mod(o,'SOLIDIFY',thickness=.012,offset=0);add(o,'shirt')
E_.sort(key=lambda v:math.atan2(v.x,-(v.z-(ey-.02))));C=[E_[0]]
for v in E_[1:]:
    if (v-C[-1]).length>.006:C.append(v)
tape([tuple(v+Vector((0,-.003,0))) for v in C],[(v.x,-.12,v.z-(ey-.02)) for v in C],.024,.012,'shirt',name='band')
# drawstrings
for s in(-1,1):
    q,nn=snap(BV,hz((s*.05,nk-.02,.2)),hz((0,0,1)),.2);q2,n2=snap(BV,hz((s*.058,nk-.15,.2)),hz((0,0,1)),.2);lock([ell(s*.62,1.05,nk+.03),q+nn*.008,q2+n2*.006],.0045,'frame',1,8,5,tip=1.);plate(q2+np.array((0,0,-.006)),n2,.012,.026,.010,'strap','rect',off=.001)
# ---- stethoscope
pts=[(-.112,nk+.0,-.06),(-.128,nk+.012,.02),(-.105,nk-.05,.12),(-.07,nk-.15,.2),(-.02,nk-.225,.2),(.045,nk-.165,.2),(.10,nk-.05,.12),(.128,nk+.012,.02),(.112,nk+.0,-.06)]
C=[]
for p in spl(pts,7):
    c=np.array((0,p[1]-.02,J['chest'][2]));d=p-c;d/=np.linalg.norm(d);q,nn=snap(BV,hz(p),hz(d),.14);C.append(Vector(q+nn*.012))
C=np.array([tuple(v) for v in C])
for _ in range(4):C[1:-1]=.5*C[1:-1]+.25*(C[:-2]+C[2:])
def tube(C,r,part,m=7,name='strap'):
    T=np.gradient(C,axis=0);P=[];Fa=[];up=Vector((.3,.1,.95))
    for i in range(len(C)):
        d=Vector(T[i]).normalized();u=up.cross(d).normalized();w=d.cross(u)
        for j in range(m):b=j/m*TAU;P.append(Vector(C[i])+u*math.cos(b)*r+w*math.sin(b)*r)
    for i in range(len(C)-1):
        for j in range(m):Fa.append([i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j])
    return add(fixn(g.mk(name,np.array(P),Fa)),part)
tube(C,.0085,'strap')
i0=int(np.argmin(C[:,2]));p0=C[i0];q,nn=front(BV,-.055,hy+.15);D_=np.array([p0*(1-t)+(q+nn*.012)*t for t in np.linspace(0,1,8)]);tube(D_,.0085,'strap')
plate(q,nn,.066,.066,.022,'gold','disc',off=.004);plate(q+nn*.014,nn,.042,.042,.014,'frame','disc',off=.004)
# ---- hospital badge, sleeve hems, dive watch
q,nn=front(BV,.105,nk-.20);plate(q,nn,.054,.074,.008,'frame','rect',off=.006);plate(q+np.array((0,0,.012)),nn,.026,.026,.011,'jacket','rect',off=.006);plate(q+np.array((0,0,-.018)),nn,.038,.007,.011,'pad','rect',off=.006);plate(q+np.array((0,0,.043)),nn,.016,.014,.014,'gold','rect',off=.004)
for s in'LR':
    a_=J['uarm'+s];l=J['larm'+s];d=(l-a_)/np.linalg.norm(l-a_);ring(bvh_of(['jacket']),a_+d*np.linalg.norm(l-a_)*.66,.030,'jacket',th=.017,off=.008,ax=d,r=.17,n=34)
h_=J['handL'];l=J['larmL'];d=(l-h_)/np.linalg.norm(l-h_);b_=bvh_of(['jacket']);w0=h_+d*.118;ring(b_,w0,.026,'strap',th=.009,off=.004,ax=d,r=.13,n=26)
q,nn=snap(b_,hz(w0),hz((.55,.35,.75)),.13);plate(q,nn,.044,.05,.018,'gold','rect',off=.008);plate(q+nn*.012,nn,.034,.04,.014,'strap','rect',off=.008)
belt(BV,hy-.02,.03,'frame','frame','rect',.02,.02)
