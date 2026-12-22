# ================= SOLID GROUND: ride exactly what is drawn =================
r("NAT=[],NB=new Map(),addN=(d,u,w,l,h,m)=>{const q=","NAT=[],NB=new Map(),addN=(d,u,w,l,h,m)=>{d=D0+Math.floor((d-D0)/2.5+.01)*2.5;const q=")
r("const wp=(d,u,y=0,o=V())","""/* the height field is sampled from the same triangles the terrain mesh uses */
const HC=[-760,-560,-420,-320,-250,-200,-170,-146,-126,-110,-97,-86,-77,-69,-62,-56,-51,-47,-43,-39.5,-36.5,-34,-31.5,-29,-26.5,-24,-21.5,-19,-16,-13,-9.5,-6,-3],HU=[...HC,0,...HC.slice().reverse().map(x=>-x)],HS=2.5,HN=Math.round((D1-D0)/HS),HM=HU.length,HF=new Float32Array((HN+1)*HM),HL=new Uint8Array(1522);
{for(let x=0,j=0;x<1522;x++){while(j<HM-2&&HU[j+1]<=x-760)j++;HL[x]=j}for(let i=0;i<=HN;i++){const d=D0+i*HS,b=baseY(d);for(let j=0;j<HM;j++)HF[i*HM+j]=terr(d,HU[j],b)}}
const hf=(d,u)=>{const y=(d-D0)/HS;if(y<0||y>=HN||u<=-760||u>=760)return terr(d,u);const i=y|0,fy=y-i;let j=HL[Math.floor(u+760)];while(j<HM-2&&HU[j+1]<=u)j++;const fx=(u-HU[j])/(HU[j+1]-HU[j]),k=i*HM+j,a=HF[k],b=HF[k+1],c=HF[k+HM],e=HF[k+HM+1];return fx+fy<=1?a+(b-a)*fx+(c-a)*fy:e+(c-e)*(1-fx)+(b-e)*(1-fy)};
const rampAt=(d,u)=>{for(const r of RAMPS)if(d<=r.d&&d>r.d-r.l&&Math.abs(u-r.u)<=r.w/2)return r;return null};
const rampY=(r,d,u)=>{const N=14,t=clamp((d-r.d+r.l)/r.l,0,1)*N,i=Math.min(N-1,t|0),f=t-i,E=(k,s)=>{const D=r.d-r.l+r.l*k/N;return hf(D,r.u+s*r.w/2)+r.h*Math.pow(k/N,1.75)+.06},x=(u-r.u)/r.w+.5;return lerp(lerp(E(i,-1),E(i,1),x),lerp(E(i+1,-1),E(i+1,1),x),f)};
const ground=(d,u,yr)=>{const r=rampAt(d,u);let g=hf(d,u);if(r)g=Math.max(g,rampY(r,d,u));if(yr!==undefined)for(const q of SHEDS)if(d>q.a&&d<q.b&&Math.abs(u-q.u)<q.w/2){const t=shedY(q,d);if(yr>t-1.6)g=Math.max(g,t)}return g};
const wp=(d,u,y=0,o=V())""")
i=s.index("const ground=(d,u,yr)=>{let g=terr(d,u)+rampAdd");j=s.index("\n",i);s=s[:i]+s[j+1:]
r("b=terr(d,u)-.4,y=ground(d,u-s*.02)+.06;","b=terr(d,u)-.4,y=rampY(r,r.d-r.l+r.l*i/N,u);")
i=s.index(" const cols=[-760");j=s.index("const us=",i);k=s.index(",st=2.5",j);s=s[:i]+" const us=HU"+s[k:]
r("P[k+1]=terr(d,us[j],b)","P[k+1]=HF[i*NC+j]")
# slope under the board, looking slightly ahead, never across a lip
i=s.index("  const e=1,gx=(terr(this.d,this.u+e)");j=s.index("cs=cxs(this.d);",i)
s=s[:i]+"""  const rp=!this.rail&&rampAt(this.d,this.u),gx=rp?(rampY(rp,this.d,rp.u+rp.w/2)-rampY(rp,this.d,rp.u-rp.w/2))/rp.w:(hf(this.d,this.u+1.2)-hf(this.d,this.u-1.2))/2.4;let gd;
  if(this.rail)gd=(this.rail.y(this.d+1)-this.rail.y(this.d-1))/2;else{const la=clamp(this.v*.035,.5,1.7),y0=ground(this.d,this.u,this.y),g0=(y0-ground(this.d-.7,this.u,this.y))/.7,g1=(ground(this.d+la,this.u,this.y)-y0)/la;gd=g1<g0-.7?g0:g1*.7+g0*.3}const """+s[j:]
r("this.y+.07-this.deep*.1","this.y+.03-this.deep*.05")
# never let the nose, tail or an edge go under the snow
i=s.index("P.position.set(-Math.sin(this.roll)*h,Math.cos(this.roll)*h,0)}}");e="P.position.set(-Math.sin(this.roll)*h,Math.cos(this.roll)*h,0)}"
s=s[:i]+e+"""
  {let up=0;if(!this.air&&!this.rail&&this.crash<=0){const k=this.c.s,L=this.c.board?.8:.86,Wd=this.c.board?.15:.19,a=this.look.P?this.look.P[16]:0,zr=this.look.P?this.look.P[17]:0,ca=Math.cos(a),sa=Math.sin(a);_q.copy(r.quaternion).multiply(P.quaternion);
    for(const[x,z]of BPT){_a.set(x*Wd*ca+z*L*sa,-.85+Math.sin(zr)*x*Wd,-x*Wd*sa+z*L*ca).multiplyScalar(k).applyQuaternion(_q);_b.copy(P.position).applyQuaternion(r.quaternion).add(_a).add(r.position);const D=-_b.z,rp2=rampAt(this.d,this.u),dd=rp2?Math.min(D,rp2.d-.01):D,g=ground(dd,_b.x-cx(dd),this.y);if(g-this.y<1.2)up=Math.max(up,g+.025-_b.y)}}
   this.lift=up>(this.lift||0)?lerp(this.lift||0,Math.min(up,.7),dt?.75:1):lerp(this.lift||0,up,ease(10,dt||1));r.position.y+=this.lift}
 }"""+s[i+len(e)+1:]
r("const me0=r=>r.me?25:0;","const BPT=[[0,-1],[0,1],[-1,-.6],[1,-.6],[-1,.6],[1,.6],[0,0]];\nconst me0=r=>r.me?25:0;")
r("(terr(player.d,player.u-1)-terr(player.d,player.u+1))*-.16","(hf(player.d,player.u-1)-hf(player.d,player.u+1))*-.16")

# ================= SPEED =================
# baked noise: one texture read instead of sixteen hashes, five times a pixel
r("const GL_N=`","""const nTex=(()=>{const N=512,F=64,d=new Uint8Array(N*N),oc=[1,2,4,8].map(k=>{const n=F*k,a=new Float32Array(n*n);for(let i=0;i<n*n;i++)a[i]=Math.random();return{n,a,k:k*F/N}});for(let y=0;y<N;y++)for(let x=0;x<N;x++){let v=0,w=.5;for(const o of oc){const X=x*o.k,Y=y*o.k,i=X|0,j=Y|0;let f=X-i,g=Y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);const n=o.n,i1=(i+1)%n,j1=(j+1)%n;v+=w*((o.a[j*n+i]*(1-f)+o.a[j*n+i1]*f)*(1-g)+(o.a[j1*n+i]*(1-f)+o.a[j1*n+i1]*f)*g);w*=.5}d[y*N+x]=v*255}const t=new T.DataTexture(d,N,N,T.RedFormat);t.wrapS=t.wrapT=T.RepeatWrapping;t.minFilter=T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.generateMipmaps=true;t.unpackAlignment=1;t.needsUpdate=true;return t})();U.nT={value:nTex};
const GL_N=`""")
i=s.index("const GL_N=`float h21");j=s.index("`;",i);old=s[i+len("const GL_N=`"):j]
k=old.index("float vn(");s=s[:i]+"const GL_O=`"+old+"`,GL_N=`"+old[:k]+"uniform sampler2D nT;float fbm(vec2 p){return texture2D(nT,p/64.).r;}`;"+s[j+2:]
s=s.replace("${GL_N}","${GL_O}")
r("{key:'terr',uniforms:{","{key:'terr',uniforms:{nT:U.nT,")
# trees
r("const n=v>-90&&v<190;","const n=v>-80&&v<NEAR;") if "const n=v>-90&&v<190;" in s else r("n=v>-90&&v<190;","n=v>-80&&v<NEAR;")
r("l.a.visible=n;","l.a.visible=n;for(const k of l.a.children)k.visible=v<NEAR*.5;")
r("const LOD=[];","const LOD=[],NEAR=touch?125:170,BUCK=[],WIDE=[];\n/* everything that never moves is filed by distance, so the far mountain costs nothing */\nfunction bucket(){const B=new Map(),bx=new T.Box3(),sp=new T.Sphere(),skip=new Set([...LOD.flatMap(l=>[l.a,l.b]),...GOND,...BEAM,...Object.values(FLOAT),...PICK.map(p=>p.o)]);S.updateMatrixWorld(true);for(const o of[...S.children]){if(skip.has(o)||o.isLight||!(o.isMesh||o.isGroup)||o.type=='Object3D')continue;if(o.isInstancedMesh&&o.boundingSphere)sp.copy(o.boundingSphere);else{bx.setFromObject(o);if(bx.isEmpty())continue;bx.getBoundingSphere(sp)}if(sp.radius>80||!isFinite(sp.radius)){if(isFinite(sp.radius)&&sp.radius<900)WIDE.push({o,d:-sp.center.z,r:Math.min(sp.radius,o.geometry?.attributes?.trk?40:sp.radius)});continue}const k=Math.floor(-sp.center.z/80);let g=B.get(k);if(!g){B.set(k,g=new T.Group());g.userData={d:k*80+40,r:0};BUCK.push(g)}g.userData.r=Math.max(g.userData.r,sp.radius);g.add(o)}for(const g of BUCK)S.add(g)}\n")
r("for(const l of LOD){","for(const g of BUCK){const v=g.userData.d-r.d,q=40+g.userData.r;g.visible=v>-30-q&&v<FARD+q}for(const w of WIDE){const v=w.d-r.d;w.o.visible=v>-60-w.r&&v<(w.o.isInstancedMesh?FARD:1150)+w.r;if(w.o.isInstancedMesh)for(const k of w.o.children)k.visible=v<230}for(const l of LOD){")
r("function buildPick","const FARD=touch?620:900;function buildPick")
r("buildDecor();buildPick();","buildDecor();buildPick();bucket();")
# riders
r("r.look.body.ink.visible=f<70;r.look.body.mesh.castShadow=f<45","const B_=r.look.body,ds=cam.position.distanceTo(r.p);B_.ink.visible=ds<(touch?26:42);B_.sh.visible=f<38;B_.level(r===player||ds<3?0:ds<15?1:2)")
r("const far=Math.abs((r.d||0)-player.d);this.body.ink.visible=far<55}else this.body.ink.visible=true;","}else{this.body.ink.visible=true}")
# start phones at a resolution they can hold, step down fast, and give it back if there is room
r("let px=Math.min(devicePixelRatio||1,2);","let px=Math.min(devicePixelRatio||1,touch?1.6:1.75);")
i=s.index(" if(raw>.0235&&raw<.3)slowN++");j=s.index("}}\n",i)+2
s=s[:i]+""" if(raw<.25){avg=lerp(avg,raw,.06);if(state!='menu'&&avg>.0195)slowN++;else slowN=Math.max(0,slowN-1)}
 if(slowN>32){slowN=0;avg=.0165;qual++;if(qual==1){px=Math.min(px,1.35);size()}else if(qual==2){sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null;bloom.enabled=false}else if(qual==3){px=Math.min(px,1.1);size()}else if(qual==4){px=Math.min(px,.9);size()}}}
"""+s[j+1:]
r("let last=0,slowN=0,okN=0;","let last=0,slowN=0,avg=.0165,qual=0,sdt=1/60;")
r("const dt=clamp(raw,.001,.05);frame(dt);comp.render(dt);","sdt=raw>.05||last==0?raw:lerp(sdt,raw,.25);const dt=clamp(sdt,.001,.05);frame(dt);comp.render(dt);")
# faces for the run are painted during the countdown, never mid air
r("function start(){","function start(){PRE.length=0;for(const e of new Set(['ouch','yell','snarl','laugh','joy','tongue','manic',LOOKS[player.c.id].sig]))PRE.push([player.look.body,e]);")
r("function frame(dt){now+=dt;","const PRE=[];function frame(dt){now+=dt;if(PRE.length&&state=='count'&&(preN=(preN+1)%5)==0){const[b,e]=PRE.pop();const t=b.paint(e);t&&R.initTexture(t)}")
r("let last=0,slowN=0,","let preN=0,last=0,slowN=0,")
r("const bl=on&&((t+c.s)%3.3)<.11;","const bl=hero&&((t+c.s)%3.3)<.11;")
# warm every material along the whole run while the loading screen is still up
r("await bar(97);R.compile(S,cam);","""await bar(94,'Waxing everything');comp.setPixelRatio(1);comp.setSize(48,48);{const ps=RP.scene,pc=RP.camera;RP.scene=S;RP.camera=cam;all.forEach(q=>{S.add(q.look.root);q.look.root.visible=true;for(const k of[1,2,0])q.look.body.level(k)});snowP.m.visible=fire.m.visible=true;for(const d of[20,500,1000,1650,2100,2500,2900,3350,3900]){player.d=d;mood(d);for(const g of BUCK)g.visible=Math.abs(g.userData.d-d)<420;for(const l of LOD){const v=l.d-d;l.a.visible=v>-80&&v<200;l.b.visible=v>150&&v<800}cam.position.set(cx(d),terr(d,0)+7,-d);cam.lookAt(cx(d+60),terr(d+60,0),-d-60);sun.position.copy(cam.position).addScaledVector(U.sunDir.value,170);sun.target.position.copy(cam.position);all.forEach(q=>q.look.root.position.set(cx(d),terr(d,0),-d-8));comp.render(.016);await wait()}all.forEach(q=>S.remove(q.look.root));RP.scene=ps;RP.camera=pc}size();menu();frame(.016);comp.render(.016);await bar(99);""")

r("if(state=='menu'){r.mode='idle';","if(state=='menu'){r.look.body.level(0);r.mode='idle';")
r("player.d-r.d>25)r.look.root.visible=false","player.d-r.d>(state=='run'?6.5:25))r.look.root.visible=false")
# ================= RIDING BACKWARDS =================
# boards stay reversed, the rider opens up to face downhill: the pose is the mirror image of the normal one
r("const c=this.c,hero=r.mode=='idle',b=c.board,S0=hero?0:b?-PI/2:0;","""const c=this.c,hero=r.mode=='idle',b=c.board,S0=hero?0:b?-PI/2:0;
  {const odd=Math.abs(Math.round((r.spin||0)/PI))%2,busy=r.air&&Math.abs(r.ws||0)>2.5&&!(r.prep>.35);if(!busy)this.swT=(r.sw?1:0)^odd;const no=hero||!b||r.crash>0||(r.air&&r.grab);this.sww=hero?0:lerp(this.sww||0,no?0:this.swT||0,ease(r.air?11:8,dt))}
  const W=this.sww<.001?0:this.sww,Wm=1-2*W;if(W){const o=r;r=Object.create(o);for(const q of['steer','edge','hipT','shT','armT','ws'])r[q]=(o[q]||0)*Wm}""")
r("const N=[...hip,fwd,sd,tw,...hL,...hR,...gp,...gr,...fL,...fR,bp,at];","const N=[...hip,fwd,sd,tw,...hL,...hR,...gp,...gr,...fL,...fR,bp,at];if(W){const M=N.slice();for(const i of[2,4,5,14,15,16])M[i]=-N[i];for(let i=0;i<3;i++){const z=i==2?-1:1;M[6+i]=N[9+i]*z;M[9+i]=N[6+i]*z}for(let i=0;i<18;i++)N[i]=lerp(N[i],M[i],W)}")
r("  const hO={L:{},R:{}},gm=G.matrix","  if(W){hd.yaw=lerp(hd.yaw,-PI-hd.yaw,W);hd.roll*=Wm}if(!b&&r.rv)hd.yaw-=clamp(r.rv,-1,1);\n  const hO={L:{},R:{}},gm=G.matrix")
r("const k=(r.hipT||0)>0?'L':'R';hO[k]={d:V(s*.5,-.55,.5),p:V(-s*.1,-.9,.25),g:.02,t:0}","const m=W>.5?-1:1,k=(r.hipT||0)*m>0?'L':'R';hO[k]={d:V(s*.5,-.55,.5*m),p:V(-s*.1,-.9,.25*m),g:.02,t:0}")
r("S0*lerp(.84,.66,this.gd)+P[5]","lerp(S0*lerp(.84,.66,this.gd),-PI-S0*lerp(.84,.66,this.gd),W)+P[5]")
r("twist:hero?.06:b?lerp(.18,.46,this.gd):0","twist:hero?.06:b?lerp(.18,.46,this.gd)*Wm:0")
r("hero?0:clamp((r.v||0)*.0032,0,.17)+Math.sin(t*17)*.008)","hero?0:(clamp((r.v||0)*.0032,0,.17)+Math.sin(t*17)*.008)*Wm)")
# skis: a quick slide round to face forward again
r("this.spin+(this.sw?PI:0)*(this.crash>0?0:1)*(this.air||this.rail||1?1:0)","this.spin+(this.rv||0)+(this.sw?PI:0)")
r(" place(dt){const r=this.look.root;"," place(dt){const r=this.look.root;if(Math.abs(this.ws)>1)this.lw=Math.sign(this.ws);if(!this.c.board&&this.sw&&!this.air&&!this.rail&&this.crash<=0){this.sw=0;this.rv0=-PI*(this.lw||1);this.rvT=0;this.rv=this.rv0}else if(this.rv){this.rvT+=dt;this.rv=this.rvT>.62?0:this.rv0*(1-ss(.06,.62,this.rvT));if(this.crash>0)this.rv=0}")
r("wipe(){this.air=false;","wipe(){if(this.sw){this.sw=0;this.spin+=PI}this.rv=0;this.air=false;")
