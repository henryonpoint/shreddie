/* ---------- mountain shape ---------- */
const D0=-160,NOP=()=>{};let LEN=4200,D1=4760,LI=0,LC=null,CLIFFS=[];
const LV_=(o)=>({cl:'',sl:.31,w:d=>25+6*Math.sin(d*.0061+1),roll:d=>9*Math.sin(d*.0085),bump:d=>2.1*Math.sin(d*.047),bk:()=>.068,side:null,clear:[],sheds:[],z:[1450,2850],zg:[1480,2870],nt:1e9,tk:1,ob:80,rk:620,rkC:'#fff',rkS:1,dye:['#e0142f','#ff6a1f','#ffb400'],dR:[.80,.03,.11],dB:[.04,.22,.82],rT:[1,1,1],aur:1,shC:['#6b4128','#7d4d30','#8d97ad'],stands:[],village:0,...o});
const LEVELS=[
 LV_({id:'neon',nm:'Neon Nowhere',tag:'Bluebird to midnight. The one that started it.',ac:'#ff2e88',
  cx:d=>60*Math.sin(d*.0042)+26*Math.sin(d*.0105+1.3),cliffs:[[762,14],[1652,22],[2452,18],[3307,24],[3922,26]],
  shorts:[{a:845,b:1215,s:-1,h:10,n:'GOAT PATH'},{a:2165,b:2405,s:1,h:11,n:'ICE PIPE'},{a:3110,b:3270,s:-1,h:9,n:'BACK ALLEY'}],
  sheds:[{a:560,b:704,u:16},{a:3448,b:3606,u:-16}],clear:[[1835,2015]],nt:2850,village:2900,zn:['','','Brain Freeze','Neon Nowhere'],
  ramps:[[245,-10],[245,10],[500,0],[500,17],[500,-17],[1075,11],[1075,-11],[1340,0],[2130,-11],[2130,11],[2790,12],[2790,-5],[3045,-10],[3045,10],[3640,0],[3640,17]],
  rails:[[330,-15,400,-15,0],[352,13,430,8,0],[590,-9,680,-3,0],[600,13.5,692,18.5,0,1],[905,8,1010,-6,2],[930,-16,1000,-16,0],[1190,-6,1290,4,0],[1440,14,1560,4,3],[1450,-14,1540,-14,0],[1865,-8,1975,-8,1],[1865,9,1985,3,1],[2230,0,2350,10,3],[2260,-14,2340,-14,0],[2600,-10,2720,4,4],[2640,15,2720,15,0],[2890,9,2980,9,0],[2885,-9,2975,-3,1],[3130,-12,3250,0,5],[3140,14,3230,14,0],[3450,0,3575,0,6],[3478,-18.5,3592,-13.5,0,1],[3700,10,3850,-4,6],[3720,-15,3830,-15,0]],
  stands:[[1075,1],[1340,-1],[2790,-1]],pano:['pano_day','pano_sunset','pano_night'],
  gates:[[2,'DROP IN','#ff2e6e','#ffe600',11],[1480,'BRAIN FREEZE','#0a6cff','#ffffff',15],[2870,'NEON NOWHERE','#1a1050','#19e3ff',15],[4200,'YOU LIVED','#ffd21a','#ff2e6e',17]],
  bb:[[180,-1,'NO REFUNDS'],[420,1,'HELMETS ARE A SUGGESTION'],[680,-1,'GRAVITY: UNDEFEATED'],[980,1,'HOT COCOA 3 MILES UP'],[1250,-1,'BEND ZE KNEES'],[1420,1,'YOUR MOM SAYS HI'],[2070,-1,'MIND THE GLACIER'],[2380,1,'COLD FEET? KEEP GOING'],[2960,-1,'LOST TEETH AND FOUND'],[3080,1,'SEND IT'],[3220,-1,'FONDUE TIL 4 AM'],[3420,1,'HEATED TOILETS'],[3580,-1,'BONES R US'],[3780,1,'LAST CHANCE TO LOOK COOL'],[4050,-1,'SMILE FOR THE CAMERA']]}),
 LV_({id:'japan',nm:'Japan',tag:'Bottomless powder, hot spring monkeys, midnight ramen.',ac:'#ff4a3a',len:4000,
  cx:d=>50*Math.sin(d*.0050+.4)+28*Math.sin(d*.0112+2),side:(d,s)=>lerp(-.75,.8,ss(.3,.75,noise(d*.0035+(s>0?40:9),s>0?3.3:8.1))),w:d=>lerp(26+5*Math.sin(d*.0066+2),16,ss(1090,1150,d)*(1-ss(1400,1460,d))),roll:d=>10*Math.sin(d*.0098+1),bump:d=>2.4*Math.sin(d*.041),
  cliffs:[[820,16],[1590,22],[2350,20],[3190,26],[3740,24]],seed:5,
  shorts:[{a:900,b:1080,s:1,h:9,n:'MONKEY PATH'},{a:1840,b:2140,s:-1,h:11,n:'BAMBOO CHUTE'},{a:2960,b:3130,s:1,h:9,n:'NOODLE ALLEY'}],
  sheds:[{a:560,b:700,u:-15},{a:3420,b:3570,u:15}],clear:[[1120,1430]],z:[1480,2650],zg:[1500,2680],nt:2650,village:0,zn:['','','Blossom Bowl','Midnight Ramen'],
  tk:.8,ob:46,rk:380,rkC:'#d8cfff',dye:['#e8321e','#ff7a9a','#ffd0dc'],dR:[.86,.08,.05],dB:[.93,.30,.48],rT:[1.05,.92,1.12],shC:['#a8281c','#c8341f','#3a3350'],
  pano:['pano_japan_a','pano_japan_a','pano_japan_c'],aur:0,
  gates:[[2,'DROP IN','#e8321e','#fff4e4',11],[1500,'BLOSSOM BOWL','#ff7aa8','#ffffff',15],[2680,'MIDNIGHT RAMEN','#1a0f3c','#ffd23a',15],[4000,'YOU LIVED','#e8321e','#ffe9c8',17]],
  bb:[[190,-1,'SHOES OFF, SEND ON'],[430,1,'POWDER: ALL YOU CAN EAT'],[1470,-1,'MIND THE MONKEYS'],[1760,1,'ONSEN: NO CANNONBALLS'],[2260,1,'PETAL TO THE METAL'],[2560,-1,'SLURP LOUDER'],[2760,1,'EXTRA NOODLES'],[2900,-1,'OPEN TIL AVALANCHE'],[3330,-1,'VENDING MACHINE AHEAD'],[3640,-1,'KARAOKE EMERGENCY'],[3870,1,'ONE MORE BOWL']],
  riff:[0,0,12,0,8,0,7,8,0,0,12,0,14,12,8,7],ch:[0,0,-4,-5],lead:[36,38,39,43,44,48],lk:'triangle'}),
 LV_({id:'swiss',py:-170,nm:'Swiss Alps',tag:'Big air, bigger cheese. Watch for the train.',ac:'#ff2a2a',len:4500,
  cx:d=>84*Math.sin(d*.0033)+15*Math.sin(d*.0094+.6),w:d=>28+6*Math.sin(d*.0052+.5),sl:.32,roll:d=>8*Math.sin(d*.0072+2),bump:d=>1.9*Math.sin(d*.05),
  cliffs:[[930,20],[1720,26],[2560,24],[3340,28],[4090,30]],seed:23,
  shorts:[{a:700,b:905,s:-1,h:10,n:'COW PATH'},{a:2230,b:2500,s:1,h:12,n:'GOAT EXPRESS'},{a:3700,b:3890,s:-1,h:9,n:'BANK SHORTCUT'}],
  sheds:[{a:440,b:590,u:15},{a:2860,b:3010,u:-16}],clear:[[1950,2160]],z:[1900,3050],zg:[1890,3080],nt:1e9,village:3060,zn:['','','Holy Cheese','Fondue O\u2019Clock'],
  tk:1,ob:70,rk:560,rkC:'#fff0dc',dye:['#e0142f','#ffffff','#ff3b3b'],dR:[.84,.03,.06],dB:[.98,.70,.06],rT:[1.12,1.04,.92],
  pano:['pano_swiss_a','pano_swiss_b','pano_swiss_b'],stands:[[1240,1],[3560,-1]],
  gates:[[2,'DROP IN','#e0142f','#ffffff',11],[1890,'HOLY CHEESE','#ffc21a','#7a2a08',15],[3080,'FONDUE O\u2019CLOCK','#8a1a2e','#ffd23a',15],[4500,'YOU LIVED','#e0142f','#ffffff',17]],
  bb:[[190,1,'NEUTRAL ABOUT GRAVITY'],[640,1,'COWS HAVE RIGHT OF WAY'],[1080,-1,'YODEL RESPONSIBLY'],[1420,1,'TRAIN IS ON TIME. ARE YOU?'],[1830,-1,'HOLES INCLUDED'],[2200,-1,'MORE COWBELL'],[2760,1,'BANK CLOSED. BANK TURN OPEN'],[3160,-1,'CHOCOLATE IS A FOOD GROUP'],[3480,1,'DIP HAPPENS'],[3960,1,'SHARP KNIVES, SHARP EDGES'],[4280,-1,'TICK TOCK, SEND IT']],
  riff:[0,0,7,0,12,0,7,4,0,0,7,0,12,16,12,7],ch:[0,5,7,0],lead:[36,40,43,48,52,55],lk:'square'}),
 LV_({id:'himal',pd:.85,py:-400,nm:'Himalayas',tag:'Above the clouds. Biggest drops. Something furry is watching.',ac:'#ffb01f',len:5000,
  cx:d=>42*Math.sin(d*.0045+1)+30*Math.sin(d*.0101+.8),w:d=>24+5*Math.sin(d*.0058+3),sl:.345,roll:d=>11*Math.sin(d*.0079+.5),bump:d=>2.4*Math.sin(d*.044),
  bk:d=>lerp(.068,.034,ss(80,200,d)*(1-ss(1560,1700,d))+ss(3420,3560,d)*(1-ss(4700,4850,d))),side:(d,s)=>{const r=ss(60,220,d)*(1-ss(1560,1760,d))+ss(3420,3600,d)*(1-ss(4720,4860,d)),b=lerp(-.2,1.0,ss(.2,.65,noise(d*.0035+(s>0?40:9),s>0?3.3:8.1)));return lerp(b,-1.05-.35*noise(d*.006,s*3+20),r)},
  cliffs:[[640,24],[1500,34],[2330,30],[3170,38],[3860,34],[4560,32]],seed:41,
  shorts:[{a:1900,b:2140,s:1,h:12,n:'YETI WAY'},{a:2560,b:2800,s:-1,h:12,n:'ICEFALL ALLEY'}],
  sheds:[],clear:[],z:[1700,3200],zg:[1730,3400],nt:3400,village:0,zn:['','','Whiteout','Lantern Pass'],
  tk:0,ob:0,rk:900,rkC:'#ffe2c0',rkS:1.35,dye:['#ff9a1f','#1f6fe0','#ffcf3a'],dR:[.96,.42,.02],dB:[.05,.30,.86],rT:[1.15,1.0,.88],
  pano:['pano_himal_a','pano_himal_b','pano_himal_b'],
  gates:[[2,'DROP IN','#ff9a1f','#1b1450',11],[1730,'WHITEOUT','#dff0ff','#1a4fc0',15],[3400,'LANTERN PASS','#7a1430','#ffc83a',15],[5000,'YOU LIVED','#ff9a1f','#1b1450',17]],
  bb:[[260,-1,'OXYGEN SOLD SEPARATELY'],[900,1,'YOU ARE ABOVE THE BIRDS'],[1330,-1,'LAST TOILET FOR 9 MILES'],[1830,1,'DO NOT FEED THE YETI'],[2460,-1,'HE IS JUST SHY'],[3050,1,'SERIOUSLY, DO NOT'],[3650,-1,'YAK PARKING ONLY'],[4300,1,'ALMOST DOWNHILL FROM HERE'],[4740,-1,'KNEES: OPTIONAL']],
  riff:[0,0,0,0,7,0,5,7,0,0,0,12,10,7,5,3],ch:[0,0,-2,0],lead:[36,39,41,43,46,48],lk:'sawtooth'})];
LC=LEVELS[0];
const cx=d=>{const k=ss(40,320,d)*(1-.7*ss(LEN-150,LEN+100,d));return k*LC.cx(d)};
const cxs=d=>(cx(d+1)-cx(d-1))/2;
const curv=d=>clamp((cxs(d+6)-cxs(d-6))/12*70,-.32,.32);
const soft=(x,w)=>(Math.sqrt(x*x+w*w)+x)/2;
function baseY(d){let y=-LC.sl*soft(d-10,34)+(LC.sl-.04)*soft(d-(LEN+40),50)-LC.roll(d)*ss(60,300,d)*(1-ss(LEN-100,LEN+60,d))-LC.bump(d)*ss(80,200,d)*(1-ss(LEN-60,LEN,d));
  for(const[c,h]of CLIFFS)y-=h*ss(c,c+20,d);return y}
const halfW=d=>LC.w(d)+14*ss(LEN-60,LEN+60,d);
function side(d,s){return LC.side?LC.side(d,s):lerp(-.55,1.25,ss(.25,.7,noise(d*.0035+(s>0?40:9),s>0?3.3:8.1)))}
/* shortcuts: a faster ice chute on the shoulder of the mountain that ends in a cornice drop */
const SHORTS=[];
const shU=(q,d)=>{const t=ss(q.a,q.a+75,d),e=ss(q.b-85,q.b-6,d);return q.s*lerp(halfW(d)+3+17*t,halfW(d)-7,e)};
const inShort=(d,u,m=10)=>SHORTS.find(q=>d>q.a-6&&d<q.b+4&&Math.abs(u-shU(q,d))<m);
const inClear=(d,m=0)=>LC.clear.some(q=>d>q[0]-m&&d<q[1]+m);
/* natural features: wind lips and drifts, filled in below once the ramps and rails are known */
const NAT=[],NB=new Map(),addN=(d,u,w,l,h,m)=>{d=D0+Math.floor((d-D0)/2.5+.01)*2.5;const q={d,u,w,l,h,m};NAT.push(q);for(let k=Math.floor((d-l)/40);k<=Math.floor((d+6)/40);k++)(NB.get(k)||NB.set(k,[]).get(k)).push(q)};
/* snow sheds: avalanche galleries you can ride under or over */
const SHEDS=[];
const prof=(q,d)=>{const i=clamp(d-q.a+2,0,q.pr.length-1.001),k=i|0;return lerp(q.pr[k],q.pr[k+1],i-k)};const shedY=(q,d)=>prof(q,d)+q.h;
function terr(d,u,b0){const by=b0??baseY(d),a=Math.abs(u),w=halfW(d),b=a-w;let y=by+.0045*Math.min(a,w)**2-clamp(u,-w-13,w+13)*curv(d);
  if(b>0){const q=Math.min(b,13);y+=LC.bk(d)*q*q;if(b>13){const f=b-13,s=side(d,u>0?1:-1),r=1-Math.abs(noise(d*.018,u*.022+50)*2-1),n=noise(d*.05+9,u*.05);
    const k=ss(0,30,f);const r2=1-Math.abs(noise(d*.052+70,u*.06+9)*2-1),r3=1-Math.abs(noise(d*.13+20,u*.14+80)*2-1),q=Math.min(f,120);y+=k*f*s*.8+(1-k)*f*(s<-.8?-.2:.5)+q*(r*r*.55+n*.1)*ss(0,24,f)+(r2*r2*Math.min(f,60)*.26+r3*Math.min(f,30)*.13)*ss(3,22,f)}}
  if(a>10)for(const q of SHORTS)if(u*q.s>0&&d>q.a&&d<q.b+4){const U0=shU(q,d),k=(1-ss(6.5,13,Math.abs(u-U0)))*ss(q.a,q.a+22,d)*(1-ss(q.b,q.b+4,d));if(k>0)y=lerp(y,by+.6+q.h*ss(q.a+4,q.a+80,d)+.045*(u-U0)**2,k)}
  const L=NB.get(Math.floor(d/40));if(L)for(const q of L){const t=(d-q.d+q.l)/q.l;if(t<=0)continue;const f=1-ss(q.w*.5,q.w*.5+(q.m?2:5),Math.abs(u-q.u));if(f<=0)continue;y+=f*(t<1?q.h*Math.pow(t,q.m?1.25:1.7):q.h*(1-ss(0,q.m?1.2:3.6,d-q.d)))}
  if(LI&&a>470)y-=ss(470,740,a)*760;return y}
/* kickers: d is the lip */
const RAMPS=[],addR=(d,u,w,l,h,m)=>RAMPS.push({d,u,w,l,h,m});
const rampAdd=(d,u)=>{for(const r of RAMPS)if(d<=r.d&&d>r.d-r.l&&Math.abs(u-r.u)<r.w/2)return r.h*Math.pow((d-r.d+r.l)/r.l,1.75);return 0};
/* chevron barriers sit on the outside of the hard turns */
const barr=(d,s)=>!SHORTS.some(q=>q.s==s&&d>q.a-20&&d<q.b+20)&&d>60&&d<Math.min(LC.nt,LEN-140)&&Math.abs(curv(d))>.13&&Math.sign(curv(d))==-s&&!inClear(d,8);
const RAILS=[];
/* the height field is sampled from the same triangles the terrain mesh uses */
const HC=[-760,-560,-420,-320,-250,-200,-170,-146,-126,-110,-97,-86,-77,-69,-62,-56,-51,-47,-43,-39.5,-36.5,-34,-31.5,-29,-26.5,-24,-21.5,-19,-16,-13,-9.5,-6,-3],HU=[...HC,0,...HC.slice().reverse().map(x=>-x)],HS=2.5,HM=HU.length,HL=new Uint8Array(1522);let HN=0,HF=null;
for(let x=0,j=0;x<1522;x++){while(j<HM-2&&HU[j+1]<=x-760)j++;HL[x]=j}
/* lays out one mountain: kickers, rails, drifts and the height field */
function course(i){LI=i;LC=LEVELS[i];LEN=LC.len||4200;D1=LEN+560;CLIFFS=LC.cliffs;for(const a of[SHORTS,SHEDS,NAT,RAMPS,RAILS])a.length=0;NB.clear();
 SHORTS.push(...LC.shorts);SHEDS.push(...LC.sheds.map(q=>({...q,w:13,h:6.4})));const raw=[...(LC.rails||[])];
 if(LC.ramps)LC.ramps.forEach(([d,u])=>addR(d,u,9,15,5.2));
 else{let sd=LC.seed*7919;const rn=()=>(sd=sd*16807%2147483647)/2147483647;let d=200,k=0,sg=1;SHEDS.forEach(q=>raw.push([q.a+26,q.u-2.4*Math.sign(q.u),q.b-13,q.u+2.4*Math.sign(q.u),0,1]));
  while(d<LEN-230){const c=CLIFFS.find(c=>c[0]>d-20),room=(c?c[0]:LEN-60)-d,cl=LC.clear.find(q=>d+130>q[0]&&d<q[1]+20);if(cl){d=cl[1]+30;continue}if(room<150){if(!c)break;d=c[0]+165;continue}
   const sh=SHEDS.find(q=>d+150>q.a&&d<q.b+14),fr=(u,w=5)=>!sh||Math.abs(u-sh.u)>w+7,t=k++%6;sg=-sg;
   if(t%2==0){const D=d+18,U=t==0?[-10,10]:t==2?[0,sg*17]:[sg*9,0,-sg*18].slice(0,2);U.filter(u=>fr(u)).forEach(u=>addR(D,u,9,15,5.2+(t==2?.6:0)));d=D+96}
   else{const l=Math.min(80+rn()*50,room-62),u0=sg*(4+rn()*8),u1=u0-sg*rn()*13;if(l>48){if(fr(u0)&&fr(u1))raw.push([d,u0,d+l,u1,t==3?3+rn()*3:rn()*1.5]);const v=-sg*(13+rn()*3);if(fr(v))raw.push([d+18,v,d+18+l*.8,v,0])}d+=l+46}}}
 CLIFFS.forEach(([d])=>addR(d,0,24,22,8.4,1));
 SHEDS.forEach(q=>{q.pr=[];for(let d=q.a-2;d<=q.b+3;d++)q.pr.push(terr(d,q.u))});
 RAILS.push(...raw.map(([a,ua,b,ub,h,top])=>{const sh=top?SHEDS.find(q=>a>q.a-2&&a<q.b):null;return{a,b,ua,ub,h,top,u(d){return lerp(ua,ub,(d-a)/(b-a))},y(d){return(sh?shedY(sh,d):prof(this,d))+.95+Math.sin(clamp((d-a)/(b-a),0,1)*PI)*h}}}));
 RAILS.forEach(r=>{r.pr=[];for(let d=r.a-2;d<=r.b+3;d++)r.pr.push(terr(d,r.u(d)))});SHEDS.forEach(q=>addN(q.a+.5,q.u,q.w,30,q.h,1));RAILS.forEach(r=>{if(!r.top)addN(r.a+.6,r.ua,2.6,7,.92,1)});
 {let sd=11;const rn=()=>(sd=sd*16807%2147483647)/2147483647;for(let d=140;d<LEN-90;d+=33){const u=(rn()*2-1)*(halfW(d)-5),l=13+rn()*9,h=l*(.2+rn()*.05),w=9+rn()*8;
  if(RAMPS.some(q=>d+4>q.d-q.l-26&&d-l<q.d+14&&Math.abs(u-q.u)<q.w/2+w/2+2)||RAILS.some(q=>d+22>q.a&&d-l<q.b&&Math.abs(u-q.u(clamp(d,q.a,q.b)))<w/2+5)||SHEDS.some(q=>d>q.a-40&&d-l<q.b+4&&Math.abs(u-q.u)<q.w/2+w/2+3)||inClear(d))continue;addN(d,u,w,l,h)}}
 HN=Math.round((D1-D0)/HS);HF=new Float32Array((HN+1)*HM);for(let i=0;i<=HN;i++){const d=D0+i*HS,b=baseY(d);for(let j=0;j<HM;j++)HF[i*HM+j]=terr(d,HU[j],b)}}
const hf=(d,u)=>{const y=(d-D0)/HS;if(y<0||y>=HN||u<=-760||u>=760)return terr(d,u);const i=y|0,fy=y-i;let j=HL[Math.floor(u+760)];while(j<HM-2&&HU[j+1]<=u)j++;const fx=(u-HU[j])/(HU[j+1]-HU[j]),k=i*HM+j,a=HF[k],b=HF[k+1],c=HF[k+HM],e=HF[k+HM+1];return fx+fy<=1?a+(b-a)*fx+(c-a)*fy:e+(c-e)*(1-fx)+(b-e)*(1-fy)};
