# ================= BIG H: pinstripes, fedora, silver beard, a violin case with no violin in it =================
BM_=np.array(b).copy()
JO=[i for i,(o,p) in enumerate(parts) if o.name.split('.')[0]=='jacket'][0];oj,pj=parts[JO];vj=g.co(oj)
parts[JO]=(oj,['jacket' if (q=='trim' and vj[list(oj.data.polygons[i].vertices)][:,2].mean()<hy+.12 and abs(vj[list(oj.data.polygons[i].vertices)][:,0].mean())<.34) else q for i,q in enumerate(pj)])
def relax(o,w,n,push=0):
    v0=g.co(o);g.smooth(o,n,.5);v1=g.co(o);v=v0+(v1-v0)*w[:,None];g.setco(o,v)
    if push:g.setco(o,v+g.nor(o)*(push*w)[:,None])
_aw=armW(oj);_v=g.co(oj);_b=g.boundary(oj);_wt=(1-np.clip(_aw*2.5,0,1))*(1-_b*(_v[:,2]>hy+.1))
relax(oj,_wt*np.clip((hy+.20-_v[:,2])/.09,0,1),60,.014);relax(oj,_wt*np.clip((_v[:,2]-hy-.02)/.08,0,1)*np.clip((nk-.0-_v[:,2])/.05,0,1)*np.clip(-(_v[:,1]+J['chest'][2]-.03)/.05,0,1),45,.007)
ext(oj,lambda p:p.z<hy+.05 and abs(p.x)<.4,4,lambda k,p,c:Vector((c.x+(p.x-c.x)*1.012,c.y+(p.y-c.y)*1.014,p.z*.7+(c.z-.032*(k+1))*.3-.02)));pj=parts[JO][1];parts[JO]=(oj,list(pj)+['jacket']*(len(oj.data.polygons)-len(pj)))
BV=bvh_of(OUT);JV=bvh_of(['jacket'])
def patch(rows,part,th=.008,off=.004,n=26,m=7,name='patch',puff=.0,bv=None):
    """cloth laid on the front of the suit: rows of (y,x0,x1)"""
    rows=sorted(rows);ys=np.array([r[0] for r in rows]);P=[];Fa=[];Y=sorted(set(list(np.linspace(ys[0],ys[-1],n))+list(ys)));n=len(Y)
    for y in Y:
        a,b_=np.interp(y,ys,[r[1] for r in rows]),np.interp(y,ys,[r[2] for r in rows])
        for j in range(m):
            x=a+(b_-a)*j/(m-1);q,nn=front(bv or JV,x,y);nn=np.array((nn[0]*.6,min(nn[1],-.5),nn[2]*.4));nn/=np.linalg.norm(nn);P.append(q+nn*(off+puff*math.sin(j/(m-1)*math.pi)))
    P=np.array(P).reshape(n,m,3)
    if n>=12:
        yc=np.linspace(-1,1,n);u_=(np.array(Y)-Y[0])/(Y[-1]-Y[0])*2-1
        for j in range(m):P[:,j,1]=np.polyval(np.polyfit(u_,P[:,j,1],5),u_);P[:,j,2]=Y
    for i in range(n-1):
        for j in range(m-1):Fa.append([i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j])
    o=fixn(g.mk(name,P.reshape(-1,3),Fa))
    if g.nor(o)[:,1].mean()>0:o.data.flip_normals()
    g.mod(o,'SOLIDIFY',thickness=th,offset=1);return add(o,part)
vb=hy+.085;vt=nk+.012;xi=lambda t:.010+.068*t
# shirt and tie live in the V: shirt is painted, tie is real
# open collar: cut the front of the standing collar away, then lay the two white points out over the lapels
_f=lambda f:(lambda c:c.z>nk-.045 and c.y<-(J['neck'][2]+.015) and abs(c.x)<.052+.35*max(0,c.z-nk+.045))(f.calc_center_median())
bm=bmesh.new();bm.from_mesh(oj.data);bm.faces.ensure_lookup_table();kp=[i for i,f in enumerate(bm.faces) if not _f(f)];pj=parts[JO][1];bmesh.ops.delete(bm,geom=[f for f in bm.faces if _f(f)],context='FACES');bm.to_mesh(oj.data);bm.free();parts[JO]=(oj,[pj[i] for i in kp])
# lapels, notched
for s in(-1,1):
    R=[]
    for t,w in((0,.006),(.12,.026),(.35,.048),(.62,.066),(.70,.070),(.725,.040),(.75,.040),(.765,.056),(.88,.052),(1,.042)):
        y=vb+(vt-vb)*t;a=xi(t);R.append((y,s*a,s*(a+w)))
    patch(R,'strap',.008,.013,30,6)
    patch([(nk-.112,s*.056,s*.062),(nk-.086,s*.042,s*.082),(nk-.060,s*.036,s*.092),(nk-.028,s*.038,s*.090),(nk+.010,s*.050,s*.084)],'trim',.007,.031,14,6)
    # shirt collar points
ring(BV,(0,nk+.028,J['neck'][2]-.004),.062,'jacket',th=.009,off=.004,r=.2,n=44,a0=.62,a1=TAU-.62,tilt=-.010)
for y in(vb-.018,vb-.095):q,nn=front(JV,.0,y);plate(q,nn,.030,.030,.011,'gold','disc',off=.002)
# pocket square and a red carnation
patch([(nk-.235,.150,.220),(nk-.213,.150,.220)],'hat',.008,.006,4,5)
for x0,x1,h in((.152,.180,.038),(.168,.200,.050),(.190,.218,.036)):patch([(nk-.217,x0,x1),(nk-.210+h*.45,x0+.002,x1-.002),(nk-.210+h,(x0+x1)/2-.003,(x0+x1)/2+.003)],'scarf',.006,.008+.004*(h>.04),7,5)
q,nn=front(JV,-.118,nk-.125);nn=np.array(nn)
o=ball(tuple(q+nn*.016),.031,'scarf',4,lambda n:.13*math.sin(math.atan2(n.x,n.z)*6+n.y*5)*(1-abs(n.y))**.5+.10*math.sin(n.y*16),(1,.72,1));o.name='petal'
o=ball(tuple(q+nn*.014+np.array((.012,0,-.024))),.012,'pad',1,None,(.7,.6,1.5));o.name='petal'
# gold watch, white cuffs come from the jacket ends
h_=J['handL'];l=J['larmL'];d=(l-h_)/np.linalg.norm(l-h_);w0=h_+d*.125;ring(JV,w0,.026,'gold',th=.009,off=.004,ax=d,r=.15,n=26);q,nn=snap(JV,hz(w0),hz((.55,.35,.75)),.15);plate(q,nn,.052,.052,.018,'gold','disc',off=.008);plate(q+nn*.012,nn,.038,.038,.013,'trim','disc',off=.008)
for s in'LR':
    h_=J['hand'+s];l=J['larm'+s];d=(l-h_)/np.linalg.norm(l-h_)
    for k in range(3):q,nn=snap(JV,hz(h_+d*(.175+k*.024)),hz((.95*(1 if h_[0]>0 else -1),-.1,-.35)),.15);plate(q,nn,.015,.015,.008,'gold','disc',off=.002)
# ---- modern snow helmet: matte shell in panels, sunk vents, short brim, soft ear pads, dial at the back
HT=top+.028;KH=1.165;YK=ey+.066;n,m=150,42
st=lambda a_,b_,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a_)/(b_-a_))))
def low(a):
    q=abs(a);return ey+.070-.034*st(.75,1.15,q)-.066*st(1.95,2.45,q)
def shell(a,y,k=0.):
    q=KH*math.sqrt(max(.0004,1-(max(0,y-YK)/(HT-YK))**2.12));q*=1+.055*max(0,-math.cos(a))**2*st(HT,YK,y);return ell(a,q+k+.05*math.exp(-((abs(a)-1.6)/.45)**2)*st(ey+.10,ey+.02,y),y)
VE=[]                                                         # vents in top-view (x, forward) units
for s_ in(-1,1):VE+=[(s_*.27,.60,.085,.20,s_*.10),(s_*.29,.05,.085,.24,0.),(s_*.27,-.52,.080,.20,-s_*.10),(s_*.66,.30,.070,.21,s_*.34),(s_*.70,-.28,.070,.21,-s_*.26)]
P=[];Fa=[];pt_=[];D_=np.zeros((n,m+1))
for i in range(n):
    a=-math.pi+TAU*i/n
    for j in range(m+1):
        y=low(a)+(HT-.0006-low(a))*math.sin(j/m*math.pi/2);p=shell(a,y);X=p.x/(hw*KH);Z=-(p.y+czh)/(hd*KH);v=0
        for cx_,cz_,rx_,rz_,ro in VE:
            u1=(X-cx_)*math.cos(ro)-(Z-cz_)*math.sin(ro);u2=(X-cx_)*math.sin(ro)+(Z-cz_)*math.cos(ro);r=(abs(u1/rx_)**2.6+abs(u2/rz_)**2.6)**(1/2.6);v=max(v,1-st(.80,1.12,r))
        edge=abs(X)-(.47-.07*Z*Z);pan=.0075*(1-st(-.018,.018,edge));lowp=.006*(1-st(.0,.012,y-low(a)-.030-.012*math.cos(a)));D_[i,j]=v;nn=(p-Vector((0,-czh,ey+.03))).normalized();P.append(p+nn*(pan+lowp*(1-(1-st(-.018,.018,edge)))-.016*v))
for i in range(n):
    for j in range(m):k=(i+1)%n;Fa.append([i*(m+1)+j,k*(m+1)+j,k*(m+1)+j+1,i*(m+1)+j+1]);pt_.append('pad' if (D_[i,j]+D_[k,j]+D_[k,j+1]+D_[i,j+1])/4>.62 else 'hat')
Fa.append([i*(m+1)+m for i in range(n)]);pt_.append('hat');o=fixn(g.mk('band',np.array(P),Fa));add(o,pt_)
W_=[-math.pi+TAU*i/110 for i in range(110)]
tape([tuple(shell(a,low(a)+.001,-.012)) for a in W_],[(math.sin(a),-math.cos(a),0) for a in W_],.014,.008,'strap',closed=True,name='band')
# brim
P=[];Fa=[];n_,m_=30,6
for i in range(n_+1):
    u=-1+2*i/n_;a=u*.80
    for j in range(m_+1):t=j/m_;y=ey+.082-.010*t-.012*u*u*t+.004*math.sin(t*3);P.append(shell(a,y,.21*t*(1-abs(u)**3.2)**.8-.01))
for i in range(n_):
    for j in range(m_):Fa.append([i*(m_+1)+j,i*(m_+1)+j+1,(i+1)*(m_+1)+j+1,(i+1)*(m_+1)+j])
o=fixn(g.mk('band',np.array(P),Fa));g.mod(o,'SOLIDIFY',thickness=.009,offset=0);add(o,'strap')
# ear pads
for s_ in(-1,1):
    P=[];Fa=[];N_=30;rr_=(0,.35,.65,.86,.96,1.0,.98)
    for r in rr_[1:]:
        for i in range(N_):
            b_=i/N_*TAU;cb,sb=math.cos(b_),math.sin(b_);f=1/((abs(cb)**2.6+abs(sb)**2.6)**(1/2.6));a=1.60+.41*r*f*cb;y=ey-.004+.056*r*f*sb-.012*r*f*cb*(1 if cb<0 else .3);P.append(ell(s_*a,(1.235 if r<.99 or r==1. else 1.05)-.10*max(0,r-.6)**1.5/.25+(-.09 if r==.98 else 0),y))
    P.append(ell(s_*1.60,1.255,ey-.004));K_=len(rr_)-1
    for i in range(N_):Fa.append([K_*N_,i,(i+1)%N_])
    for l_ in range(K_-1):
        for i in range(N_):Fa.append([l_*N_+i,(l_+1)*N_+i,(l_+1)*N_+(i+1)%N_,l_*N_+(i+1)%N_])
    o=fixn(g.mk('band',np.array(P),Fa));add(o,'pad')
    c_=np.array(ell(s_*1.62,1.262,ey+.002));plate(c_,(s_,0,0),.034,.034,.006,'hat','disc');parts[-1][0].name='band'
# fit dial
c_=np.array(shell(math.pi,ey-.012,.004));plate(c_,(0,1,0),.058,.046,.012,'pad','disc');parts[-1][0].name='band';plate(c_+np.array((0,.010,0)),(0,1,0),.036,.030,.010,'strap','disc');parts[-1][0].name='band'
# ---- shades
for s in(-1,1):
    c=eyeL if s>0 else eyeR;cx,cy,cz=c[0]*1.04,c[1]-.003,c[2]+.047;W_,H_=.0375,.0262;n=28
    def pt(a,k,dz=0):
        ca,sa=math.cos(a),math.sin(a);x=W_*k*math.copysign(abs(ca)**.50,ca);y=H_*k*math.copysign(abs(sa)**.56,sa);y*=(.80 if y>0 else 1.10)-.16*(x*s/W_<0)*(y<0);X=cx+x;return Vector((X,-(cz+dz-max(0,abs(X)-.03)**1.0*.32),cy+y+.05*(x*s)*0+x*s*.05))
    P=[pt(0,0,.006)];Fa=[]
    for k in(.5,1.):
        for i in range(n):P.append(pt(i/n*TAU,k,.006*(1-k*k)))
    for i in range(n):Fa.append([0,1+i,1+(i+1)%n]);Fa.append([1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n])
    add(fixn(g.mk('lens',np.array(P),Fa)),'pack')
    P=[];Fa=[];R=6
    for i in range(n):
        p=pt(i/n*TAU,1.);q=pt(i/n*TAU,1.12);d=(q-p).normalized()
        for r in range(R):b=r/R*TAU;P.append(p+d*(math.cos(b)*.0021+.0002)+Vector((0,-1,0))*math.sin(b)*.0026)
    for i in range(n):
        for r in range(R):Fa.append([i*R+r,((i+1)%n)*R+r,((i+1)%n)*R+(r+1)%R,i*R+(r+1)%R])
    add(fixn(g.mk('gl',np.array(P),Fa)),'strap')
    lock([pt(0 if s>0 else math.pi,1.02)+Vector((s*.002,0,.006)),ell(s*1.18,1.10,ey+.008),ell(s*1.6,1.06,ey+.004)],.0036,'strap',1,10,6,tip=.9)
z_=-(eyeL[2]+.047);lock([Vector((-.0065,z_+.001,ey+.004)),Vector((0,z_-.002,ey+.0085)),Vector((.0065,z_+.001,ey+.004))],.0055,'strap',1,6,6,tip=.9)
# throat and collarbones under the open collar
nm_=BM_&(V[:,1]>nk-.13)&(V[:,1]<nk+.055)&(np.abs(V[:,0])<.13)&(V[:,2]>J['neck'][2]-.02)&(I('uarmL','uarmR')<.3)
o,_=g.sub(V,bf,nm_,'throat');g.smooth(o,3);g.setco(o,g.co(o)+g.nor(o)*(.004+.021*np.clip((nk-.004-g.co(o)[:,2])/.05,0,1))[:,None]);g.mod(o,'SUBSURF',levels=1);add(o,'skin')
# ---- cigar, parked in the corner of the mouth
_mm=(joint(V,SK['bones']['oris01']['tail'])+joint(V,SK['bones']['oris05']['tail']))/2
q,nn=snap(HB if 'HB' in dir() else bvh_of(['head']),(.0235,-_mm[2],_mm[1]+.001),(.25,-1,0),.1);d=Vector((.50,-.86,-.10)).normalized();q=Vector(q)
def seg(t0,t1,r0,r1,part):
    u=Vector((0,0,1)).cross(d).normalized();w=d.cross(u);P=[];M_=14
    for t,r in((t0,r0*.86),(t0+.0012,r0),(t1-.0012,r1),(t1,r1*.86)):
        for i in range(M_):b_=i/M_*TAU;P.append(q+d*t+(u*math.cos(b_)+w*math.sin(b_))*r)
    Fa=[[l_*M_+i,l_*M_+(i+1)%M_,(l_+1)*M_+(i+1)%M_,(l_+1)*M_+i] for l_ in range(3) for i in range(M_)]+[list(range(M_))[::-1],[3*M_+i for i in range(M_)]];o=fixn(g.mk('band',np.array(P),Fa));add(o,part)
seg(-.010,.026,.0082,.0098,'fur');seg(.026,.037,.0108,.0108,'gold');seg(.037,.080,.0100,.0098,'fur');seg(.080,.084,.0099,.0099,'scarf');seg(.084,.096,.0096,.0082,'metal')
bootstraps([fy+.055],'strap','gold',.024)
