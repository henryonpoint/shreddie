import numpy as np,json,os
D='/home/claude/assets/mh/makehuman/data/'
def load():
    V=[];VT=[];F=[];FT=[];G=[];g=None
    for l in open(D+'3dobjs/base.obj'):
        s=l.split()
        if not s:continue
        if s[0]=='v':V.append([float(x) for x in s[1:4]])
        elif s[0]=='vt':VT.append([float(x) for x in s[1:3]])
        elif s[0]=='g':g=s[1]
        elif s[0]=='f':
            a=[x.split('/') for x in s[1:]];F.append([int(x[0])-1 for x in a]);FT.append([int(x[1])-1 for x in a]);G.append(g)
    return np.array(V),np.array(VT),F,FT,G
def target(V,name,w=1.):
    p=D+'targets/'+name+'.target'
    for l in open(p):
        if l[0]=='#':continue
        s=l.split()
        if len(s)==4:V[int(s[0])]+=w*np.array([float(x) for x in s[1:]])
SK=json.load(open(D+'rigs/default.mhskel'));WT=json.load(open(D+'rigs/default_weights.mhw'))['weights']
def joint(V,n):return V[SK['joints'][n]].mean(0)
