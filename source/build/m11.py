# ================= FAIR RACES =================
# rivals hold a gap that depends on how well you are riding, instead of disappearing down the hill
r("for(const q of rivals){if(q.net){q.remote(dt);","if(state=='run'&&runT>1){const k=ss(26,41,r.d/runT);skl=runT<4?.4:lerp(skl,k,ease(.35,dt))}for(const[qi,q]of rivals.entries()){if(q.net){q.remote(dt);")
r("q.rub=clamp((r.d-q.d)*.05,-7,9)+(q.c.sp-1)*10-1.5;","{const g=q.gap??=[32,13,-4,-21,-37][q.rk??0]+R1(8),e=r.d+(state=='run'?g*ss(0,14,runT)-skl*88+Math.sin(runT*.21+qi*2.1)*13:g-skl*88)-q.d;q.lead=e;q.rub=clamp(e*(e<0?.3:.12),-24,10)-(e<-25?ss(25,90,-e)*6:0)}")
r("function start(){","let skl=.4;function start(){skl=.4;{const o=[0,1,2,3,4].sort(()=>Math.random()-.5);rivals.forEach((q,i)=>{q.rk=o[i];q.gap=null})}")
r("boost:r.meter>50&&!r.me||r.un>0||(r.me&&","boost:!r.me&&(r.lead==null||r.lead>-4)&&(r.meter>50||r.un>0)||(r.me&&r.un>0)||(r.me&&")
# one shove at a time: the whole field may not gang up on you
r("if(!b){o.wd=0;return}o.wd=","if(b&&b.me&&now-(b.lastWd||-99)<11&&b.lastBy!==r)b=null;if(!b){o.wd=0;return}if(b.me){b.lastWd=now;b.lastBy=r}o.wd=")
