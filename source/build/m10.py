# ================= THE MOON =================
r("LC=LEVELS[0];\nconst cx=",_o('lv_moon_c.js')+"LC=LEVELS[0];\nconst cx=")
r("\nLEVELS.forEach((l,i)=>l.mood=MD_(MOODS[i]));","\n"+_o('lv_moon_m.js')+"LEVELS.forEach((l,i)=>l.mood=MD_(MOODS[i]));")
r("\n/* ---------- light and mood down the hill ---------- */","\n"+_o('lv_moon.js')+"\n/* ---------- light and mood down the hill ---------- */")
r("decorHimal,decorAspen][LI]()","decorHimal,decorAspen,decorMoon][LI]()")
s=s.replace("five mountains (Neon Nowhere, Japan, the Swiss Alps, the Himalayas and Aspen)","six mountains (Neon Nowhere, Japan, the Swiss Alps, the Himalayas, Aspen and the Moon)")
assert 'six mountains' in s
# picker: six cards
r("#cards{display:grid;grid-template-rows:repeat(5,minmax(0,1fr));gap:9px}","#cards{display:grid;grid-template-rows:repeat(6,minmax(0,1fr));gap:8px}")
r("#cards button{grid-column:span 2}#cards button:nth-child(n+4){grid-column:span 3}","#cards button{grid-column:span 2}")
# gravity is a local custom
r("const GRAV=21,WORD='SHRED';","let GRAV=21;const WORD='SHRED';")
r("function course(i){LI=i;LC=LEVELS[i];","function course(i){LI=i;LC=LEVELS[i];GRAV=LC.g||21;U.moon.value=LC.moon||0;")
r("aur:{value:1}};","aur:{value:1},moon:{value:0}};")
r("p+=(this.airT-1.8)*500;return{n,p:p*(1+.25*(n.length-1)),G}","p+=(this.airT-1.8)*500;return{n,p:p*(LC.ps||1)*(1+.25*(n.length-1)),G}")
r("q.vy-=q.gr*dt;const k=1-q.dr*dt;","q.vy-=q.gr*(GRAV/21)*dt;const k=1-q.dr*dt;")
# sky: no weather up here
r("uniform float time,night,dusk,aur;uniform vec3 sunDir","uniform float time,night,dusk,aur,moon;uniform vec3 sunDir")
r("c=mix(c,cc*(.92+.5*pow(s,6.)),cl*.8);","c=mix(c,cc*(.92+.5*pow(s,6.)),cl*.8*(1.-moon));\n if(moon>.5){float mw=pow(clamp(1.-abs(dot(n,normalize(vec3(.55,-.35,.62)))),0.,1.),5.);float mk=fbm(n.xy*4.+n.z*3.);c+=mix(vec3(.30,.10,.62),vec3(.10,.45,.85),fbm(n.zx*3.))*mw*smoothstep(.34,.7,mk)*1.25;for(int i=0;i<2;i++){float q=i==0?46.:90.;vec2 g=vec2(atan(n.x,n.z)*q,n.y*q*1.3);vec2 id=floor(g);float r=h21(id+float(i)*31.);c+=step(i==0?.93:.9,r)*(1.-smoothstep(.0,i==0?.42*fract(r*91.)+.08:.2,length(fract(g)-.5)))*mix(vec3(1.),fract(r*57.)>.5?vec3(1.,.8,.55):vec3(.6,.85,1.),.6)*(.75+.35*sin(time*2.+r*200.))*(i==0?1.5:.8);}}")
# ground: dust and craters
r("rT:{value:V(...LC.rT)},nT","rT:{value:V(...LC.rT)},sT:{value:V(...(LC.sT||[1,1,1]))},mo:{value:LC.moon||0},sD:U.sunDir,nT")
r("uniform float night;uniform vec3 sunC,dR,dB,rT;","uniform float night,mo;uniform vec3 sunC,dR,dB,rT,sT,sD;")
r("snow=mix(snow,snow*vec3(.72,.86,1.02),band(n2+n1*.18,.66,.015)*.65);","snow=mix(snow,snow*vec3(.72,.86,1.02),band(n2+n1*.18,.66,.015)*.65);float cI=0.;if(mo>.5){snow*=sT;vec2 a=crt(q+n1*.35,5.5,.3)*exp(-D*.022),b=crt(q+31.+n1*.6,17.,.42)*exp(-D*.006),c=crt(q-77.+n1,52.,.55)*step(4.,ov);snow*=1.+a.x+b.x+c.x;cI=(a.y*.5+b.y*.7+c.y)*exp(-D*.008);snow=mix(snow,snow*vec3(.70,.62,.92),band(n2,.52,.02)*.55);}")
r("tInk=edge*.55*exp(-D*.004);tRim=0.;tHalf=.7*exp(-D*.02);","tInk=max(edge*.55*exp(-D*.004),cI*.5*(1.-rockK));tRim=0.;tHalf=.7*exp(-D*.02);")
r("  if(LI&&a>470)y-=","  if(LC.crat&&a>w+15)for(const q of LC.crat){const t=Math.hypot(d-q[0],u-q[1])/q[2];if(t<1.9)y+=(t<1?q[3]*(1.25*t*t-1):q[3]*.25*Math.exp(-(t-1)*4.5))*ss(w+15,w+30,a)}\n  if(LI&&a>470)y-=")
r("varying vec2 vT,vP;float rockK;'+GL_N,","varying vec2 vT,vP;float rockK;'+GL_N+'vec2 crt(vec2 q,float s,float p){vec2 g=q/s,id=floor(g);float r=h21(id+s),o=mix(.17,.40,h21(id+7.3));if(r>p)return vec2(0.);vec2 c=(fract(g)-.5-(vec2(h21(id+3.),h21(id+5.))-.5)*(1.-2.2*o))/o;float d=length(c),l=dot(c/max(d,.01),normalize(sD.xz));float fl=1.-smoothstep(.80,.84,d),rm=smoothstep(.80,.84,d)*(1.-smoothstep(1.02,1.07,d));return vec2(fl*(step(.42,d)*mix(-.20,.44,step(0.,l))*-1.-.17)*1.+rm*mix(-.12,.30,step(-.2,l)),smoothstep(.035,.0,abs(d-.83))+smoothstep(.05,.0,abs(d-1.05))*.6);}',")
# locals in the cheap seats
r("map:TX.crowd,alphaTest:.5","map:LC.moon?alienTex():TX.crowd,alphaTest:.5")
# fishbowls for everybody
r("  if(c.id=='Slappy'){const J=body.J,on=","""  {const q=this.helm=new T.Mesh(new T.SphereGeometry(HR_[c.id]||.34,26,18),HM_),h=new T.Group();h.position.copy(V(0,1.905+((HR_[c.id]||.34)-.34)*.5,.0)).sub(body.J.head);q.visible=false;q.renderOrder=3;h.add(q);body.B.head.add(h)}
  if(c.id=='Slappy'){const J=body.J,on=""")
r("class Look{constructor(c){","""const HR_={Wanda:.42,Shredder:.38,Gary:.40,Queso:.36,Slappy:.38},HM_=new T.ShaderMaterial({transparent:true,depthWrite:false,vertexShader:'varying vec3 n,v;void main(){vec4 q=modelViewMatrix*vec4(position,1.);n=normalize(normalMatrix*normal);v=normalize(-q.xyz);gl_Position=projectionMatrix*q;}',fragmentShader:'varying vec3 n,v;void main(){float f=1.-max(0.,dot(normalize(n),normalize(v)));float s=smoothstep(.90,.915,dot(normalize(n),normalize(vec3(-.52,.62,.6))))*(1.-smoothstep(.955,.965,dot(normalize(n),normalize(vec3(-.40,.50,.77)))));gl_FragColor=vec4(mix(vec3(.55,.92,1.),vec3(1.),smoothstep(.72,.9,f)+s),.04+smoothstep(.45,.95,f)*.55+s*.6);}'});
class Look{constructor(c){""")
r(" RP.scene=state=='menu'?MS:S;"," {const hv=!!LC.moon&&state!='menu';for(const q of all)if(q.look.helm)q.look.helm.visible=hv}RP.scene=state=='menu'?MS:S;")
r("this.launch(this.lag+(this.charge>.1?this.charge*6*c.po:0));","this.launch(Math.max(LC.hop?(rampAt(od,this.u)?.m?LC.hop:LC.hop*.6):-99,this.lag)+(this.charge>.1?this.charge*6*c.po:0));")
r("launch(vy,why){this.air=true;","launch(vy,why){if(LC.hop)vy=Math.min(vy,28);this.air=true;")
r("(LC.st&&LC.st(d)>.1&&Math.abs(u)<halfW(d)+38)||(LI&&inClear(d,10)","(LC.st&&LC.st(d)>.1&&Math.abs(u)<halfW(d)+38)||(LC.moon&&Math.abs(u)<halfW(d)+26&&LC.bb.some(q=>q[1]==s&&d>q[0]-26&&d<q[0]+8))||(LI&&inClear(d,10)")
r("@media(max-height:460px){#lvls{","@media(max-height:700px) and (max-aspect-ratio:1/1){#cards em{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px}#cards b{font-size:24px}#cards button>span{padding:6px 12px}#cards small{top:6px;font-size:12px}}\n@media(max-height:460px){#lvls{")
r("const t=finT*.5+.6;want=V(","const t=LC.moon?PI-.5+finT*.1:finT*.5+.6;want=V(")
r("cp.lerp(want,ease(2.6,dt));ct.lerp(tgt,ease(6,dt))}","if(LC.moon){const d=LEN+132,k=.35;tgt.set(lerp(r.x,cx(d),k),r.y+1.6+(state=='res'?0:clamp(finT*3-3,0,9)),-lerp(r.d,d,k));want.y-=.9;want.y=Math.max(want.y,ground(-want.z,want.x-cx(-want.z))+.8);fov=por?84:72}cp.lerp(want,ease(LC.moon?4:2.6,dt));ct.lerp(tgt,ease(6,dt))}")
r("this.vy-=GRAV*dt;this.y+=this.vy*dt;if(","this.vy-=GRAV*(LC.moon&&this.me&&this.d>LEN?4:1)*dt;this.y+=this.vy*dt;if(")
r("if(finT>3.6&&state=='fin')","if(finT>(LC.moon?5:3.6)&&state=='fin')")
