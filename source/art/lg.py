import sys,glob,math,numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,MultiPolygon,LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity as A
def font(n):
    f=[x for x in glob.glob(f'/home/claude/fonts/node_modules/@fontsource/{n}/files/*-latin-*.woff2') if 'ext' not in x][-1];return TTFont(f)
from fontTools.pens.basePen import BasePen
class Fl(BasePen):
    def __init__(s,g):super().__init__(g);s.R=[];s.c=[]
    def _moveTo(s,p):s.c=[np.array(p,float)]
    def _lineTo(s,p):s.c.append(np.array(p,float))
    def _curveToOne(s,a,b,e):
        P=s.c[-1];a,b,e=[np.array(q,float) for q in(a,b,e)]
        for t in np.linspace(0,1,17)[1:]:s.c.append((1-t)**3*P+3*t*(1-t)**2*a+3*t*t*(1-t)*b+t**3*e)
    def _closePath(s):s.R.append(s.c);s.c=[]
    _endPath=_closePath
def glyph(f,c):
    gs=f.getGlyphSet();g=f.getBestCmap()[ord(c)];p=Fl(gs);gs[g].draw(p);R=p.R
    s=[Polygon(r).buffer(0) for r in R if len(r)>3];area=lambda r:sum(r[i][0]*r[(i+1)%len(r)][1]-r[(i+1)%len(r)][0]*r[i][1] for i in range(len(r)))
    # nonzero fill via signed area
    sg=[area(r) for r in R if len(r)>3];m=sg[int(np.argmax(np.abs(sg)))];o=unary_union([p for p,a in zip(s,sg) if a*m>0]);h=[p for p,a in zip(s,sg) if a*m<0]
    return o.difference(unary_union(h)) if h else o,gs[g].width/f['head'].unitsPerEm
def word(fn,w,size,scale0=1.,track=0,bold=0):
    f=font(fn);u=f['head'].unitsPerEm;x=0;L=[]
    for i,c in enumerate(w):
        g,a=glyph(f,c);k=size*(scale0 if i==0 else 1);g=A.scale(g,k/u,-k/u,origin=(0,0));g=A.translate(g,x,(k-size)*.12);x+=a*k*(1+track);L.append(g)
    return unary_union(L).buffer(bold,resolution=12)
def dens(p,d=5):return p.segmentize(d)
def warp(p,fn):
    def r(c):return [fn(x,y) for x,y in c]
    q=[Polygon(r(g.exterior.coords),[r(h.coords) for h in g.interiors]).buffer(0) for g in geoms(dens(p))];return unary_union(q)
def geoms(p):return [g for g in (p.geoms if hasattr(p,'geoms') else [p]) if g.geom_type=='Polygon' and g.area>1]
def path(p,tol=.12):
    o=[]
    for g in geoms(p.simplify(tol)):
        for r in [g.exterior]+list(g.interiors):
            c=list(r.coords)[:-1];o.append('M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in c)+'Z')
    return ''.join(o)
def ribbon(P,W,n=160):
    """tapered ribbon along a cubic chain; P control pts list of 4-tuples, W(t) -> (left,right) half widths"""
    pts=[]
    for a,b,c,d in P:
        a,b,c,d=[np.array(q,float) for q in(a,b,c,d)]
        for t in np.linspace(0,1,n,endpoint=False):pts.append((1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d)
    pts.append(d);pts=np.array(pts);T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];N=np.stack([-T[:,1],T[:,0]],1);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];s/=s[-1]
    return pts,N,s
def strip(P,w0,w1,n=160):
    pts,N,s=ribbon(P,None,n);a=pts+N*np.array([w0(t) for t in s])[:,None];b=pts+N*np.array([w1(t) for t in s])[:,None]
    q=[Polygon([a[i],a[i+1],b[i+1],b[i]]).buffer(.05) for i in range(len(a)-1)];return unary_union(q).buffer(.3).buffer(-.3)
