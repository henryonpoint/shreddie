# ================= JUANNIE, THE COUSIN WHO IS ON FIRE =================
r("gear:['#7a4dff','#ff7420','#49dcc0'],vp:1.3,vr:1.05}];CAST","gear:['#7a4dff','#ff7420','#49dcc0'],vp:1.3,vr:1.05},\n {id:'Juannie',nm:'Juannie',shout:'Juannie’s on fire!',bio:'The cousin who shows up late, on fire, and still wins. Calm face, burning head. Do not pat the helmet.',board:1,sp:1.07,sk:1.07,po:1.04,gear:['#1d6fa3','#ff6420','#fff3dc'],vp:.9,vr:1}];CAST")
r("const ATT={","const ATT={Juannie:[['board','up',.9,{e:'calm'}],['board','shaka',-.9,{big:1.3,tw:-.1,e:'cocky'}],['crossB','cross',.6,{f:-.04,e:'calm'}]],")
r("Queso:'fist',Slappy:'open'}[c.id]","Queso:'fist',Slappy:'open',Juannie:'shaka'}[c.id]")
r("Queso:.36,Slappy:.38}","Queso:.36,Slappy:.38,Juannie:.42}")
r("  this.P=null;this.spin=0;this.sway=V();",_o('jn_fire.js')+"  this.P=null;this.spin=0;this.sway=V();")
r("  /* hair follows with a lag */",_o('jn_pose.js')+"  /* hair follows with a lag */")
# his own board art; and top decks used to read backwards for everybody
r("function deckTex(c){const[A,B,D]=c.gear;","function deckTex(c){const[A,B,D]=c.gear;if(TX['deck_'+c.id])return tex(512,1024,x=>{const m=TX['deck_'+c.id].image;for(const o of[0,256]){x.save();x.translate(o+128,512);x.rotate(PI);x.drawImage(m,-128,-512,256,1024);x.restore()}});")
r("()=>loadTex('crowd.webp')];","()=>loadTex('crowd.webp'),()=>loadTex('deck_Juannie.webp')];")
r("uv.push(k<0?1.5+s*.5:s*.5+.5,(t+1)/2)","uv.push(k<0?1.5+s*.5:.5-s*.5,(t+1)/2)")
r("#chips{display:grid;grid-template-columns:repeat(8,","#chips{display:grid;grid-template-columns:repeat(9,")
r("#mpc{display:grid;grid-template-columns:repeat(8,","#mpc{display:grid;grid-template-columns:repeat(9,")
