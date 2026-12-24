import numpy as np, sys, cv2, OpenEXR
from PIL import Image
sys.path.insert(0,'/home/claude/art/envA'); from hf import fbm
def hx(s): return np.array([int(s[i:i+2],16) for i in (0,2,4)],np.float32)/255
PAL={
'day':dict(
 snow=['fffaf0','d3e6f7','5d95e0','2a5cb8','17408c'],
 rockA=['c79e86','8d7486','475089','252a5c'], rockB=['a9a3b0','6f7398','36508a','1c2d63'], rockC=['d0ab8c','94708a','51468a','2b245a'],
 tree=['4f8a6a','23616a','12414f','0b2a3d'], haze='9fd0ef', mist='dff1fb', ink='0b1440', hz=.80, D=34000., mistA=.92),
'sunset':dict(
 snow=['ffd29a','ff8f7e','9a52b8','563096','361f70'],
 rockA=['e8795c','a8456f','48276e','241448'], rockB=['cf6a74','8b3f7c','3b2470','1d1145'], rockC=['f6955a','bb4a63','562668','2a1246'],
 tree=['8a4a68','3f2a5e','251b4a','150f34'], haze='ee8fa0', mist='ffb59c', ink='1c0a35', hz=.78, D=30000., mistA=.9),
'night':dict(
 snow=['bdf3f2','6fbdd8','2c5c9e','17356e','0d2250'],
 rockA=['5f86a8','3a5585','1b2c5c','0e1838'], rockB=['527f98','304f7a','172a55','0b1534'], rockC=['6c80ac','454d86','22295a','111434'],
 tree=['2d6478','143a58','0c2442','07142c'], haze='294a80', mist='3f6c9e', ink='040a1f', hz=.75, D=36000., mistA=.85)}
PAL.update({
'japan_a':dict(snow=['fff4ea','ffd3d6','b39be4','6f6cc8','4a4aa6'],rockA=['a98fc0','7a68aa','4f4a98','2f2a68'],rockB=['98a0cc','6a70ac','43488f','282860'],rockC=['c49ab8','8a6aa4','574a96','30275f'],tree=['6fa39a','2f7a7c','1c5468','173a58'],haze='ffc9cf',mist='ffe3de',ink='241446',hz=.80,D=36000.,mistA=.95),
'japan_c':dict(snow=['cfe4ff','8fa6ea','4a4fb0','2c2f86','1b1c60'],rockA=['6d6cb4','44408e','262466','15143f'],rockB=['6070ac','3a4488','20265c','121638'],rockC=['8468b0','503f8a','2c2262','18123c'],tree=['3a5a8a','20386c','131f4c','0a1130'],haze='3a2f7c',mist='6a4aa0',ink='06061f',hz=.78,D=34000.,mistA=.9),
'swiss_a':dict(snow=['fffdf4','dcebfa','69a0ea','2f64c6','1c4798'],rockA=['d8b48c','a08a7c','56628e','303a68'],rockB=['b9b0b4','7f86a6','43588e','26386c'],rockC=['e2c08e','a68674','5c5684','332f60'],tree=['7fc24e','2f9348','14653f','0b4437'],haze='a4d8f6',mist='e6f6ff',ink='0a1540',hz=.76,D=38000.,mistA=.8),
'swiss_b':dict(snow=['ffe0a0','ffa07e','b066b8','6a48a4','452c80'],rockA=['ff9a5a','c06248','5c3672','301c52'],rockB=['e8846a','a0507c','4a2e78','28184e'],rockC=['ffb062','d06a58','6a3470','361a4a'],tree=['8a7a3a','4a5a3c','2c3a4a','1a1e3e'],haze='ffb489',mist='ffd9a8',ink='220c38',hz=.76,D=32000.,mistA=.85),
'moon_a':dict(snow=['fffaff','cfc8ea','7f78cc','443a9e','241a66'],rockA=['b9a9d8','7d6cb0','40347e','1c1448'],rockB=['a8a4d4','6a66a8','363078','191242'],rockC=['d4b4d8','90709e','4a3478','20164a'],tree=['8a80c0','5a4e98','30276a','1a1444'],haze='4b3a9a',mist='7a66cc',ink='0a0428',hz=.42,D=52000.,mistA=.35),
'moon_b':dict(snow=['f2dcff','b993f6','6a4ad0','37269a','1a1158'],rockA=['a884e0','6c48b0','341f7a','160c44'],rockB=['8f8ce0','5450ac','2a2674','130e40'],rockC=['dc8ad8','984c9e','4a2474','1d1046'],tree=['8a80c0','5a4e98','30276a','1a1444'],haze='6a2f9c',mist='b04ac0',ink='080320',hz=.5,D=44000.,mistA=.55),
'aspen_a':dict(snow=['fffdf6','dbe8fb','6a9cec','3060c8','1d4499'],rockA=['d88a78','a2536a','5c3468','2f1f50'],rockB=['e8b49c','b0707c','664078','33245a'],rockC=['c4685c','8c3c58','4c2a5c','281a48'],tree=['e8b83a','9a8a3c','2c6250','124238'],haze='a2d4f8',mist='eaf6ff',ink='140c3a',hz=.72,D=40000.,mistA=.8),
'aspen_b':dict(snow=['ffd9a8','ff94a0','a85cc0','5a3ea4','37267c'],rockA=['ff8a62','c64a5e','662c70','341a52'],rockB=['ffb07e','d4667a','76387e','3a1e5c'],rockC=['f06e50','a83a58','542464','2a1648'],tree=['c88a3a','6e4a50','2e2a54','191642'],haze='f59ab0',mist='ffc4b4',ink='1e0a3a',hz=.72,D=36000.,mistA=.85),
'himal_a':dict(snow=['ffffff','dbe9fb','5f93e6','2654b8','143a88'],rockA=['caa27a','8c6e62','43487c','1e2550'],rockB=['a89a94','6c6a88','30407c','182854'],rockC=['dcb07c','a07660','4c4070','241f4c'],tree=['4f8a6a','23616a','12414f','0b2a3d'],haze='8cc4f2',mist='f2f9ff',ink='081036',hz=.62,D=46000.,mistA=1.),
'loco_a':dict(snow=['fff4d8','ffd9a0','ff9a5a','d8503a','7a2250'],rockA=['e08a4a','a8482c','5e2038','2c0f30'],rockB=['c8643a','7e3040','42183c','200c2c'],rockC=['f0a860','c05a30','6a2438','300f30'],tree=['8a4a4a','5a2a40','341a38','1c0e28'],haze='ff9a4a',mist='ffd08a',ink='240620',hz=.5,D=46000.,mistA=1.),
'loco_b':dict(snow=['d89ac0','96509a','5a2a78','34184e','1c0c34'],rockA=['8a3448','501a3a','2a0f2c','14061c'],rockB=['6a2848','3a1638','200c28','100418'],rockC=['a84440','5e2038','300f2c','16061c'],tree=['4a2440','2e1630','1c0c24','100618'],haze='8a2440',mist='ff5a2a',ink='12021a',hz=.55,D=38000.,mistA=.9),
'himal_b':dict(snow=['ffe6b0','ff9c74','8a58c4','4638a0','2a2274'],rockA=['f0905a','a85450','4a2c74','22164a'],rockB=['d87c68','8a4478','3a2874','1a1244'],rockC=['ffa45a','c05c50','542c6c','281644'],tree=['8a4a68','3f2a5e','251b4a','150f34'],haze='c884c0',mist='ffc8b0',ink='160830',hz=.68,D=38000.,mistA=1.)})
def load(n):
    f=OpenEXR.File(f'/home/claude/art/envA/{n}.exr'); c={}
    for p in f.parts:
        for k,v in p.channels.items(): c[k.split('.',1)[1]]=np.array(v.pixels,np.float32)
    g=lambda k: c[k] if k in c else c[k+'.X']
    comb=c['Combined']; A=comb[...,3]
    P=np.stack([c['Position.X'],c['Position.Y'],c['Position.Z']],-1); N=np.stack([c['Normal.X'],c['Normal.Y'],c['Normal.Z']],-1)
    L=comb[...,0]/np.maximum(A,1e-3)
    return A,L,P,N,g('snow'),g('ice'),g('mat'),g('layer')
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def shift(a,dx,dy):
    b=np.roll(a,dx,1)
    if dy:
        b=np.roll(b,dy,0)
        if dy>0: b[:dy]=a[:dy] if dx==0 else b[dy:dy+1]
        else: b[dy:]=b[dy-1:dy]
    return b
def mix(a,b,t): return a+(b-a)*t[...,None]
def process(name,outpath,W=4096,H=1024):
    Q=PAL[name]; A,L,P,N,snowA,ice,mt,layer=load(name)
    h,w=A.shape; solid=A>.5
    CAM=np.array([0,0,1100],np.float32)
    d=np.linalg.norm(P-CAM,axis=-1); d[~solid]=1e6
    # world-space noises (seamless, stick to surfaces)
    Ps=P[solid]
    def nz(s,o=4,seed=0):
        a=np.full((h,w),.5,np.float32); a[solid]=fbm(Ps,s,o,seed); return a
    streak=nz((1/55,1/55,1/330),4,1); patch=nz(1/240,4,2); fine=nz(1/45,3,3)
    brush=nz((1/110,1/110,1/38),3,4); big=nz(1/1900,3,5)
    warp=nz(1/900,4,6)
    zz=P[...,2]+warp*900+P[...,0]*.12
    band=np.full((h,w),.5,np.float32); q=np.stack([zz[solid]*0,zz[solid]*0,zz[solid]],-1); band[solid]=fbm(q,(1,1,1/150),3,7)
    nzv=N[...,2]
    # ---- snow / rock decision
    sv=snowA+(streak-.5)*1.7+(patch-.5)*.9+(fine-.5)*.5+(nzv-.62)*.55
    sv+=np.where(layer<1.5,-.10,0.06)+ss(1500,4200,P[...,2])*.18
    sv=np.maximum(sv,ice*1.3)+(.17 if name.startswith(('himal','loco')) else 0)
    ft=(layer>.5)&(layer<1.5)
    sv=np.where(ft,sv-.75+ss(380,900,P[...,2]+(big-.5)*500)*.8,sv)
    sv=np.where(layer<.5,snowA*1.2+(fine-.5)*.5+.05,sv)
    snow=ss(.47,.53,sv); tree=(mt>.5)
    # ---- light
    l=np.clip(L,0,1.2)+(brush-.5)*.16+(fine-.5)*.05
    cloud=ss(.53,.56,nz((1/3200,1/3200,1/5200),4,21)+(patch-.5)*.05)*(layer>1.5)
    l=l*(1-cloud*.9)
    s=Q['snow']; S=[hx(x) for x in s]
    col=np.empty((h,w,3),np.float32); col[:]=S[3]
    col=mix(col,S[2],ss(.42,.62,nzv+(brush-.5)*.5))           # sky-facing shadow
    col=mix(col,S[4],ss(.42,.30,nzv+(patch-.5)*.3)*.8)
    col=mix(col,S[1],ss(.09,.12,l))
    col=mix(col,S[0],ss(.40,.45,l))
    col=col*(1+((ss(.45,.95,l))*.05+(big-.5)*.10)[...,None])
    col=mix(col,S[2],ss(.13,.10,l)*ss(.0,.03,l)*.35)          # soft core edge
    # rock
    rk=np.empty((h,w,3),np.float32); R={k:[hx(x) for x in Q[k]] for k in ('rockA','rockB','rockC')}
    w1=ss(.44,.47,band); w2=ss(.55,.58,band)
    tones=[]
    for i in range(4):
        t=np.empty((h,w,3),np.float32); t[:]=R['rockA'][i]; t=mix(t,R['rockB'][i],w1); t=mix(t,R['rockC'][i],w2); tones.append(t)
    rk[:]=tones[3]; rk=mix(rk,tones[2],ss(.45,.6,nzv+(streak-.5)*1.1)*.9+.0*l)
    rk=mix(rk,tones[1],ss(.08,.11,l)); rk=mix(rk,tones[0],ss(.38,.43,l))
    rk*=(1+(streak-.5)*.35+(fine-.5)*.22)[...,None]
    # pale limestone ledges and dark seams give the faces drawn strata
    led=ss(.585,.60,band)*ss(.66,.64,band); seam=ss(.012,.004,np.abs(band-.50))+ss(.010,.003,np.abs(band-.38))
    rk=mix(rk,np.clip(rk*1.22+.03,0,1),led*.8); rk=mix(rk,hx(Q['ink']),seam*.45*ss(.4,.55,patch))
    col=mix(rk,col,snow)
    floor=ft&(~tree)&(snow<.5)&(nzv>.66)
    col=mix(col,hx(Q['tree'][2])*(1+(fine-.5)*.7)[...,None],floor*ss(.66,.74,nzv)*ss(900,500,P[...,2]))
    # ice tint and crevasses
    ic=ss(.25,.6,ice)*snow
    col=mix(col,col*hx('a8e6ee')*1.05,ic*.7)
    crev=np.abs(((zz*0+P[...,2]+warp*500+patch*120)/70)%1-.5)<.07
    col=mix(col,hx(s[3]),(crev&(patch>.52))*ss(.5,.8,ice)*.75)
    # forest
    T=[hx(x) for x in Q['tree']]
    tc=np.empty((h,w,3),np.float32); tc[:]=T[3]; tc=mix(tc,T[2],ss(.3,.5,fine+(patch-.5))); tc=mix(tc,T[1],ss(.08,.14,l)); tc=mix(tc,T[0],ss(.42,.55,l))
    clump=nz(1/330,3,31)
    tc=tc*(1+(clump-.5)*.9)[...,None]; tc=mix(tc,T[3],ss(.47,.40,clump)*.5)
    if name not in('night','japan_c'): tc=mix(tc,S[1]*.9,ss(.62,.68,fine)*ss(.2,.4,l)*.5)
    col=mix(col,tc,tree.astype(np.float32))
    if name.startswith(('himal','loco')):   # sea of cloud
        gd=(layer<.5)&solid; cl=np.empty((h,w,3),np.float32); cl[:]=S[2]*.35+hx(Q['mist'])*.65; cl=mix(cl,S[1]*.5+hx(Q['mist'])*.5,ss(.18,.22,l)); cl=mix(cl,S[0],ss(.46,.50,l)); cl=mix(cl,S[2]*.6+hx(Q['mist'])*.4,ss(.45,.3,nzv))
        col=mix(col,cl,gd.astype(np.float32)); ft=ft|gd; tree=tree|gd
    # ---- hatching & cracks (ink on rock)
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    wob=brush*7+fine*5
    def hatch(period,slope,th):
        k=round(w/period)
        return ss(th,th+.12,np.sin(2*np.pi*(xx*k/w+yy*slope/period)+wob))
    rockm=(1-snow)*(~tree)*solid
    dark=ss(.20,.08,l)
    hz1=hatch(9,.55,.62)*dark*rockm*ss(.42,.55,patch)
    hz2=hatch(11,-.8,.75)*ss(.45,.3,nzv)*dark*rockm*ss(.5,.6,streak)
    hsn=hatch(10,.62,.86)*snow*ss(.10,.02,l)*ss(.62,.35,nzv)*ss(.52,.62,patch)      # sparse strokes in steep snow shade
    crack=ss(.016,.006,np.abs(nz((1/70,1/70,1/520),3,9)-.5))*ss(.45,.6,fine)*rockm
    ink=hx(Q['ink'])
    fade=np.clip(1.15-d/26000,.15,1)
    col=mix(col,ink,np.clip((hz1*.75+hz2*.7+crack*.8)*fade,0,1))
    col=mix(col,ink,hsn*.35*fade)
    # outline of rock patches
    sm=(snow>.5)&solid
    bnd=(~sm)&solid&(~tree)&(shift(sm,2,0)|shift(sm,0,2)|shift(sm,0,-2))
    col=mix(col,ink,bnd*np.clip(patch*2.2-.55,0,1)*fade*.8)
    # ---- ink lines from depth + normals
    lnd=np.zeros((h,w),bool); lnm=np.zeros((h,w),bool)
    for dx,dy in [(2,0),(-2,0),(0,2),(0,-2)]:
        dn=shift(d,dx,dy)
        jump=solid&(dn-d>d*.045+45)
        lnd|=jump; lnm|=jump&(dn-d>d*.20+400)
    Nb=cv2.GaussianBlur(N,(0,0),1.0)
    cre=np.zeros((h,w),np.float32)
    for dx,dy in [(3,0),(0,3),(2,2)]:
        dot=(Nb*shift(Nb,dx,dy)).sum(-1); cre=np.maximum(cre,ss(.52,.30,dot))
    cre*=solid*(~tree)*(d<24000)
    k3=np.ones((2,2),np.uint8)
    big_=cv2.dilate(lnm.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(4,4))).astype(np.float32)
    bigger=cv2.dilate(lnm.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(6,6))).astype(np.float32)
    thick=np.where(nz(1/600,2,11)>.52,bigger,big_)*np.where((d<13000)&(layer>1.5),1,.0)
    line=np.clip(lnd*.8+thick*.95+lnm*1.0+cre*.45*ss(.4,.6,fine),0,1)
    line=cv2.GaussianBlur(line.astype(np.float32),(0,0),.55)
    line*=np.where(tree,.2,np.where(ft,.6,1))*(np.where(layer<.5,.0,1) if name.startswith(('himal','loco')) else 1)
    col=mix(col,ink,np.clip(line*np.clip(1.1-d/48000,.35,1),0,1)*solid)
    # ---- aerial perspective and valley mist
    el=np.degrees(np.arctan2(P[...,2]-1100,np.hypot(P[...,0],P[...,1])))
    hcol=np.empty((h,w,3),np.float32); hcol[:]=hx(Q['haze'])
    hcol=mix(hcol,hx(Q['mist']),ss(8,-3,el))
    f=(1-np.exp(-np.maximum(d-3500,0)/Q['D']))*Q['hz']*(1.0-.3*ss(500,4000,P[...,2]))
    f=np.where(solid,f,0)
    # step per depth layer for graphic separation
    f=np.clip(f+np.select([layer>3.5,layer>2.5,layer>1.5],[.16,.05,.04],0.),0,.93)
    col=mix(col,hcol,f)
    xy=P*np.array([1,1,0],np.float32)
    top=np.full((h,w),0,np.float32); top[solid]=fbm(xy[solid],1/1100,3,13)
    bil=nz((1/420,1/420,1/240),3,14)
    mtop=(top-.5)*900+(bil-.5)*260+np.clip((d-3000)*.055,0,900)
    if name.startswith(('himal','loco')): mtop=mtop*1.2+620
    mist=ss(90,-30,P[...,2]-mtop)*.55+ss(700,-200,P[...,2]-mtop)*.45
    mist*=ss(3200,7500,d)*Q['mistA']*solid*(np.where(layer<.5,.0,1) if name.startswith(('himal','loco')) else 1)
    mc=hx(Q['mist'])
    col=mix(col,mc*(1+(ss(-120,40,P[...,2]-mtop)*.07-.02))[...,None],mist)
    # grain + paint mottling
    rng=np.random.default_rng(1)
    g=rng.standard_normal((h,w)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.8)
    col*=(1+g*.035+(brush-.5)*.05)[...,None]
    col=np.clip(col,0,1)
    # ---- downsample premultiplied, wrap-padded
    pad=48
    pm=np.dstack([col*A[...,None],A])
    pm=np.concatenate([pm[:,-pad:],pm,pm[:,:pad]],1)
    s_=W/w; pw=int(round(pad*s_))
    sm_=cv2.resize(pm,(W+2*pw,H),interpolation=cv2.INTER_AREA)[:,pw:pw+W]
    a=np.clip(sm_[...,3],0,1); rgb=sm_[...,:3]/np.maximum(a,1e-3)[...,None]
    blur=cv2.GaussianBlur(rgb,(0,0),.8); rgb=np.clip(rgb+(rgb-blur)*.5,0,1)
    rgb[a<.02]=hx(Q['haze'])
    Image.fromarray((np.dstack([rgb,a])*255+.5).astype(np.uint8),'RGBA').save(outpath,quality=85,method=5,alpha_quality=90)
if __name__=='__main__':
    W=int(sys.argv[2]) if len(sys.argv)>2 else 4096
    for n in sys.argv[1].split(','):
        process(n,f'/home/claude/art/out/pano_{n}.webp',W,W//4); print('done',n)
