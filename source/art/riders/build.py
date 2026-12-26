import sys,time,json,base64;sys.path.insert(0,'/home/claude/art/src')
from body import *;import gar as g,bpy,bmesh,math
from mathutils import Vector,noise as mn
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
SPEC={
 'Wanda':dict(h=dict(face={'nose/nose-scale-depth-decr':.4,'nose/nose-volume-decr':.5,'cheek/*-cheek-bones-incr':.5,'cheek/*-cheek-volume-incr':.35,'chin/chin-triangle':.25},sex='female',race='african',muscle='maxmuscle',weight='averageweight',mw=.8,head=1.2,foot=1.2,wid=1.13,fh=0.95,ck=0.05,sho=1.0,leg=1.14),grow=0.1,off=0.014,fl=2.8,open=(.052,.115),crop=.075),
 'Dex':dict(h=dict(face={'chin/chin-prominent-incr':.4,'chin/chin-width-incr':.25,'cheek/*-cheek-bones-incr':.5,'nose/nose-scale-depth-decr':.2,'nose/nose-point-up':.5},sex='male',race='caucasian',muscle='averagemuscle',weight='minweight',mw=.8,head=1.19,foot=1.2,wid=1.12,fh=0.9,ck=0.07,sho=1.04,leg=1.13),grow=0.16,off=0.026,fl=1.0,open=(.05,.1),crop=.02,tall=1),
 'Nana':dict(h=dict(face={'head/head-round':.9,'cheek/*-cheek-volume-incr':1.,'nose/nose-volume-incr':.3,'nose/nose-scale-vert-decr':.5,'nose/nose-scale-depth-decr':.3,'chin/chin-height-decr':.4},sex='female',race='caucasian',muscle='averagemuscle',weight='averageweight',head=1.3,foot=1.2,wid=1.04,fh=0.96,ck=0.05,sho=1.0,leg=1.02),grow=0.12,off=0.026,fl=1.5,open=(.075,.1),vest=1,crop=.02),
 'Gary':dict(h=dict(face={'head/head-square':.5,'chin/chin-width-incr':.6,'nose/nose-volume-incr':.7,'nose/nose-scale-depth-decr':.1,'cheek/*-cheek-volume-incr':.6},sex='male',race='caucasian',muscle='maxmuscle',weight='maxweight',mw=.75,head=1.15,foot=1.2,wid=1.05,fh=0.95,ck=0.03,sho=1.05,leg=1.05,hand=1.28),grow=0.13,off=0.03,fl=1.6,open=(.05,.095),crop=.0),
 'Roxy':dict(h=dict(face={'chin/chin-triangle':.55,'cheek/*-cheek-bones-incr':.5,'cheek/*-cheek-volume-incr':.35,'nose/nose-scale-depth-decr':.35,'nose/nose-volume-decr':.6,'nose/nose-point-up':.6},sex='female',race='asian',muscle='averagemuscle',weight='averageweight',head=1.2,foot=1.2,wid=1.08,fh=0.94,ck=0.035,sho=1.0,leg=1.14),grow=0.09,off=0.013,fl=1.0,open=(.05,.105),crop=.12,tall=1),
 'Shredder':dict(h=dict(face={'nose/nose-scale-depth-decr':.25,'cheek/*-cheek-bones-incr':.5,'chin/chin-prominent-incr':.35,'chin/chin-width-incr':.4},sex='male',race='african',muscle='maxmuscle',weight='minweight',mw=.8,head=1.18,foot=1.2,wid=1.11,fh=0.92,ck=0.06,sho=1.06,leg=1.12,hand=1.2),grow=0.18,off=0.03,fl=2.0,open=(.055,.1),vest=1,puff=1,crop=.01),
 'Queso':dict(h=dict(face={'head/head-square':.3,'chin/chin-prominent-incr':.4,'chin/chin-width-incr':.5,'nose/nose-scale-depth-decr':.3},sex='male',race='african',muscle='maxmuscle',weight='averageweight',mw=1.,head=1.17,foot=1.2,wid=1.09,fh=0.93,ck=0.05,sho=1.06,leg=1.08,hand=1.24),grow=0.09,off=0.018,fl=1.0,tall=1)}
SPEC['Juannie']=dict(h=dict(face={'chin/chin-prominent-incr':.25,'chin/chin-width-incr':.2,'cheek/*-cheek-bones-incr':.45,'nose/nose-scale-depth-decr':.3,'nose/nose-volume-decr':.15},sex='male',race='asian',muscle='averagemuscle',weight='averageweight',mw=.8,head=1.2,foot=1.24,wid=1.09,fh=0.93,ck=0.05,sho=1.04,leg=1.10,hand=1.18),grow=0.2,off=0.034,fl=1.45,puff=1,crop=.01)
SPEC['Ollie']=dict(h=dict(face={'chin/chin-prominent-incr':.45,'chin/chin-width-incr':.2,'cheek/*-cheek-bones-incr':.55,'nose/nose-scale-depth-decr':.2,'nose/nose-point-up':.3},sex='male',race='caucasian',muscle='averagemuscle',weight='minweight',mw=.8,head=1.2,foot=1.24,wid=1.11,fh=0.92,ck=0.06,sho=1.05,leg=1.12,hand=1.18),grow=0.17,off=0.028,fl=1.9,open=(.06,.115),crop=.0)
SPEC['Gaku']=dict(h=dict(face={'chin/chin-prominent-incr':.35,'chin/chin-width-incr':.45,'cheek/*-cheek-bones-incr':.35,'nose/nose-scale-depth-decr':.1},sex='male',race='caucasian',muscle='maxmuscle',weight='averageweight',mw=.62,head=1.18,foot=1.24,wid=1.08,fh=0.94,ck=0.05,sho=1.05,leg=1.10,hand=1.18),grow=0.15,off=0.026,fl=1.0,tall=1,crop=.0)
SPEC['BigH']=dict(h=dict(face={'head/head-fat-incr':.15,'head/head-square':.45,'chin/chin-width-incr':1.,'chin/chin-prominent-incr':.45,'chin/chin-bones-incr':.8,'cheek/*-cheek-bones-incr':.5,'cheek/*-cheek-volume-incr':.2,'nose/nose-volume-incr':.55,'nose/nose-scale-depth-decr':.1,'neck/neck-scale-horiz-incr':.5,'stomach/stomach-pregnant-incr':.62,'torso/torso-scale-horiz-incr':.75,'torso/torso-scale-depth-incr':.5},sex='male',race='caucasian',muscle='averagemuscle',weight='maxweight',mw=1.12,head=1.17,foot=1.28,wid=1.05,fh=1.0,ck=0.03,sho=1.16,leg=1.09,hand=1.3),grow=0.10,off=0.028,fl=1.35,crop=.0)
SPEC['Chan']=dict(h=dict(face={'nose/nose-nostrils-width-incr':1.0,'head/head-fat-decr':.25,'head/head-square':0.2,'chin/chin-bones-incr':0.15,'nose/nose-scale-horiz-incr':1.1,'nose/nose-width3-incr':0.6,'chin/chin-width-incr':0.5,'chin/chin-prominent-incr':0.05,'cheek/*-cheek-volume-decr':.35,'cheek/*-cheek-bones-incr':.4,'nose/nose-scale-depth-incr':.45,'nose/nose-point-up':.25,'nose/nose-volume-incr':0.55,'neck/neck-scale-horiz-incr':.7,'neck/neck-scale-depth-incr':.5,'torso/torso-scale-horiz-incr':.7,'torso/torso-scale-depth-incr':.4},sex='male',race='asian',muscle='maxmuscle',weight='averageweight',mw=.95,head=1.18,foot=1.27,wid=1.07,fh=.98,ck=.005,sho=1.15,leg=1.09,hand=1.22),grow=.2,off=.032,fl=1.36,crop=.0)
PART=['skin','jacket','trim','pants','boot','glove','hair','hat','lens','frame','eye','metal','sole','scarf','shirt','strap','gold','fur','hair2','pad','pack']
id_=sys.argv[1];sp=SPEC[id_];t0=time.time()
V,VT,F,FT,G,W,J=human(**sp['h']);g.reset()
if id_=='BigH': # JAW: corners you could hang a coat on
    _e=(joint(V,SK['bones']['eye.L']['head'])+joint(V,SK['bones']['eye.R']['head']))/2;_m=(joint(V,SK['bones']['oris01']['tail'])+joint(V,SK['bones']['oris05']['tail']))/2;_d=_e[1]-_m[1];_k=W[:,BN.index('head')];_t=(_m[1]-V[:,1])/_d;V=V.copy()
    _q=np.exp(-((_t-.22)/.42)**2)*np.clip((np.abs(V[:,0])/.05-.35)/.5,0,1)*np.clip((V[:,2]-_e[2]+.17)/.06,0,1);V[:,0]*=1+_k*_q*.10;_u=np.maximum(0,V[:,1]-_e[1]-.012);V[:,1]+=_k*_u*.20;V[:,1]-=_k*np.clip(_m[1]+.012-V[:,1],0,.06)*.16
if id_=='Chan': # JAW, squared off
    _e=(joint(V,SK['bones']['eye.L']['head'])+joint(V,SK['bones']['eye.R']['head']))/2;_m=(joint(V,SK['bones']['oris01']['tail'])+joint(V,SK['bones']['oris05']['tail']))/2;_d=_e[1]-_m[1];_k=W[:,BN.index('head')];_t=(_m[1]-V[:,1])/_d;V=V.copy()
    _q=np.exp(-((_t-.30)/.40)**2)*np.clip((np.abs(V[:,0])/.05-.35)/.5,0,1)*np.clip((V[:,2]-_e[2]+.17)/.06,0,1);V[:,0]*=1+_k*_q*.02
    _c=np.exp(-((_t-.62)/.22)**2)*np.exp(-(V[:,0]/.05)**4)*np.clip((V[:,2]-_e[2]+.06)/.05,0,1);V[:,2]+=_k*_c*.001
if id_=='BigH': # BELLY: round and proud
    _w=W[:,[BN.index(x) for x in('hips','spine','chest')]].sum(1);_h=J['hips'][1];_c=J['hips'][2];_y=np.exp(-((V[:,1]-_h-.135)/np.where(V[:,1]>_h+.135,.20,.125))**2);_f=np.clip((V[:,2]-_c+.02)/.12,0,1);V=V.copy();V[:,2]+=_w*_y*_f*.085;V[:,0]*=1+_w*_y*.10
bf=[f for f,x in zip(F,G) if x=='body'];b=np.zeros(len(V),bool);b[:13380]=1
body,bid=g.sub(V,bf,b,'body');KB=KDTree(13380)
zb=g.Z(V[:13380]);[KB.insert(p,i) for i,p in enumerate(zb)];KB.balance()
I=lambda *n:W[:,[BN.index(x) for x in n]].sum(1)
hy=J['hips'][1];ay=J['footL'][1]
hz_=lambda p:(p[0],-p[2],p[1])
parts=[]  # (obj,part name array per face or str)
def add(o,p):parts.append((o,p));return o
def cut(o,z,up):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,z),plane_no=(0,0,1),clear_inner=up,clear_outer=not up);bm.to_mesh(o.data);bm.free()
def ext(o,sel,steps,fn):
    """extrude boundary edges picked by sel(co) several times, fn(step,co,center)->co"""
    bm=bmesh.new();bm.from_mesh(o.data);E=[e for e in bm.edges if e.is_boundary and all(sel(v.co) for v in e.verts)];c=sum((v.co for e in E for v in e.verts),Vector())/max(1,2*len(E))
    for k in range(steps):
        r=bmesh.ops.extrude_edge_only(bm,edges=E);vs=[x for x in r['geom'] if isinstance(x,bmesh.types.BMVert)]
        for v in vs:v.co=fn(k,v.co.copy(),c)
        E=[x for x in r['geom'] if isinstance(x,bmesh.types.BMEdge) and x.is_boundary]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free();return c
def outward(o):
    v=g.co(o);n=g.nor(o)
    if ((v-v.mean(0))*n).sum()<0:
        o.data.flip_normals()
# ---------- jacket
nk=J['neck'][1]
jm=b&(I('chest','spine','clavL','clavR','uarmL','uarmR','larmL','larmR','hips','neck')>.5)&(V[:,1]>hy-.06)&(V[:,1]<nk+.035)&(I('handL','handR','fAL','fAR','tAL','tAR')<.35)&(I('thighL','thighR')<.45)
o,_=g.sub(V,bf,jm,'jacket');cut(o,hy+.035,True);g.smooth(o,12);g.setco(o,g.co(o)+g.nor(o)*sp['off']);g.smooth(o,5)
ext(o,lambda p:p.z<hy+.12 and abs(p.x)<.3,4,lambda k,p,c:Vector((c.x+(p.x-c.x)*1.025,c.y+(p.y-c.y)*1.03,p.z-.032)));outward(o)
g.mod(o,'SUBSURF',levels=1)
bd=g.boundary(o);v=g.co(o);hem=bd&(v[:,2]<hy+.0)&(np.abs(v[:,0])<.35);col=bd&(v[:,2]>nk-.04)&(np.abs(v[:,0])<.2);cuf=bd&~hem&~col
g.cloth(o,body,26,sp['grow'],.7,g.grow(o,cuf|col,2)|g.grow(o,hem,1));g.smooth(o,1,.35)
ring=g.grow(o,hem,3)|g.grow(o,cuf,3)
c=ext(o,lambda p:p.z>nk-.05 and abs(p.x)<.2,4,lambda k,p,c:Vector((c.x+(p.x-c.x)*(.96 if k<1 else 1.0),c.y+(p.y-c.y)*(.96 if k<1 else 1.),p.z+[.012,.02,.018,-.004][k])))
armW=lambda o_:np.array([W[KB.find(v_)[1]][AI].sum() for v_ in g.co(o_)]);AI=[BN.index(k) for k in('uarmL','uarmR','larmL','larmR','handL','handR')]
def pbis(o_,co_,no_,sel,drop):
    """clean cut: split the faces picked by sel along a plane, then delete what drop() names"""
    bm=bmesh.new();bm.from_mesh(o_.data);bm.verts.ensure_lookup_table();F_=[f for f in bm.faces if sel(f)];G_=list({v for f in F_ for v in f.verts})+list({e for f in F_ for e in f.edges})+F_
    bmesh.ops.bisect_plane(bm,geom=G_,plane_co=co_,plane_no=no_);bmesh.ops.delete(bm,geom=[f for f in bm.faces if drop(f)],context='FACES');bm.to_mesh(o_.data);bm.free()
ring=np.r_[ring,np.zeros(len(o.data.vertices)-len(ring),bool)]
o.data.attributes.new('rg','FLOAT','POINT').data.foreach_set('value',ring.astype(float))
hem_z=hy-.09
if sp.get('puff'):
    v=g.co(o);n=g.nor(o);aw=armW(o);tz=(v[:,2]-hem_z)/.088;g.setco(o,v+n*((np.abs(np.sin(tz*math.pi))**.55*.026-.006)*(v[:,2]<nk-.03))[:,None])
if sp.get('crop') is not None:
    zc=hem_z+sp['crop']+.02;pbis(o,Vector((0,0,zc)),Vector((0,0,1)),lambda f:abs(f.calc_center_median().x)<.3,lambda f:f.calc_center_median().z<zc and armW_f(f)<.5) if 0 else cut(o,min(zc,J['handL'][1]-.12) if zc>J['handL'][1]-.1 else zc,True)
if sp.get('vest'):
    for s_ in'LR':
        a_=Vector(hz_(J['uarm'+s_]));d_=(Vector(hz_(J['larm'+s_]))-a_).normalized();p_=a_+d_*.035;sx=1 if a_.x>0 else -1
        KBW={}
        aw=armW(o);sel_=lambda f:f.calc_center_median().x*sx>abs(a_.x)*.72 and (f.calc_center_median()-p_).length<.2
        pbis(o,p_,d_,sel_,lambda f:f.calc_center_median().x*sx>abs(a_.x)*.72 and (f.calc_center_median()-p_).dot(d_)>0 and W[KB.find(f.calc_center_median())[1]][AI].sum()>.3)
if sp.get('open'):
    w0,w1=sp['open'];zt=nk+.06;yc=-J['chest'][2]
    for q in(-1,1):
        n_=Vector((q*(zt-hem_z),0,-(w1-w0))).normalized();c_=Vector((q*w0,0,hem_z));pbis(o,c_,n_,lambda f:f.calc_center_median().y<yc,lambda f:False)
    def dr(f):
        c_=f.calc_center_median();return c_.y<yc-.0 and abs(c_.x)<w0+(w1-w0)*(c_.z-hem_z)/(zt-hem_z)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if dr(f)],context='FACES');bm.to_mesh(o.data);bm.free()
    v=g.co(o);n=g.nor(o);e_=w0+(w1-w0)*(v[:,2]-hem_z)/(zt-hem_z);k_=np.exp(-np.maximum(np.abs(v[:,0])-e_,0)/.035)*(v[:,1]<yc);v=v+n*(k_*.014)[:,None];v[:,0]+=np.sign(v[:,0])*k_*.012*np.clip((v[:,2]-J['chest'][1])/.3,0,1);g.setco(o,v)
    LE={q:sorted([Vector(x) for x in g.co(o)[g.boundary(o)] if x[1]<yc-.02 and x[0]*q>0 and abs(abs(x[0])-(w0+(w1-w0)*(x[2]-hem_z)/(zt-hem_z)))<.028],key=lambda x:x.z) for q in(-1,1)}
    g.mod(o,'SOLIDIFY',thickness=.012,offset=-1)
    o2,_=g.sub(V,bf,jm,'shirt');cut(o2,hy-.03,True);g.smooth(o2,3);g.setco(o2,g.co(o2)+g.nor(o2)*(.011 if not sp.get('vest') else .017));g.smooth(o2,3);g.mod(o2,'SUBSURF',levels=1)
    if sp.get('vest'):
        v=g.co(o2);n=g.nor(o2);aw=armW(o2);g.setco(o2,v+n*np.array([aw[i]*.011*mn.noise(Vector((v[i][0]*9,v[i][1]*9,v[i][2]*26))) for i in range(len(v))])[:,None])
    add(o2,'shirt')
_r=np.empty(len(o.data.vertices));o.data.attributes['rg'].data.foreach_get('value',_r);ring=_r>.5
fp=[]
for p in o.data.polygons:
    vs=list(p.vertices);fp.append('trim' if all(i>=len(ring) or ring[i] for i in vs) else 'jacket')
add(o,fp);print(id_,'jacket',time.time()-t0)
# ---------- pants
pm=b&(I('hips','thighL','thighR','shinL','shinR','spine')>.5)&(V[:,1]<hy+.1)&(V[:,1]>ay+.02)
o,_=g.sub(V,bf,pm,'pants');cut(o,hy+.075,False);cut(o,ay+.03,True);g.smooth(o,12);v=g.co(o);g.setco(o,v+g.nor(o)*(sp['off']*(.12+.83*np.clip((hy-.02-v[:,2])/.14,0,1)))[:,None]);g.smooth(o,4)
v=g.co(o);kn=J['shinL'][1];tt=np.clip((kn+.02-v[:,2])/(kn+.02-ay-.05),0,1)**1.5
for s_ in'LR':
    m_=(v[:,0]>0) if J['foot'+s_][0]>0 else (v[:,0]<=0);u_=np.clip((v[:,2]-ay)/(kn-ay),0,1)[:,None];ax_=g.Z(J['foot'+s_][None])[0]*(1-u_)+g.Z(J['shin'+s_][None])[0]*u_;d_=v-ax_;d_[:,2]=0;v=np.where(m_[:,None],v+d_*(tt*(sp['fl']-1))[:,None],v)
g.setco(o,v)
def flare(k,p,c0):
    s='L' if p.x>0 else 'R';cc=J['foot'+s];q=1.05 if k==0 else 1.03;return Vector((cc[0]+(p.x-cc[0])*q,-cc[2]-.01+(p.y+cc[2]+.01)*q,p.z-.03))
ext(o,lambda p:p.z<ay+.12,2,flare);outward(o);g.mod(o,'SUBSURF',levels=1)
bd=g.boundary(o);g.cloth(o,body,26,sp['grow']*1.25,.6,g.grow(o,bd,1));g.smooth(o,1,.35);add(o,'pants');print('pants',time.time()-t0)
# ---------- gloves
for s in'LR':
    m=b&(I('hand'+s,'fA'+s,'fB'+s,'tA'+s)>.45);o,_=g.sub(V,bf,m,'gl'+s);g.setco(o,g.co(o)+g.nor(o)*.0065);g.smooth(o,2,.45)
    w=Vector(g.Z(J['hand'+s][None])[0]);e=Vector(g.Z(J['larm'+s][None])[0]);ax=(e-w).normalized()
    n0=len(o.data.vertices)
    def fl(k,p,c):
        q=p-w;a=q.dot(ax);r=(q-ax*a);r=r.normalized()*([.049,.058,.06,.057][k]);return w+ax*([0.0,.03,.075,.08][k])+r
    ext(o,lambda p:(p-w).length<.09,4,fl);outward(o);g.mod(o,'SUBSURF',levels=1);add(o,['trim' if sum(((Vector(o.data.vertices[i].co)-w).dot(ax)>.022) for i in p.vertices)>2 else 'glove' for p in o.data.polygons])
# ---------- boots
for s in'LR':
    m=b&(I('foot'+s,'shin'+s)>.5)&(V[:,1]<(J['shinL'][1]-.075 if sp.get('tall') else ay+(.055 if sp['fl']>1.4 else .2)));o,_=g.sub(V,bf,m,'bt'+s);g.smooth(o,10);v=g.co(o);g.setco(o,v+g.nor(o)*(.036+.012*np.clip((v[:,2]-ay-.1)/.15,0,1))[:,None]);g.mod(o,'SUBSURF',levels=1)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]);bm.to_mesh(o.data);bm.free()
    g.mod(o,'REMESH',mode='VOXEL',voxel_size=.011);v=g.co(o);v[:,2]=np.where(v[:,2]<.03,np.maximum(v[:,2],-.03),v[:,2]);g.setco(o,v);g.smooth(o,6);v=g.co(o);v[:,2]=np.maximum(v[:,2],-.034)
    low=v[:,2]<.012;cc=v[low].mean(0);n=g.nor(o);v[low,:2]+=n[low,:2]*.013;g.setco(o,v)
    add(o,['sole' if np.mean([v[i,2] for i in p.vertices])<.012 else 'boot' for p in o.data.polygons])
# ---------- head skin and eyes
o,_=g.sub(V,bf,b&(I('head','neck')>.45)&(V[:,1]>nk-.03),'head')
ef=[f for f,x in zip(F,G) if x in('helper-l-eye','helper-r-eye')];em=np.zeros(len(V),bool);em[[i for f in ef for i in f]]=1
bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free()
g.mod(o,'REMESH',mode='VOXEL',voxel_size=.0042);v=g.co(o)
_ey=V[em&(V[:,0]>0)].mean(0);_mo=(joint(V,SK['bones']['oris01']['tail'])+joint(V,SK['bones']['oris05']['tail']))/2;_n0=v.copy()
zf=-v[:,1];front=np.clip((zf-(_ey[2]-.03))/.03,0,1);eyeW=np.exp(-(((np.abs(v[:,0])-_ey[0])/.03)**2+((v[:,2]-_ey[1])/.026)**2)**2)*front;mouW=np.exp(-((v[:,0]/.045)**2+((v[:,2]-_mo[1])/.024)**2)**2)*front;ear=(np.abs(v[:,0])>np.abs(v[:,0]).max()*.86)
def sm(n,w):
    v0=g.co(o);g.smooth(o,n,.5);v1=g.co(o);g.setco(o,v0+(v1-v0)*w[:,None])
sm(55,np.clip(eyeW*1.3,0,1));sm(40,np.clip(mouW*1.2,0,1));sm(5,np.ones(len(v)));sm(4,front*.5)
add(o,'skin')
HV=V[b&(I('head')>.6)];hc=np.array([0,(J['head'][1]+J['headtop'][1])/2+.01,HV[:,2].mean()]);eyeL=joint_=V[em&(V[:,0]>0)].mean(0);eyeR=V[em&(V[:,0]<0)].mean(0);ey=eyeL[1]
hz=lambda p:Vector((p[0],-p[2],p[1]))
hw=max(abs(HV[(np.abs(HV[:,1]-ey-.03)<.02)][:,0]));hf=HV[np.abs(HV[:,1]-ey-.035)<.015][:,2].max();hb=HV[np.abs(HV[:,1]-ey-.02)<.02][:,2].min();top=HV[:,1].max();czh=(hf+hb)/2;hd=(hf-hb)/2
print('head',hw,hd,top-ey,J['headtop'],eyeL)
def ell(a,k,y):return Vector((hw*k*math.sin(a),-(czh+hd*k*math.cos(a)),y))
def cap(off,ylow,back,name,part,sm=8,rnd=1.):
    """shell over the skull above a tilted line"""
    line=ylow+(czh+hd-V[:,2])*back
    m=b&(I('head')>.6)&(V[:,1]>line);o,_=g.sub(V,bf,m,name);g.smooth(o,sm);g.setco(o,g.co(o)+g.nor(o)*off);g.smooth(o,2);g.mod(o,'SUBSURF',levels=1);return add(o,part)
def band(y0,y1,k0,k1,part,ribs=0,amp=.004,n=96,a0=-math.pi,a1=math.pi,tilt=0,th=.01,rows=5):
    P=[];Fa=[];cl=abs(a1-a0-TAU)<1e-6
    for i in range(n+(0 if cl else 1)):
        a=a0+(a1-a0)*i/n
        for j in range(rows*2):
            t=j/(rows-1) if j<rows else 1-(j-rows)/(rows-1);inn=j>=rows
            k=k0+(k1-k0)*t+math.sin(t*math.pi)*.03*(0 if inn else 1)-(th/hw if inn else 0)+(math.cos(a*ribs)*amp/hw if ribs and not inn else 0);y=y0+(y1-y0)*t+tilt*math.cos(a);P.append(ell(a,k,y))
    R=rows*2;N=n+(0 if cl else 1)
    for i in range(n):
        for j in range(R):Fa.append([i*R+j,((i+1)%N)*R+j,((i+1)%N)*R+(j+1)%R,i*R+(j+1)%R])
    o=g.mk('band',np.array(P),Fa);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free();return add(o,part)
TAU=math.tau
def ball(c,r,part,sub=4,disp=None,sc=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        n=v.co.copy();k=1+(disp(n) if disp else 0);v.co=Vector(c)+Vector((n.x*sc[0],n.y*sc[1],n.z*sc[2]))*r*k
    me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('b',me);bpy.context.scene.collection.objects.link(o);return add(o,part)
def lock(pts,r,part,flat=.55,n=10,m=7,tip=.05,up=None):
    P=[];Fa=[];pts=[Vector(p) for p in pts]
    def bez(t):
        q=pts[:]
        while len(q)>1:q=[q[i].lerp(q[i+1],t) for i in range(len(q)-1)]
        return q[0]
    for i in range(n+1):
        t=i/n;p=bez(t);d=(bez(min(1,t+.01))-bez(max(0,t-.01))).normalized();u=(up or Vector((0,0,1))).cross(d)
        if u.length<.01:u=Vector((1,0,0)).cross(d)
        u.normalize();w=d.cross(u);rr=r*(math.sin(min(1,t*2.2+.25)*math.pi/2)*(1-t**2.2)+tip*(1-t))
        for j in range(m):a=j/m*TAU;P.append(p+u*math.cos(a)*rr+w*math.sin(a)*rr*flat)
    for i in range(n):
        for j in range(m):Fa.append([i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j])
    Fa.append(list(range(m))[::-1]);Fa.append([n*m+j for j in range(m)]);o=g.mk('lock',np.array(P),Fa);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free();return add(o,part)
def goggles(y,k=1.12,hgt=.042,part='lens',w=1.12):
    P=[];Fa=[];n=36;m=8
    for i in range(n+1):
        a=(-1+2*i/n)*w;e=abs(a)/w;hh=hgt*(1-e**5*.55);nose=.022*math.exp(-(a/.17)**2)
        for j in range(m+1):
            t=j/m*2-1;yy=y+t*hh+(nose if t<0 else 0)*-t*1.;bul=.05*math.sqrt(max(0,1-t*t*.8))*(1-e**4);P.append(ell(a,k+bul,yy)+Vector((0,-.006,0)))
    for i in range(n):
        for j in range(m):Fa.append([i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1])
    o=g.mk('lens',np.array(P),Fa);add(o,part)
    L=[j for j in range(m+1)]+[i*(m+1)+m for i in range(1,n)]+[n*(m+1)+m-j for j in range(m+1)]+[i*(m+1) for i in range(n-1,0,-1)]
    pts=[Vector(P[i]) for i in L];c=sum(pts,Vector())/len(pts);Q=[];Fb=[];q=len(pts);R=6
    for i,p in enumerate(pts):
        d=(p-c);d.normalize();dn=(p-Vector((0,-czh,p.z))).normalized()
        for r in range(R):a=r/R*TAU;Q.append(p+d*(math.cos(a)*.009+.003)+dn*(math.sin(a)*.013-.003))
    for i in range(q):
        for r in range(R):Fb.append([i*R+r,((i+1)%q)*R+r,((i+1)%q)*R+(r+1)%R,i*R+(r+1)%R])
    o=g.mk('fr',np.array(Q),Fb);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.to_mesh(o.data);bm.free();add(o,'frame')
curl=lambda f,a:(lambda n:a*(1-min(1,mn.voronoi(n*f)[0][0]*1.7))+mn.noise(n*2.1)*.04)
rng=np.random.default_rng(4)
mouth=np.array([0,ey-.075,hf])
exec(open('/home/claude/art/src/fit.py').read())
exec(open('/home/claude/art/src/looks.py').read())
if id_=='Gary':exec(open('/home/claude/art/src/shared.py').read());exec(open('/home/claude/art/src/gary.py').read())
if id_=='BigH':exec(open('/home/claude/art/src/shared.py').read());exec(open('/home/claude/art/src/bigh.py').read())
if id_=='Chan':exec(open('/home/claude/art/src/shared.py').read());exec(open('/home/claude/art/src/chan.py').read())
if id_=='Gaku':exec(open('/home/claude/art/src/shared.py').read());exec(open('/home/claude/art/src/gaku.py').read())
if id_=='Ollie':exec(open('/home/claude/art/src/ollie.py').read())
if id_=='Juannie':exec(open('/home/claude/art/src/juannie.py').read())
print('gear',time.time()-t0,len(parts))
# ---------- merge, decimate, bake ao/cavity, skin, export
TG={'jacket':5200,'pants':3600,'glove':900,'boot':1100,'head':3600,'hair':0}
A={k:[] for k in('p','n','ao','cv','pt','w','j','hs')};IX=[];off=0;allV=[];allF=[]
for o,p in parts:
    n=len(o.data.vertices);nm=o.name.split('.')[0]
    t={'jacket':5200,'pants':3800,'glL':1700,'glR':1700,'btL':1900,'btR':1900,'shirt':4200,'pack':900,'cape':1500,'fur':1900,'head':6500,'b':5200,'cap':900,'hr':900,'hat':900,'eye':200}.get(nm)
    pi=[PART.index(p)]*len(o.data.polygons) if isinstance(p,str) else [PART.index(x) for x in p]
    o.data.polygons.foreach_set('material_index',[0]*len(pi))
    for _ in PART:o.data.materials.append(bpy.data.materials.new('x')) if len(o.data.materials)<len(PART) else None
    o.data.polygons.foreach_set('material_index',pi);o.data.polygons.foreach_set('use_smooth',[True]*len(pi))
    # cavity on the dense mesh first
    v=g.co(o);e=g.edges(o);nn=g.nor(o);cv=np.zeros(n)
    for it,wt in((1,.5),(4,1.)):
        q=v.copy();d=np.bincount(e.ravel(),minlength=n)[:,None]
        for _ in range(it):
            s=np.stack([np.bincount(e[:,0],q[e[:,1],k],n)+np.bincount(e[:,1],q[e[:,0],k],n) for k in range(3)],1);q=.5*q+.5*s/np.maximum(d,1)
        cv+=wt*((q-v)*nn).sum(1)
    at=o.data.attributes.new('cv','FLOAT','POINT');at.data.foreach_set('value',cv)
    if t and n>t:g.mod(o,'DECIMATE',ratio=t/n)
    g.mod(o,'TRIANGULATE')
dg=bpy.context.evaluated_depsgraph_get()
for o,p in parts:
    if o.name.split('.')[0]!='body':
        k=len(allV);allV+= [tuple(x.co) for x in o.data.vertices];allF+=[tuple(i+k for i in q.vertices) for q in o.data.polygons]
bvh=BVHTree.FromPolygons(allV,allF);D=[]
for i in range(40):
    z=1-(i+.5)/40;r=math.sqrt(1-z*z);a=i*2.39996;D.append(Vector((r*math.cos(a),r*math.sin(a),z)))
headish={'skin','eye','hair','hair2','hat','lens','frame','metal'}
for o,p in parts:
    me=o.data;v=g.co(o);n=g.nor(o);N=len(v);cv=np.empty(N);me.attributes['cv'].data.foreach_get('value',cv)
    ao=np.zeros(N)
    for i in range(N):
        nv=Vector(n[i]);
        if nv.length<.5:nv=Vector((0,0,1))
        q=nv.to_track_quat('Z','Y');h=0;og=Vector(v[i])+nv*.004
        for d in D:
            r=bvh.ray_cast(og,q@d,.22)
            if r[0] is not None:h+=1-r[3]/.22*.8
        ao[i]=1-h/len(D)
    ww=np.zeros((N,len(BN)));rigid=o.name.split('.')[0] not in('ngog',) and o.name.split('.')[0] in('scX','eye','lens','fr','band','lock','b','gl','cap','hr','hat')
    if rigid:ww[:,4]=1
    else:
        for i in range(N):
            for (c0,ix,ds) in KB.find_n(v[i],6):ww[i]+=W[ix]/(ds+.004)
        ww/=ww.sum(1,keepdims=True);e=g.edges(o);d=np.bincount(e.ravel(),minlength=N)[:,None]
        for _ in range(4):
            s=np.stack([np.bincount(e[:,0],ww[e[:,1],k],N)+np.bincount(e[:,1],ww[e[:,0],k],N) for k in range(len(BN))],1);ww=.5*ww+.5*s/np.maximum(d,1)
        if o.name.split('.')[0] in('cape','pack'):ww=np.zeros((N,len(BN)));ww[:,2]=1
        if o.name.startswith('jacket') or o.name.startswith('shirt'):ww[v[:,2]>nk+.0,:]=ww[v[:,2]>nk+.0,:]*np.array([1]*4+[.0]+[1]*20)
    top4=np.argsort(-ww,1)[:,:4];w4=np.take_along_axis(ww,top4,1);w4/=w4.sum(1,keepdims=True)
    # split by material so colours stay crisp
    mi=np.empty(len(me.polygons),int);me.polygons.foreach_get('material_index',mi);tri=np.array([list(q.vertices) for q in me.polygons]);yv=g.Y(v);yn=g.Y(n)
    for m in np.unique(mi):
        tt=tri[mi==m];u,inv=np.unique(tt,return_inverse=True);IX.append(inv.reshape(-1,3)+off);off+=len(u)
        A['p'].append(yv[u]);A['n'].append(yn[u]);A['ao'].append(ao[u]);A['cv'].append(cv[u]);A['pt'].append(np.full(len(u),m));A['w'].append(w4[u]);A['j'].append(top4[u])
        A['hs'].append(np.full(len(u),1 if PART[m] in headish or (rigid and PART[m]=='trim') else 0))
A={k:np.concatenate(x) for k,x in A.items() if x};IX=np.concatenate(IX)
E64=lambda a:base64.b64encode(a.tobytes()).decode()
mn_,mx=A['p'].min(0),A['p'].max(0);q=((A['p']-mn_)/(mx-mn_)*65535).round().astype('<u2')
w=(A['w']*255).round().astype(int);w[:,0]+=255-w.sum(1)
_hv=V[:13380][(I('head')[:13380]>.6)&(np.abs(V[:13380,0])<.012)&(V[:13380,1]<ey-.01)&(V[:13380,1]>_mo[1]+.012)];nose=_hv[np.argmax(_hv[:,2])];print('face',hw,ey,'nose',nose,'mouth',_mo);land={'nose':nose,'eyeL':eyeL,'eyeR':eyeR,'hw':hw,'hf':hf,'hb':hb,'top':top,'ey':ey,'chin':joint(V,'jaw____tail') if 'jaw____tail' in SK['joints'] else mouth,'mouth':(joint(V,SK['bones']['oris01']['tail'])+joint(V,SK['bones']['oris05']['tail']))/2,'nk':nk}
out=dict(id=id_,min=mn_.tolist(),max=mx.tolist(),n=len(q),pos=E64(q),nor=E64((A['n']*127).round().astype('i1')),ao=E64((A['ao'].clip(0,1)*255).astype('u1')),cv=E64((128+A['cv']*1000*26).clip(0,255).astype('u1')),part=E64(A['pt'].astype('u1')),head=E64(A['hs'].astype('u1')),w=E64(w.clip(0,255).astype('u1')),j=E64(A['j'].astype('u1')),idx=E64(IX.astype('<u2')),parts=PART,bones=BN,joints={k:v.round(4).tolist() for k,v in J.items()},land={k:(v.round(4).tolist() if hasattr(v,'tolist') else round(float(v),4)) for k,v in land.items()})
json.dump(out,open(f'/home/claude/art/out/r_{id_}.json','w'));print(id_,'verts',len(q),'tris',len(IX),time.time()-t0)
