# ================= SLAPPY THE ROBOT =================
r("vp:.55,vr:.95}];CAST","vp:.55,vr:.95},\n {id:'Slappy',nm:'Slappy',shout:'Slappy is happy!',bio:'Built to fold laundry. Fired for slapping it. Rides goofy, is goofy, runs on expired batteries.',board:1,sp:.99,sk:1.1,po:1.13,gear:['#7a4dff','#ff7420','#49dcc0'],vp:1.3,vr:1.05}];CAST")
r("const ATT={","const ATT={Slappy:[['board','wave',1.3,{big:1.9,tw:-.1,e:'joy'}],['low','disco',-1.3,{big:2,tw:.12,e:'manic'}],['board','up',.9,{big:1.5,e:'ooh'}]],")
r("Queso:'fist'}[c.id]","Queso:'fist',Slappy:'open'}[c.id]")
for a in("clamp(p.team|0,0,6)",): 
    s=s.replace(a,"clamp(p.team|0,0,CAST.length-1)")
r("while(used.has(i))i=(i+1)%7;","while(used.has(i))i=(i+1)%CAST.length;")
r("if(this.fill)for(let i=0;i<7&&used.size<6;i++)if(!used.has(i))","if(this.fill)for(const i of CAST.map((_,i)=>i).sort(()=>Math.random()-.5))if(used.size<6&&!used.has(i))")
r("sel=clamp(sel|0,0,6);","sel=clamp(sel|0,0,CAST.length-1);")
r("#chips{display:grid;grid-template-columns:repeat(7,","#chips{display:grid;grid-template-columns:repeat(8,")
r("#mpc{display:grid;grid-template-columns:repeat(7,","#mpc{display:grid;grid-template-columns:repeat(8,")
# extras: a springy antenna with a tiny slapping glove, and a wind-up key
r("  this.P=null;this.spin=0;this.sway=V();","""  if(c.id=='Slappy'){const J=body.J,on=(b,m,p)=>{const q=inked(new T.Mesh(m,comic(new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide}),{key:'toy',pre:'tSpec=.6;tSat=.4;'})));q.castShadow=true;const h=new T.Group();h.position.copy(p).sub(J[b]);h.add(q);body.B[b].add(h);return h},ob=(r,x,y,z,k,a=1,b=1,d=1)=>{const g=new T.SphereGeometry(r,12,8);g.scale(a,b,d);return tint(mv(g,x,y,z),k)},cap=(r,l,x,y,rz,k)=>tint(mv(new T.CapsuleGeometry(r,l,3,8),x,y,0,0,0,rz),k),co=[];for(let i=0;i<=54;i++){const a=i/54*TAU*6;co.push(V(Math.cos(a)*.011,.012+i/54*.12,Math.sin(a)*.011))}
   const O='#ff7420';this.ant=on('head',mergeGeometries([tint(mv(new T.CylinderGeometry(.022,.03,.018,14),0,.004,0),'#ffd23a'),tint(new T.TubeGeometry(new T.CatmullRomCurve3(co),90,.0042,5),'#dfe7fb'),tint(mv(new T.CylinderGeometry(.021,.024,.018,12),0,.137,0),'#fff1d6'),ob(.034,0,.170,0,O,1,1.05,.62),cap(.0115,.026,-.026,.212,.2,O),cap(.0125,.032,-.009,.219,.05,O),cap(.012,.03,.0095,.218,-.08,O),cap(.0105,.022,.026,.208,-.26,O),cap(.012,.02,.041,.176,-1.0,O)]),V(0,2.066,-.043));this.ant.scale.setScalar(1.25);
   this.key=on('chest',mergeGeometries([tint(mv(new T.CylinderGeometry(.013,.013,.075,10),0,0,.03,PI/2),'#dfe7fb'),tint(mv(new T.CylinderGeometry(.03,.034,.014,16),0,0,-.004,PI/2),'#ffd23a'),...[-1,1].map(q=>tint(mv(new T.TorusGeometry(.034,.0125,8,18),q*.040,0,.078),'#ffd23a')),ob(.016,0,0,.078,'#ffd23a')]),V(0,1.445,.182));this.boing=0;this.bv=0}
  this.P=null;this.spin=0;this.sway=V();""")
r("  /* hair follows with a lag */","""  if(this.ant){const B=this.body.B,h=B.head,cr=r.crash>0,win=r.mode=='win',sg=r.grab&&r.grab.sig,cyc=(t+2)%7.2,hop=hero&&cyc>5.6&&cyc<6.6;
   /* head on a spring: pops up when he wipes out, wins, or just feels like it */
   const to=cr?.2+.05*Math.sin(t*13):win?.05+.09*Math.abs(Math.sin(t*6)):sg?.13:hop?.12:r.air&&!r.prep?.035:0,hh=Math.min(dt,.03);this.bv+=((to-this.boing)*260-this.bv*9)*hh;this.boing=clamp(this.boing+this.bv*hh,-.03,.34);const land=r.air?1:0;if(this.wa&&!land&&!hero)this.bv+=1.9;this.wa=land;
   const up_=V(0,1,0).applyQuaternion(h.quaternion).lerp(UP,.25).normalize();h.position.addScaledVector(up_,Math.max(-.012,this.boing));const a=cr?t*11:sg?t*14:win?Math.sin(t*3)*.5:hop?ss(5.65,6.5,cyc)*TAU:0;if(a)h.quaternion.multiply(new T.Quaternion().setFromAxisAngle(UP,a));if(cr)h.quaternion.multiply(new T.Quaternion().setFromAxisAngle(V(0,0,1),Math.sin(t*15)*.3));
   {const J=this.body.J,n=B.neck,c0=B.chest,u0=J.head.clone().sub(J.neck),p0=J.neck.clone().sub(J.chest).applyQuaternion(c0.quaternion).add(c0.position),u1=h.position.clone().sub(p0),l=u1.length();n.position.copy(p0);n.quaternion.setFromUnitVectors(u0.clone().normalize(),u1.clone().normalize());n.scale.set(1,clamp(l/u0.length(),.6,4),1)}
   this.key.rotation.z-=dt*(hero?2.4:2+(r.v||0)*.16+(r.boosting?9:0));const sw=this.sway;this.ant.rotation.set(clamp(sw.z*3.2,-.9,.9)+Math.sin(t*9)*.05,0,clamp(-sw.x*4-this.bv*.0,-.9,.9)+Math.sin(t*(hero?6.7:12))*(hero?.2:.13)+(r.atk>0?Math.sin(t*40)*.5:0))}
  /* hair follows with a lag */""")
# he slaps
r("const POWS=['POW!','BAM!','WHAM!','CRUNCH!','BONK!'].map(","const POWS=['POW!','BAM!','WHAM!','CRUNCH!','BONK!','SLAP!'].map(")
r("'#ff7a1a','#8dff3a'][i];x.fill()","'#ff7a1a','#8dff3a','#a583ff'][i];x.fill()")
r("function pow(p,k=1){const i=Math.random()*5|0;","function pow(p,k=1,w){const i=w??(Math.random()*5|0);")
r("if(seen){pow(v.p,1.15);","if(seen){pow(v.p,1.15,a.c.id=='Slappy'?5:undefined);")
