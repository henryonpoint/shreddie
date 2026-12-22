from t2 import *
import json
# 1) physics ground vs the drawn mesh  2) board points vs drawn ground during a real run
with sync_playwright() as p:
    b,pg=page(p,412,800,True,1);LV=int(sys.argv[1]) if len(sys.argv)>1 else 0;LV and pg.evaluate(f'__g.go({LV},true)')
    print(pg.evaluate("""async()=>{const g=__g,T=await import('three');const rc=new T.Raycaster(),ms=[];g.S.traverse(o=>{if(o.isMesh&&(o.geometry.attributes.trk||(o.geometry.attributes.uv&&!o.isInstancedMesh&&o.material.map&&o.geometry.index?.count==84)))ms.push(o)});ms.forEach(m=>{m.visible=true;for(let q=m.parent;q;q=q.parent)q.visible=true;m.material.side=2});const out=[];
      const test=(d,u)=>{g.p.d=d;g.setU(u);const x=g.p.x;rc.set(new T.Vector3(x,g.ground(d,u)+30,-d),new T.Vector3(0,-1,0));const h=rc.intersectObjects(ms,false)[0];return h?g.ground(d,u)-h.point.y:null};
      let mx=0,n=0,sum=0,bad=[];for(let i=0;i<500;i++){const d=60+Math.random()*4000,u=(Math.random()*2-1)*26,e=test(d,u);if(e===null)continue;n++;sum+=Math.abs(e);if(Math.abs(e)>.15)bad.push([d|0,u|0,+e.toFixed(2)]);mx=Math.max(mx,Math.abs(e))}
      const R=[];for(const[d,u]of g.RAMPS.slice(0,3).concat(g.RAMPS.slice(-2)).map(r=>[r.d,r.u]))for(const k of[.5,3,7,12])R.push(+(test(d-k,u)??9).toFixed(3));return JSON.stringify({n,avg:sum/n,mx,bad:bad.slice(0,12),ramps:R,meshes:ms.length})}"""))
    J="""([n])=>{const g=__g,o=[];const V=g.p.p.constructor;for(let i=0;i<n;i++){g.frame(1/60);const p=g.p;if(p.air||p.rail||p.crash>0)continue;const G=p.look.gear;G.updateWorldMatrix(true,false);let w=9,wx=0;for(const[x,z]of[[0,-.72],[0,.72],[.13,0],[-.13,0],[0,0],[.12,.5],[-.12,-.5]]){const q=new V(x,0,z).applyMatrix4(G.matrixWorld),d=-q.z;const e=q.y-g.ground(d,q.x-(p.x-p.u),p.y);if(Math.abs(e)<1.5&&e<w){w=e;wx=z}}o.push([+w.toFixed(3),p.d|0,+p.lift.toFixed(2),+(p.p.y-p.y).toFixed(2)])}return o}"""
    for c in ((0,5) if not LV else (LV,)):
        pg.evaluate(f"__g.menu();__g.choose({c});__g.auto(true);__g.start()");pg.evaluate(STEP,[230,0]);A=[]
        while True:
            A+=pg.evaluate(J,[240]);
            if pg.evaluate("__g.st")!='run':break
        w=sorted(a[0] for a in A if a[0]<9);n=len(w);print('rider',c,'frames',n,'min %.3f p1 %.3f p5 %.3f median %.3f p95 %.3f'%(w[0],w[n//100],w[n//20],w[n//2],w[int(n*.95)]),'under -5cm: %.1f%%'%(100*sum(x<-.05 for x in w)/n));print([a for a in A if a[0]<-.12][:14])
