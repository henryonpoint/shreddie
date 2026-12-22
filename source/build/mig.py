import re
s=open('/home/claude/game/index.html').read()
def r(a,b,all=False):
    global s
    assert a in s,a[:100]
    s=s.replace(a,b) if all else s.replace(a,b,1)
def blk(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);old=s[i:j];s=s[:i]+new+s[j:];return old
F=lambda n:open('/home/claude/v2/'+n).read()
r("import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';","import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';\nimport {Body,LOOKS,TU,comic,inkMat} from './rider.js';")
# renderer / resolution
r("let px=Math.min(devicePixelRatio||1,touch?1.6:1.75);","let px=Math.min(devicePixelRatio||1,2);")
r("const U={time:{value:0},","const U={time:TU.time,sunK:{value:1},")
# sky: cleaner comic clouds
r("float k=fbm(p*1.3+time*.012);float cl=(smoothstep(.52,.8,k)" if "float cl=(smoothstep" in s else "float cl=smoothstep(.52,.8,k)","float cl=(smoothstep(.56,.575,k)*.55+smoothstep(.64,.66,k)*.45)" if "float cl=smoothstep(.52,.8,k)" in s else "")
# backdrop
blk("/* distant range that follows the camera */","/* ---------- glow pools","""/* painted alpine backdrop that follows the camera */
const range=new T.Group();S.add(range);
function buildPano(){const e0=-12,e1=33,g=new T.SphereGeometry(2300,96,10,0,TAU,(90-e1)*PI/180,(e1-e0)*PI/180);const m=new T.Mesh(g,new T.ShaderMaterial({side:T.BackSide,transparent:true,depthWrite:false,fog:false,uniforms:{a:{value:TX.pano_day},b:{value:TX.pano_sunset||TX.pano_day},c:{value:TX.pano_night||TX.pano_day},w:PANO,fogC:U.fogC},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 v;uniform sampler2D a,b,c;uniform vec3 w,fogC;void main(){vec2 u=vec2(1.-v.x,v.y);vec4 k=texture2D(a,u)*w.x+texture2D(b,u)*w.y+texture2D(c,u)*w.z;float f=1.-smoothstep(.12,.42,v.y);gl_FragColor=vec4(mix(k.rgb,fogC,max(f,.12)),max(k.a,step(v.y,.2)));}'}));m.renderOrder=-1;m.frustumCulled=false;m.rotation.y=PANO.rot;range.add(m)}
const PANO={value:V(1,0,0),rot:0};

""")
blk("const std=(o)=>","const tint=",F('n_mat.js'))
r("const inst=(geo,mat,list,shadow=true)=>","const inst=(geo,mat,list,shadow=true,ink=0)=>")
r("m.computeBoundingSphere();S.add(m)}};","m.computeBoundingSphere();if(ink)inked(m);S.add(m)}};")
blk("function buildDecor(){","function buildTerrain(){",F('n_world.js')+"\n")
# terrain: finer cliffs with fractured ridges
r("y+=k*f*s*.8+(1-k)*f*.5+Math.min(f,120)*(r*r*.55+n*.16)*ss(0,24,f)}","const r2=1-Math.abs(noise(d*.052+70,u*.06+9)*2-1),r3=1-Math.abs(noise(d*.13+20,u*.14+80)*2-1),q=Math.min(f,120);y+=k*f*s*.8+(1-k)*f*.5+q*(r*r*.55+n*.1)*ss(0,24,f)+(r2*r2*Math.min(f,60)*.26+r3*Math.min(f,30)*.13)*ss(3,22,f)}")
r("const cols=[-760,-520,-360,-260,-190,-145,-110,-86,-70,-58,-50,-44,-39,-35,-31,-27,-23,-19,-15,-10,-5]","const cols=[-760,-560,-420,-320,-250,-200,-170,-146,-126,-110,-97,-86,-77,-69,-62,-56,-51,-47,-43,-39.5,-36,-33,-30,-27,-23,-19,-15,-10,-5]")
r("c.copy(snow).lerp(rock[z],r);Co[k]=c.r;Co[k+1]=c.g;Co[k+2]=c.b","Co[k]=r;Co[k+1]=z?1:0;Co[k+2]=z==1?1:0")
r("ss(.74,.5,a.y+noise(d*.09,u*.09)*.22-.08)","(1-ss(.52,.86,a.y))")
i=s.index(" const m=std({vertexColors:true,roughness:.68});");j=s.index(" const CH=24,ix=[]");s=s[:i]+F('n_terr.js')+s[j:]
# riders
old=blk("/* ---------- riders ---------- */","/* ---------- tricks ---------- */","@@LOOK@@")
a=old.index(" pose(r,dt,t){");b=old.index("const G=this.gear;G.position.set(P[12]");pose=old[a:b]
pose=pose.replace("const c=this.c,b=c.board,S0=b?-PI/2:0;","const c=this.c,hero=r.mode=='idle',b=c.board,S0=hero?0:b?-PI/2:0;")
i=pose.index("else if(r.mode=='idle'){");j=pose.index("else if(r.mode=='win'){")
pose=pose[:i]+"""else if(hero){const q=Math.sin(t*2.1),v=Math.floor(t/3.2)%3;at=0;k=6;hip=[.035+q*.008,.905+q*.006,0];fwd=.0+q*.012;sd=-.05;tw=.1;gp=[-.5,.8,.1];gr=[PI/2,0,.05];hL=[-.325,1.13+q*.006,.07];hR=v==0?[.335,1.03,.03]:v==1?[.3,1.38+q*.03,-.33]:[.42,1.72+q*.03,-.1];fL=[-.17,.09,.03];fR=[.2,.09,-.06]}
  """+pose[j:]
pose=pose.replace("const N=[...hip,fwd,sd,tw,...hL,...hR,...gp,...gr,...fL,...fR,bp,at];","""if(!hero){if(sig){const m=v=>[v[0],.68+(v[1]-.8)*.78,v[2]];hip=m(hip);hL=m(hL);hR=m(hR);fL=m(fL);fR=m(fR);gp=m(gp)}else{hip[1]-=.13;for(const h of[hL,hR]){if(h[1]>.22)h[1]-=.13;h[0]*=.9;h[2]*=.9}}}
  const N=[...hip,fwd,sd,tw,...hL,...hR,...gp,...gr,...fL,...fR,bp,at];""")
assert 'if(!hero){if(sig)' in pose
s=s.replace("@@LOOK@@",F('n_look.js').replace("__POSE__",pose.rstrip()))
# cast handling
r("P.position.set(-Math.sin(this.roll)*h","P.position.set(-Math.sin(this.roll)*h")
r("store.get('rider',0)","store.get('rider7',0)");r("store.set('rider',i)","store.set('rider7',i)")
r("clamp(sel|0,0,5)","clamp(sel|0,0,6)");r("(sel+1)%6","(sel+1)%7");r("(sel+5)%6","(sel+6)%7")
r("rivals=all.filter(r=>r!==player);","rivals=all.filter(r=>r!==player).sort(()=>Math.random()-.5).slice(0,5);")
# moods in comic light units
M=[("'#0d58d6',mid:'#46a6fb',hor:'#d3eeff',fog:'#b9e0ff',sun:'#fff0d2',si:3.1","'#0b4fc4',mid:'#2f8df0',hor:'#a9dcff',fog:'#9ccdf5',sun:'#fff1d6',si:1.22,am:'#5f86e6',ak:.62,rc:'#c9f6ff'"),
("'#3a34a8',mid:'#ff6aa8',hor:'#ffd07a',fog:'#ffb39a',sun:'#ff9a4d',si:3.6","'#3a2c9c',mid:'#f0508f',hor:'#ffc46a',fog:'#f59a92',sun:'#ffb469',si:1.35,am:'#7a4fd0',ak:.62,rc:'#ffd27a'"),
("'#241a78',mid:'#d83a94',hor:'#ff8f5e',fog:'#e0709a',sun:'#ff6f5a',si:3,","'#241a78',mid:'#c22f8c',hor:'#ff8458',fog:'#c95a94',sun:'#ff8a6a',si:1.2,am:'#6a3fd0',ak:.62,rc:'#ff9ad0',"),
("'#040826',mid:'#10245e',hor:'#4a49b8',fog:'#1f2f7e',sun:'#a9c6ff',si:1.5","'#040720',mid:'#0d1f55',hor:'#3a3fa8',fog:'#1b2a72',sun:'#b4ccff',si:.72,am:'#3a55d8',ak:.6,rc:'#38e8ff'")]
for a,b in M:r(a,b,True)
r("for(const k of['top','mid','hor','fog','sun','hs','hg'])","for(const k of['top','mid','hor','fog','sun','hs','hg','am','rc'])")
r("sun.intensity=lerp(a.si,b.si,t);","sun.intensity=U.sunK.value=lerp(a.si,b.si,t);L('am',TU.amb.value);TU.amb.value.multiplyScalar(lerp(a.ak,b.ak,t));L('rc',TU.rimC.value);TU.rimK.value=lerp(.8,1.15,U.night.value);{const n=ss(2500,2950,d),k=ss(1300,1750,d)*(1-n);PANO.value.set(Math.max(0,1-k-n),k,n)}")
# post: crisp print look
i=s.index("const fin=new ShaderPass(");j=s.index("comp.addPass(fin);",i)
s=s[:i]+"""const fin=new ShaderPass({uniforms:{tDiffuse:{value:null},sp:{value:0},un:{value:0},time:U.time,asp:{value:1},rs:{value:new T.Vector2(1,1)}},vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`varying vec2 v;uniform sampler2D tDiffuse;uniform float sp,un,time,asp;uniform vec2 rs;float hh(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
 vec3 sh(vec3 x){vec3 h=.72+.28*(1.-exp(-(x-.72)/.28));return mix(x,h,step(.72,x));}
 void main(){vec2 c=v-vec2(.5,.45);float r=length(c*vec2(asp,1.)/max(asp,1.)*1.5);vec2 ab=c*(.0016+sp*.004)*smoothstep(.25,1.,r);
 vec3 s=vec3(texture2D(tDiffuse,v+ab).r,texture2D(tDiffuse,v).g,texture2D(tDiffuse,v-ab).b);
 if(sp>.05){vec3 q=s;float k=sp*.035*smoothstep(.5,1.1,r);for(int i=1;i<5;i++)q+=texture2D(tDiffuse,v-c*k*float(i)/4.).rgb;s=q/5.;}
 float a=atan(c.y,c.x);float l=smoothstep(.975,1.,sin(a*53.+floor(time*18.)*7.)*.5+.5)*smoothstep(.62,1.05,r)*max(0.,sp-.45);s=mix(s,vec3(1.),l*.8);
 vec3 hue=.5+.5*cos(6.283*(a/6.283*2.+time*.5+vec3(0.,.33,.67)));s=mix(s,hue*1.1,un*smoothstep(.85,1.3,r)*.7);
 s=sh(s);float g=dot(s,vec3(.299,.587,.114));s=mix(vec3(g),s,1.1);s=pow(max(s,0.),vec3(1./2.2));s+=(hh(floor(v*rs*.5)+floor(time*12.))-.5)*.022;s*=1.-.16*smoothstep(.8,1.5,r);gl_FragColor=vec4(s,1.);}`});"""+s[j:]
r("fin.uniforms.asp.value=W/H0}","fin.uniforms.asp.value=W/H0;fin.uniforms.rs.value.set(W*px,H0*px);TU.px.value=px}")
r("new UnrealBloomPass(new T.Vector2(256,256),.42,.55,1.0)","new UnrealBloomPass(new T.Vector2(256,256),.3,.45,1.05)")
r("bloom.strength=.36+U.night.value*.22","bloom.strength=.16+U.night.value*.3")
r("if(slowN>45&&px>.75){px=Math.max(.75,px*.84);slowN=0;size()}else if(slowN>60&&px<=.75&&bloom.enabled){bloom.enabled=false;slowN=0}","if(slowN>50){slowN=0;if(px>1.5){px=Math.max(1.5,px*.88);size()}else if(bloom.enabled)bloom.enabled=false;else if(!window.__lo){window.__lo=1;sun.shadow.mapSize.set(1024,1024);sun.shadow.map?.dispose();sun.shadow.map=null}else if(px>1.1){px=Math.max(1.1,px*.9);size()}}")
# pickups: gold records
i=s.index("const g=mergeGeometries([tint(new T.BoxGeometry(1.7,1,.5),'#ff2e88')");j=s.index(" const add=(d,u,h)=>{",i)
s=s[:i]+"const cy=(r,h,c)=>tint(new T.CylinderGeometry(r,r,h,28).rotateX(PI/2),c),g=mergeGeometries([cy(1,.09,'#ffc21a'),cy(.86,.11,'#ff9d0a'),cy(.8,.12,'#ffc21a'),cy(.66,.13,'#ff9d0a'),cy(.6,.14,'#ffd84a'),cy(.36,.16,'#ff2e6e'),cy(.09,.18,'#0b0a1e')]),m=comic(new T.MeshLambertMaterial({vertexColors:true}),{key:'gold',pre:'tSpec=1.4;totalEmissiveRadiance+=diffuseColor.rgb*.35;'});\n"+s[j:]
r("const o=new T.Mesh(g,m);o.scale.setScalar(1.25);","const o=inked(new T.Mesh(g,m));")
# frame updates
r("for(const f of FLOAT){f.position.y=f.userData.b+Math.sin(now*.4+f.position.x)*3;f.rotation.y=now*.08}for(const g of GOND){g.userData.t=(g.userData.t+dt*.006)%1;g.userData.c.getPoint(g.userData.t,g.position);g.rotation.z=Math.sin(now+g.userData.t*50)*.06}","for(const g of GOND){const u=g.userData.g;u.t=(u.t+dt*.006)%1;u.c.getPoint(u.t,g.position);g.position.y-=u.h;g.rotation.z=Math.sin(now+u.t*50)*.05}for(const l of LOD){const v=l.d-r.d,n=v>-90&&v<190;l.a.visible=n;l.b.visible=!n&&v>-160&&v<1500}")
r("cam.position.y-40,cam.position.z)","cam.position.y,cam.position.z)")
r("[pm,pm" ,"[pm,pm") if "[pm,pm" in s else None
# env bake removed, asset loading added
i=s.index(" {const pm=new T.PMREMGenerator(R)");j=s.index(" CAST.forEach(c=>{all.push(new Rider(c,false))})");s=s[:i]+s[j:]
r("await bar(20,'Planting trees you will hit');buildDecor();","""let got=0;const jobs=[...CAST.map(c=>async()=>{RD[c.id]=await(await fetch('r_'+c.id+'.json')).json()}),async()=>{const j=await(await fetch('props.json')).json();for(const k in j.meshes)PG[k]=propGeo(j.meshes[k]);TREE_R=j.trees},...['pano_day','pano_sunset','pano_night'].map(n=>()=>loadTex(n+'.webp',{an:1})),()=>loadTex('snow_ink.webp',{rep:1,lin:1}),()=>loadTex('snow_nrm.webp',{rep:1,lin:1}),()=>loadTex('rock_ink.webp',{rep:1}),()=>loadTex('spruce_branch.webp'),()=>loadTex('tree_far.webp'),()=>loadTex('chalet_atlas.webp'),()=>loadTex('chalet_emit.webp'),()=>loadTex('crowd.webp')];$('lt').textContent='Inking the mountain';
 await Promise.all(jobs.map(async f=>{await f();$('bar').style.width=(++got/jobs.length*62)+'%'}));buildPano();await bar(66,'Planting trees you will hit');buildDecor();""")
r("await bar(55,'Pouring","await bar(76,'Pouring");r("await bar(78,'Waking up the Yeti')","await bar(86,'Lacing up the crew')")
r("all.forEach(r=>r.look.gear.traverse(o=>o));","")
r("fetch('r_'","fetch('./r_'");
# voices
r("let voice=store.get('mc',false);","let voice=store.get('mc7',true);");r("store.set('mc',voice)","store.set('mc7',voice)")
r("function speak(t){","let VO=null;try{speechSynthesis.onvoiceschanged=()=>{VO=speechSynthesis.getVoices().filter(v=>/^en/i.test(v.lang))};VO=speechSynthesis.getVoices().filter(v=>/^en/i.test(v.lang))}catch{}\nfunction speak(t,p=.7,rt=1.15){")
r("u.rate=1.2;u.pitch=.7;","u.lang='en-US';const m=VO&&(VO.find(v=>(p<1?/aaron|alex|daniel|fred|guy|david|male/i:/samantha|ava|allison|zira|female/i).test(v.name))||VO.find(v=>/en.US/i.test(v.lang)));if(m)u.voice=m;u.rate=rt;u.pitch=p;")
s=s.replace("(player.un>0||player.inf)?.55+.2*Math.sin(now*8):0","(player.un>0||player.inf)?.7:0")
r("hsl.set(r.c.gear[0]=='#111426'?r.c.gear[1]:r.c.gear[0])","hsl.set(LOOKS[r.c.id].acc)")
open('/home/claude/v2/index.html','w').write(s)
