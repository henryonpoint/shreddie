exec(open('/home/claude/v2/mig2.py').read().rsplit("open('/home/claude/v2/index.html','w')",1)[0])
# ================= MOUNTAIN: natural jumps, shortcuts, snow sheds =================
r("function terr(d,u,b0){","""/* shortcuts: a faster ice chute on the shoulder of the mountain that ends in a cornice drop */
const SHORTS=[{a:845,b:1215,s:-1,h:10,n:'GOAT PATH'},{a:2165,b:2405,s:1,h:11,n:'ICE PIPE'},{a:3110,b:3270,s:-1,h:9,n:'BACK ALLEY'}];
const shU=(q,d)=>{const t=ss(q.a,q.a+75,d),e=ss(q.b-85,q.b-6,d);return q.s*lerp(halfW(d)+3+17*t,halfW(d)-7,e)};
const inShort=(d,u,m=10)=>SHORTS.find(q=>d>q.a-6&&d<q.b+4&&Math.abs(u-shU(q,d))<m);
/* natural features: wind lips and drifts, filled in below once the ramps and rails are known */
const NAT=[],NB=new Map(),addN=(d,u,w,l,h,m)=>{const q={d,u,w,l,h,m};NAT.push(q);for(let k=Math.floor((d-l)/40);k<=Math.floor((d+6)/40);k++)(NB.get(k)||NB.set(k,[]).get(k)).push(q)};
/* snow sheds: avalanche galleries you can ride under or over */
const SHEDS=[{a:560,b:704,u:16,w:13,h:6.4},{a:3448,b:3606,u:-16,w:13,h:6.4}];
const prof=(q,d)=>{const i=clamp(d-q.a+2,0,q.pr.length-1.001),k=i|0;return lerp(q.pr[k],q.pr[k+1],i-k)};const shedY=(q,d)=>prof(q,d)+q.h;
function terr(d,u,b0){""")
i=s.index("  return y}\n/* kickers");s=s[:i]+"""  if(a>10)for(const q of SHORTS)if(u*q.s>0&&d>q.a&&d<q.b+4){const U0=shU(q,d),k=(1-ss(6.5,13,Math.abs(u-U0)))*ss(q.a,q.a+22,d)*(1-ss(q.b,q.b+4,d));if(k>0)y=lerp(y,by+.6+q.h*ss(q.a+4,q.a+80,d)+.045*(u-U0)**2,k)}
  const L=NB.get(Math.floor(d/40));if(L)for(const q of L){const t=(d-q.d+q.l)/q.l;if(t<=0)continue;const f=1-ss(q.w*.5,q.w*.5+(q.m?2:5),Math.abs(u-q.u));if(f<=0)continue;y+=f*(t<1?q.h*Math.pow(t,q.m?1.25:1.7):q.h*(1-ss(0,q.m?1.2:3.6,d-q.d)))}
"""+s[i:]
r("[500,0],[500,-17]","[500,0],[500,17],[500,-17]");r("[3625,0],[3625,17]]","[3640,0],[3640,17]]")
r("const barr=(d,s)=>d>60","const barr=(d,s)=>!SHORTS.some(q=>q.s==s&&d>q.a-20&&d<q.b+20)&&d>60")
r("const ground=(d,u)=>terr(d,u)+rampAdd(d,u);","const ground=(d,u,yr)=>{let g=terr(d,u)+rampAdd(d,u);if(yr!==undefined)for(const q of SHEDS)if(d>q.a&&d<q.b&&Math.abs(u-q.u)<q.w/2){const t=shedY(q,d);if(yr>t-1.6)g=Math.max(g,t)}return g};")
r("[610,16,690,16,0]","[600,13.5,692,18.5,0,1]");r("[3470,-16,3550,-16,0]","[3478,-18.5,3592,-13.5,0,1]")
r(".map(([a,ua,b,ub,h])=>({a,b,ua,ub,h,",".map(([a,ua,b,ub,h,top])=>({a,b,ua,ub,h,top,")
r("y(d){return terr(d,this.u(d))+1.05+","y(d){return(this.top?shedY(this.top==1&&d<2000?SHEDS[0]:SHEDS[1],d):prof(this,d))+.95+")
r("const wp=(d,u,y=0,o=V())","""SHEDS.forEach(q=>{q.pr=[];for(let d=q.a-2;d<=q.b+3;d++)q.pr.push(terr(d,q.u))});RAILS.forEach(r=>{r.pr=[];for(let d=r.a-2;d<=r.b+3;d++)r.pr.push(terr(d,r.u(d)))});SHEDS.forEach(q=>addN(q.a+.5,q.u,q.w,30,q.h,1));RAILS.forEach(r=>{if(!r.top)addN(r.a+.6,r.ua,2.6,7,.92,1)});
{let sd=11;const rn=()=>(sd=sd*16807%2147483647)/2147483647;for(let d=140;d<LEN-90;d+=33){const u=(rn()*2-1)*(halfW(d)-5),l=13+rn()*9,h=l*(.2+rn()*.05),w=9+rn()*8;
 if(RAMPS.some(q=>d+4>q.d-q.l-26&&d-l<q.d+14&&Math.abs(u-q.u)<q.w/2+w/2+2)||RAILS.some(q=>d+22>q.a&&d-l<q.b&&Math.abs(u-q.u(clamp(d,q.a,q.b)))<w/2+5)||SHEDS.some(q=>d>q.a-40&&d-l<q.b+4&&Math.abs(u-q.u)<q.w/2+w/2+3)||(d>1835&&d<2015))continue;addN(d,u,w,l,h)}}
const wp=(d,u,y=0,o=V())""")
r("const near=(d,u,r=6)=>","const near=(d,u,r=6)=>NAT.some(q=>d>q.d-q.l-12&&d<q.d+6&&Math.abs(u-q.u)<q.w/2+r*.5)||!!inShort(d,u,11+r*.3)||SHEDS.some(q=>d>q.a-40&&d<q.b+16&&Math.abs(u-q.u)<q.w/2+r)||")
# keep decor out of the chutes
r("if(z<.36||(d>1700&&d<2100))continue;","if(z<.36||(d>1700&&d<2100)||inShort(d,u,12))continue;")
r("k=rr(.7,3.6);rk[i%3].push","k=rr(.7,3.6);if(inShort(d,u,14))continue;rk[i%3].push")
r("k=rr(.8,4.6);cr.push","k=rr(.8,4.6);if(inShort(d,u,13))continue;cr.push")
r("for(const d of[1500,2215,2560,2700])","for(const d of[1500,2560,2700])")
r("u=s*(halfW(dd)+rr(3.5,9));CROWD.push","u=s*(halfW(dd)+rr(3.5,9));if(inShort(dd,u,11)||SHEDS.some(q=>dd>q.a-34&&dd<q.b&&u*q.u>0&&Math.abs(u-q.u)<10))continue;CROWD.push")
r("for(let d=2905;d<LEN+240;d+=21)for(const s of[-1,1]){if(rnd()<.12)continue;","for(let d=2905;d<LEN+240;d+=21)for(const s of[-1,1]){if(rnd()<.12||SHORTS.some(q=>q.s==s&&d>q.a-14&&d<q.b+14))continue;")
r("put(2130,1);put(2790,-1);inst(PG.grandstand","put(2790,-1);inst(PG.grandstand")
r("bb.forEach(([d,s,t],i)=>{const u=s*(halfW(d)+9)","bb.forEach(([d,s,t],i)=>{if(SHORTS.some(q=>q.s==s&&d>q.a-12&&d<q.b+12))s=-s;const u=s*(halfW(d)+9)")
# shed and shortcut art
r(" /* cable cars */",""" /* snow sheds */
 SHEDS.forEach((q,k)=>{const P=[],T0=[],n=Math.round((q.b-q.a)/6),bx=(w,h,l,x,y,z,ry,c)=>{const g=new T.BoxGeometry(w,h,l);g.rotateY(ry);g.translate(x,y,z);return tint(g,c)};for(let i=0;i<=n;i++){const d=q.a+i*6,y=shedY(q,d),ry=-Math.atan(cxs(d));for(const s of[-1,1]){const p=wp(d,q.u+s*(q.w/2-.5),y);P.push(bx(.7,q.h+2.4,.7,p.x,y-q.h/2-1.4,p.z,ry,'#6b4128'),bx(1.1,.6,1.1,p.x,y-q.h+.2,p.z,ry,'#8d97ad'))}const c=wp(d,q.u,y);P.push(bx(q.w+.6,.55,.55,c.x,y-.75,c.z,ry,'#7d4d30'))}
  const st=[],uv=[],ix=[],m=Math.round((q.b-q.a)/2.5);for(let i=0;i<=m;i++){const d=lerp(q.a-.4,q.b,i/m),y=shedY(q,d);[[-.5,-.45],[-.52,.02],[-.3,.1],[0,.12],[.3,.1],[.52,.02],[.5,-.45]].forEach(([a,h])=>{const p=wp(d,q.u+a*(q.w+.8),y+h-.06);st.push(p.x,p.y,p.z)});if(i<m)for(let j=0;j<6;j++){const a=i*7+j;ix.push(a,a+1,a+7,a+1,a+8,a+7)}}ix.push(...[0,1,2,3,4,5].flatMap(j=>[m*7,m*7+j+1,m*7+j].map(x=>x)));let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(st,3));g.setIndex(ix);g=g.toNonIndexed();g.computeVertexNormals();const rf=inked(new T.Mesh(g,std({color:'#c3d6f2',side:T.DoubleSide})));rf.receiveShadow=rf.castShadow=true;S.add(rf);
  const wd=inked(new T.Mesh(mergeGeometries(P),std({vertexColors:true})));wd.castShadow=wd.receiveShadow=true;S.add(wd);for(let d=q.a;d<q.b;d+=16)glow(d,q.u,9,NEON[k*3])});
 /* shortcut markers: slalom poles and a hand painted arrow */
 SHORTS.forEach((q,k)=>{const P=[],c=['#ff5a1f','#19e3ff','#ff2e88'][k];for(let d=q.a+16;d<q.b-10;d+=13)for(const s of[-1,1]){const u=shU(q,d)+s*7.4,p=wp(d,u,terr(d,u));P.push(tint(mv(new T.CylinderGeometry(.07,.07,2.4,6),p.x,p.y+1,p.z),s<0?c:'#ffd21a'),tint(mv(new T.BoxGeometry(.9,.5,.06),p.x-.45*s,p.y+1.9,p.z),s<0?c:'#ffd21a'));glow(d,u,5,c)}const pm=inked(new T.Mesh(mergeGeometries(P),std({vertexColors:true,emissive:c,emissiveIntensity:.08})));pm.castShadow=true;S.add(pm);
  const tx=tex(1024,360,(x,w,h)=>{x.fillStyle='#5b3520';x.fillRect(0,0,w,h);for(let i=0;i<5;i++){x.fillStyle=i%2?'#70442a':'#653c25';x.fillRect(0,i*72,w,68)}x.fillStyle=c;x.beginPath();const f=q.s>0?1:-1,X=v=>f>0?v:w-v;x.moveTo(X(30),230);x.lineTo(X(700),230);x.lineTo(X(700),190);x.lineTo(X(980),275);x.lineTo(X(700),350);x.lineTo(X(700),312);x.lineTo(X(30),312);x.fill();x.font='italic 900 150px Kanit,sans-serif';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=26;x.strokeStyle='#0b0a1e';x.strokeText(q.n,w/2,110);x.fillStyle='#fff';x.fillText(q.n,w/2,110)}),e=std({color:'#6b4128'}),fm=std({map:tx,emissive:0xffffff,emissiveMap:tx,emissiveIntensity:q.a>2800?.9:.12});for(const dd of[-62,-4]){const d=q.a+dd,u=q.s*(halfW(d)+(dd<-9?5:-9.5)),g=new T.Group();if(dd>-9)g.position.y=0;const p=wp(d,u,terr(d,u));g.position.copy(p);g.rotation.y=-Math.atan(cxs(d))-q.s*.25;const m=inked(new T.Mesh(new T.BoxGeometry(8.6,3,.35),[e,e,e,e,fm,e]));m.position.y=6.2;m.castShadow=true;g.add(m);for(const s of[-3.4,3.4]){const l=inked(new T.Mesh(new T.CylinderGeometry(.17,.2,9,7),e));l.position.set(s,2.4,-.35);l.castShadow=true;g.add(l)}S.add(g)}});
 /* cable cars */""")
# terrain colouring: lips get a painted edge and the chutes read as blue ice
r("else if(d>70)Pa[k+1]","else if(d>70)Pa[k+1]")
r("const m=comic(new T.MeshLambertMaterial({}),{key:'terr'","""const Ic=new Float32Array((NR+1)*NC);for(const q of SHORTS)for(let i=((q.a-D0)/st)|0;i<=((q.b-D0)/st+2)|0;i++)for(let j=0;j<NC;j++){const d=D0+i*st;Ic[i*NC+j]=Math.max(Ic[i*NC+j],(1-ss(4.5,7.5,Math.abs(us[j]-shU(q,d))))*ss(q.a-4,q.a+14,d)*(1-ss(q.b,q.b+3,d)))}
 for(const q of NAT)if(!q.m)for(let i=((q.d-9-D0)/st)|0;i<=((q.d+1-D0)/st)|0;i++)for(let j=0;j<NC;j++){const d=D0+i*st,u=Math.abs(us[j]-q.u);if(u<q.w/2+1)Pa[(i*NC+j)*2]=Math.max(Pa[(i*NC+j)*2],ss(-9,-2,d-q.d)*.62)}
 const m=comic(new T.MeshLambertMaterial({}),{key:'terr'""")
r("vpars:'attribute vec3 gl0,color;attribute vec2 trk,pa;","vpars:'attribute vec3 gl0,color;attribute vec2 trk,pa;attribute float ic;varying float vI;")
r("vert:'vG=gl0;","vert:'vI=ic;vG=gl0;")
r("varying vec3 vG,vW,vZ;varying vec2 vT,vP;float rockK;","varying float vI;varying vec3 vG,vW,vZ;varying vec2 vT,vP;float rockK;")
r("['pa',Pa,2]]","['pa',Pa,2],['ic',Ic,1]]")
r("diffuseColor.rgb=mix(snow,rk*.95,rockK);","{float iv=band(vI+(n1-.5)*.5,.5,.03);vec3 icc=mix(vec3(.36,.72,.98),vec3(.72,.94,1.),band(fbm(vec2(vT.x*.9,dd*.09)+7.),.5,.03));icc=mix(icc,vec3(.95,1.,1.),band(sin(dd*.42+abs(fract(vT.x*.08)-.5)*9.),.86,.05)*.55);snow=mix(snow,icc*mix(.85,1.,ik),iv);rockK*=1.;e-=iv*1.5;rockK=band(e,.5,.03);tSpec=iv*.7;}diffuseColor.rgb=mix(snow,rk*.95,rockK);")
r("float e=vZ.x+(n1-.5)*.75","float e=vZ.x+(n1-.5)*.75")
# ================= RIDER PHYSICS =================
r("get slopeV(){const e=1.2,cu=this.u;return(ground(this.d+e,cu)-ground(this.d-e,cu))/(2*e)}","get slopeV(){const e=1.2,cu=this.u;return(ground(this.d+e,cu,this.y)-ground(this.d-e,cu,this.y))/(2*e)}")
r("rly:0,inv:0,","rly:0,inv:0,sketch:0,prep:0,cork:0,deep:0,ro:0,rx:0,ry2:0,style:0,styles:null,press:0,chute:null,")
r("this.squash=Math.max(0,this.squash-dt*3.4);","this.squash=Math.max(0,this.squash-dt*3.4);this.sketch=Math.max(0,this.sketch-dt);this.prep=0;")
# rails: glide on, change style, tip in, pop off
i=s.index("  if(this.rail){const r=this.rail;");j=s.index("  else if(!this.air){",i)
s=s[:i]+"""  if(this.rail){const r=this.rail;this.v=lerp(this.v,this.boosting?60:Math.max(47,Math.min(this.v,54)),ease(1.2,dt));this.d+=this.v*Math.cos(th)*dt;this.railT+=dt;this.ro=Math.max(0,this.ro-dt*6);const k=this.ro*this.ro*(3-2*this.ro);this.u=r.u(this.d)+this.rx*k;this.x=cx(this.d)+this.u;const y=r.y(Math.min(this.d,r.b))+this.ry2*k,yr=r.y(Math.min(this.d+1,r.b))-r.y(Math.min(this.d,r.b)-.001);this.rly=yr*this.v;this.y=y;this.H=th;
   /* stick picks the grind: sideways slides, forward and back presses */
   const st=Math.abs(I.x)>.45&&Math.abs(I.x)>=Math.abs(I.y)?(I.x>0?1:2):I.y>.45?3:I.y<-.45?4:this.railT<.25?this.style:this.style;if(st!=this.style&&this.railT>.12){this.style=st;if(!this.styles.has(st)){this.pot+=500;if(this.me)snd.clank()}}this.styles.add(this.style);
   const sp0=[0,-PI/2,PI/2,0,0][this.style];this.spin=lerp(this.spin,sp0,ease(9,dt));this.press=lerp(this.press,[0,0,0,-.34,.34][this.style],ease(8,dt));this.flip=this.press;this.pot+=(1300+this.styles.size*350)*dt;this.ct=1.6;
   if(I.jump)this.charge=Math.min(1,this.charge+dt*2);if(jr||this.d>=r.b){if(this.railT>.22){this.addT([...this.styles].map(q=>GRIND[q]).join(' to ')+' '+Math.round(this.railT*this.v*3)+' ft',300+this.railT*900+this.styles.size*350)}const s=this.spin,v=clamp(this.rly,-.34*this.v,8);this.launch(v+(jr?9.5+5.5*this.charge*c.po:3.6));this.H=th+I.x*.2;this.spin=s;this.ws=I.x*-3;this.flip=0;this.lastG=this.d;this.railCd=.35;this.charge=0;this.press=0;if(this.me)snd.pop(.5)}}
"""+s[j:]
r("getOn(r){this.rail=r;this.air=false;this.railT=0;this.flip=0;this.ws=this.wf=0;this.railS=Math.random()<.5?PI/2:-PI/2;this.charge=0;","getOn(r,I){this.rail=r;this.air=false;this.railT=0;this.flip=0;this.ws=this.wf=0;this.charge=0;this.ro=1;this.rx=this.u-r.u(this.d);this.ry2=this.y-r.y(this.d);this.press=0;this.styles=new Set();this.style=Math.abs(I?.x||0)>.35?(I.x>0?1:2):(I?.y||0)>.45?3:(I?.y||0)<-.45?4:this.me?0:1+(Math.random()*2|0);this.pmul=this.pmul||1;")
r("const GRABS=[","const GRIND=['Straight Razor','Cheese Grater','Butter Knife','Nosebleed','Tailgate Party'];\nconst GRABS=[")
r("this.railCd","this.railCd") 
r("this.inv=Math.max(0,this.inv-dt);","this.inv=Math.max(0,this.inv-dt);this.railCd=Math.max(0,(this.railCd||0)-dt);")
# ground: chute, powder, pumping
r("const w=halfW(this.d),ov=Math.abs(this.u)-w;if(ov>0)H-=","const w=halfW(this.d),q0=inShort(this.d,this.u,10);let ov=Math.abs(this.u)-w;this.chute=q0||null;if(q0){H-=(this.u-shU(q0,this.d))*.05*dt*6;const e=1.5;H+=((shU(q0,this.d+e)-shU(q0,this.d-e))/(2*e))*dt*2.2;ov=0}this.deep=!q0&&!rampAdd(this.d,this.u)?ss(-3.5,1.5,ov)*(1-ss(7,10,ov)):0;if(ov>0)H-=")
r("-Math.abs(this.steer)*2.5+(sl-.3)*13;","-Math.abs(this.steer)*2.5+(sl-.3)*13+(this.chute?15:0)-(this.boosting?0:this.deep*6);if(I.jump&&this.absorb>.05)this.v+=dt*9;")
s=s.replace("const gy=ground(this.d,this.u),sv=(gy-this.y)/dt;","let gy=ground(this.d,this.u,this.y),sv=(gy-this.y)/dt;if(gy-this.y>1.9+this.v*dt*1.2){/* side of a kicker or a shed post: glance off */this.x=ox;this.u=this.x-cx(this.d);gy=ground(this.d,this.u,this.y);if(gy-this.y>1.9+this.v*dt*1.2){this.u=od;this.u=ox-cx(this.d);this.y=gy}sv=clamp((gy-this.y)/dt,-60,.5*this.v)}")
r("this.u=od;this.u=ox-cx(this.d);","")
r("const o=Math.abs(this.u)-halfW(this.d);if(o>2)","const o=Math.abs(this.u)-halfW(this.d);if(o>2&&!this.chute)")
r("else if(this.crash<=0&&this.v>24&&Math.abs(this.u)-halfW(this.d)>8.6","else if(this.crash<=0&&!this.chute&&this.v>24&&Math.abs(this.u)-halfW(this.d)>8.6")
r("for(const r of RAILS)if(this.d>r.a&&od<=r.a+3&&Math.abs(this.u-r.u(this.d))<1.6){this.getOn(r);break}","if(!this.railCd)for(const r of RAILS)if(this.d>r.a-.6&&od<=r.a+2.5&&Math.abs(this.u-r.u(this.d))<2.1&&Math.abs(this.y-r.y(this.d))<2.4){this.getOn(r,I);break}")
r("this.launch(this.lag+(this.charge>.1?this.charge*4:0));this.y+=0;","this.launch(this.lag+(this.charge>.1?this.charge*6*c.po:0));if(this.charge>.1)this.charge=0;")
# air: inertia, cork, magnetised rails, landing prep
r("this.vy-=GRAV*dt;this.y+=this.vy*dt;const gy=ground(this.d,this.u),hgt","this.vy-=GRAV*dt;this.y+=this.vy*dt;if(this.vy<4&&!this.railCd)for(const r of RAILS)if(this.d>r.a-22&&this.d<r.b-6){const du=r.u(this.d)-this.u,h=this.y-r.y(clamp(this.d,r.a,r.b));if(Math.abs(du)<4.2&&h>-.6&&h<7&&Math.abs(I.x)<.9){this.x+=clamp(du*3.2,-7,7)*dt;this.u=this.x-cx(this.d)}}\n   const gy=ground(this.d,this.u,this.y),hgt")
r("this.tl=tl;","this.tl=tl;this.prep=this.airT>.35?1-ss(.08,.42,tl):0;")
r("if(Math.abs(I.y)>.3)this.wf+=(-I.y*6.4*sp*gk-this.wf)*ease(6,dt);","const fe=Math.abs(this.flip-Math.round(this.flip/TAU)*TAU),save=tl<.34&&fe<1.15,tk=1+.18*ss(.15,.5,this.airT)*(this.grab?0:1);if(Math.abs(I.y)>.3&&!save)this.wf+=(-I.y*6.4*sp*gk*tk-this.wf)*ease(this.airT<.25?4:7,dt);")
r("if(Math.abs(I.x)>.3)this.ws+=(-I.x*9*sp*gk-this.ws)*ease(6,dt);","const se=Math.abs(this.spin-Math.round(this.spin/PI)*PI),sv2=tl<.26&&se<.8;if(Math.abs(I.x)>.3&&!sv2)this.ws+=(-I.x*9*sp*gk*tk-this.ws)*ease(this.airT<.25?4:7,dt);")
r("this.flip+=this.wf*dt;this.spin+=this.ws*dt;","this.flip+=this.wf*dt;this.spin+=this.ws*dt;this.cork=lerp(this.cork,Math.abs(this.wf)>2.5?clamp(this.ws*.075,-.62,.62):0,ease(2.2,dt));")
r("if(this.vy<3||hgt<3)for(const r of RAILS)if(this.d>r.a-1&&this.d<r.b-4&&Math.abs(this.u-r.u(this.d))<2&&this.y-r.y(this.d)<.9&&this.y-r.y(this.d)>-1.3&&","if(!this.railCd&&(this.vy<3||hgt<3))for(const r of RAILS)if(this.d>r.a-1&&this.d<r.b-4&&Math.abs(this.u-r.u(this.d))<2.3&&this.y-r.y(this.d)<.7&&this.y-r.y(this.d)>-1.5&&")
r("if(this.crash<=0){this.getOn(r)}return","if(this.crash<=0){this.getOn(r,I)}return")
r("this.lag=(ground(this.d+.8,this.u)-gy)/.8*this.v*.9;this.land(false,rel)","{const sl=(ground(this.d+.8,this.u,this.y)-gy)/.8;this.lag=sl*this.v*.9;this.land(false,this.vy-sl*this.v)}")
r("const pf=wf<.3&&wsp<.35&&!this.grab;this.grab=null;","const pf=wf<.3&&wsp<.35&&!this.grab;this.grab=null;if(!onRail){if(wf>.5||wsp>.6){this.sketch=.7;this.v*=.9}if(rel>-13&&this.airT>.7)this.v+=3;else if(rel<-26)this.v*=.93}")
r("const w=halfW(this.d)+12.5;if(Math.abs(this.u)>w)","const q=inShort(this.d,this.u,16);const w=q&&this.u*q.s>0?Math.max(halfW(this.d)+12.5,Math.abs(shU(q,this.d))+9):halfW(this.d)+12.5;if(Math.abs(this.u)>w)")
r("(ground(this.d+.7,this.u)-ground(this.d-.7,this.u))/1.4","(ground(this.d+.7,this.u,this.y)-ground(this.d-.7,this.u,this.y))/1.4")
r("this.p.set(this.x,this.y+.07,-this.d)","this.p.set(this.x,this.y+.07-this.deep*.1,-this.d)")
r("P.quaternion.setFromAxisAngle(_b.set(1,0,0),this.flip)","P.quaternion.setFromAxisAngle(_b.set(Math.cos(this.cork),0,Math.sin(this.cork)),this.flip)")
r("this.air||this.rail?0:-this.steer*.82*clamp(this.v/34,0,1)","this.air?0:this.rail?Math.sin(now*4.2)*.07-I0.x*.1*(this.me?1:0):-this.steer*.82*clamp(this.v/34,0,1)")
r("const K={},I={","const K={},I={") 
r("let snowP,fire;","const I0={x:0};let snowP,fire;")
r("function read(){","function read(){queueMicrotask?.(()=>{I0.x=I.x});")
# rivals sometimes take the shortcut
r("const l=RAILS.find(q=>q.a>r.d&&q.a<r.d+70);if(l&&(o.n*10+l.a|0)%2)u=l.u(l.a)}","const l=RAILS.find(q=>!q.top&&q.a>r.d&&q.a<r.d+70);if(l&&(o.n*10+l.a|0)%2)u=l.u(l.a)}\n {const q=SHORTS.find(q=>r.d>q.a-70&&r.d<q.b-4);if(q&&(q.s>0?o.n>.6:o.n<.4)&&!r.air){u=shU(q,Math.max(r.d+14,q.a+4));n.jump=false}}")
# ================= TRICK POSES =================
r("else if(r.air&&!r.grab){hip=[0,.66,0];fwd=.45;gp=[0,.04,0];","else if(r.air&&!r.grab){const pp=r.prep||0,up=clamp((r.vy||0)*.03,-.1,.16);hip=[0,lerp(.66-up*.5,.84,pp),0];fwd=lerp(.45,.3,pp);gp=[0,lerp(.07,0,pp),0];")
r("if(Math.abs(f)>.4){hip[1]=.56;fwd=.8}gr=[f*.12,0,w*.12]}","if(Math.abs(f)>.4){const a=Math.abs(f)*(1-pp);hip[1]=lerp(hip[1],.5,a);fwd=lerp(fwd,f>0?.72:1.02,a);const kn=.42;hL=hL.map((v,i)=>lerp(v,B(-.3,kn+.34,-.42)[i],a*.85));hR=hR.map((v,i)=>lerp(v,B(.3,kn+.34,-.42)[i],a*.85))}\n   if(Math.abs(w)>.35){const a=Math.abs(w)*(1-pp)*(1-Math.abs(f)*.6),q=B(-.24,.98,-.36),z=B(.26,.92,-.3);hL=hL.map((v,i)=>lerp(v,q[i],a*.8));hR=hR.map((v,i)=>lerp(v,z[i],a*.8))}tw=w*.42;sd=w*.14;gr=[f*.1,-w*.12,w*.1];if(pp>0){hL=hL.map((v,i)=>lerp(v,B(-.66,1.02,-.12)[i],pp));hR=hR.map((v,i)=>lerp(v,B(.66,1.02,-.12)[i],pp))}k=lerp(11,16,pp)}")
i=s.index("else if(r.air&&r.grab&&!sig){const n=r.grab.i;");j=s.index("  else if(sig){const n=r.grab.i;",i)
s=s[:i]+"""else if(r.air&&r.grab&&!sig){const n=r.grab.i,w=clamp((r.ws||0)/8,-1,1),tv=ss(.25,.8,r.grab.t),m=1+tv*.55;hip=[0,.6,0];fwd=1.0;gp=[0,.13,0];tw=w*.2;
   /* free hand goes high and back, the held edge gets tweaked the longer you hold it */
   if(n==0){hL=B(-.5,1.55,.22);gr=[.1*m,.12*tv,.3*m];hip[0]=-.05}
   if(n==1){hR=B(.5,1.5,.28);gr=[-.08,-.2*tv,-.42*m];sd=-.16;fwd=.9}
   if(n==2){hL=B(-.5,1.45,-.35);gr=[.36*m,0,.06];hip[2]=.17;gp[1]=.18}
   if(n==3){hR=B(.52,1.45,.4);gr=[-.36*m,0,-.06];hip[2]=-.17;gp[1]=.18}
   if(n==4){gr=[0,0,.18*m];fwd=1.16;hip[1]=.56}
   if(n==5){hL=B(-.55,1.55,.2);gr=[.1,(b?.75:.45)*m*.8,.24*m];sd=.24}hL=hL||[0,1,0];hR=hR||[0,1,0];k=15}
"""+s[j:]
i=s.index("  else if(r.rail){hip=[0,.7,0];");j=s.index("  else{const ch=r.charge||0",i)
s=s[:i]+"""  else if(r.rail){const y=r.style||0,q=Math.sin(t*4.2)*.1,q2=Math.sin(t*9.3)*.05,pr=(r.press||0)/.34,ch=r.charge||0;hip=[y==1?-.07:y==2?.07:0,.74-ch*.2+q2*.3,pr*.16];fwd=.42+(y==1||y==2?.16:0)+ch*.3;tw=y==1?.35:y==2?-.35:0;sd=q*.5;hL=B(-.66,1.12+q+pr*.2,-.1+q2);hR=B(.66,1.12-q-pr*.2,.02-q2);k=12}
"""+s[j:]
# landing windmill, powder stance
r("  if(!hero){if(sig){const m=v=>","  if(r.sketch>0&&!r.air&&r.mode!='win'){const a=ss(0,.3,r.sketch),f=t*19;hL=hL.map((v,i)=>lerp(v,B(-.55,1.15+Math.sin(f)*.45,Math.cos(f)*.45)[i],a));hR=hR.map((v,i)=>lerp(v,B(.55,1.15-Math.sin(f)*.45,-Math.cos(f)*.45)[i],a));fwd+=Math.sin(f)*.2*a}\n  if(r.deep>.2&&!r.air&&!r.rail){fwd-=.2*r.deep;hip[2]+=.1*r.deep}\n  if(!hero){if(sig){const m=v=>")
# hands lock to the real edge of the tilted board
r("   for(const[S_,v]of[['L',hLw],['R',hRw]])if(hO[S_].d){v.addScaledVector","   const e_=b?.15:.2,GT=[['R',[e_,.02,.1]],['L',[-e_,.02,-.1]],['R',[0,.12,b?.74:.8]],['L',[0,.12,b?-.74:-.8]],['R',[e_,.02,.17]],['R',[e_,.02,.3]]][gi],put=(S_,p)=>{(S_=='L'?hLw:hRw).lerp(V(...p).applyMatrix4(gm),ss(0,.16,r.grab.t))};put(...GT);if(gi==4)put('L',b?[e_,.02,-.17]:[-e_,.02,-.05]);\n   for(const[S_,v]of[['L',hLw],['R',hRw]])if(hO[S_].d){v.addScaledVector")
# head spots the rotation
r("yaw:hero?P[5]+.05:sig?P[5]*.6:clamp(-S0*.0,-1,1)+(b?-.12:0)","yaw:hero?P[5]+.05:sig?P[5]*.6:(b?-.12:0)+(r.air?clamp((r.ws||0)*.075,-.75,.75):clamp(s*-.35,-.35,.35))")
r("pitch:-P[3]*.16-(r.tuck?.1:0)","pitch:-P[3]*.16-(r.tuck?.1:0)+(r.air?clamp((r.wf||0)*.05,-.3,.4):0)")
# ================= SNOW =================
i=s.index("class Ribbon{");s=s[:i]+"""/* carved groove: two raised lips, a cut wall and a floor, painted as ink and shadow */
class Groove{constructor(n){this.n=n;this.p=[];const g=this.g=new T.BufferGeometry();this.a=new Float32Array(n*18);this.c=new Float32Array(n*24);g.setAttribute('position',new T.BufferAttribute(this.a,3));g.setAttribute('col',new T.BufferAttribute(this.c,4));const ix=[];for(let i=0;i<n-1;i++)for(let j=0;j<5;j++){const a=i*6+j;ix.push(a,a+1,a+6,a+1,a+7,a+6)}g.setIndex(ix);this.m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,vertexShader:'attribute vec4 col;varying vec4 c;void main(){c=col;vec4 q=modelViewMatrix*vec4(position,1.);c.a*=smoothstep(1.2,3.6,-q.z);gl_Position=projectionMatrix*q;}',fragmentShader:'varying vec4 c;void main(){gl_FragColor=c;}'}));this.m.frustumCulled=false;this.m.renderOrder=1;S.add(this.m)}
 push(d,u,H,w,dp,on,side){this.p.unshift({d,u,H,w,dp,on,side});if(this.p.length>this.n)this.p.pop();const i=0}
 draw(){const L=this.p.length;if(L<2){this.m.visible=false;return}this.m.visible=true;const N=U.night.value,lit=_a.set(1,1,1).lerp(_b.set(.42,.5,.85),N),sh=_c.set(TU.amb.value.r,TU.amb.value.g,TU.amb.value.b).multiplyScalar(.95);for(let i=0;i<this.n;i++){const q=this.p[Math.min(i,L-1)],f=q.on*(1-ss(.72,1,i/this.n)),sx=Math.cos(q.H),sz=Math.sin(q.H),xs=[-1.9,-1.15,-.75,.75,1.15,1.9],hs=[.02,.03+q.dp*.35,.03,.03,.03+q.dp*.35,.02];for(let j=0;j<6;j++){const o=xs[j]*q.w,U1=q.u+sx*o,D1_=q.d+sz*o,k=(i*6+j)*3;this.a[k]=cx(D1_)+U1;this.a[k+1]=(q.y??(q.y=[]))[j]??(q.y[j]=ground(D1_,U1,q.yr)+hs[j]);this.a[k+2]=-D1_;const m=(i*6+j)*4,w2=j==0||j==5?0:j==1||j==4?.5:.5,L1=j==1||j==4;this.c[m]=L1?lit.x:sh.x*.8;this.c[m+1]=L1?lit.y:sh.y*.85;this.c[m+2]=L1?lit.z:sh.z*1.15;this.c[m+3]=w2*f}}this.g.attributes.position.needsUpdate=this.g.attributes.col.needsUpdate=true}
 clear(){this.p=[]}}
/* the wave: a curling sheet of snow thrown off a carving edge */
class Wave{constructor(n){this.n=n;this.R=6;this.p=[];const g=this.g=new T.BufferGeometry(),R=this.R;this.a=new Float32Array(n*R*3);this.b=new Float32Array(n*R*3);g.setAttribute('position',new T.BufferAttribute(this.a,3));g.setAttribute('w',new T.BufferAttribute(this.b,3));const ix=[];for(let i=0;i<n-1;i++)for(let j=0;j<R-1;j++){const a=i*R+j;ix.push(a,a+1,a+R,a+1,a+R+1,a+R)}g.setIndex(ix);
  this.m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{lit:{value:C('#fff')},shd:{value:C('#9fc0f5')},time:U.time},vertexShader:'attribute vec3 w;varying vec3 v;varying float z;void main(){v=w;vec4 q=modelViewMatrix*vec4(position,1.);z=-q.z;gl_Position=projectionMatrix*q;}',fragmentShader:`varying vec3 v;varying float z;uniform vec3 lit,shd;${GL_N} void main(){float n=fbm(vec2(v.z*5.+v.x*1.5,v.x*3.-v.y*2.5))*.75+vn(vec2(v.z*19.,v.x*9.-v.y*3.))*.4;float k=n-(v.x*.72+v.y*.7)+.12;float e=fwidth(k)+.004;float a=smoothstep(0.,e,k)*smoothstep(.0,.12,1.-v.y)*smoothstep(1.2,2.6,z);if(a<.01)discard;float ink=1.-smoothstep(.022,.022+e*1.5,k);vec3 c=mix(shd,lit,step(.42,n+v.x*.35-v.y*.1));c=mix(c,shd*.5,ink*.75);gl_FragColor=vec4(c,a*.96);}`}));this.m.frustumCulled=false;this.m.renderOrder=2;S.add(this.m)}
 push(o){this.p.unshift(o);if(this.p.length>this.n)this.p.pop()}
 step(dt){for(const q of this.p)q.t+=dt}
 draw(){const L=this.p.length,R=this.R;if(L<3){this.m.visible=false;return}this.m.visible=true;this.m.material.uniforms.lit.value.setRGB(1,1,1).lerp(tmpC.set('#7f95e8'),U.night.value*.8).lerp(tmpC.set('#ffd3c4'),U.dusk.value*.5);this.m.material.uniforms.shd.value.copy(TU.amb.value).multiplyScalar(1.25);
  for(let i=0;i<this.n;i++){const q=this.p[Math.min(i,L-1)],t=q.t,s=q.s;for(let j=0;j<R;j++){const f=j/(R-1),out=s*(f*(.35+t*6.5)+f*f*t*2.5),up=s*(f*(.55+t*5.2)-f*f*.25)-8*t*t*f,k=(i*R+j)*3;this.a[k]=q.x+q.ox*out+q.vx*t;this.a[k+1]=Math.max(q.y-.05,q.y+up-t*1.1*(1-f));this.a[k+2]=q.z+q.oz*out+q.vz*t;this.b[k]=f;this.b[k+1]=s<.05?1:Math.min(1,t/.42);this.b[k+2]=q.l}}this.g.attributes.position.needsUpdate=this.g.attributes.w.needsUpdate=true}
 clear(){this.p=[]}}
"""+s[i:]
r("let trail,rib,rib2;","let trail,trail2,wave,rib,rib2,gl_=0;");r("trail=new Ribbon(150,false);","trail=new Groove(110);trail2=new Groove(110);wave=new Wave(30);")
s=s.replace("trail.clear();","trail.clear();trail2.clear();wave.clear();")
i=s.index("trail.push(_b,_c,tmpC.set('#5b86c9')");j=s.index("trail.draw(false);",i)+len("trail.draw(false);")
s=s[:i]+"""{const on=!r.air&&!r.rail&&r.crash<=0?1:0,A=Math.abs(r.steer),sk=!r.c.board;if(sk){for(const[t_,o]of[[trail,-.17],[trail2,.17]]){const e={};t_.push(r.d+Math.sin(r.H)*o,r.u+Math.cos(r.H)*o,r.H,.085+A*.09,.12+A*.25+r.deep*.2,on);t_.p[0].yr=r.y;t_.draw()}}else{trail.push(r.d,r.u,r.H,.105+A*.15+r.deep*.1,.1+A*.3+r.deep*.3,on);trail.p[0].yr=r.y;trail.draw();trail2.clear();trail2.draw()}
   const sg=Math.sign(r.steer),st=on*Math.max(ss(.22,.95,A),r.deep*.55)*clamp(r.v/38,.2,1.3);gl_+=r.v*dt;wave.step(dt);const cH=Math.cos(r.H),sH=Math.sin(r.H),dir=A>.15?-sg:(Math.sin(now*3)>0?1:-1);wave.push({x:r.x+cH*dir*.12,y:r.y+.02,z:-r.d+sH*dir*.12+.25*cH,ox:cH*dir,oz:sH*dir,vx:sH*r.v*.84,vz:-cH*r.v*.84,s:st*.95,t:0,l:gl_*.35});wave.draw()}"""+s[j:]
# comic snow puffs
r("fragmentShader:`varying vec3 c;varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;float k=(1.-smoothstep(${add?'0.':'.15'},1.,d));gl_FragColor=vec4(c,a*k);}`","fragmentShader:add?`varying vec3 c;varying float a;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c,a*(1.-smoothstep(0.,1.,d)));}`:`varying vec3 c;varying float a;void main(){vec2 p=(gl_PointCoord-.5)*2.;float an=atan(p.y,p.x);float r=.84+.05*sin(an*4.+a*7.)+.04*sin(an*7.-a*11.);float d=length(p);float e=fwidth(d)*1.4;float k=1.-smoothstep(r-e,r,d);if(k<.02)discard;float lo=smoothstep(.0,.06,p.y*.9+p.x*.35-.12);vec3 q=mix(c,c*vec3(.62,.75,.98),lo);q=mix(q,c*vec3(.34,.42,.7),smoothstep(r-.17,r-.14,d)*.7);gl_FragColor=vec4(q,k*min(1.,a*2.6));}`")
r("n=(q===r?.35+A*A*11+(q.boosting?.5:0):.4+A*2)*dt*60","n=(q===r?.12+A*A*4.5+(q.boosting?.4:0)+(q.deep||0)*5:.3+A*2+(q.deep||0)*2)*dt*60")
r("s*.7-sg*A*(5+k*11)+R1(.8)","s*.7-sg*A*(5+k*11)+R1(.8+(q.deep||0)*4)");r("lerp(.07,.12,Math.random())+A*.2*k","lerp(.05,.1,Math.random())+A*.13*k+(q.deep||0)*.12*Math.random()")
# rails light up as you line up
r("m.castShadow=true;S.add(m);\n  const posts=[]","m.castShadow=true;r.mat=m.material;r.base=nt?1.1:0;if(!nt)m.material.emissive.set('#ffffff');S.add(m);\n  const posts=[]")
r(" snowP.step(dt);fire.step(dt);"," if(state=='run')for(const q of RAILS){if(q.a>r.d+130||q.b<r.d-20){if(q.lit){q.mat.emissiveIntensity=q.base;q.lit=0}continue}const near_=Math.abs(r.u-q.u(clamp(r.d,q.a,q.b)))<6?1:0;q.lit=lerp(q.lit||0,near_,ease(8,dt))+1e-4;q.mat.emissiveIntensity=q.base+q.lit*(.35+.3*Math.sin(now*11))}\n if(state=='run'&&r.chute&&!r.chS){r.chS=1;say(r.chute.n+'!',1);snd.whoosh()}else if(!r.chute&&r.chS&&!r.air)r.chS=0;\n snowP.step(dt);fire.step(dt);")
# ================= LOGO =================
import re as _re
svg=open('/home/claude/art/out/logo4.svg').read();svg=svg[svg.index('<svg'):]
r('<div id="logo"><h1>Stupid <span>Steep</span></h1></div>','<div id="logo" role="img" aria-label="Stupid Steep"></div>')
r('<b>Stupid<br>Steep</b>','<div id="lgw">'+svg+'</div>')
i=s.index("#logo h1{");j=s.index("#pick{",i);s=s[:i]+"#logo svg,#lgw svg{width:100%;height:auto;display:block;overflow:visible}\n#logo{padding:0;width:min(70vw,37vh);margin:max(8px,env(safe-area-inset-top)) auto 0 10px}\n"+s[j:]
r("#load b{","#lgw{width:min(82vw,560px)}#load b{")
r("#load{background:var(--pink)","#load{background:#0b0a1e")
r("display:grid;place-content:center;text-align:center;z-index:20","display:grid;place-content:center;justify-items:center;text-align:center;z-index:20")
r("@media(min-aspect-ratio:1/1){#menu{display:block}","@media(min-aspect-ratio:1/1){#menu{display:block}#logo{position:absolute;right:30px;top:10px;margin:0;width:min(40vw,62vh)}")
r("align-content:center;padding:14px 34px 14px 26px","align-content:end;padding:14px 34px 18px 26px")
r("setTimeout(()=>$('load').remove(),450);","$('logo').append($('lgw').firstElementChild);setTimeout(()=>$('load').remove(),450);")
# leave room for the bigger logo
r("mcam.fov=land?30:38;const D=land?5.6:6.1;","mcam.fov=land?30:38;const D=land?5.2:5.9;");r("land?1.1:.42","land?1.16:1.47")
r("#logo{position:absolute;right:30px;","#logo{position:absolute;z-index:3;pointer-events:none;right:30px;")
r("const PL=[","const MX=m=>m<=4?m:Math.min(10,4+Math.floor((m-4)/2));const PL=[")
r("this.pot*Math.max(1,this.mult)/10","this.pot*Math.max(1,MX(this.mult))/10")
r("(r.mult?' x'+(r.mult+1):'')","(r.mult?' x'+MX(r.mult+1):'')");r("(r.mult>1?' x'+r.mult:'')","(r.mult>1?' x'+MX(r.mult):'')")
r("[[40000,'Bronze'],[100000,'Silver'],[200000,'Gold'],[350000,'Stupid']]","[[60000,'Bronze'],[200000,'Silver'],[450000,'Gold'],[900000,'Stupid']]")
r("RANK=[[350000,","RANK=[[900000,");r("[200000,'Cert","[450000,'Cert");r("[100000,'Kinda","[200000,'Kinda");r("[40000,'Week","[60000,'Week")
r("[30000,18000,10000,5000,0,0]","[60000,35000,20000,10000,0,0]")
r("this.ct=1.35;","this.ct=1.15;")
r("['Go Unhinged',","['Rails','Ride up the little ramp or land on one. The stick changes your grind'],['Shortcuts','Follow the arrow signs onto blue ice'],['Go Unhinged',")
r("TU.rimC.value.set(LOOKS[r.c.id].acc);const h=V()","r.look.body.headC.value.setFromMatrixPosition(r.look.body.B.head.matrixWorld).add(_a.set(0,.1*r.c.s,0));TU.rimC.value.set(LOOKS[r.c.id].acc);const h=V()")
# ================= STANCE AND CARVING =================
# separated motion: board edge, legs, hips, shoulders, head and arms each follow the turn in their own time
r("  this.roll=lerp(this.roll,this.air?0:this.rail?Math.sin(now*4.2)*.07-I0.x*.1*(this.me?1:0):-this.steer*.82*clamp(this.v/34,0,1),ease(8,dt||1));",
"""  {const v1=clamp(this.v/36,0,1),q=this.me?0:this.c.s*9,free=1-ss(.05,.4,Math.abs(this.steer)),cd=state=='count'?1:0,h=dt||.016;
   /* idle weave: nobody stands still on a board */
   const wv=(Math.sin(now*1.55+q)*.16+Math.sin(now*.83+q*2)*.09)*free*(.35+.65*v1)+cd*Math.sin(now*3.1+q)*.3;
   const tg=clamp(this.steer,-1,1)+wv;this.edge=lerp(this.edge||0,tg,ease(11,h));const pe=this.hipT||0;this.hipT=lerp(pe,tg,ease(7.5,h));this.shT=lerp(this.shT||0,tg,ease(4.6,h));this.armT=lerp(this.armT||0,tg,ease(3.1,h));
   /* cross-over: quick change of edges stands you up, holding the edge loads the legs */
   const rate=Math.abs(tg-this.hipT)*Math.max(0,1-Math.abs(this.hipT)*.9);this.unw=lerp(this.unw||0,clamp(rate*1.5,0,1),ease(rate*1.5>(this.unw||0)?14:5,h));this.load=lerp(this.load||0,Math.max(0,this.hipT*this.hipT*v1-this.unw*.6),ease(6,h));
   /* legs are springs: a steady pump, a sink into every turn, a pop between turns */
   this.ph=(this.ph??q)+h*(4.7+1.5*v1);const bt=Math.sin(this.ph)+.28*Math.sin(this.ph*2+.6),on=this.air||this.rail?0:1,tp=on*(bt*(.034+.03*v1+cd*.012)*(1-.45*this.load)+this.unw*.13-this.load*.085);
   this.pv=(this.pv||0)+((tp-(this.pp||0))*135-(this.pv||0)*10.5)*Math.min(h,.034);this.pp=clamp((this.pp||0)+this.pv*Math.min(h,.034),-.17,.17);this.ap=lerp(this.ap||0,this.pp,ease(6.5,h))}
  this.roll=lerp(this.roll,this.air?0:this.rail?Math.sin(now*4.2)*.07-I0.x*.1*(this.me?1:0):-this.hipT*.44*clamp(this.v/30,.15,1),ease(12,dt||1));""")
i=s.index("  else{const ch=r.charge||0,tk=r.tuck?1:0");j=s.index("  if(r.sketch>0&&!r.air",i)
s=s[:i]+"""  else{const ch=r.charge||0,tk=r.tuck?1:0,bo=r.boosting?.7:0,e=r.edge||0,hp=r.hipT||0,sh=r.shT||0,am=r.armT||0,un=r.unw||0,ld=r.load||0,lo=Math.max(tk,bo),v1=clamp((r.v||0)/40,0,1),br=Math.sin(t*2.1+c.s*5)*.012,chat=Math.sin(t*23)*.006*v1*v1,R_=Math.max(0,hp),L_=Math.max(0,-hp);k=12;
   const pp=r.pp||0,lag=(r.ap||0)-pp,ph=r.ph||0,H0=Math.max(.52,(b?.755:.8)-ch*.17-lo*.09-r.squash*.24-(r.absorb||0)*.8+pp+chat);tw=0;
   if(b){ /* boards: right turns ride the toes, left turns sit on the heels */
    hip=[-.075+pp*.25+R_*.13-L_*.17,H0-L_*.03,.03+Math.sin(ph*.5)*.035-ch*.03];fwd=.5-pp*1.5+ch*.34+lo*.42+(r.absorb||0)*.8+L_*.26-R_*.08;sd=-hp*.05+Math.sin(ph*.5)*.045;
    /* shoulders open into the turn, hips lead them, and everything breathes with the legs */
    tw=.14-sh*(sh>0?.12:.5)+Math.sin(ph*.5+.7)*.07;const by=.2-e*.46+Math.cos(ph*.5)*.07,ca=S0*.4+by*.55+tw,Bh=(x,y,z)=>[x*Math.cos(ca)+z*Math.sin(ca),y,-x*Math.sin(ca)+z*Math.cos(ca)];this.by=by;gr=[-pp*.12,by,-e*.24];gp=[0,Math.abs(e)*.012,0];
    const l0=[-.8,1.04-ch*.2-lo*.12,-.2-lo*.12],r0=[.78,1.08-ch*.16-lo*.06,.04+ch*.24+lo*.3];
    /* lead hand points where you are going, back hand trails and floats */
    const lR=[-.62,.98,-.4],rR=[.74,1.22,.14],lL=[-.7,1.16,-.3],rL=[.66,.98,-.38],ra=clamp(Math.max(0,am)*1.15,0,1),la=clamp(Math.max(0,-am)*1.15,0,1),bl=(p,q,z)=>p.map((v,i)=>v+(q[i]-v)*ra+(z[i]-v)*la);
    const a=bl(l0,lR,lL),d=bl(r0,rR,rL);a[1]+=pp*.7+lag*1.5+Math.sin(ph*.5)*.03;d[1]+=pp*.7+lag*1.5-Math.sin(ph*.5)*.03;a[0]-=lag*.7+un*.05;d[0]+=lag*.7+un*.05;hL=Bh(a[0],a[1],a[2]);hR=Bh(d[0],d[1],d[2]);
    /* full lock at speed: lay it down and brush the snow */
    const hc_=ss(.86,1,Math.abs(hp))*ss(.5,.8,v1);if(hc_>0){if(hp>0)hL=hL.map((v,i)=>lerp(v,[.62,.44,-.3][i],hc_*.9));else hR=hR.map((v,i)=>lerp(v,[-.7,.42,.24][i],hc_*.9))}}
   else{ /* skis: hips drop inside, chest stays level, poles tick on every change of edge */
    hip=[hp*.2+Math.sin(ph*.5)*.02,H0,.1-pp*.3+ch*.04];fwd=.52-pp*1.4+ch*.32+lo*.5+(r.absorb||0)*.8+ld*.1;sd=hp*.42*-1*-1;sd=-hp*-.36;tw=sh*.2;gr=[0,-e*.13,-e*.3];
    const hb=pp*.7+lag*1.4,l0=[-.46,.9-ch*.14-lo*.08+hb,-.36-lo*.1],r0=[.46,.9-ch*.14-lo*.08+hb,-.36-lo*.1],pl=un*(am>0?1:-1);hL=[l0[0]-am*.03,l0[1]+am*.1,l0[2]+am*.05];hR=[r0[0]-am*.03,r0[1]-am*.1,r0[2]-am*.05];if(ch>.15){hL=[-.44,.86,.26*ch];hR=[.44,.86,.26*ch]}
    const pt=ss(.25,.8,un);if((r.steer||0)>(r.hipT||0)){hR[2]-=pt*.24;hR[1]-=pt*.06;this.pt=[0,pt]}else{hL[2]-=pt*.24;hL[1]-=pt*.06;this.pt=[pt,0]}
    hL[1]+=Math.sin(t*2.1)*.018;hR[1]+=Math.sin(t*2.1+.6)*.018}}
"""+s[j:]
# skiers angulate: chest counters the lean
r("sd=hp*.42*-1*-1;sd=-hp*-.36;","sd=-hp*.34;")
r("yaw:hero?P[5]+.05:sig?P[5]*.6:(b?-.12:0)+(r.air?clamp((r.ws||0)*.075,-.75,.75):clamp(s*-.35,-.35,.35))","yaw:hero?P[5]+.05+Math.sin(t*.7)*.12:sig?P[5]*.6:(b?-.1:0)+(r.air?clamp((r.ws||0)*.075,-.75,.75):clamp((r.edge||0)*-.6,-.6,.6))")
r("roll:-s*.12};","roll:hero?Math.sin(t*2.2)*.035:(r.hipT||0)*.2};")
r("yaw:hero?P[5]:S0*.84+P[5]","yaw:hero?P[5]:S0*(r.air||r.rail?.84:.74)+P[5]")
r("p.rotation.set(sig?1.5:hero?.05:-.95-(r.tuck||r.boosting?.55:0),0,sg*-.12)","p.rotation.set(sig?1.5:hero?.05:lerp(-.95-(r.tuck||r.boosting?.55:0),-.12,(this.pt?.[j]||0)*(r.air?0:1)),0,sg*-.12)")
r("else if(!this.poles){const A=Math.abs(s);","else if(!this.poles){const A=Math.abs(r.hipT||0);")
r("if(A>.55&&!r.air&&!r.rail){const k=s>0?'L':'R';","if(A>.9&&!r.air&&!r.rail&&(r.v||0)>24){const k=(r.hipT||0)>0?'L':'R';")
# steering response: rolls in, holds, and rolls out
r("const k=9,a=(this.air?0:I.x)-this.steer;","const k=7.5,a=(this.air?0:I.x)-this.steer;")
# character select: every rider has their own attitude, on the beat
i=s.index("const q=Math.sin(t*2.1),v=Math.floor(t/3.2)%3;at=0;k=6;hip=");j=s.index("}\n",i)
s=s[:i]+open('pose_a.js').read().rstrip()+s[j:]
i=s.index("if(hero){const v=Math.floor(t/3.2)%3;hO.L=");j=s.index("\n",i)
s=s[:i]+open('pose_b.js').read().rstrip()+s[j:]
r("  this.body.solve({hO,","  {const o=this.body,on=hero||r.me;let e=r.crash>0?'ouch':hero?this.at[3].e:r.mode=='win'?'joy':!on?LOOKS[c.id].sig:sig?'yell':r.grab&&r.air?({Dex:'tongue',Roxy:'tongue',Shredder:'laugh',Wanda:'joy',Nana:'laugh'}[c.id]||'manic'):r.air&&(Math.abs(r.ws||0)+Math.abs(r.wf||0)>5||r.at>.8)?'yell':r.boosting||(r.charge||0)>.5?'snarl':LOOKS[c.id].sig;const bl=on&&((t+c.s)%3.3)<.11;o.face(e,bl);o.jw.value=lerp(o.jw.value,o.jT*(1+(hero?.12*Math.sin(t*9):0)),1-Math.exp(-14*dt));const h=o.ex.hd;if(hero&&h){this.hq=this.hq||[0,0];this.hq[0]=lerp(this.hq[0],h[0],1-Math.exp(-7*dt));this.hq[1]=lerp(this.hq[1],h[1],1-Math.exp(-7*dt));hd.pitch+=this.hq[0];hd.roll+=this.hq[1]}}\n  this.body.solve({hO,")
r("class Look{constructor(c){",open('att.js').read()+"class Look{constructor(c){")
r("yaw:hero?P[5]:S0*(r.air","ht:hero?clamp((P[0]/.085),-1.6,1.6)*.09:0,ct:hero?P[5]*1.6:0,yaw:hero?P[5]:S0*(r.air")
r("fd=h.clone().sub(e)","fd=h.clone().sub(e)") if 0 else None
r("window.__g={frame,","window.__g={ground,cxs,NAT,SHORTS,RAILS,setU:u=>{player.x=cx(player.d)+u;player.u=u},camReset:()=>{camInit=true},frame,")

# ================= LAYOUT + FONTS =================
import base64 as _b
_F='/home/claude/fonts/node_modules/@fontsource/'
_ff=''.join("@font-face{font-family:%s;font-style:%s;font-weight:%s;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(f,st,w,_b.b64encode(open(_F+q,'rb').read()).decode()) for f,st,w,q in(('Kanit','italic','900','kanit/files/kanit-latin-900-italic.woff2'),('Kanit','italic','700','kanit/files/kanit-latin-700-italic.woff2'),('Kanit','normal','700','kanit/files/kanit-latin-700-normal.woff2'),('Kanit','normal','500','kanit/files/kanit-latin-500-normal.woff2'),("'Permanent Marker'",'normal','400','permanent-marker/files/permanent-marker-latin-400-normal.woff2')))
i=s.index('<link rel="stylesheet" href="https://fonts.googleapis.com');j=s.index('>',i)+1;s=s[:i]+'<style>'+_ff+'</style>'+s[j:]
r("#logo{padding:0;width:min(70vw,37vh);","#logo{padding:0;width:min(90vw,44vh);filter:drop-shadow(0 6px 0 #0b0a1e55);")
r("#logo{position:absolute;z-index:3;pointer-events:none;right:30px;top:10px;margin:0;width:min(40vw,62vh)}","#logo{position:absolute;z-index:3;pointer-events:none;left:26px;top:12px;margin:0;width:min(43vw,78vh)}#shout{position:absolute;left:calc(100% - 34px);bottom:26px;white-space:nowrap}")
r("#pick{position:absolute;right:0;top:0;bottom:0;width:min(52vw,620px);align-content:end;padding:14px 34px 18px 26px;background:linear-gradient(90deg,#0b0a1e00,#0b0a1ed9 24%)}","#pick{position:absolute;left:0;top:0;bottom:0;width:min(54vw,660px);align-content:end;padding:14px 60px 18px 34px;background:linear-gradient(270deg,#0b0a1e00,#0b0a1ed0 34%)}")
r("innerWidth*.23,0,","-innerWidth*.22,0,");r("land?.27:.5","land?.72:.5")
# rivals far away drop the ink shell, and vanish when they are specks
r("  this.body.solve({hO,","  if(!hero&&!r.me&&typeof player!='undefined'&&player){const far=Math.abs((r.d||0)-player.d);this.body.ink.visible=far<55}else this.body.ink.visible=true;\n  this.body.solve({hO,")
r("this.body.solve({hO,","this.body.solve({ko:hero||sig||r.air||r.rail||r.mode=='win'?0:b?.62:.16,hO,")
# ---- view and motion polish
r("yaw:hero?P[5]:S0*(r.air||r.rail?.84:.74)+P[5]","yaw:hero?P[5]:S0*lerp(.84,.66,this.gd)+P[5]*lerp(1,.7,this.gd)+P[16]*.75*this.gd")
r("twist:hero?.06:b?.18:0","twist:hero?.06:b?lerp(.18,.46,this.gd):0")
r("this.body.solve({ko:","this.gd=lerp(this.gd??0,b&&!hero&&!sig&&!r.air&&!r.rail&&r.mode!='win'?1:0,ease(9,dt));this.body.solve({ko:")
r("D=(por?3.35:3.3)+v*.35","D=(por?2.95:3)+v*.35")
r("const lat=-r.steer*(por?.35:1);","const lat=r.steer*(por?.3:.5)+(r.c.board?(por?.5:.8):0)*(r.air?.4:1);")
r("s:st*.95,","s:st*.44,")
# ---- the game is called Shreddie
s=s.replace("Stupid Steep","Shreddie")
r("WORD='STUPID'","WORD='SHRED'");r("this.let<6&&!this.inf","this.let<5&&!this.inf");r("this.let==6","this.let==5");r("r.let<6&&!r.grab","r.let<5&&!r.grab")
r("FULL STUPID!","FULL SHRED!");r("[900000,'Stupid']","[900000,'Legend']");r("['Spell STUPID','Six signature","['Spell SHRED','Five signature")
exec(open('/home/claude/v2/m4.py').read())
exec(open('/home/claude/v2/m5.py').read())
exec(open('/home/claude/v2/m6.py').read())
exec(open('/home/claude/v2/m7.py').read())
exec(open('/home/claude/v2/m8.py').read())
exec(open('/home/claude/v2/m9.py').read())
exec(open('/home/claude/v2/m10.py').read())
exec(open('/home/claude/v2/m11.py').read())
exec(open('/home/claude/v2/m12.py').read())
exec(open('/home/claude/v2/m13.py').read())
exec(open('/home/claude/v2/m14.py').read())
exec(open('/home/claude/v2/m15.py').read())
exec(open('/home/claude/v2/m16.py').read())
exec(open('/home/claude/v2/m17.py').read())
exec(open('/home/claude/v2/m18.py').read())
exec(open('/home/claude/v2/m19.py').read())
exec(open('/home/claude/v2/m20.py').read())
open('/home/claude/v2/index.html','w').write(s)
