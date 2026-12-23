# ================= MANY MOUNTAINS =================
def cut(a,b,new,inc=False):
    global s
    i=s.index(a);j=s.index(b,i)+(len(b) if inc else 0);s=s[:i]+new+s[j:]
_o=lambda f:open('/home/claude/v2/'+f).read()
cut("/* ---------- mountain shape ---------- */","const rampAt=(d,u)=>",_o('lv_core.js'))
# paint, rails and gates read the current mountain
r("const chev=paint('#e0142f','#ff6a1f'),chev2=paint('#e0142f','#ffb400',1);","const chev=paint(LC.dye[0],LC.dye[1]),chev2=paint(LC.dye[0],LC.dye[2],1);")
r("const nt=r.d>2850,nm","const nt=r.d>LC.nt,nm");r("nt=r.a>2850,col","nt=r.a>LC.nt,col")
r("for(let i=0;i<4300;i++){const d=rr(-140,LEN+350)","for(let i=0;i<4300*LC.tk*LEN/4200;i++){const d=rr(-140,LEN+350)")
r("if(z<.36||(d>1700&&d<2100)||inShort(d,u,12))continue;if(d>2850&&","if(z<.36||(!LI&&d>1700&&d<2100)||(LI&&inClear(d,20)&&Math.abs(u)<w+34)||inShort(d,u,12))continue;if(LI==1&&d>1480&&Math.abs(u)<w+44)continue;if((d>LC.nt||(LC.village&&d>LC.village))&&")
r("for(let i=0;i<80;i++){const d=rr(290,2780)","for(let i=0;i<LC.ob;i++){const d=rr(290,LI==1?1450:LI==2?3000:2780)")
r("if(near(d,u,7)||(d>1700&&d<2110))continue;","if(near(d,u,7)||(LI?inClear(d,20):d>1700&&d<2110))continue;")
r("['tree_a','tree_b','tree_c'].forEach((n,i)=>instLOD","LC.tk&&['tree_a','tree_b','tree_c'].forEach((n,i)=>instLOD")
r("for(let i=0;i<620;i++){const d=rr(-60,LEN+300),s=rnd()<.5?-1:1,u=s*(halfW(d)+rr(8,80)),k=rr(.7,3.6);if(inShort(d,u,14))continue;","for(let i=0;i<LC.rk;i++){const d=rr(-60,LEN+300),s=rnd()<.5?-1:1,u=s*(halfW(d)+rr(8,80)),k=rr(.7,3.6)*LC.rkS;if(inShort(d,u,14)||(LI&&inClear(d,10)&&Math.abs(u)<halfW(d)+22))continue;")
r("color:C('#fff').multiplyScalar(1.9)}","color:C(LC.rkC).multiplyScalar(1.9)}")
r(" /* ice, zone two */"," if(!LI){/* ice, zone two */");r(" /* truss gates */"," }\n /* truss gates */")
cut(" gate(2,'DROP IN'"," /* billboards */"," LC.gates.forEach(g=>gate(...g));\n")
cut(" const bb=[[180,-1"," bb.forEach("," const bb=LC.bb;\n")
r("emissiveIntensity:d>2800?.6:.12","emissiveIntensity:d>LC.nt-60?.6:.12");r("n=d>2800,tx=signTex","n=d>LC.nt-50,tx=signTex")
r(" {const H=[[],[],[]];for(let d=2905;"," if(LC.village){const H=[[],[],[]];for(let d=LC.village+5;")
r("for(let d=2920;d<LEN;d+=46){if(RAMPS","if(LC.village)for(let d=LC.village+20;d<LEN;d+=46){if(RAMPS")
r("for(let d=2900;d<LEN;d+=60)who(d,16,28);","for(let d=LC.zg[1]+30;d<LEN;d+=60)who(d,16,28);")
r("put(1075,1);put(1340,-1);put(2790,-1);","LC.stands.forEach(q=>put(...q));")
r(" buildCrowd();\n"," if(LI){mats();[NOP,decorJapan,decorSwiss,decorHimal][LI]()}\n buildCrowd();\n")
r("for(let d=60;d<2860;d+=4){","const bE=Math.min(LC.nt,LEN-140);for(let d=60;d<bE+10;d+=4){");r("(!on||d>2850)&&st0","(!on||d>bE)&&st0")
r("ry,'#6b4128'),bx(1.1,.6,1.1","ry,LC.shC[0]),bx(1.1,.6,1.1");r("p.z,ry,'#8d97ad'))}const c=wp","p.z,ry,LC.shC[2]))}const c=wp");r("c.z,ry,'#7d4d30'","c.z,ry,LC.shC[1]")
r("q.a>2800?.9:.12","q.a>LC.nt-50?.9:.12")
r(" /* cable cars */\n {"," /* cable cars */\n if(LI==0||LI==2){");r("for(let d=-100;d<1900;d+=60)cable","for(let d=-100;d<(LI?1180:1900);d+=60)cable");r("for(let i=0;i<14;i++){const g=inked(new T.Mesh(PG.gondola","for(let i=0;i<(LI?9:14);i++){const g=inked(new T.Mesh(PG.gondola")
r("color:['#ff5a6e','#ffd24a','#6fd0ff','#ffffff'][i%4]","color:LI?['#ff3a4a','#ffffff'][i%2]:['#ff5a6e','#ffd24a','#6fd0ff','#ffffff'][i%4]")
r("for(let d=2920;d<LEN+100;d+=130)for(const s of[-1,1]){const m=new T.Mesh(bg,new","if(!LI)for(let d=2920;d<LEN+100;d+=130)for(const s of[-1,1]){const m=new T.Mesh(bg,new")
# terrain
r("z=d<1450?0:d<2850?1:2;","z=d<LC.z[0]?0:d<LC.z[1]?1:2;")
r("uniforms:{nT:U.nT,night:U.night,sunC:U.sunC,sI","uniforms:{dR:{value:V(...LC.dR)},dB:{value:V(...LC.dB)},rT:{value:V(...LC.rT)},nT:U.nT,night:U.night,sunC:U.sunC,sI")
r("fpars:'uniform float night;uniform vec3 sunC;uniform sampler2D sI","fpars:'uniform float night;uniform vec3 sunC,dR,dB,rT;uniform sampler2D sI")
r("vec3 red=vec3(.80,.03,.11),blu=vec3(.04,.22,.82);","rk*=rT;vec3 red=dR,blu=dB;")
# light per mountain
cut("const MOOD=[","function mood(d){","const MD_=a=>a.map(m=>{m={...m};for(const k of['top','mid','hor','fog','sun','hs','hg','am','rc'])m[k]=C(m[k]);m.dir=V(...m.dir).normalize();m.fd??=lerp(.0016,.0021,m.n);m.st??=0;return m});\n"+_o('lv_mood.js')+"\nLEVELS.forEach((l,i)=>l.mood=MD_(MOODS[i]));\n")
r("let i=0;while(MOOD[i+1].d<d)i++;const a=MOOD[i],b=MOOD[i+1]","const MOOD=LC.mood;let i=0;while(MOOD[i+1].d<d)i++;const a=MOOD[i],b=MOOD[i+1]")
r("{const n=ss(2500,2950,d),k=ss(1300,1750,d)*(1-n);PANO.value.set(Math.max(0,1-k-n),k,n)}","{const n=ss(LC.pw[2],LC.pw[3],d),k=ss(LC.pw[0],LC.pw[1],d)*(1-n);PANO.value.set(Math.max(0,1-k-n),k,n)}U.aur.value=LC.aur;{const w=flakes.material.uniforms,q=lerp(a.st,b.st,t);w.st.value=q;w.wt.value=(w.wt.value||0)+sdt*(3+q*34)}")
r("fog.density=lerp(.0016,.0021,U.night.value)}","fog.density=lerp(a.fd,b.fd,t)}")
r("party:{value:0}};","party:{value:0},aur:{value:1}};");r("uniform float time,night,dusk;uniform vec3 sunDir","uniform float time,night,dusk,aur;uniform vec3 sunDir");r(" c+=night*a*mix("," c+=night*aur*a*mix(")
# weather
r("time:U.time,h:{value:800}},vertexShader:`uniform vec3 c;uniform float time,h;varying float a;","time:U.time,st:{value:0},wt:{value:0},h:{value:800}},vertexShader:`uniform vec3 c;uniform float time,h,st,wt;varying float a;")
r("p.x+=sin(time+position.z*30.)*1.2;p=mod","p.x+=sin(time+position.z*30.)*1.2+wt*(.8+position.y*.4)*step(.001,st);p.y-=st*wt*.12;p=mod");r("gl_PointSize=h*.07/max(-q.z,1.);","gl_PointSize=h*(.07+st*.07)/max(-q.z,1.);")
# backdrop swaps textures in place
r("a:{value:TX.pano_day},b:{value:TX.pano_sunset||TX.pano_day},c:{value:TX.pano_night||TX.pano_day}","a:PT[0],b:PT[1],c:PT[2]");r("const range=new T.Group();","const PT=[{value:null},{value:null},{value:null}];const range=new T.Group();")
r("*texture2D(c,u)*w.z","*texture2D(c,u)*w.z") if 0 else None
# flow
r("if(q.mn","if(q.mn") if 0 else None
r("const z=r.d>2870?3:r.d>1480?2:1;","const z=r.d>LC.zg[1]?3:r.d>LC.zg[0]?2:1;");r("['','','Brain Freeze','Neon Nowhere'][z]","LC.zn[z]")
r("(U.night.value>.7&&r.d>2850||","(U.night.value>.7&&r.d>LC.nt&&LI!=3||")
r(" for(const g of GOND){const u=g.userData.g;"," for(const f of ANIM)f(dt,r);\n for(const g of GOND){const u=g.userData.g;")
r("const PRE=[];function frame(dt)",_o('lv_load.js')+"\nconst PRE=[];function frame(dt)")
r("...['pano_day','pano_sunset','pano_night'].map(n=>()=>loadTex(n+'.webp',{an:1})),","")
r("$('lt').textContent='Inking the mountain';","$('lt').textContent='Inking the mountain';BASE.push(...S.children);")
r("buildPano();await bar(66,'Planting trees you will hit');buildDecor();buildPick();bucket();await bar(76,'Pouring 14 million tons of snow');buildTerrain();await bar(86,'Lacing up the crew');","await bar(66,'Planting trees you will hit');buildPano();await buildWorld(lvl,(p,t)=>bar(66+p*20,t));await bar(86,'Lacing up the crew');")
cut("comp.setPixelRatio(1);comp.setSize(48,48);{const ps=RP.scene","RP.scene=ps;RP.camera=pc}size();","await warm();",True)
r("setTimeout(()=>$('load').remove(),450);","setTimeout(()=>$('load').remove(),450);")
r("window.__g={ground,","window.__g={LEVELS,course,go,terr,halfW,get LEN(){return LEN},get lvl(){return LI},SHEDS,RAMPS,OBST,LC:()=>LC,WORLD,shotAt,BUCK,WIDE,LOD,vis:d=>{for(const g of BUCK){const v=g.userData.d-d;g.visible=v>-60&&v<FARD}for(const w of WIDE)w.o.visible=true;for(const l of LOD){const v=l.d-d,n=v>-80&&v<NEAR;l.a.visible=n;l.b.visible=!n&&v>-160&&v<1500}for(const f of ANIM)f(.016,{d,r:0})},ground,")
# menu: rider first, then the mountain
r("$('go').onclick=start;$('again').onclick=start;$('swap').onclick=menu;","$('go').onclick=()=>{snd.init();picker()};$('again').onclick=start;$('swap').onclick=menu;$('mtn').onclick=()=>{snd.init();menu();picker()};")
r("for(const i of['menu','hud','res','pau'])","for(const i of['menu','lvls','hud','res','pau'])")
r('<button id="again">Run it back</button><button id="swap">Swap rider</button></div>','<button id="again">Run it back</button><button id="mtn">New mountain</button><button id="swap">Swap rider</button></div>')
r(".pan .b button+button{background:var(--cy);color:var(--ink)}",".pan .b button+button{background:var(--cy);color:var(--ink)}#res .b button:first-child{grid-column:1/-1}#res .b #swap{background:#fff}")
r('<div id="hud" class="scr hide">',_o('lv_menu.html')+'<div id="hud" class="scr hide">')
r("id=player.c.id,b=store.get('best',{})","id=player.c.id,bk=LI?'best_'+LC.id:'best',b=store.get(bk,{})");r("store.set('best',b)}","store.set(bk,b)}")
r("['Your best with '+id,","['Mountain',LC.nm],['Your best with '+id,")
r("'Best: '+b.toLocaleString():'No score yet'","'Best: '+b.toLocaleString():'No score yet'")
r("const b=store.get('best',{})[c.id];","const b=Math.max(0,...LEVELS.map(l=>store.get(l.cl_||(l===LEVELS[0]?'best':'best_'+l.id),{})[c.id]||0));")
# music takes on the place
r("const m=riff[(i+(bar%4==3?4:0))%16];","const m=(LC.riff||riff)[(i+(bar%4==3?4:0))%16];");r("n=ch[(bar>>1)%4],z=nx","n=(LC.ch||ch)[(bar>>1)%4],z=nx")
r("if(play&&bar%8>3&&[0,3,6,8,11,14].includes(i))osc('triangle',mf([36,39,41,43,46,48][(i*7+bar*3)%6]+n),z,.2,hot?.17:.1,lp);","if(play&&bar%8>(LI?1:3)&&[0,3,6,8,11,14].includes(i)){const L=LC.lead||[36,39,41,43,46,48],k=LC.lk||'triangle';osc(k,mf(L[(i*7+bar*3)%6]+n),z,LI==1?.34:.2,(hot?.17:.1)*(k=='triangle'?1.25:.42),lp,0,k=='triangle'?0:2600)}if(LI==2&&play&&i%8==4)osc('square',830,z,.09,.045,lp,0,2400);if(LI==3&&i==0)osc('sawtooth',mf(n),z,s16*15,.16,lp,0,500);")
r("/* ---------- light and mood down the hill ---------- */",_o('lv_decor.js')+"\n/* ---------- light and mood down the hill ---------- */")
r("snowboard and ski trick racing game","snowboard and ski trick racing game with four mountains (Neon Nowhere, Japan, the Swiss Alps and the Himalayas)")
r("sel=store.get('rider7',0),","sel=store.get('rider7',0),lvl=clamp(store.get('lvl',0)|0,0,3),")

r("vec3 b=vec3(60.,34.,60.);vec3 p=position*b;p.y-=time*(2.+position.x*2.)","vec3 b=mix(vec3(60.,34.,60.),vec3(34.,20.,34.),step(.3,st));vec3 p=position*b;p.y-=time*(2.+position.x*2.)")
r("(.07+st*.07)","(.07+st*.09)")
r("fogC:U.fogC},vertexShader:'varying vec2 v;","fogC:U.fogC,st:flakesSt},vertexShader:'varying vec2 v;");r("uniform sampler2D a,b,c;uniform vec3 w,fogC;","uniform sampler2D a,b,c;uniform vec3 w,fogC;uniform float st;");r("float f=1.-smoothstep(.12,.42,v.y);","float f=max(1.-smoothstep(.12,.42,v.y),st*.96);")
r("const PT=[","const flakesSt={value:0};const PT=[");r("time:U.time,st:{value:0},wt","time:U.time,st:flakesSt,wt")
r("range.position.set(cam.position.x,cam.position.y,cam.position.z)","range.position.set(cam.position.x,cam.position.y+(LC.py||0),cam.position.z)")

r("st:flakesSt},vertexShader:'varying vec2 v;","st:flakesSt,nd:PND},vertexShader:'varying vec2 v;");r("uniform float st;void","uniform float st,nd;void") if "uniform float st;void" in s else r("uniform float st;","uniform float st,nd;")
r("texture2D(c,u)*w.z;","texture2D(c,u)*w.z;k.rgb*=mix(vec3(1.),vec3(.30,.34,.74),nd);")
r("const PT=[","const PND={value:0};const PT=[")
r("U.aur.value=LC.aur;","U.aur.value=LC.aur;PND.value=(LC.pd||0)*lerp(a.n,b.n,t);")
# ================= TAPS THAT ALWAYS LAND, MOUNTAIN ON THE FRONT SCREEN =================
r("document.addEventListener('touchmove',e=>{if(!e.target.closest?.('.pan'))e.preventDefault()},{passive:false});","""document.addEventListener('touchmove',e=>{if(state=='run'||state=='count')if(!e.target.closest?.('.pan'))e.preventDefault()},{passive:false});
/* menus act the moment the finger lifts, even if it slid a little; the browser's own late click is then ignored */
{let t=null,mute=0;const near_=(b,e,m)=>{const r=b.getBoundingClientRect();return e.clientX>r.left-m&&e.clientX<r.right+m&&e.clientY>r.top-m&&e.clientY<r.bottom+m};
 const find=e=>{const b=e.target.closest?.('button');if(b)return b.closest('#pad')?null:b;const g=e.target.closest?.('#pick,#lvls,.pan');return g?[...g.querySelectorAll('button')].find(q=>near_(q,e,7))||null:null};const off=()=>{t?.b.classList.remove('hit');t=null};
 document.addEventListener('pointerdown',e=>{if(e.button||(t&&t.id!=e.pointerId&&performance.now()-t.at<1500))return;off();const b=find(e);if(b){t={b,id:e.pointerId,at:performance.now()};b.classList.add('hit')}},true);
 document.addEventListener('pointerup',e=>{if(!t||t.id!=e.pointerId)return;const b=t.b;off();if(near_(b,e,30)&&b.isConnected){mute=performance.now()+600;b.onclick?.(e)}},true);
 document.addEventListener('pointercancel',e=>{if(t&&t.id==e.pointerId)off()},true);
 document.addEventListener('click',e=>{if(e.isTrusted&&e.detail>0&&performance.now()<mute){e.preventDefault();e.stopImmediatePropagation()}},true)}""")
r('    <button id="go">Drop in</button>','    <button id="lv" aria-label="Change mountain"><span><small>Mountain</small><b id="lvn"></b></span><em>Change</em></button>\n    <button id="go">Drop in</button>')
r("#go:active{background:#fff}","""#go:active,#go.hit{background:#fff}#chips button.hit{background:#fff}#chips button.hit canvas{filter:none}#lvls button.hit,.pan button.hit,#lv.hit{filter:brightness(1.3)}
#lv{position:relative;height:62px;width:100%;transform:skewX(-10deg);background:#1c1b3a center 42%/cover;border:2px solid #ffffff55;overflow:hidden;text-align:left}
#lv::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0b0a1eee 20%,#0b0a1e55 60%,#0b0a1ecc)}
#lv>*{position:absolute;transform:skewX(10deg);font-style:normal}#lv>span{left:18px;top:7px}#lv small{display:block;font:500 13px/1.1 Kanit,sans-serif;color:#dfe3f5}#lv b{display:block;font:italic 900 26px/1.05 Kanit,sans-serif;white-space:nowrap;text-shadow:2px 2px 0 #0b0a1e}
#lv em{right:16px;top:50%;translate:0 -50%;font:700 15px/30px Kanit,sans-serif;background:#fff;color:#0b0a1e;padding:0 13px}""")
r("#go{height:44px;font-size:24px}","#go{height:44px;font-size:24px}#lv{height:44px}#lv>span{top:4px}#lv small{font-size:11px}#lv b{font-size:20px}#lv em{line-height:26px;font-size:13px}")
r("$('go').onclick=()=>{snd.init();picker()};","$('go').onclick=()=>{snd.init();go(lvl)};$('lv').onclick=()=>{snd.init();picker()};")
r("menu();picker()};$('quit')","menu();picker(true)};$('quit')")
r("function picker(){const B=","let ride=false;const showLv=()=>{const l=LEVELS[lvl];$('lvn').textContent=l.nm;$('lv').style.backgroundImage=`url(lv_${l.id}.webp)`;const b=store.get(lvl?'best_'+l.id:'best',{})[CAST[sel].id];$('best').textContent=b?'Best here: '+b.toLocaleString():'No score here yet'};\nfunction picker(r=false){ride=r;const B=")
r("c.onclick=()=>{snd.init();go(i)});","c.onclick=()=>{snd.init();if(ride)return go(i);lvl=i;store.set('lvl',i);showLv();show('menu')});")
r("$('best').textContent=b?'Best: '+b.toLocaleString():'No score yet';lineup()}","showLv();lineup()}")
r("e.code=='Enter'&&document.activeElement.tagName!='BUTTON')start()","e.code=='Enter'&&document.activeElement.tagName!='BUTTON'&&$('lvls').classList.contains('hide'))go(lvl)")
r("$('load').style.opacity=0;","$('load').style.opacity=0;$('load').style.pointerEvents='none';")
r("lineup();if(drop)start()}","lineup();if(drop)start()}") 
r("@media(max-height:460px){#pick{gap:5px}","@media(max-aspect-ratio:1/1) and (max-height:700px){#bio{display:none}#mid{grid-template-columns:minmax(0,1fr)}#stats{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}#pick{gap:7px}#nm{font-size:clamp(36px,11.5vw,60px)}#lv{height:54px}#lv>span{top:4px}#lv b{font-size:23px}#go{height:52px;font-size:27px}#row button{min-height:34px}#logo{width:min(72vw,36vh)}#pick{padding-bottom:8px}}\n@media(max-aspect-ratio:1/1) and (min-height:700px){#pick{gap:8px}#bio{min-height:3em}#lv{height:58px}#go{height:56px}}\n@media(max-height:460px){#bio{display:none}#mid{grid-template-columns:minmax(0,1fr)}#stats{grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}#logo{width:50vh!important;top:8px!important}#pick{gap:5px}")
r("const D=land?5.2:5.9;mcam.position.set(0,1.35,-D);mcam.lookAt(0,land?1.16:1.47,0);","const sh=!land&&innerHeight<700,D=land?5.2:sh?6.3:5.9;mcam.position.set(0,1.35,-D);mcam.lookAt(0,land?1.16:sh?.98:1.3,0);")
