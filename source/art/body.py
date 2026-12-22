import sys;sys.path.insert(0,'/home/claude/art/src')
from mh import *
import re
BN=['hips','spine','chest','neck','head','clavL','uarmL','larmL','handL','clavR','uarmR','larmR','handR','thighL','shinL','footL','thighR','shinR','footR','fAL','fBL','tAL','fAR','fBR','tAR']
def bmap(b):
    s=b[-1] if b[-2:] in('.L','.R') else ''
    n=b[:-2] if s else b
    if n in('root','pelvis','spine05'):return 'hips'
    if n in('spine03','spine04'):return 'spine'
    if n in('spine01','spine02','breast'):return 'chest'
    if n.startswith('neck'):return 'neck'
    if n in('clavicle','shoulder01'):return 'clav'+s
    if n.startswith('upperarm'):return 'uarm'+s
    if n.startswith('lowerarm'):return 'larm'+s
    if n.startswith('finger'):return ('tA' if n[6]=='1' else 'fA' if n[-1]=='1' else 'fB')+s
    if re.match('wrist|meta',n):return 'hand'+s
    if n.startswith('upperleg'):return 'thigh'+s
    if n.startswith('lowerleg'):return 'shin'+s
    if n.startswith('foot') or n.startswith('toe'):return 'foot'+s
    return 'head'
def rot(a,t):
    a=a/np.linalg.norm(a);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def human(sex='male',race='caucasian',age='young',muscle='averagemuscle',weight='averageweight',mw=1.,head=1.08,hand=1.18,foot=1.05,curl=.2,face={},leg=1.12,sho=1.,wid=1.12,fh=.93,ck=.08):
    V,VT,F,FT,G=load()
    target(V,f'macrodetails/{race}-{sex}-{age}');target(V,f'macrodetails/universal-{sex}-{age}-{muscle}-{weight}',mw)
    for k,w in face.items():
        for q in ([k] if '*' not in k else [k.replace('*','l'),k.replace('*','r')]):target(V,q,w)
    n=len(V);W=np.zeros((n,len(BN)))
    for b,l in WT.items():
        k=BN.index(bmap(b))
        for i,w in l:W[i,k]+=w
    _hj=joint(V,SK['bones']['head']['head']);_z=(W.sum(1)<1e-6)&(V[:,1]>_hj[1]-.05)&(np.abs(V[:,0])<1.3)&(np.arange(n)>=13380);W[_z,BN.index('head')]=1
    W/=np.maximum(W.sum(1,keepdims=True),1e-6)
    J=lambda b,e='head':joint(V,SK['bones'][b][e]).copy()
    # curl the fingers into a relaxed grip (per joint rotation, children follow)
    if curl:
        fw={}
        for b,l in WT.items():
            if b.startswith('finger'):
                fw[b]=l
        def turn(s,f,k0,o,Rm):
            nonlocal V
            acc=np.zeros(n)
            for kk in range(k0,4):
                for i,w in WT.get(f'finger{f}-{kk}.{s}',[]):acc[i]+=w
                for e in('head','tail'):
                    if kk==k0 and e=='head':continue
                    for i in SK['joints'][SK['bones'][f'finger{f}-{kk}.{s}'][e]]:acc[i]=1
            acc=np.clip(acc,0,1)[:,None];V=V+acc*(((V-o)@Rm.T+o)-V)
        for s in'LR':
            wr=J('wrist.'+s);k2,k3,k5=[J(f'finger{i}-1.{s}') for i in(2,3,5)];hd=k3-wr;ac=k5-k2;nn=np.cross(hd,ac);nn/=np.linalg.norm(nn);palm=-nn if s=='L' else nn
            mid=J('finger3-1.'+s,'tail')-k3
            for f in(2,4,5):
                o=J(f'finger{f}-1.{s}');d=J(f'finger{f}-1.{s}','tail')-o;d-=palm*d.dot(palm);m=mid-palm*mid.dot(palm);d/=np.linalg.norm(d);m/=np.linalg.norm(m);a=np.arctan2(np.cross(d,m).dot(palm),d.dot(m));turn(s,f,1,o,rot(palm,a*.75))
            for f in range(2,6):
                for k in(1,2,3):turn(s,f,k,J(f'finger{f}-{k}.{s}'),rot(ac,(1 if s=='L' else -1)*curl))
    # comic proportions
    def scale(b,anchor,k,extra=()):
        nonlocal V
        w=W[:,[BN.index(x) for x in(b,)+tuple(extra)]].sum(1)[:,None];V=V+w*((V-anchor)*(k-1))
    scale('head',J('head'),head);V=V+W[:,[BN.index('head')]]*np.array([0,(head-1)*1.05,(head-1)*.12])
    # broad cartoon face: wider skull and jaw, shorter lower face, full cheeks
    h_=W[:,BN.index('head')];A_=J('head');e_=(J('eye.L')+J('eye.R'))/2;V=V.copy();V[:,0]*=1+h_*(wid-1);V[:,2]=A_[2]+(V[:,2]-A_[2])*(1+h_*(wid-1)*.45);lo=np.minimum(V[:,1]-e_[1],0);V[:,1]+=h_*lo*(fh-1)
    m_=(joint(V,SK['bones']['oris01']['tail'])+joint(V,SK['bones']['oris05']['tail']))/2;dy=e_[1]-m_[1];fr=np.clip((V[:,2]-A_[2])/max(m_[2]-A_[2],.1),0,1)
    c1=np.exp(-((V[:,1]-(m_[1]+dy*.42))/(dy*.5))**2-((np.abs(V[:,0])-.62*wid*head/1.2)/.33)**2)*fr;c2=np.exp(-((V[:,1]-(m_[1]-dy*.12))/(dy*.42))**2-((np.abs(V[:,0])-.55*wid)/.3)**2)*fr
    V[:,0]+=np.sign(V[:,0])*h_*(c1*ck*.9+c2*ck*1.1);V[:,2]+=h_*c1*ck*.9
    for s in'LR':scale('hand'+s,J('wrist.'+s),hand,('fA'+s,'fB'+s,'tA'+s));scale('foot'+s,J('foot.'+s),foot)
    joints={'hips':J('root','tail'),'spine':J('spine04'),'chest':J('spine02'),'neck':J('neck01'),'head':J('head'),'headtop':J('head','tail')}
    for s in'LR':joints.update({'clav'+s:J('clavicle.'+s),'uarm'+s:J('upperarm01.'+s),'larm'+s:J('lowerarm01.'+s),'hand'+s:J('wrist.'+s),'mid'+s:J('finger3-1.'+s),'fA'+s:sum(J(f'finger{i}-1.{s}') for i in range(2,6))/4,'fB'+s:sum(J(f'finger{i}-2.{s}') for i in range(2,6))/4,'tA'+s:J('finger1-1.'+s),'tT'+s:J('finger1-3.'+s,'tail'),'k2'+s:J('finger2-1.'+s),'k5'+s:J('finger5-1.'+s),'thigh'+s:J('upperleg01.'+s),'shin'+s:J('lowerleg01.'+s),'foot'+s:J('foot.'+s),'toe'+s:J('toe2-1.'+s)})
    # long legs, broad shoulders
    hp=J('upperleg01.L')[1];lw=W[:,[BN.index(x+s) for x in('thigh','shin','foot') for s in'LR']].sum(1);V=V.copy();V[:,1]+=lw*(V[:,1]-hp)*(leg-1)*(V[:,1]<hp)
    for k in joints:
        if k[:-1] in('thigh','shin','foot','toe'):joints[k]=joints[k]*1.;joints[k][1]=hp+(joints[k][1]-hp)*leg
    aw=W[:,[BN.index(x+s) for x in('clav','uarm','larm','hand','fA','fB','tA') for s in'LR']].sum(1)
    dx=(sho-1)*abs(J('upperarm01.L')[0]);V[:,0]+=np.sign(V[:,0])*dx*aw
    for k in joints:
        if k[:-1] in('uarm','larm','hand','mid','fA','fB','tA','tT','k2','k5'):joints[k]=joints[k]*1.;joints[k][0]+=np.sign(joints[k][0])*dx
    y0=V[:13380,1].min();sc=.1
    V=(V-[0,y0,0])*sc
    joints={k:(v-[0,y0,0])*sc for k,v in joints.items()}
    return V,VT,F,FT,G,W,joints
