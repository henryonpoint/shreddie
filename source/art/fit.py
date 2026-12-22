# layered outfits: straps, belts, buckles, armor, packs. Game coords in (x right, y up, z front), snapped to the clothes
def bvh_of(names):
    vv=[];ff=[]
    for o,p in parts:
        if o.name.split('.')[0] in names:
            k=len(vv);o.data.calc_loop_triangles();vv+=[tuple(v.co) for v in o.data.vertices];ff+=[tuple(i+k for i in q.vertices) for q in o.data.polygons]
    return BVHTree.FromPolygons(vv,ff)
def spl(P,n):
    P=[np.array(p,float) for p in P];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-3*c+d-a)*t**3))
    o.append(P[-2]);return np.array(o)
def fixn(o):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free();return o
def snap(bv,p,out,r=.12):
    """ray from outside toward p along -out, fallback nearest"""
    o_=Vector(p)+Vector(out)*r;h=bv.ray_cast(o_,-Vector(out),r*2.2)
    if h[0] is None:h=bv.find_nearest(Vector(p))
    n=h[1].copy()
    if n.dot(Vector(out))<0:n=-n
    return np.array(h[0]),np.array(n)
def tape(C,N,w,th,part,closed=False,name='strap',taper=None,puff=0):
    """ribbon with thickness along centers C with normals N"""
    C=np.array(C);N=np.array(N);n=len(C)
    for _ in range(3):
        if closed:C=.5*C+.25*(np.roll(C,1,0)+np.roll(C,-1,0));N=.5*N+.25*(np.roll(N,1,0)+np.roll(N,-1,0))
        else:C[1:-1]=.5*C[1:-1]+.25*(C[:-2]+C[2:]);N[1:-1]=.5*N[1:-1]+.25*(N[:-2]+N[2:])
    T=(np.roll(C,-1,0)-np.roll(C,1,0)) if closed else np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=N-T*(N*T).sum(1)[:,None];N/=np.linalg.norm(N,axis=1)[:,None];S=np.cross(T,N);P=[];Fa=[]
    prof=[(-1,-.4),(-.93,.8),(-.45,1),(.45,1),(.93,.8),(1,-.4)];m=len(prof)
    for i in range(n):
        ww=w/2*(taper(i/(n-1)) if taper else 1)
        for a,b_ in prof:P.append(C[i]+S[i]*a*ww+N[i]*b_*th)
    for i in range(n if closed else n-1):
        for j in range(m):Fa.append([i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m,i*m+(j+1)%m])
    if not closed:Fa.append(list(range(m)));Fa.append([(n-1)*m+j for j in range(m)][::-1])
    return add(fixn(g.mk(name,P,Fa)),part)
def strap(bv,pts,w,part,th=.007,off=.004,cen=None,n=12,**k):
    """pts game coords, snapped radially from the body axis"""
    C=[];N=[]
    for p in spl(pts,n):
        c=np.array(cen if cen is not None else(0,p[1]-.03,J['chest'][2]-.005));d=p-c;d/=np.linalg.norm(d);q,nn=snap(bv,hz(p),hz(d));C.append(q+nn*off);N.append(nn)
    return tape(C,N,w,th,part,**k)
def ring(bv,c,w,part,th=.008,off=.004,ax=(0,1,0),r=.3,n=56,a0=0,a1=None,tilt=0,**k):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);u=np.cross(ax,(0,0,1.));u/=np.linalg.norm(u);v=np.cross(u,ax);C=[];N=[];cl=a1 is None;a1=a1 or TAU
    for i in range(n if cl else n+1):
        a=a0+(a1-a0)*i/n;d=u*math.sin(a)+v*math.cos(a);o_=np.array(c)+ax*tilt*math.cos(a);q=o_+d*r;h=bv.ray_cast(Vector(hz(q)),Vector(-np.array(hz(d))),r)
        if h[0] is None:h=bv.find_nearest(Vector(hz(o_+d*.08)))
        dd=np.array(hz(d));C.append(np.array(h[0])+dd*off);N.append(dd)
    # drop spikes in radius
    return tape(C,N,w,th,part,closed=cl,**k)
def frame(n,up=(0,0,1)):
    n=np.array(n,float);n/=np.linalg.norm(n);u=np.array(up,float);u=u-n*u.dot(n);u/=np.linalg.norm(u);return n,u,np.cross(u,n)
def plate(q,n,w,h,d,part,shape='rect',rot=0,off=.0,hole=0,bev=.3):
    """little solid plate standing on the surface: buckles, studs, badges"""
    n,u,s=frame(n);c,sn=math.cos(rot),math.sin(rot);u,s=u*c+s*sn,s*c-u*sn
    if shape=='rect':
        L=[];r=min(w,h)*.22
        for cx,cy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
            for t in(0,45,90):a=math.radians(a0+t);L.append((cx*(w/2-r)+r*math.cos(a),cy*(h/2-r)+r*math.sin(a)))
    elif shape=='star':L=[((w/2 if i%2==0 else w*.22)*math.sin(i*math.pi/5),(w/2 if i%2==0 else w*.22)*math.cos(i*math.pi/5)) for i in range(10)]
    else:L=[(w/2*math.cos(i/20*TAU),h/2*math.sin(i/20*TAU)) for i in range(20)]
    P=[];Fa=[];m=len(L);lev=[(1,-.004),(1,d*.65),(1-bev,d)]+([(1-bev-.12,d*.6),(.0,d*.6)] if hole else [(0,d*1.04)])
    for k,z in lev:
        for x,y in L:P.append(q+s*x*k+u*y*k+n*(z+off))
    for l in range(len(lev)-1):
        for j in range(m):Fa.append([l*m+j,l*m+(j+1)%m,(l+1)*m+(j+1)%m,(l+1)*m+j])
    return add(fixn(g.mk('plate',P,Fa)),part)
def cone(q,n,r,h,part):
    n,u,s=frame(n);P=[];Fa=[];m=6
    for k,z in((1.15,-.003),(1.,.004),(.55,h*.55),(.06,h)):
        for j in range(m):a=j/m*TAU;P.append(q+(s*math.cos(a)+u*math.sin(a))*r*k+n*z)
    for l in range(3):
        for j in range(m):Fa.append([l*m+j,l*m+(j+1)%m,(l+1)*m+(j+1)%m,(l+1)*m+j])
    Fa.append([3*m+j for j in range(m)]);return add(fixn(g.mk('plate',P,Fa)),part)
def front(bv,x,y,z=1):return snap(bv,(x,-J['hips'][2]-z*.05,y),(0,-z,0),.5)
def pad(bv,c,rx,ry,d,part,dirn=(0,0,1),ridge=0,n=8,m=22,flat=.0,sq=2.6):
    """domed armor plate"""
    f=np.array(dirn,float);f/=np.linalg.norm(f);u=np.array((0,1.,0));u-=f*u.dot(f);u/=np.linalg.norm(u);s=np.cross(u,f);P=[];Fa=[]
    for i in range(n+1):
        t=i/n
        for j in range(m):
            a=j/m*TAU;ca,sa=math.cos(a),math.sin(a);k=1/((abs(ca)**sq+abs(sa)**sq)**(1/sq));x,y=rx*t*k*ca,ry*t*k*sa;p=np.array(c)+s*x+u*y;h=bv.ray_cast(Vector(hz(p+f*.3)),Vector(-np.array(hz(f))),.6);b_=np.array(h[0]) if h[0] is not None else np.array(bv.find_nearest(Vector(hz(p)))[0]);z=d*math.sqrt(max(0,1-(t*.93)**4))*(1 if t<1 else 0)+(ridge*max(0,math.cos(y/ry*8.5)) if t<.9 else 0)
            P.append(b_*.55+np.array(hz(p+f*(np.dot(np.array([b_[0],b_[2],-b_[1]])-p,f))))*.45+np.array(hz(f))*(z if i<n else -.004))
    for i in range(n):
        for j in range(m):Fa.append([i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m])
    o=fixn(g.mk('pad',P,Fa));bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5);bm.to_mesh(o.data);bm.free();return add(o,part)
def pack(part,w=.27,h=.36,d=.12,y=None,flap='trim'):
    """backpack"""
    y=y or (J['chest'][1]+nk)/2-.0;bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);me=bpy.data.meshes.new('pack');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('pack',me);bpy.context.scene.collection.objects.link(o)
    bz=min(v[1] for v in[(0,snap(BV,(0,.3,y),(0,1,0),.4)[0][1])]);v=g.co(o);v=v*np.array([w,d,h])+np.array([0,snap(BV,(0,.05,y),(0,1,0),.4)[0][1]+d*.42,y]);g.setco(o,v);g.mod(o,'SUBSURF',levels=3);v=g.co(o);c=v.mean(0);q=(v-c)/np.array([w/2,d/2,h/2]);k=1/np.maximum((np.abs(q)**4).sum(1)**.25,.2);v=c+(v-c)*(1+(k-1)*.75)[:,None];g.setco(o,v);add(o,part)
    b2=bvh_of(['pack'])
    for s in(-1,1):
        P=[(s*w*.24,y+h*.42-t*h*.8,-1) for t in np.linspace(0,1,14)];C=[];N=[]
        for p in P:q_,n_=snap(b2,(p[0],c[1]+.05,p[1]),(0,1,0),.4);C.append(q_+n_*.003);N.append(n_)
        tape(C,N,.028,.006,'strap')
        q_,n_=snap(b2,(s*w*.24,c[1]+.05,y-h*.12),(0,1,0),.4);plate(q_,n_,.042,.034,.012,'gold',hole=1)
    q_,n_=snap(b2,(0,c[1]+.05,y+h*.05),(0,1,0),.4)
    return b2
def shoulder_straps(bv,part='strap',w=.044,x=.115,clip=1,buck='gold',yb=None):
    ys=J['uarmL'][1]+.05;yb=yb or J['chest'][1]+.02
    for s in(-1,1):
        P=[(s*(x+.035),yb,.02),(s*(x+.02),yb+.06,.14),(s*x,(ys+yb)/2+.04,.2),(s*(x-.005),ys-.03,.14),(s*(x-.012),ys+.05,.02),(s*(x-.01),ys-.0,-.12),(s*(x-.015),ys-.1,-.2)]
        strap(bv,P,w,part,th=.009,off=.005,cen=None,n=9);q,n=snap(bv,hz((s*(x+.012),yb+.11,.18)),hz((s*.15,0,1)),.2);plate(q,n,w*1.25,.034,.014,buck,off=.012,hole=1)
    if clip:
        yy=(ys+yb)/2+.045;P=[(-x+.0,yy,.25),(-x*.5,yy-.004,.27),(0,yy-.006,.27),(x*.5,yy-.004,.27),(x,yy,.25)];strap(bv,P,.02,part,th=.005,off=.012,n=7);q,n=snap(bv,hz((0,yy-.006,.25)),hz((0,0,1)),.2);plate(q,n,.05,.034,.014,buck,off=.015,hole=1)
def belt(bv,y,h,part,buck='gold',shape='rect',bw=.085,bh=.06,studs=0,tilt=0):
    ring(bv,(0,y,J['hips'][2]),h,part,th=.009,off=.004,tilt=tilt,n=46)
    q,n=front(bv,0,y+tilt);plate(q,(0,-1,.05),bw,bh,.02,buck,shape,off=.008,hole=shape!='star',bev=.2)
    for i in range(studs):
        a=(i+1)/(studs+1)*TAU
        if min(a,TAU-a)<.4:continue
        d=np.array((math.sin(a),0,math.cos(a)));h_=bv.ray_cast(Vector(hz(np.array((0,y+tilt*math.cos(a),J['hips'][2]))+d*.4)),Vector(-np.array(hz(d))),.5)
        if h_[0] is not None:cone(np.array(h_[0])+np.array(hz(d))*.011,hz(d),.011,.012,buck)
def legring(bv,s,y,w,part,buck=None,th=.007,side=1.2,off=.004):
    k,f=J['shin'+s],J['foot'+s];t_=J['thigh'+s];p=(k+(f-k)*((k[1]-y)/(k[1]-f[1]))) if y<k[1] else (k+(t_-k)*((y-k[1])/(t_[1]-k[1])));sg=1 if p[0]>0 else -1
    ring(bv,p,w,part,th=th,off=off,r=.17,n=24)
    if buck:
        d=np.array((sg*math.sin(side),0,math.cos(side)));h_=bv.ray_cast(Vector(hz(p+d*.25)),Vector(-np.array(hz(d))),.3)
        if h_[0] is not None:plate(np.array(h_[0])+np.array(hz(d))*(off+th),hz(d),w*1.5,w*1.15,.012,buck,hole=1)
def knee(bv,s,part,rx=.075,ry=.095,d=.03,ridge=.006,dy=0):
    k=J['shin'+s]+np.array((0,dy,0));pad(bv,k,rx,ry,d,part,(0.12*(1 if k[0]>0 else -1),0,1),ridge)
def chain(bv,pts,part='gold',r=.0075,n=10,step=2):
    P=spl(pts,n)
    for i in range(0,len(P),step):
        q,nn=snap(bv,hz(P[i]),hz((P[i][0]*.8,0,1)) if P[i][2]>0 else hz((P[i][0],0,-1)),.15);ball(tuple(q+nn*r*.8),r,part,1)
def hoop(s,r=.03,part='gold',th=.0036):
    c=np.array(ell(s*1.5,1.05,ey-.055-r));P=[];Fa=[];n=24
    for i in range(n):
        a=i/n*TAU
        for q in range(6):b_=q/6*TAU;rr=r+th*math.cos(b_);P.append(c+np.array((s*.006+th*math.sin(b_),rr*math.sin(a),rr*math.cos(a))))
    for i in range(n):
        for q in range(6):Fa.append([i*6+q,((i+1)%n)*6+q,((i+1)%n)*6+(q+1)%6,i*6+(q+1)%6])
    add(fixn(g.mk('gl',P,Fa)),part)
def furband(fn,part='fur',n=110,R=14,r=.036,amp=.34,f=40):
    """fluffy tube along closed or open curve fn(i/n)->(center z-up, outward)"""
    P=[];Fa=[];C=np.array([fn(i/n)[0] for i in range(n+1)]);T=np.gradient(C,axis=0)
    for i in range(n+1):
        t=T[i]/np.linalg.norm(T[i]);o_=np.array(fn(i/n)[1],float);o_-=t*o_.dot(t);o_/=np.linalg.norm(o_);s_=np.cross(t,o_)
        for q in range(R):
            a=q/R*TAU;d=o_*math.cos(a)+s_*math.sin(a);p=Vector(C[i]+d*r);rr=r*(1+amp*(1-min(1,mn.voronoi(p*f)[0][0]*1.7)))*fn(i/n)[2];P.append(C[i]+d*rr)
    for i in range(n):
        for q in range(R):Fa.append([i*R+q,(i+1)*R+q,(i+1)*R+(q+1)%R,i*R+(q+1)%R])
    Fa.append(list(range(R)));Fa.append([n*R+q for q in range(R)][::-1]);return add(fixn(g.mk('fur',P,Fa)),part)
