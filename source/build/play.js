/* ================= HITS ================= */
const KO={hit:['Knockdown!','Lights out!','Nap time!','Take a seat!','Delivered!'],got:['Payback!','Watch your back!']};
const RL_=VJ.r;
/* comic impact words */
const POWS=['POW!','BAM!','WHAM!','CRUNCH!','BONK!'].map((w,i)=>()=>tex(512,320,(x,W,H)=>{x.translate(W/2,H/2);x.beginPath();for(let k=0;k<26;k++){const a=k/26*TAU,r=k%2?.62:1;x[k?'lineTo':'moveTo'](Math.cos(a)*245*r,Math.sin(a)*150*r)}x.closePath();x.fillStyle=['#ffe600','#ff2e88','#19e3ff','#ff7a1a','#8dff3a'][i];x.fill();x.lineWidth=14;x.strokeStyle='#0b0a1e';x.stroke();x.rotate(-.09);x.font='italic 900 '+(w.length>5?92:120)+'px Kanit,sans-serif';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=30;x.strokeText(w,0,6);x.fillStyle='#fff';x.fillText(w,0,6)}));
const POWT=[],powS=Array.from({length:4},()=>{const s=new T.Sprite(new T.SpriteMaterial({transparent:true,depthTest:false,fog:false}));s.visible=false;s.renderOrder=9;s.userData.t=9;S.add(s);return s});let powN=0;
function pow(p,k=1){const i=Math.random()*5|0;POWT[i]=POWT[i]||POWS[i]();const s=powS[powN++%4];s.material.map=POWT[i];s.material.needsUpdate=true;s.userData.o=V(clamp(p.x-player.p.x,-2.1,2.1)+R1(.2),clamp(p.y-player.p.y,-.6,1.2)+1.9,Math.min(-1.2,p.z-player.p.z));s.userData.t=0;s.userData.k=k;s.visible=true;for(let i=0;i<26;i++){const a=Math.random()*TAU,q=5+Math.random()*9;fire.add(p.x,p.y+1.2,p.z,Math.cos(a)*q,Math.sin(a)*q+3,-player.v+R1(5),.3+Math.random()*.3,.16,C(pick(['#ffe600','#fff','#ff7a1a'])).multiplyScalar(2),14,.6)}}
function powStep(dt){for(const s of powS){const u=s.userData;if((u.t+=dt)>.75){s.visible=false;continue}const e=u.t<.12?u.t/.12*1.25:1.25-.25*Math.min(1,(u.t-.12)/.1),z=e*1.05*u.k*(1-ss(.55,.75,u.t)*.4);s.scale.set(z*1.6,z,1);s.userData.o.y+=dt*.5;s.position.copy(player.p).add(s.userData.o);s.material.opacity=1-ss(.5,.75,u.t)}}
const field=()=>[player,...rivals];
/* a tries to floor v. true only when v goes down */
function knock(a,v){if(v.crash>0||v.inv>0||v.done||a.done)return false;const s=Math.sign(v.u-a.u)||a.atkDir||1,seen=a.me||v.me;
 if(v.un>0||v.inf||(v.atk>.12&&v.atkDir==-a.atkDir&&!v.net)){if(seen){pow(v.p,.7);snd.clank();say('Blocked!',1);kick=.8}a.x-=s*1.2;v.x+=s*.8;a.atkCd=1.1;return false}
 if(v.net){if((v.hitCd||0)>now)return false;v.hitCd=now+1;v.pk=now+.7;MP.hit(a,v)}else v.wipe(a);
 v.crash=Math.max(v.crash,1);v.x+=s*1.6;a.kos=(a.kos||0)+1;if(!a.net){a.v=Math.min(60,a.v+5);a.fill(18);a.addT('Knockdown',1800)}
 if(seen){pow(v.p,1.15);snd.land(1);snd.crash();kick=1.6}if(a.me){const d=now-(a.lastKO||-9);a.lastKO=now;say(d<4?'Double knockdown!':pick(KO.hit),2);snd.cheer(.6);slow=MP.on?1:.5}return true}
/* swing: a short lunge toward whoever is closest, with a small window where it connects */
function swing(r,I,dt){r.atkCd=Math.max(0,(r.atkCd||0)-dt);const was=r.atk||0;r.atk=Math.max(0,was-dt);
 if(I.hit&&!r.atkCd&&r.crash<=0&&!r.rail&&!r.done){let b=null,bd=99;for(const q of field()){if(q===r||q.crash>0)continue;const dd=q.d-r.d,du=q.u-r.u,m=Math.hypot(dd*.8,du);if(Math.abs(dd)<7.5&&Math.abs(du)<6.5&&m<bd){bd=m;b=q}}r.atk=.44;r.atkCd=.8;r.atkHit=0;r.atkDir=b?Math.sign(b.u-r.u)||1:Math.abs(r.steer)>.15?Math.sign(r.steer):(r.atkDir||1);r.atkT=b;if(r.me)snd.whoosh()}
 if(r.atk>0&&r.crash<=0){const t=.44-r.atk,b=r.atkT;if(b&&t<.3){const du=b.u-r.u,dd=b.d-r.d;if(Math.abs(du)>1.3)r.x+=clamp(du,-1,1)*9*dt;if(!r.air)r.d+=clamp(dd,-1,1)*5*dt}
  if(!r.atkHit&&t>.09&&t<.32)for(const q of field()){if(q===r)continue;const dd=q.d-r.d,du=q.u-r.u;if(Math.abs(dd)<2.7&&Math.abs(du)<2.7&&Math.abs(q.y-r.y)<2.8){r.atkHit=1;knock(r,q);break}}}}
/* rivals pick fights too: they wind up where you can see it, and leave you alone for a while after */
function fight(r,n){const o=r.ai;o.fc=Math.max(0,(o.fc??4+Math.random()*6)-1/90);if(r.air||r.rail||r.crash>0||o.fc>0||runT<6)return;let b=null;for(const q of field())if(q!==r&&q.crash<=0&&q.inv<=0&&Math.abs(q.d-r.d)<4.2&&Math.abs(q.u-r.u)<4.6){b=q;break}if(!b){o.wd=0;return}o.wd=(o.wd||0)+1/90;r.wind=o.wd>.05;if(o.wd>.5){n.hit=true;o.wd=0;o.fc=(b.me?7:10)+Math.random()*7}}

/* ================= RACE AND TRICK STANDINGS ================= */
const PB_=[60000,35000,20000,10000,0,0],nmOf=r=>r.nick||(r.me?'You':r.c.nm);
/* the rest of the field finishes off screen so every score is final */
function wrapUp(){if(MP.on)return;let t=runT;const L=rivals.filter(q=>!q.done);for(let n=0;n<4200&&L.some(q=>!q.done);n++){t+=1/45;for(const q of L)if(!q.done){q.rub=0;for(let k=0;k<2;k++)q.update(1/90,brain(q));if(q.d>=LEN){q.bank();q.done=t}}}for(const q of L)if(!q.done){q.bank();q.done=t+(LEN-q.d)/40}}
function standings(){const F=field().map(r=>({r,done:Math.round(r.done*1e4)/1e4,d:r.d,i:all.indexOf(r)})).sort((a,b)=>(a.done||1e9)-(b.done||1e9)||(a.done?a.i-b.i:b.d-a.d));F.forEach((e,i)=>{e.place=i;e.pts=Math.round(e.r.score+(e.done?PB_[i]:0))});return F}
function drawStand(){const F=standings(),tr=[...F].sort((a,b)=>b.pts-a.pts),all_=F.every(e=>e.done);tr.forEach((e,i)=>e.tr=i);const box=$('stand');box.replaceChildren();const row=(c,...t)=>{const d=document.createElement('div');d.className=c;t.forEach(x=>{const s=document.createElement('span');s.textContent=x;d.append(s)});box.append(d);return d};row('hd','','Rider','Race','Points');
 tr.forEach((e,i)=>{const d=row('rw'+(e.r.me?' me':''),String(i+1),nmOf(e.r),e.done?PL[e.place]:'riding',e.pts.toLocaleString());d.style.setProperty('--c',LOOKS[e.r.c.id].acc)});
 const me=F.find(e=>e.r.me);$('wr').textContent=all_||F[0].done?nmOf(F[0].r):'...';$('wt').textContent=all_?nmOf(tr[0].r):'Still riding';return{me,all:all_}}

/* ================= ONLINE RACES ================= */
const MPM={POSE:40,SNAP:41,START:42,READY:43,GO:44,HIT:45,KO:46,LVL:47};
const PLAYSITE='https://henryonpoint.github.io/shreddie/';
const MP={on:false,room:false,NET:null,W:null,slots:null,bots:[],ready:new Set(),fill:true,t:0,st:0,wait:false,err:'',
 can:/github\.io$|^localhost$|^127\.|^g$/.test(location.hostname),
 async load(){if(this.NET)return this.NET;const m=await import('./net.js');this.NET=m.NET;this.W=m.NetW;const N=m.NET,J=r=>r.json(),on=(k,f)=>N.on('msg:'+MPM[k],(from,r)=>{try{f(from,J(r))}catch(e){console.warn(k,e)}});
  on('POSE',(from,a)=>{if(!N.isHost||!this.on)return;const i=this.slots[from];if(i!=null&&a[0]===i)this.take(a)});
  on('SNAP',(from,L)=>{if(N.isHost||from!==N.hostId||!this.on)return;for(const a of L)if(all[a[0]]!==player)this.take(a)});
  on('START',(from,o)=>{if(from===N.hostId)this.begin(o)});
  on('READY',from=>{this.ready.add(from);this.tryGo()});
  on('GO',from=>{if(from===N.hostId)this.go()});
  on('HIT',(from,o)=>{const v=all[o.v],a=all[o.a];if(!this.on||!v||!a||v.net)return;if(!(v===player||(N.isHost&&this.bots.includes(o.v))))return;if(v.crash>0||v.inv>0||v.done)return;if(v.un>0||v.inf){if(v.me){pow(v.p,.7);say('Blocked!',1)}return}v.wipe(a);v.x+=(o.s||1)*1.6;if(v.me){pow(v.p,1.15);snd.land(1)}});
  on('LVL',(from,o)=>{if(from===N.hostId){lvl=clamp(o.lvl|0,0,3);this.fill=!!o.fill;showLv();this.draw()}});
  N.on('roster',()=>{if(N.isHost){const k=[...N.peers.keys()].join();if(k!==this.rk){if(this.rk&&k.length>this.rk.length)speak('New challenger!');this.rk=k;this.tell()}this.tryGo()}this.draw()});
  N.on('peerleave',p=>{if(!p||!this.slots)return;const i=this.slots[p.id];if(i==null)return;delete this.slots[p.id];const r=all[i];if(this.on&&r!==player){rivals=rivals.filter(q=>q!==r);r.look.root.visible=false;r.net=0;toast((r.nick||'A rider')+' left')}});
  N.on('host',is=>{if(is&&this.on)for(const i of this.bots){const r=all[i];if(r&&r!==player){r.net=0;r.ai=null}}this.draw()});
  N.on('status',()=>this.draw());N.on('left',()=>{this.room=false;this.draw()});return N},
 msg(k,o,opt){this.NET.send(MPM[k],new this.W().json(o??0),opt)},
 tell(){if(this.NET?.isHost)this.msg('LVL',{lvl,fill:this.fill},{reliable:true})},
 name(){return($('mpn').value||store.get('nick','')||CAST[sel].id).trim().slice(0,14)},
 async enter(code){const N=await this.load().catch(()=>null);if(!N){this.err='Could not load online play. Check your connection.';return this.draw()}this.err='';this.busy=true;const nm=this.name();store.set('nick',nm);$('mpn').value=nm;N.setMe({name:nm,team:sel,ready:false});this.draw();
  try{if(code)await N.join(code);else{await N.host({name:nm+"'s race",max:6,pub:false,mode:'race'});this.tell()}N.setMe({name:nm,team:sel});this.room=true}catch(e){this.err=String(e.message||e)}this.busy=false;this.draw()},
 leave(){if(this.NET?.active)this.NET.leave();this.on=this.room=this.wait=false;this.slots=null;for(const r of all){r.net=0;r.nick=''}tags()},
 /* everyone gets a different rider: first come, first served */
 deal(){const N=this.NET,P=[...N.peers.values()].sort((a,b)=>a.joinOrder-b.joinOrder).slice(0,6),used=new Set(),slots={},names={};for(const p of P){let i=clamp(p.team|0,0,6);while(used.has(i))i=(i+1)%7;used.add(i);slots[p.id]=i;names[i]=p.name}const bots=[];if(this.fill)for(let i=0;i<7&&used.size<6;i++)if(!used.has(i)){used.add(i);bots.push(i)}return{lvl,slots,names,bots,id:Math.random()*1e9|0}},
 startRace(){const N=this.NET;if(!N.isHost)return;const o=this.deal();this.ready=new Set();N.setPhase('playing');this.msg('START',o,{reliable:true});this.begin(o)},
 async begin(o){const N=this.NET,i=o.slots[N.myId];if(i==null)return;this.o=o;this.slots={...o.slots};this.bots=[...o.bots];this.wait=true;this.on=false;if(!N.isHost)this.ready=new Set();if(state!='menu'){state='menu'}paused=false;sel=i;store.set('rider7',i);const F=$('fly');
  await go(o.lvl,false);if(this.o!==o)return;const L=LEVELS[o.lvl];F.style.backgroundImage=`url(lv_${L.id}.webp)`;F.style.setProperty('--lc',L.ac);$('flyn').textContent=L.nm;$('flyt').textContent='Waiting for the other riders';$('flyb').style.width='100%';F.classList.remove('hide');
  if(N.isHost){this.ready.add(N.myId);clearTimeout(this.to);this.to=setTimeout(()=>this.tryGo(true),45000);this.tryGo()}else this.msg('READY',1,{to:'host',reliable:true})},
 tryGo(force){const N=this.NET;if(!this.wait||!N.isHost||!this.ready.has(N.myId))return;if(!force&&Object.keys(this.slots).some(id=>N.peers.has(+id)&&!this.ready.has(+id)))return;clearTimeout(this.to);this.msg('GO',1,{reliable:true});this.go()},
 go(){if(!this.wait)return;this.wait=false;const N=this.NET,o=this.o;player=all[o.slots[N.myId]];all.forEach(r=>{r.me=false;r.net=0;r.nick='';r.ns=null});player.me=true;const ids=[...Object.values(this.slots),...this.bots];rivals=ids.map(i=>all[i]).filter(r=>r!==player);for(const[id,i]of Object.entries(this.slots)){all[i].nick=String(o.names[i]||'Rider').slice(0,14);if(all[i]!==player)all[i].net=1}if(!N.isHost)for(const i of this.bots)all[i].net=1;ids.sort((a,b)=>a-b).forEach((i,k)=>all[i].slot=k);this.on=true;$('fly').classList.add('hide');last=0;start();tags()},
 pack(q){const f=v=>Math.round(v*100)/100,g=q.grab;return[all.indexOf(q),f(q.d),f(q.x),f(q.y),f(q.H),f(q.v),f(q.vy),(q.air?1:0)|(q.sw?2:0)|(q.tuck?4:0)|(q.boosting?8:0)|(q.inf?16:0)|(q.crash>0?32:0)|(q.inv>0?64:0)|(q.wind?128:0),f(q.flip),f(q.spin),f(q.wf),f(q.ws),f(q.cork),f(q.steer),g?(g.i+(g.sig?10:0)):-1,g?f(g.t):0,f(q.charge),Math.round(q.score),q.let,f(Math.max(0,q.un)),Math.round(q.done*1e4)/1e4,f(q.atk||0),q.atkDir||0,q.rail?RAILS.indexOf(q.rail):-1,q.kos||0]},
 take(a){if(!Array.isArray(a)||a.length<25||!a.every(Number.isFinite))return;const r=all[a[0]];if(!r||!r.net||r===player)return;r.ns=a;r.nt=performance.now()/1000},
 step(dt){if(!this.on||!this.NET?.active)return;this.t+=dt;if(this.t<1/15)return;this.t=0;const N=this.NET;if(N.isHost)this.msg('SNAP',[player,...rivals].filter(q=>q!==undefined).map(q=>q.net?q.ns:this.pack(q)).filter(Boolean),{});else this.msg('POSE',this.pack(player),{to:'host'})},
 hit(a,v){this.msg('HIT',{a:all.indexOf(a),v:all.indexOf(v),s:Math.sign(v.u-a.u)||1},{reliable:true})},
 lobby(){this.on=false;for(const r of all){r.net=0;r.nick=''}tags();if(this.NET?.isHost)this.NET.setPhase('lobby');menu();show('menu','mp');this.draw()},
 link(){return(this.can&&location.hostname!='g'?location.origin+location.pathname:PLAYSITE)+'?room='+this.NET.code},
 draw(){const N=this.NET,inR=!!N?.active&&this.room,b=$('mp');b.classList.toggle('in',inR);b.classList.toggle('no',!this.can);b.classList.toggle('host',inR&&N.isHost);b.classList.toggle('busy',!!this.busy);$('mperr').textContent=this.busy?(N?.note||'Connecting...'):this.err||(inR&&/lost|new host|Choosing/i.test(N.note)?N.note:'');
  [...$('mpc').children].forEach((c,i)=>{const o=inR&&[...N.peers.values()].find(p=>p.id!==N.myId&&p.team===i);c.setAttribute('aria-pressed',i===sel);c.disabled=!!o});
  if(!inR)return;$('mpcode').textContent=N.code;const L=$('mpl');L.replaceChildren(...[...N.peers.values()].sort((a,b)=>a.joinOrder-b.joinOrder).map(p=>{const d=document.createElement('div'),i=clamp(p.team|0,0,6),n=document.createElement('b'),s=document.createElement('span');d.style.setProperty('--c',LOOKS[CAST[i].id].acc);n.textContent=p.name+(p.id===N.myId?' (you)':'');s.textContent=CAST[i].nm+(p.id===N.hostId?' · host':'');d.append(n,s);return d}));
  $('mplv').textContent=LEVELS[lvl].nm;$('mplvb').style.backgroundImage=`url(lv_${LEVELS[lvl].id}.webp)`;$('mpfill').textContent='Computer riders: '+(this.fill?'on':'off');const n=N.peers.size;$('mpgo').textContent=n<2&&!this.fill?'Waiting for a friend':'Start the race';$('mpgo').disabled=n<2&&!this.fill;$('mpw').textContent=N.phase=='playing'&&!this.on&&!this.wait?'A race is running. You are in the next one.':'Waiting for the host to start'}};
/* name tags over real people */
const TAG=[];function tags(){TAG.forEach(s=>{S.remove(s);s.material.map.dispose();s.material.dispose()});TAG.length=0;if(!MP.on)return;for(const r of rivals)if(r.nick){const c=LOOKS[r.c.id].acc,t=tex(512,128,(x,w,h)=>{x.font='italic 900 78px Kanit,sans-serif';x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=22;x.strokeStyle='#0b0a1e';x.strokeText(r.nick,w/2,h/2,480);x.fillStyle=c;x.fillText(r.nick,w/2,h/2,480)}),s=new T.Sprite(new T.SpriteMaterial({map:t,transparent:true,depthTest:false,fog:false}));s.renderOrder=8;s.userData.r=r;S.add(s);TAG.push(s)}}
function tagStep(){for(const s of TAG){const r=s.userData.r,d=cam.position.distanceTo(r.p),v=r.look.root.visible&&d>3&&d<220&&state!='menu'&&rivals.includes(r);s.visible=v;if(v){const k=clamp(d*.075,.75,9);s.position.set(r.p.x,r.p.y+2.75+k*.2,r.p.z);s.scale.set(k*2.6,k*.65,1)}}}
let toT=0;function toast(t){const e=$('toast');e.textContent=t;e.classList.add('on');clearTimeout(toT);toT=setTimeout(()=>e.classList.remove('on'),2600)}

/* ================= SCREENS ================= */
$('mpc').innerHTML=CAST.map(c=>`<button aria-label="${c.nm}"></button>`).join('');[...$('mpc').children].forEach((b,i)=>b.onclick=()=>{if(b.disabled)return;choose(i);if(MP.NET?.active)MP.NET.setMe({team:i});MP.draw()});
const mpFaces=()=>[...$('mpc').children].forEach((b,i)=>{if(b.firstChild)return;const s=$('chips').children[i].firstChild;if(!s)return;const c=document.createElement('canvas');c.width=s.width;c.height=s.height;c.getContext('2d').drawImage(s,0,0);b.append(c)});
function online(){snd.init();mpFaces();if(!$('mpn').value)$('mpn').value=store.get('nick','');show('menu','mp');MP.draw()}
$('multi').onclick=online;$('mpx').onclick=()=>{MP.leave();show('menu')};$('mpnew').onclick=()=>MP.enter();$('mpjoin').onclick=()=>{const c=$('mpk').value.trim();if(c.length<4){MP.err='Type the 4 letter code your friend sees.';return MP.draw()}MP.enter(c)};
$('mpsh').onclick=async()=>{const u=MP.link();try{if(touch&&navigator.share)return await navigator.share({title:'Shreddie',text:'Race me in Shreddie. Code '+MP.NET.code,url:u})}catch(e){if(e.name=='AbortError')return}try{await navigator.clipboard.writeText(u);toast('Link copied. Send it to a friend')}catch{toast(u)}};
$('mpgo').onclick=()=>{if(!$('mpgo').disabled)MP.startRace()};$('mpfill').onclick=()=>{if(!MP.NET.isHost)return;MP.fill=!MP.fill;MP.tell();MP.draw()};$('mplvb').onclick=()=>{if(MP.NET.isHost)picker()};
for(const i of['mpn','mpk'])$(i).addEventListener('keydown',e=>{e.stopPropagation();if(e.key=='Enter'){e.target.blur();i=='mpk'?$('mpjoin').onclick():0}});
let howGo=null;function how(cb){howGo=cb||null;$('howok').textContent=cb?'Got it, drop in':'Got it';$('how').classList.remove('hide');$('how').firstElementChild.scrollTop=0}
$('howb').onclick=$('howp').onclick=()=>how();$('howok').onclick=()=>{$('how').classList.add('hide');const f=howGo;howGo=null;f&&f()};
