import bpy,bmesh,numpy as np,math
from mathutils import Vector
from mathutils.kdtree import KDTree
def reset():bpy.ops.wm.read_factory_settings(use_empty=True)
def Z(v):return np.stack([v[:,0],-v[:,2],v[:,1]],1)   # y-up -> z-up
def Y(v):return np.stack([v[:,0],v[:,2],-v[:,1]],1)
def mk(name,V,F):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(x) for x in V],[],[tuple(f) for f in F]);me.update();o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o;return o
def co(o):
    a=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',a);return a.reshape(-1,3)
def setco(o,v):o.data.vertices.foreach_set('co',v.reshape(-1));o.data.update()
def nor(o):
    a=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('normal',a);return a.reshape(-1,3)
def edges(o):
    a=np.empty(len(o.data.edges)*2,int);o.data.edges.foreach_get('vertices',a);return a.reshape(-1,2)
def smooth(o,n,l=.5,keep=None):
    v=co(o);e=edges(o);N=len(v);d=np.bincount(e.ravel(),minlength=N).astype(float)[:,None]
    for _ in range(n):
        s=np.zeros_like(v)
        for k in range(3):s[:,k]=np.bincount(e[:,0],v[e[:,1],k],N)+np.bincount(e[:,1],v[e[:,0],k],N)
        q=v+(s/np.maximum(d,1)-v)*l
        v=q if keep is None else np.where(keep[:,None],v,q)
    setco(o,v)
def sub(V,F,mask,name):
    fs=[f for f in F if all(mask[i] for i in f)];ids=sorted({i for f in fs for i in f});m={a:b for b,a in enumerate(ids)}
    return mk(name,Z(V[ids]),[[m[i] for i in f] for f in fs]),np.array(ids)
def mod(o,t,**k):
    bpy.context.view_layer.objects.active=o;m=o.modifiers.new('m',t)
    for a,b in k.items():setattr(m,a,b)
    bpy.ops.object.modifier_apply(modifier=m.name)
def boundary(o):
    bm=bmesh.new();bm.from_mesh(o.data);b=np.zeros(len(bm.verts),bool)
    for e in bm.edges:
        if e.is_boundary:
            for v in e.verts:b[v.index]=1
    bm.free();return b
def grow(o,b,n):
    e=edges(o);b=b.copy()
    for _ in range(n):
        q=b.copy();q[e[b[e[:,0]],1]]=1;q[e[b[e[:,1]],0]]=1;b=q
    return b
def cloth(o,body,frames,growth,bend,pin,mass=.4,press=0):
    if not any(m.type=='COLLISION' for m in body.modifiers):
        bpy.context.view_layer.objects.active=body;m=body.modifiers.new('c','COLLISION');body.collision.thickness_outer=.012;body.collision.cloth_friction=8
    g=o.vertex_groups.new(name='pin');[g.add([int(i)],1,'ADD') for i in np.nonzero(pin)[0]]
    m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=6;s.mass=mass;s.vertex_group_mass='pin';s.shrink_min=-growth;s.bending_stiffness=bend;s.tension_stiffness=s.compression_stiffness=14;s.shear_stiffness=6;s.air_damping=3;s.bending_damping=1
    s.effector_weights.gravity=.35
    if press:s.use_pressure=True;s.uniform_pressure_force=press
    m.collision_settings.distance_min=.006;m.collision_settings.collision_quality=3;m.collision_settings.use_self_collision=False
    m.point_cache.frame_start=1;m.point_cache.frame_end=frames;sc=bpy.context.scene
    for f in range(1,frames+1):sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();ev=o.evaluated_get(dg);a=np.empty(len(ev.data.vertices)*3);ev.data.vertices.foreach_get('co',a)
    o.modifiers.clear();setco(o,a.reshape(-1,3));sc.frame_set(1)
def view(objs,path,cams=((0,'f'),(180,'b')),h=1.9,res=700,look=.95):
    s=bpy.context.scene;s.render.engine='BLENDER_WORKBENCH' if 0 else 'CYCLES';s.cycles.samples=12;s.cycles.use_denoising=True;s.render.resolution_x=res*2//3;s.render.resolution_y=res
    if not bpy.data.worlds:s.world=bpy.data.worlds.new('w')
    s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.7,1)
    l=bpy.data.objects.get('sun') or bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));l.data.energy=3;l.rotation_euler=(.8,.2,.6)
    if l.name not in s.collection.objects:s.collection.objects.link(l)
    c=bpy.data.objects.get('cam') or bpy.data.objects.new('cam',bpy.data.cameras.new('cam'))
    if c.name not in s.collection.objects:s.collection.objects.link(c)
    c.data.type='ORTHO';c.data.ortho_scale=h;s.camera=c;out=[]
    from PIL import Image
    for a,n in cams:
        r=math.radians(a);l.rotation_euler=(.8,.2,.6+r);c.location=(6*math.sin(r),-6*math.cos(r),look);c.rotation_euler=(math.pi/2,0,r);s.render.filepath=f'{path}_{n}.png';bpy.ops.render.render(write_still=True);out.append(s.render.filepath)
    im=[Image.open(x).convert('RGB') for x in out];W=Image.new('RGB',(sum(i.width for i in im),im[0].height));x=0
    for i in im:W.paste(i,(x,0));x+=i.width
    W.save(path+'.jpg',quality=88)
def mat(o,c,rough=.6):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;o.data.materials.clear();o.data.materials.append(m)
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
