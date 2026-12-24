# ================= EL LOCO =================
r("LC=LEVELS[0];\nconst cx=",_o('lv_loco_c.js')+"LC=LEVELS[0];\nlet LIPS=[];\nconst cx=")
r("\nLEVELS.forEach((l,i)=>l.mood=MD_(MOODS[i]));","\n"+_o('lv_loco_m.js')+"LEVELS.forEach((l,i)=>l.mood=MD_(MOODS[i]));")
r("\n/* ---------- light and mood down the hill ---------- */","\n"+_o('lv_loco.js')+"\n/* ---------- light and mood down the hill ---------- */")
r("decorMoon,decorPark][LI]()","decorMoon,decorPark,decorLoco][LI]()")
s=s.replace("Aspen and the Moon)","Aspen, the Moon and a volcano called El Loco)").replace("with six mountains (","with seven mountains (")
# no carpentry here: every ramp is snow
r(" CLIFFS.forEach(([d])=>addR(d,0,24,22,8.4,1));",""" if(!LC.wild)CLIFFS.forEach(([d])=>addR(d,0,24,22,8.4,1));LIPS=RAMPS;
 if(LC.wild){LIPS=[];const lip=(d,u,w,l,h,m)=>{addN(d,u,w,l,h,m);const q=NAT[NAT.length-1];LIPS.push({d:q.d,u,w,l,h,m});};CLIFFS.forEach(([d])=>lip(d,0,2*halfW(d)-6,30,7.5,1));let sd=LC.seed*7919,k=0;const rn=()=>(sd=sd*16807%2147483647)/2147483647;for(let d=170;d<LEN-150;){const c=CLIFFS.find(q=>d>q[0]-95&&d<q[0]+75);if(c){d=c[0]+80;continue}const t=k++%5,s=rn()<.5?-1:1;
   if(t==0){lip(d,0,20,22,6.4);d+=74}else if(t==1){lip(d,-12,13,18,5.4);lip(d,12,13,18,5.4);d+=70}else if(t==2){for(let i=0;i<3;i++)addN(d+i*26,0,2*halfW(d)-10,13,2.5);d+=118}else if(t==3){lip(d,s*13,17,24,7.4);lip(d+14,-s*9,11,15,4.4);d+=84}else{lip(d,s*4,28,20,5.6);d+=72}}}""")
r("for(let d=LC.free?1e9:140;","for(let d=LC.free||LC.wild?1e9:140;")
r("let R0=RAMPS.filter(q=>q.d>r.d+2","let R0=LIPS.filter(q=>q.d>r.d+2")
r("RAMPS.forEach(r=>{add(r.d+(r.m?60:42),r.u,r.m?22:13)});","LIPS.forEach(r=>{add(r.d+(r.m?(LC.wild?95:60):42),r.u,r.m?(LC.wild?16:22):13)});")
r("RAMPS.forEach(r=>who(r.d+8,r.m?50:18));","RAMPS.forEach(r=>who(r.d+8,r.m?50:18));if(LC.wild)CLIFFS.forEach(q=>who(q[0]-16,34));")
r("for(const q of RAMPS){const i0=","for(const q of LIPS){const i0=")
r("color:nt?'#dfe8ff':","color:LC.wild?'#8a4a2a':nt?'#dfe8ff':")
r("new T.TubeGeometry(c,60,.15,8),std({color:LC","new T.TubeGeometry(c,60,LC.wild?.34:.15,8),std({color:LC")
r("metalness:.7,emissive:nt?col:'#000',emissiveIntensity:1.1","metalness:.7,emissive:LC.wild?'#ff5a1a':nt?col:'#000',emissiveIntensity:LC.wild?.12:1.1")
r("(rampAt(od,this.u)?.m?LC.hop:LC.hop*.6)","(rampAt(od,this.u)?.m||(LC.wild&&CLIFFS.some(c=>Math.abs(od-c[0])<8))?LC.hop:LC.hop*.6)")
r('inst(PG.grandstand,std({vertexColors:true}),L,true,1)}','if(LC.wild){L.length=CROWD.length=0}else inst(PG.grandstand,std({vertexColors:true}),L,true,1)}')
r("+(sl-.3)*13+","+(sl-.3)*13+(LC.fast||0)+")
r("rel=this.vy-(-.3*this.v)","rel=this.vy-(-(LC.wild?LC.sl:.3)*this.v)")
# lava in the cracks
r("mo:{value:LC.moon||0},sD","mo:{value:LC.moon||0},lv:{value:LC.lava||0},tm:U.time,sD")
r("uniform float night,mo;uniform vec3 sunC","uniform float night,mo,lv,tm;uniform vec3 sunC")
r("   totalEmissiveRadiance+=vG*night*.8*mix(1.,.5,rockK);","""   if(lv>.5){float g=smoothstep(.12,.8,night);float c1=abs(fbm(q*.045+n1*.25)-.5),c2=abs(fbm(q*.11+20.)-.5);float w=smoothstep(3.,9.,ov)*(.35+g),k=max(1.-smoothstep(.004,.012+.007*w,c1),(1.-smoothstep(.004,.014,c2))*.55*exp(-D*.03))*step(.3,w);float f=fbm(vec2(q.x*.5,q.y*.5+tm*.9));vec3 L=mix(vec3(1.,.12,.01),vec3(1.,.8,.2),smoothstep(.42,.6,f));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.02,.03),(1.-smoothstep(.02,.05,min(c1,c2+.012)))*step(.3,w)*.75);totalEmissiveRadiance+=L*k*w*(1.45-.5*g)*mix(1.,.5,smoothstep(60.,260.,D))+vec3(1.,.25,.05)*exp(-min(c1,c2)*42.)*w*.2;}
   totalEmissiveRadiance+=vG*night*.8*mix(1.,.5,rockK);""")
# picker: eight cards, el loco gets the hot seat at the end
r("repeat(7,minmax(0,1fr));gap:7px}","repeat(8,minmax(0,1fr));gap:6px}#cards button:nth-child(8){box-shadow:inset 0 0 0 3px #ffb400}#cards button:nth-child(8) b{color:#ffe600}")
r("#cards.mp{grid-template-rows:repeat(6,minmax(0,1fr))}","#cards.mp{grid-template-rows:repeat(7,minmax(0,1fr))}")
r("#cards button{grid-column:span 4}#cards button:nth-child(-n+3),#cards button:nth-child(7){grid-column:span 3}#cards.mp{grid-template-rows:repeat(2,minmax(0,1fr))}#cards.mp button{grid-column:span 4}","#cards button{grid-column:span 3}#cards.mp{grid-template-rows:repeat(2,minmax(0,1fr))}#cards.mp button:nth-child(n+5){grid-column:span 4}")

# look down the mountain, not across it
r("tgt=V(r.x+sx*7,r.y+(r.air?.6:-.1)-au*.4+(por?.15:.5),-r.d-cz*7);","tgt=V(r.x+sx*7,r.y+(r.air?.6:-.1)-au*.4+(por?.15:.5),-r.d-cz*7);if(LC.wild){const hg=r.air?clamp((r.y-ground(r.d+12,r.u))*.05,0,2.2):0;want.y+=.35+hg*.5;tgt.y-=1.5+hg}")
for a_,b_ in(("const t=LC.moon?PI","const t=LC.moon||LC.wild?PI"),("if(LC.moon){const d=LEN+132","if(LC.moon||LC.wild){const d=LEN+132"),("ease(LC.moon?4","ease(LC.moon||LC.wild?4"),("finT>(LC.moon?5","finT>(LC.moon||LC.wild?5")):r(a_,b_)
# giant falls deserve a kinder landing
r("if(wf>1||(wsp>1.15&&!onRail)","if(wf>(LC.wild?1.6:1)||(wsp>(LC.wild?1.42:1.15)&&!onRail)")
r("   const sp=c.sk,gk=this.grab?.72:1;if(","   const sp=c.sk,gk=this.grab?.72:1;if(LC.wild&&this.me&&this.airT>.8&&tl<.62)I={...I,x:0,y:0,...(tl<.22?{g1:false,g2:false}:{})};if(")
