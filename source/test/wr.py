import sys,json
from t2 import *
# wrist honesty: forearm twist and wrist bend against what an arm can do, sampled over real runs
M='''()=>{const g=__g,p=g.p,V3=p.look.body.J.hips.constructor,b=p.look.body,o=[];for(const S of'LR'){const B=b.B,s=B['uarm'+S].position,e=B['larm'+S].position,h=B['hand'+S].position,q=B['hand'+S].quaternion,H=b.HB[S];const f=h.clone().sub(e).normalize(),el=e.clone().sub(s.clone().lerp(h,.5));let n=el.clone().negate();n.addScaledVector(f,-n.dot(f)).normalize();const pn=S=='R'?new V3().crossVectors(n,f):new V3().crossVectors(f,n);const y=H.y.clone().applyQuaternion(q),z=H.z.clone().applyQuaternion(q);const zz=z.clone().addScaledVector(f,-z.dot(f)).normalize();let a=Math.atan2(n.clone().negate().dot(zz),pn.dot(zz))*57.3;const c=B.chest.quaternion.clone().invert(),L=h.clone().sub(s).applyQuaternion(c);const th=H.x.clone().applyQuaternion(q);o.push([Math.round(a),Math.round(y.angleTo(f)*57.3),+(L.z).toFixed(2),+(L.x*(S=='R'?1:-1)).toFixed(2),+(L.y).toFixed(2)])}
const m=p.crash>0?'crash':p.rail?'rail':p.air?(p.grab?(p.grab.sig?'sig'+p.grab.i:'grab'+p.grab.i):Math.abs(p.wf)>2?'flip':Math.abs(p.ws)>2?'spin':'air'):p.atk>0?'hit':p.boosting?'boost':p.charge>.2?'crouch':Math.abs(p.steer)>.5?'carve':'ride';return[m+(p.look.sww>.5?'/sw':''),...o]}'''
if __name__=='__main__':
  from collections import defaultdict
  with sync_playwright() as p:
    b,pg=page(p,200,300,True,1);pg.evaluate("localStorage.setItem('steep_how1','1')")
    for r in map(int,sys.argv[1].split(',')):
        D=defaultdict(list);pg.evaluate(f"__g.choose({r});__g.auto(true);__g.go(0,true)");pg.evaluate(STEP,[300,0])
        for i in range(int(sys.argv[2])):
            if i%60==30:pg.evaluate("__g.p.un=6")
            if pg.evaluate(STEP,[5,0])[0]!='run':break
            m=pg.evaluate(M);D[m[0]].append(m[1:])
        print('rider',r)
        import statistics as st
        for k,v in sorted(D.items()):
            f=lambda s,j:[x[s][j] for x in v];q=lambda a:f'{min(a)}/{int(st.median(a))}/{max(a)}'
            print(f'  {k:9}{len(v):4} L twist {q(f(0,0)):>14} bend {max(f(0,1)):3} back {max(f(0,2)):5} | R twist {q(f(1,0)):>14} bend {max(f(1,1)):3} back {max(f(1,2)):5}')
