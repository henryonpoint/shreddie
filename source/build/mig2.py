exec(open('/home/claude/v2/mig.py').read().split("open('/home/claude/v2/index.html','w')")[0])
i=s.index("<style>\n#menu{");j=s.index("<style>\n#hud{");s=s[:i]+F('menu.html')+s[j:]
r("Kanit:ital,wght@0,500;0,700;1,700;1,900&display=swap","Kanit:ital,wght@0,500;0,700;1,700;1,900&family=Permanent+Marker&display=swap")
r(":root{color-scheme:dark;",":root{color-scheme:dark;--acc:#2bffd5;")
r("let TREE_R=[];","const TREE_R=[{uv:[.0029,.002,.3301,.7303],height_m:13.65,width_m:6.16},{uv:[.3359,.002,.6631,.5474],height_m:11.55,width_m:6.98},{uv:[.6689,.002,.9961,.565],height_m:9.45,width_m:5.53}];");r("TREE_R=j.trees}","}")
r("ROW={x0:.45,y0:1.2,","ROW={x0:-3.3,y0:1.2,")
r("alphaTest:.45,side:T.DoubleSide}),{key:'tree',pre:'tRim=0.;tHalf=.4;'}","alphaTest:.45,vertexColors:true,side:T.DoubleSide}),{key:'tree',pre:'tRim=0.;tHalf=.4;diffuseColor.rgb*=1.25;',nrm:'normal=normalize(vNormal);'}")
r("{key:'treef',pre:'tRim=0.;tHalf=0.;'}","{key:'treef',pre:'tRim=0.;tHalf=0.;diffuseColor.rgb*=1.1;',nrm:'normal=normalize(vNormal);'}")
r("emissiveMap:TX.chalet_emit,emissiveIntensity:1.5,","emissiveMap:TX.chalet_emit,emissiveIntensity:1.5,vertexColors:true,")
# studio scene for the character select
r("/* ---------- game flow ---------- */","""/* ---------- character select studio ---------- */
const MS=new T.Scene(),mcam=new T.PerspectiveCamera(30,1,.1,60),ML=new T.DirectionalLight('#fff4e0',1.35);ML.position.set(-2.4,4,-4.2);MS.add(ML,ML.target);
const ACC={value:C('#2bffd5')},ring=new T.Mesh(new T.TorusGeometry(1.16,.017,8,90),new T.MeshBasicMaterial());ring.rotation.x=PI/2;ring.position.y=.02;MS.add(ring);const ring2=new T.Mesh(new T.TorusGeometry(1.42,.007,8,90),ring.material);ring2.rotation.x=PI/2;ring2.position.y=.01;MS.add(ring2);
const mbg=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{acc:ACC,time:U.time,res:{value:new T.Vector2(1,1)},cx:{value:.5}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,.999,1.);}',fragmentShader:`varying vec2 v;uniform vec3 acc;uniform float time,cx;uniform vec2 res;void main(){vec2 p=(v-vec2(cx,.6))*vec2(res.x/res.y,1.);vec3 c=mix(vec3(.018,.014,.05),acc*.30+vec3(.02,.01,.06),smoothstep(.75,.0,length(p*vec2(1.,.8))));
 float g=gl_FragCoord.x+gl_FragCoord.y*.35;vec2 q=mat2(.707,-.707,.707,.707)*gl_FragCoord.xy/(res.y*.0125);float d=length(fract(q)-.5);float rr=.42*smoothstep(.62,.1,length(p-vec2(.0,.02)))*(.75+.25*sin(time*1.3));c=mix(c,acc*.55,step(d,rr)*.55);
 float s=(v.x-v.y*.28*res.y/res.x);float e=abs(s-(cx-.40*min(1.,res.y/res.x)));float e2=abs(s-(cx+.23*min(1.,res.y/res.x)));c+=acc*(smoothstep(.006,.0,e)+smoothstep(.006,.0,e2))*.8+acc*(exp(-e*26.)+exp(-e2*26.))*.16;
 float fl=smoothstep(.36,.0,abs(p.y+.33));c+=acc*fl*exp(-abs(p.x)*3.)*.35;gl_FragColor=vec4(c,1.);}`}));mbg.frustumCulled=false;mbg.renderOrder=-5;MS.add(mbg);
function portraits(){const P=new T.Scene(),L=new T.DirectionalLight('#fff4e0',1.35),pc=new T.PerspectiveCamera(17,1,.1,20);L.position.set(-2,3,-4);P.add(L);const op=R.getPixelRatio();R.setPixelRatio(1);R.setSize(180,200,false);pc.aspect=.9;pc.updateProjectionMatrix();TU.amb.value.set('#5a62b8').multiplyScalar(.62);TU.rimK.value=1.2;TU.px.value=.7;const tm=R.outputColorSpace;
 all.forEach((r,i)=>{r.mode='idle';for(let k=0;k<30;k++)r.look.pose(r,.05,1);r.look.root.position.set(0,0,0);r.look.root.quaternion.identity();r.look.root.rotation.y=.35;r.look.piv.rotation.set(0,0,0);r.look.piv.position.set(0,.85*r.c.s,0);P.add(r.look.root);r.look.root.updateMatrixWorld(true);TU.rimC.value.set(LOOKS[r.c.id].acc);const h=V().setFromMatrixPosition(r.look.body.B.head.matrixWorld);pc.position.set(h.x,h.y+.16,h.z-2.55);pc.lookAt(h.x,h.y+.09,h.z);R.setClearColor(0,0);R.setRenderTarget(null);R.clear();R.render(P,pc);const c=document.createElement('canvas');c.width=180;c.height=200;c.getContext('2d').drawImage(canvas,0,0);$('chips').children[i].replaceChildren(c);S.add(r.look.root)});R.setPixelRatio(op)}

/* ---------- game flow ---------- */""")
r("new RenderPass(S,cam)","RP=new RenderPass(S,cam)") if "comp.addPass(RP" in s else r("comp.addPass(new RenderPass(S,cam));","const RP=new RenderPass(S,cam);comp.addPass(RP);")
r("$('nm').textContent=c.nm;","$('nm').textContent=c.nm;{const a=LOOKS[c.id].acc;document.documentElement.style.setProperty('--acc',a);ACC.value.set(a);ring.material.color.set(a).multiplyScalar(2.2);const h=$('shout');h.textContent=c.shout;h.classList.remove('go');void h.offsetWidth;h.classList.add('go');const w=$('nm');w.style.fontSize='';const over=w.scrollWidth/w.clientWidth;if(over>1)w.style.fontSize=parseFloat(getComputedStyle(w).fontSize)/over*.98+'px';if(window.__ok&&state=='menu')speak(c.shout,c.vp,c.vr)}")
r("$('chips').innerHTML=CAST.map(c=>`<button>${c.id}</button>`)","$('chips').innerHTML=CAST.map(c=>`<button aria-label=\"${c.nm}\"></button>`)")
r("'Your best with '+c.id+': '+b.toLocaleString():'No score yet with '+c.id","'Best: '+b.toLocaleString():'No score yet'")
r("'MC voice: '+","'Voice: '+")
r("cntT=0;cntN=0;runT=0;zone=0;finT=0;finP=0;show('hud');","cntT=-1.5;cntN=0;runT=0;zone=0;finT=0;finP=0;show('hud');all.forEach(q=>S.add(q.look.root));")
r("camInit=true;E.tn._t=E.tp._t=null;","camInit=true;callT=0;{const c=player.c;const v=voice;voice=false;say(c.shout,3);voice=v;callT=0;speak(c.shout,c.vp,c.vr)}E.tn._t=E.tp._t=null;")
r("want=V(r.x+lerp(7,0,k),r.y+lerp(1.2,4.2,k),-r.d+lerp(-7,8.4,k));tgt=V(r.x,r.y+lerp(1.2,.6,k),-r.d-lerp(0,9,k));","const z0=ss(-1.5,0,cntT);want=V(r.x+lerp(lerp(1.5,2.6,z0),0,k),r.y+lerp(1.45,3.1,k),-r.d+lerp(lerp(-2.9,-4,z0),5.6,k));tgt=V(r.x,r.y+lerp(1.5,.9,k),-r.d-lerp(0,7,k));")
r("const k=ss(0,2.6,cntT);","const k=ss(.2,2.5,cntT);")
r("for(const q of all){q.mode='';q.charge=clamp(cntT/2.5,0,.8)}","for(const q of all){q.mode=q===r&&cntT<-.1?'win':'';q.charge=clamp(cntT/2.5,0,.8)}")
# menu frame
i=s.index("if(state=='menu'){r.mode='idle';");j=s.index("r.look.pose(r,g||dt,now);",i)
s=s[:i]+"if(state=='menu'){r.mode='idle';r.steer=0;if(r!==player){r.look.root.visible=false;continue}const L=r.look.root;if(L.parent!==MS)MS.add(L);L.position.set(0,0,0);L.rotation.set(0,.12+Math.sin(now*.5)*.1,0);r.look.piv.rotation.set(0,0,0);r.look.piv.position.set(0,.85*r.c.s,0);L.visible=true}else if(r!==player&&!rivals.includes(r)){r.look.root.visible=false;continue}"+s[j:]
r("r.look.root.visible=state!='menu'||r===player;if(r.d-player.d>260","r.look.root.visible=true;if(state!='menu'){const f=Math.abs(r.d-player.d);r.look.body.ink.visible=f<70;r.look.body.mesh.castShadow=f<45}if(r.d-player.d>260")
r(" FLOAT.gate.visible=state!='menu';mood(player.d);fx(g);camera(dt);"," RP.scene=state=='menu'?MS:S;RP.camera=state=='menu'?mcam:cam;if(state=='menu'){TU.amb.value.set('#4a4fae').multiplyScalar(.62);TU.rimC.value.copy(ACC.value);TU.rimK.value=1.25;U.night.value=0;const a=innerWidth/innerHeight,land=a>=1;mcam.aspect=a;mcam.fov=land?30:38;const D=land?5.6:6.1;mcam.position.set(0,1.35,-D);mcam.lookAt(0,land?1.1:.42,0);mcam.updateProjectionMatrix();if(land)mcam.setViewOffset(innerWidth,innerHeight,innerWidth*.23,0,innerWidth,innerHeight);else mcam.clearViewOffset();mbg.material.uniforms.res.value.set(innerWidth*px,innerHeight*px);mbg.material.uniforms.cx.value=land?.27:.5;ring.material.color.copy(ACC.value).multiplyScalar(1.7+Math.sin(now*3)*.4);fin.uniforms.sp.value=fin.uniforms.un.value=0;bloom.strength=.12;snd.tick(null,false);return}mood(player.d);fx(g);camera(dt);")
r("size();sel=clamp(sel|0,0,6);menu();","portraits();size();sel=clamp(sel|0,0,6);menu();")
r("window.__g={frame,R,","window.__g={frame,R,S,RP,TU,LOD,")
r("frame(.016);R.compile(S,cam);comp.render(.016);","frame(.016);comp.render(.016);await bar(97);R.compile(S,cam);")
r("D=(por?4.2:4.1)+v*.45+au*.8-(r.grab&&r.grab.sig?.7:0),h=(por?1.55:1.4)+au*.3,","D=(por?3.35:3.3)+v*.35+au*.7-(r.grab&&r.grab.sig?.4:0),h=(por?1.3:1.15)+au*.25,")
r("c+=acc*fl*exp(-abs(p.x)*3.)*.35","c+=acc*fl*exp(-abs(p.x)*3.)*.12")
r("dir:[-.55,.62,-.42],n:0","dir:[-.62,.6,.4],n:0");r("dir:[-.55,.6,-.45],n:0","dir:[-.62,.58,.4],n:0");r("dir:[.45,.55,-.7],n:1","dir:[.55,.6,.42],n:1",True)
r("pre:'tSpec=1.;'}),add=","pre:'tSpec=.25;'}),add=")
r("const rm=std({vertexColors:true});","const rm=std({vertexColors:true,color:C('#fff').multiplyScalar(1.9)});")
r('hc=lerp(Math.atan(cxs(r.d)),r.H,.7)','hc=lerp(Math.atan(cxs(r.d)),r.H,.82)')
r("const rk=place();","const rk=state=='fin'||state=='res'?finP:place();")
i=s.index('content="Stupid Steep is');j=s.index('">',i);s=s[:i]+'content="Stupid Steep is a 3D arcade downhill snowboard and ski trick racing game drawn like a playable comic book, with inked outlines and cel shading. Pick one of seven riders such as Shredder, launch off kickers, spin, flip, grab and grind rails, go Unhinged for signature tricks and race five rivals from bright alpine snow through a sunset ice canyon to a neon night village. Similar in genre to early 2000s extreme snowboarding games.'+s[j:]
open('/home/claude/v2/index.html','w').write(s)
