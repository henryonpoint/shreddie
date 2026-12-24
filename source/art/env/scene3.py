import bpy, numpy as np, sys, math, time
sys.path.insert(0,'/home/claude/art/envA'); from hf import *
W_,H_=int(sys.argv[1]),int(sys.argv[2]);LV=sys.argv[4]
CAMZ=1100.0
rs=np.random.default_rng(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mesh_from(name,V,F,attrs):
    me=bpy.data.meshes.new(name); nv=len(V); nf=len(F); k=F.shape[1]
    me.vertices.add(nv); me.vertices.foreach_set('co',np.ascontiguousarray(V,np.float32).ravel())
    me.loops.add(nf*k); me.loops.foreach_set('vertex_index',np.ascontiguousarray(F,np.int32).ravel())
    me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(0,nf*k,k,dtype=np.int32))
    me.update(calc_edges=True)
    for an,a in attrs.items():
        at=me.attributes.new(an,'FLOAT','POINT'); at.data.foreach_set('value',np.ascontiguousarray(a,np.float32))
    return me
# ---- trees
def cone_tree(sides=4):
    V=[];F=[]
    for z0,r,z1 in [(0.0,.30,.70),(.36,.20,1.0)]:
        b=len(V)
        for s in range(sides):
            a=2*math.pi*s/sides; V.append((r*math.cos(a),r*math.sin(a),z0))
        V.append((0,0,z1))
        for s in range(sides): F.append((b+s,b+(s+1)%sides,b+sides))
    return np.array(V,np.float32),np.array(F,np.int32)
TV,TF=cone_tree()
def trees(P,hs):
    n=len(P); ang=rs.uniform(0,6.28,n)
    V=TV[None]*hs[:,None,None]
    c,s=np.cos(ang)[:,None],np.sin(ang)[:,None]
    V=np.stack([V[...,0]*c-V[...,1]*s,V[...,0]*s+V[...,1]*c,V[...,2]],-1)+P[:,None,:]
    F=TF[None]+(np.arange(n)*len(TV))[:,None,None]
    return V.reshape(-1,3).astype(np.float32),F.reshape(-1,3).astype(np.int32)
# ---- massif meshes
def grid_faces(N):
    i=np.arange(N*N).reshape(N,N); a=i[:-1,:-1].ravel(); 
    q=np.stack([a,a+1,a+N+1,a+N],1)
    return q.astype(np.int32)
def massif(name,kind,N,seed,W,H,forest=False):
    h,snow,ice=make(kind,N,seed,W,H)
    x=np.linspace(-W/2,W/2,N,dtype=np.float32); X,Y=np.meshgrid(x,x)
    V=np.stack([X,Y,h],-1).reshape(-1,3)
    V[:,2][h.ravel()<1]=-30
    me=mesh_from(name,V,grid_faces(N),{'snow':snow.ravel(),'ice':ice.ravel(),'mat':np.zeros(N*N)})
    out=[me]
    if forest:
        gy,gx=np.gradient(h,W/(N-1)); slope=np.degrees(np.arctan(np.hypot(gx,gy)))
        M=170000
        ij=rs.uniform(1,N-2,(M,2)); i=ij[:,0].astype(int); j=ij[:,1].astype(int)
        z=h[j,i]; P=np.stack([x[i],x[j],z-3],-1).astype(np.float32)
        P[:,:2]+=rs.uniform(-.5,.5,(M,2))*W/(N-1)
        nz=fbm(P,1/450,4,seed+2)
        keep=(z>12)&(z<H*(.66+.9*(nz-.5)))&(slope[j,i]<55)&(nz>.40)
        P=P[keep]
        tv,tf=trees(P,rs.uniform(30,62,len(P)))
        out.append(mesh_from(name+'t',tv,tf,{'snow':np.zeros(len(tv)),'ice':np.zeros(len(tv)),'mat':np.ones(len(tv))}))
        print('trees',len(P))
    return out
MS={}
def fuji(name,N,seed,W,H):
    x=np.linspace(-W/2,W/2,N,dtype=np.float32); X,Y=np.meshgrid(x,x); r=np.hypot(X,Y)/(W/2); a=np.arctan2(Y,X)
    P=np.stack([np.cos(a)*9,np.sin(a)*9,r*1.2],-1).astype(np.float32); g=fbm(P,1.0,4,seed); g2=fbm(np.stack([np.cos(a)*26,np.sin(a)*26,r*2],-1).astype(np.float32),1.0,3,seed+3)
    t=np.clip(r,0,1); h=np.power(1-t,2.35)*.62+np.power(1-t,1.0)*.16+np.power(np.clip(1-t*1.6,0,1),1.5)*.34
    rim=.955+.02*(fbm(np.stack([np.cos(a)*2,np.sin(a)*2,r*0],-1).astype(np.float32),1.0,3,5)-.5)*2; top=h.max()*.86
    h=np.where(h>top,top-(h-top)*.9+ (g2-.5)*.012,h)
    h=h-(np.abs(g-.5)*.10+np.abs(g2-.5)*.05)*np.clip(t*5,0,1)*np.clip((1-t)*2.2,0,1)*(.25+.75*t)
    h=np.maximum(h/top*H,0)
    line=.40+.30*(g-.5)*2+.13*(g2-.5)*2
    snow=np.clip((h/H-line)*14+.5,0,1)
    V=np.stack([X,Y,h],-1).reshape(-1,3).astype(np.float32); V[:,2][h.ravel()<1]=-30
    return [mesh_from(name,V,grid_faces(N),{'snow':snow.ravel(),'ice':np.zeros(N*N),'mat':np.zeros(N*N)})]
def pyramid(name,N,seed,W,H):
    # one lonely crooked tooth with four hard edges and a shoulder
    x=np.linspace(-1,1,N,dtype=np.float32); X,Y=np.meshgrid(x,x); Z0=np.zeros_like(X)
    n=lambda s,o,k: fbm(np.stack([X,Y,Z0],-1).astype(np.float32),s,o,k)-.5
    U=X+n(3,4,seed)*.10+n(14,3,seed+1)*.022; Q=Y+n(3,4,seed+2)*.10+n(14,3,seed+3)*.022
    def fac(u,v,ang,k):
        d=np.zeros_like(u)-9
        for i in range(4):
            a=ang+i*math.pi/2+[0,.13,-.08,.1][i]; d=np.maximum(d,(u*math.cos(a)+v*math.sin(a))*k[i])
        return d
    d=fac(U,Q,.62,[1,1.18,.92,1.22])
    t=np.clip(1-d/.62,0,1); h=t**1.12*.92+np.clip(1-d/.13,0,1)*.10
    d2=fac(U-.20,Q+.12,.5,[1.2,1,1.1,1]); h=np.maximum(h,np.clip(1-d2/.42,0,1)**1.35*.62)
    d3=fac(U+.34,Q-.08,.9,[1,1.2,1,1.1]); h=np.maximum(h,np.clip(1-d3/.5,0,1)**1.4*.42)
    h=np.maximum(h,np.clip(1-np.hypot(U,Q)/1.0,0,1)**1.3*.30)
    rr=1-np.abs(n(9,5,seed+7)*2)*2; h=h*(1+.16*(rr-.6))
    e=np.clip((1-np.maximum(np.abs(X),np.abs(Y)))/.1,0,1); h=np.ascontiguousarray(h/h.max()*H*e/(W/(N-1)),np.float32)
    lib.hydro(N,fp(h),int(N*N*.18),seed); h=np.maximum(h,0)*(W/(N-1))
    gy,gx=np.gradient(gaussian_filter(h,1.6),W/(N-1)); sl=np.degrees(np.arctan(np.hypot(gx,gy)))
    snow=np.clip((50-sl+n(20,4,seed+9)*46)/9+.5,0,1)
    V=np.stack([X*W/2,Y*W/2,h],-1).reshape(-1,3).astype(np.float32); V[:,2][h.ravel()<1]=-30
    return [mesh_from(name,V,grid_faces(N),{'snow':snow.ravel(),'ice':np.zeros(N*N),'mat':np.zeros(N*N)})]
def lunar(name,N,seed,W,H,peak):
    # soft old mountains, beaten up by craters
    x=np.linspace(-1,1,N,dtype=np.float32); X,Y=np.meshgrid(x,x); Z0=np.zeros_like(X); q=np.random.default_rng(seed)
    n=lambda s,o,k: fbm(np.stack([X*s,Y*s,Z0+k*.37],-1).astype(np.float32),1.0,o,seed+k)-.5
    U,Q_=X+n(3,3,1)*.16,Y+n(3,3,2)*.16; h=np.zeros_like(X)
    for i in range(7 if peak else 9):
        a,b=(0,0) if i==0 and peak else q.uniform(-.55,.55,2); R=q.uniform(.34,.55) if i else .62; A=1.0 if i==0 and peak else q.uniform(.25,.55); D=np.hypot(U-a,Q_-b)/R; h=np.maximum(h,A*np.clip(1-D**1.6,0,1)**1.5)
    h=h+(1-np.abs(n(5,5,3)*2)*2.4)*.05*np.clip(h*3,0,1)+n(16,4,4)*.05*np.clip(h*4,0,1)
    e=np.clip((1-np.hypot(X,Y))/.16,0,1); h=h*e
    for i in range(60):
        a,b=q.uniform(-.75,.75,2); R=q.uniform(.025,.06) if i>13 else q.uniform(.09,.2); D=np.hypot(X-a,Y-b)/R
        h+=R*.62*np.where(D<1,(D*D-1)*1.05+.30*D**4,0)+R*.2*np.exp(-((D-1)/.22)**2)
    h=np.maximum(h*e,0)*H/max(h.max(),1e-3); gy,gx=np.gradient(gaussian_filter(h,1.2),W/(N-1)); sl=np.degrees(np.arctan(np.hypot(gx,gy)))
    snow=np.clip((47-sl+n(18,4,6)*40)/8+.5,0,1); V=np.stack([X*W/2,Y*W/2,h],-1).reshape(-1,3).astype(np.float32); V[:,2][h.ravel()<1]=-30
    return [mesh_from(name,V,grid_faces(N),{'snow':snow.ravel(),'ice':np.zeros(N*N),'mat':np.zeros(N*N)})]
def M_(k,*a): MS[k]=massif(k,*a)
if LV=='japan':
    M_('footA','foot',640,21,4200,1050,True);M_('footB','foot',640,35,4200,850,True);M_('footC','foot',768,77,9000,1700,True)
    M_('massif','massif',768,14,9000,2300);MS['fuji']=fuji('fuji',1400,4,15000,3900)
elif LV=='moon':
    MS['pk']=lunar('pk',900,3,9000,2900,1);MS['pk2']=lunar('pk2',900,12,9000,2500,1);MS['rg']=lunar('rg',800,21,9000,1800,0);MS['footA']=lunar('footA',640,31,4200,560,0);MS['footB']=lunar('footB',640,44,4200,480,0)
elif LV=='swiss':
    M_('footA','foot',640,21,4200,1050,True);M_('footB','foot',640,35,4200,850,True)
    MS['pyr']=pyramid('pyr',1400,19,9000,4400);M_('wall','wall',1024,8,9000,3300);M_('massif','massif',1024,52,9000,3300);M_('wall2','wall',768,41,9000,2900);M_('horn2','horn',768,27,9000,3300)
elif LV=='aspen':
    M_('footA','foot',640,21,4200,1050,True);M_('footB','foot',640,35,4200,850,True)
    MS['pyr']=pyramid('pyr',1200,33,9000,4100);MS['pyr2']=pyramid('pyr2',1200,58,9000,4000);M_('massif','massif',1024,52,9000,3000);M_('wall2','wall',768,41,9000,2800);M_('horn2','horn',768,27,9000,3000)
else:
    M_('massif','massif',1024,14,9000,4300);M_('wall','wall',1024,8,9000,4000);M_('horn','horn',1024,63,9000,4300);M_('massif2','massif',1024,91,9000,4600);M_('wall2','wall',768,41,9000,3600)
# ---- material
mat=bpy.data.materials.new('m'); mat.use_nodes=True; nt=mat.node_tree; nt.nodes.clear()
out=nt.nodes.new('ShaderNodeOutputMaterial'); d=nt.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs['Color'].default_value=(1,1,1,1)
nt.links.new(d.outputs[0],out.inputs[0])
vl=sc.view_layers[0]
for an,typ in [('snow','GEOMETRY'),('ice','GEOMETRY'),('mat','GEOMETRY'),('layer','OBJECT')]:
    a=nt.nodes.new('ShaderNodeAttribute'); a.attribute_name=an; a.attribute_type=typ
    o=nt.nodes.new('ShaderNodeOutputAOV'); o.aov_name=an; nt.links.new(a.outputs['Fac'],o.inputs['Value'])
    av=vl.aovs.add(); av.name=an; av.type='VALUE'
def inst(me_list,loc,rot,sc3,layer,name):
    for me in me_list:
        if not me.materials: me.materials.append(mat)
        for p in [me]:
            pass
        ob=bpy.data.objects.new(name,me); ob.location=loc; ob.rotation_euler=(0,0,rot); ob.scale=sc3; ob['layer']=float(layer)
        sc.collection.objects.link(ob)
def place(key,az,r,s,sz,rot,layer,mirror=False):
    a=math.radians(az)
    inst(MS[key],(r*math.sin(a),r*math.cos(a),0),math.radians(rot),(-s if mirror else s,s,sz),layer,key)
if LV=='japan':
    place('fuji',13,19500,1.95,1.62,30,3)
    for k,az,r,s,sz,rot in [('massif',-40,19000,1.5,1.0,100),('massif',-95,18000,1.6,1.15,200),('massif',-150,17000,1.6,1.2,20),('massif',165,18000,1.6,1.1,300),('massif',110,17500,1.5,1.15,60),('massif',64,20000,1.5,.95,140)]: place(k,az,r,s,sz,rot,4,az<0)
    for i,az in enumerate(range(-172,180,30)):
        low=abs(((az-13)+180)%360-180)<34; place('footC',az+rs.uniform(-7,7),rs.uniform(8200,9800),rs.uniform(.8,1.05),(.42 if low else rs.uniform(.8,1.2)),rs.uniform(0,360),2,i%2==0)
elif LV=='moon':
    place('pk',-20,13500,1.4,1.25,30,3);place('pk2',26,14500,1.5,1.3,110,3)
    for k,az,r,s,sz,rot in [('rg',2,17500,1.6,1.0,100),('pk2',-62,15000,1.5,1.35,60),('rg',-98,14500,1.6,1.5,140),('pk',-138,15500,1.5,1.3,190),('rg',178,15500,1.6,1.5,20),('pk2',138,15000,1.5,1.2,300),('rg',98,14500,1.6,1.5,-80),('pk',62,16500,1.5,1.1,10)]: place(k,az,r,s,sz,rot,3)
    for i,az in enumerate(range(-172,180,26)): place(['pk','rg','pk2'][i%3],az+rs.uniform(-8,8),rs.uniform(25000,31000),2.4,rs.uniform(1.1,1.5),rs.uniform(0,360),4,i%2==0)
elif LV=='loco':
    for k,az,r,s,sz,rot in [('horn',-34,14500,1.7,2.0,100),('horn',-58,13500,1.3,2.5,30),('wall',-84,14500,1.8,2.1,60),('massif',-118,14000,1.8,2.2,140),('wall2',-155,15000,1.7,2.2,170),('horn',172,14500,1.8,2.2,200),('massif2',132,15500,1.8,1.9,70),('wall',92,14500,1.8,2.1,-80),('horn',58,13500,1.4,2.4,10),('massif',36,15500,1.6,1.8,10)]: place(k,az,r,s,sz,rot,3,az<0)
    for i,az in enumerate(range(-172,180,22)): place(['wall','horn','massif','wall2'][i%4],az+rs.uniform(-8,8),rs.uniform(26000,32000),2.6,rs.uniform(1.2,1.5) if abs(az)<24 else rs.uniform(2.2,3.0),rs.uniform(0,360),4,i%2==0)
elif LV=='swiss':
    place('pyr',12,12500,1.65,1.66,28,3)
    for k,az,r,s,sz,rot in [('massif',-42,15500,1.6,1.35,100),('wall',-92,14500,1.6,1.45,95),('massif',-138,14500,1.5,1.5,140),('wall2',178,16000,1.6,1.6,200),('horn2',132,15500,1.5,1.4,70),('wall',86,15500,1.6,1.4,-80),('massif',50,17500,1.6,1.25,10)]: place(k,az,r,s,sz,rot,3)
    for i,az in enumerate(range(-172,180,26)): place(['wall','horn2','massif','wall2'][i%4],az+rs.uniform(-8,8),rs.uniform(25000,31000),2.4,rs.uniform(1.4,1.9),rs.uniform(0,360),4,i%2==0)
elif LV=='aspen':
    place('pyr',4,12800,1.35,1.42,40,3);place('pyr2',25,13600,1.4,1.45,115,3)
    for k,az,r,s,sz,rot in [('massif',-36,16500,1.6,1.15,100),('horn2',-78,15500,1.6,1.25,95),('massif',-128,15500,1.5,1.35,140),('wall2',178,16000,1.6,1.4,200),('horn2',128,15500,1.5,1.3,70),('massif',84,15500,1.6,1.3,-80),('wall2',56,17500,1.5,1.05,10)]: place(k,az,r,s,sz,rot,3)
    for i,az in enumerate(range(-172,180,26)): place(['massif','horn2','wall2'][i%3],az+rs.uniform(-8,8),rs.uniform(25000,31000),2.4,rs.uniform(1.2,1.6),rs.uniform(0,360),4,i%2==0)
else:
    place('massif2',14,14500,2.5,1.9,20,3)
    for k,az,r,s,sz,rot in [('horn',-26,15500,1.7,1.7,100),('wall',-66,14500,1.8,1.75,60),('massif',-108,14000,1.8,1.9,140),('wall2',-150,15000,1.7,1.9,170),('horn',172,14500,1.8,1.8,200),('massif2',130,15500,1.8,1.6,70),('wall',88,14500,1.8,1.8,-80),('massif',52,16500,1.8,1.75,10)]: place(k,az,r,s,sz,rot,3,az<0)
    for i,az in enumerate(range(-172,180,22)): place(['wall','horn','massif','wall2'][i%4],az+rs.uniform(-8,8),rs.uniform(26000,32000),2.6,rs.uniform(1.8,2.4),rs.uniform(0,360),4,i%2==0)
if LV not in('himal','loco'):
  for i,az in enumerate(np.arange(-180,180,24)):
    low=abs(((az-10)+180)%360-180)<28
    place('footA' if i%2 else 'footB',az+rs.uniform(-6,6),rs.uniform(3600,4700),rs.uniform(.85,1.05),rs.uniform(.35,.5) if low else rs.uniform(.7,1.05),rs.uniform(0,360),1,rs.random()<.5)
# ground
nr,na=260,1440
r=np.geomspace(300,48000,nr); a=np.linspace(0,2*math.pi,na,endpoint=False)
R,A=np.meshgrid(r,a,indexing='ij'); G=np.stack([R*np.sin(A),R*np.cos(A),np.zeros_like(R)],-1).reshape(-1,3).astype(np.float32)
G[:,2]=(fbm(G,1/1600,5,3)-.5)*420-40
if LV in('himal','loco'):
    b=lambda s,k: np.sqrt(np.clip(1-(2*np.abs(fbm(G,s,2,k)-.5)*2.1)**2,0,1)); G[:,2]=330+b(1/2600,3)*330+b(1/900,6)*190+b(1/330,9)*70
idx=np.arange(nr*na).reshape(nr,na); nx=np.roll(idx,-1,1)
F=np.stack([idx[:-1],idx[1:],nx[1:],nx[:-1]],-1).reshape(-1,4)
sn=np.clip((fbm(G,1/700,5,8)-.47)*5,0,1)
inst([mesh_from('ground',G,F,{'snow':sn,'ice':np.zeros(len(G)),'mat':np.zeros(len(G))})],(0,0,0),0,(1,1,1),0,'ground')
M=170000 if LV not in('himal','moon','loco') else 2000
rr=np.sqrt(rs.uniform(1800**2,7500**2,M)); aa=rs.uniform(0,6.283,M)
P=np.stack([rr*np.sin(aa),rr*np.cos(aa),np.zeros(M)],-1).astype(np.float32)
P[:,2]=(fbm(P,1/1600,5,3)-.5)*420-46-(3000 if LV in('himal','moon','loco') else 0)
P=P[(fbm(P,1/700,5,8)<.50)&(fbm(P,1/300,3,12)>.45)]
tv,tf=trees(P,rs.uniform(24,52,len(P)))
inst([mesh_from('gt',tv,tf,{'snow':np.zeros(len(tv)),'ice':np.zeros(len(tv)),'mat':np.ones(len(tv))})],(0,0,0),0,(1,1,1),0,'gtrees')
# ---- camera, sun
cam=bpy.data.cameras.new('c'); cam.type='PANO'; cam.panorama_type='EQUIRECTANGULAR'
cam.latitude_min=math.radians(-12); cam.latitude_max=math.radians(33); cam.clip_end=120000
co=bpy.data.objects.new('c',cam); co.location=(0,0,CAMZ); co.rotation_euler=(math.radians(90),0,0); sc.collection.objects.link(co); sc.camera=co
sun=bpy.data.lights.new('s','SUN'); sun.energy=math.pi; sun.angle=math.radians(.6)
so=bpy.data.objects.new('s',sun); sc.collection.objects.link(so)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
bg=[n for n in w.node_tree.nodes if n.type=='BACKGROUND'][0]; bg.inputs['Strength'].default_value=0
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=3; cy.use_denoising=False; cy.use_adaptive_sampling=False
cy.max_bounces=0; cy.diffuse_bounces=0; cy.filter_width=0.8
sc.render.film_transparent=True
sc.render.resolution_x=W_; sc.render.resolution_y=H_
vl.use_pass_position=True; vl.use_pass_normal=True
im=sc.render.image_settings
try: im.media_type='MULTI_LAYER_IMAGE'
except Exception as e: print(e)
im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='32'; im.exr_codec='ZIP'
sc.render.use_persistent_data=False
SUNS={}
SUNS.update({'a':(-72,30),'b':(-80,11),'c':(-64,30),'day':(-72,30),'sunset':(-80,11),'night':(-64,30)})
if LV!='x': SUNS.update({'a':(-128,30),'b':(-112,13),'c':(-128,32)})
if LV=='moon': SUNS['a']=(-104,24);SUNS['b']=(-122,16)
if LV=='swiss': SUNS['a']=(-92,34)   # azimuth, elevation
for n in sys.argv[3].split(','):
    az,el=map(math.radians,SUNS[n])
    from mathutils import Vector
    v=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)))
    so.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    sc.render.filepath=f'/home/claude/art/envA/{LV}_{n}.exr'
    t=time.time(); bpy.ops.render.render(write_still=True); print("render",n,time.time()-t,flush=True)
import resource; print('peakKB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
