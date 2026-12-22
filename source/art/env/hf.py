import numpy as np, ctypes as C, time
from scipy.ndimage import gaussian_filter
lib=C.CDLL('/home/claude/art/envA/terr.so')
fp=lambda a:a.ctypes.data_as(C.POINTER(C.c_float))
lib.gen.argtypes=[C.c_int,C.POINTER(C.c_float),C.POINTER(C.c_float),C.c_int,C.c_int,C.c_float]
lib.hydro.argtypes=[C.c_int,C.POINTER(C.c_float),C.c_int,C.c_int]
lib.thermal.argtypes=[C.c_int,C.POINTER(C.c_float),C.c_float,C.c_int]
lib.fbm.argtypes=[C.c_int,C.POINTER(C.c_float),C.POINTER(C.c_float),C.c_float,C.c_float,C.c_float,C.c_int,C.c_int]
def fbm(pos,s,oct=4,seed=0):
    p=np.ascontiguousarray(pos.reshape(-1,3),np.float32); o=np.empty(len(p),np.float32)
    if np.isscalar(s): s=(s,s,s)
    lib.fbm(len(p),fp(p),fp(o),*map(float,s),oct,seed); return o.reshape(pos.shape[:-1])
def peaks(kind,rs):
    P=[]
    def add(x,y,H,R,nf,p): P.append([x,y,H,R,nf,rs.uniform(0,6.28),p])
    if kind=='horn':
        add(0,0,1.0,.82,4,1.55)
        for i in range(5):
            a=rs.uniform(0,6.28); r=rs.uniform(.25,.55); add(r*np.cos(a),r*np.sin(a),rs.uniform(.4,.66),.42,3,1.25)
    elif kind=='wall':
        for i,x in enumerate(np.linspace(-.6,.6,6)):
            add(x+rs.uniform(-.08,.08),rs.uniform(-.15,.15),rs.uniform(.6,1.0),rs.uniform(.38,.55),int(rs.integers(3,6)),1.25)
    elif kind=='aiguille':
        add(0,0,.55,.9,5,1.1)
        for i in range(11):
            add(rs.uniform(-.5,.5),rs.uniform(-.3,.3),rs.uniform(.55,1.0),rs.uniform(.16,.28),3,1.15)
    elif kind=='massif':
        add(rs.uniform(-.1,.1),0,1.0,.8,5,1.3); add(-.42,.15,.78,.5,4,1.35); add(.4,-.12,.7,.5,3,1.2); add(.1,.4,.55,.45,4,1.2)
    else:
        for i in range(9):
            add(rs.uniform(-.6,.6),rs.uniform(-.6,.6),rs.uniform(.45,1.0),rs.uniform(.3,.5),int(rs.integers(5,8)),1.15)
    return np.array(P,np.float32)
def make(kind,N,seed,W,H):
    """returns height in metres (NxN), and snow/glacier attribute"""
    t=time.time(); rs=np.random.default_rng(seed); P=peaks(kind,rs)
    h=np.zeros((N,N),np.float32)
    lib.gen(N,fp(h),fp(P),len(P),seed,0.55 if kind=='foot' else 1.0)
    cell=W/(N-1)
    h=np.ascontiguousarray(h*(H/h.max())/cell,np.float32)   # cell units
    lib.hydro(N,fp(h),int(N*N*(.35 if kind=='foot' else .5)),seed)
    lib.thermal(N,fp(h),1.0 if kind=='foot' else 1.9,6 if kind=='foot' else 3)
    h=np.maximum(h,0)*cell
    if kind=='foot': h=(gaussian_filter(h,7)*.55+h*.45).astype(np.float32)
    gy,gx=np.gradient(gaussian_filter(h,1.6),cell); slope=np.degrees(np.arctan(np.hypot(gx,gy)))
    conc=(gaussian_filter(h,9*N/1024)-h)/(cell*9*N/1024)   # + in gullies
    Y,X=np.mgrid[0:N,0:N]
    pos=np.stack([X*cell,Y*cell,h],-1).astype(np.float32)
    n1=fbm(pos,1/(W*.06),5,seed)-.5
    s=(52-slope+np.clip(conc*70,-18,26)+n1*30)/9
    snow=np.clip(s+.5,0,1)
    # hanging glaciers: smooth ice fields in high concave basins
    g=np.clip((gaussian_filter(h,5)/H-.28)*6,0,1)*np.clip((gaussian_filter(conc,7)-.02)*9,0,1)*np.clip((55-gaussian_filter(slope,6))/8,0,1)
    g*=np.clip((fbm(pos,1/(W*.14),3,seed+4)-.45)*8,0,1)
    if kind=='foot': g*=0
    else:
        hs=gaussian_filter(h,4)
        h=h*(1-g*.85)+(hs+W*.004)*g*.85     # bulging glacier with a serac cliff edge
        snow=np.maximum(snow,g)
    print(kind,seed,'%.1fs'%(time.time()-t))
    return h.astype(np.float32),snow.astype(np.float32),g.astype(np.float32)
