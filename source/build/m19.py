r("gear:['#3f9be8','#f08a2c','#ffcb52'],vp:.95,vr:1}];CAST","gear:['#3f9be8','#f08a2c','#ffcb52'],vp:.95,vr:1},\n {id:'BigH',nm:'Big H',shout:'Fuggedaboudit!',bio:'Runs this mountain. You ride it because he lets you. Nobody asks twice.',board:1,sp:1.1,sk:.95,po:.98,gear:['#0b0a10','#a3141f','#c9973f'],vp:.85,vr:1}];CAST")
r("const ATT={","const ATT={BigH:[['board','glass',.6,{f:-.05,e:'tough'}],['board','toast',-.9,{big:.9,tw:-.08,e:'smirk'}],['board','glass',.9,{f:-.03,e:'tough'}]],")
r("Gaku:'thumb'}[c.id]","Gaku:'thumb',BigH:'glass'}[c.id]")
r("Ollie:.42,Gaku:.44}","Ollie:.42,Gaku:.44,BigH:.5}")
r("function deckTex(c){const[A,B,D]=c.gear;","function deckTex(c){const[A,B,D]=c.gear;"+_o('bh_deck.js').rstrip('\n'))

# ================= a scotch he never spills =================
r("const HAND={board:","const HAND={glass:{h:[.36,1.20,-.42],d:[-.40,.12,-.90],p:[-.90,0,.40],e:[.9,-.7,.2],s:'glass'},toast:{h:[.44,1.50,-.42],d:[-.35,.25,-.9],p:[-.9,0,.35],e:[1,-.5,.1],s:'glass'},board:")
r("{const q=this.helm=new T.Mesh(","""if(c.id=='BigH'){const h=this.glass=new T.Group(),cy=(a,b,l,y,o)=>mv(new T.CylinderGeometry(a,b,l,20,1,!!o),0,y,0),J=body.J;
   h.add(inked(new T.Mesh(cy(.0460,.0432,.060,-.006),new T.MeshBasicMaterial({color:'#cc7400'}))));
   h.add(new T.Mesh(cy(.0458,.0458,.003,.0245),new T.MeshBasicMaterial({color:'#ffb63a'})));
   const ic=[[-.014,.024,-.012,.4],[.014,.029,.006,1.1]].map(([x,y,z,q])=>{const g=new T.BoxGeometry(.026,.026,.026);g.rotateY(q);g.rotateX(.4);g.translate(x,y,z);return g});h.add(inked(new T.Mesh(mergeGeometries(ic),std({color:'#e6f6ff'}))));
   h.add(inked(new T.Mesh(cy(.0432,.0428,.012,-.042),std({color:'#cfe6f2'}))));
   const rim=new T.TorusGeometry(.0455,.0028,6,26);rim.rotateX(PI/2);rim.translate(0,.052,0);h.add(new T.Mesh(rim,std({color:'#ffffff'})));
   const w=new T.Mesh(cy(.0455,.042,.098,.003,1),new T.MeshBasicMaterial({color:'#dff2ff',transparent:true,opacity:.13,side:T.DoubleSide,depthWrite:false}));w.renderOrder=3;h.add(w);h.traverse(q=>{if(q.isMesh)q.castShadow=q!==w});
   this.gl={};for(const S_ of'LR'){const A=body.HA[S_],L=J['mid'+S_].distanceTo(J['hand'+S_]),ax=J['k2'+S_].clone().sub(J['k5'+S_]).normalize();ax.addScaledVector(A.hd,-ax.dot(A.hd)).normalize();this.gl[S_]={ax,p:A.hd.clone().multiplyScalar(L*.86).addScaledVector(A.pm,L*.16+.056).addScaledVector(ax,.052)}}h.scale.setScalar(1.5);this.glS='';}
  {const q=this.helm=new T.Mesh(""")
r("  this.gd=lerp(this.gd??0,b&&!hero&&!sig","""  let gS=0;if(this.glass){const bR=hO.R.s=='board',bL=hO.L.s=='board'&&!hero;gS=bR?(bL?0:'L'):'R';if(gS&&!hero)hO[gS]=r.mode=='win'?{d:V(-.2,.35,-.9),p:V(-.9,0,.2),s:'glass'}:{s:'glass'}}
  this.gd=lerp(this.gd??0,b&&!hero&&!sig""")
r("  if(this.poles)[['L',6,-1]","""  if(this.glass){const h=this.glass;h.visible=!!gS;if(gS){const B=this.body.B['hand'+gS],q=this.gl[gS];if(this.glS!=gS){B.add(h);this.glS=gS}h.position.copy(q.p);
    /* level in any weather: the glass leans toward straight up as far as his fingers allow */
    const wq=B.getWorldQuaternion(new T.Quaternion()).invert(),up=V(0,1,0).applyQuaternion(wq),an=q.ax.angleTo(up),k=an>.001?Math.min(1,1.05/an):0,to=q.ax.clone().lerp(up,k).normalize();h.quaternion.setFromUnitVectors(UP,to)}}
  if(this.poles)[['L',6,-1]""")

# el jefe does not hit people. people walk into his arm
r("'SLAP!','CLEAR!'].map(","'SLAP!','CLEAR!','WHACK!'].map(")
r("'#a583ff','#43c6ff'][i];x.fill()","'#a583ff','#43c6ff','#ffb52e'][i];x.fill()")
r("{Slappy:5,Gaku:6}[a.c.id]","{Slappy:5,Gaku:6,BigH:7}[a.c.id]")
# eleven faces: six and five on a phone, one row when it is wide
r("#chips{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:5px}","#chips{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:5px}")
r("#chips button{aspect-ratio:1.62;","#chips button{aspect-ratio:1.34;")
r("#chips{grid-template-columns:repeat(10,minmax(0,1fr));gap:3px}","#chips{grid-template-columns:repeat(11,minmax(0,1fr));gap:3px}")
r("#mpc{display:grid;grid-template-columns:repeat(5,","#mpc{display:grid;grid-template-columns:repeat(6,")
r("['Your best with '+id,","['Your best with '+(id=='BigH'?'Big H':id),")
