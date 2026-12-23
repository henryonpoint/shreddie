import numpy as np,json,subprocess,soundfile as sf,os,sys,pyworld as pw
from kokoro_onnx import Kokoro
from scipy.signal import butter,sosfilt,fftconvolve
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style
print(len(K.get_voices()))
mix=lambda **k:sum(V(n)*w for n,w in k.items())
# voice, speed, pitch shift (semitones), how lively the pitch swings, formant scale
ANN=(mix(am_onyx=.45,am_fenrir=.35,am_michael=.2),.98,-4.2,1.7,.89,'en-us')
W={'Shredder':(mix(am_onyx=.7,am_fenrir=.3),.97,-3.4,1.6,.92,'en-us'),'Wanda':(mix(af_bella=.7,af_kore=.3),1.05,0,1.45,1.,'en-us'),'Dex':(mix(am_puck=.8,am_liam=.2),1.28,1.5,1.5,1.03,'en-us'),
'Nana':(mix(bf_emma=.7,bf_isabella=.3),.98,2.2,1.45,1.05,'en-us'),'Gary':(mix(am_onyx=.7,am_adam=.3),.95,-3.5,1.3,.88,'en-us'),'Roxy':(mix(af_nova=.5,af_sky=.5),1.15,-.5,1.4,1.,'en-us'),'Queso':(mix(em_alex=.75,em_santa=.25),1.0,-1,1.5,.97,'en-us'),'Slappy':(mix(am_puck=.6,af_sky=.4),.94,3.2,.35,1.14,'en-us')}
A={}
LL={'ok': ['Okay, okay!', 'Butter!', 'Smoother than a waxed penguin!', 'My grandma felt that!', 'I’d pay eight dollars for that!', 'Clean!'], 'good': ['Filthy!', 'Somebody film that!', 'My eyebrows just left!', 'Put that on a pizza!', 'That was on purpose?!', 'Call your mom! Tell her to sit down!', 'Too much sauce!'], 'huge': ['Gravity just filed a complaint!', 'I dropped my sandwich!', 'The mountain wants your autograph!', 'Birds are taking notes!', 'Scientists are crying!', 'Refund the laws of physics!'], 'crash': ['Yard sale!', 'That’s gonna tickle tomorrow!', 'The snow won that one!', 'Ten out of ten for the faceplant!', 'Nobody saw that. Everybody saw that.', 'Snow angel, no angel!', 'Tell people you meant that.'], 'shove': ['Move it!', 'Excuse you!'], 'rail': ['Greasy grind!', 'Toasty!', 'Sparks fly!']};KO=['Knockdown!', 'Lights out!', 'Nap time!', 'Delivered! No signature needed!', 'Sit down, snowflake!', 'That one came with a receipt!'];GOT=['Payback!', 'Ooh, that was personal!', 'You got mail!']
for t in [q for v in LL.values() for q in v]+KO+GOT+["Off the wall!", "Surf’s up!", "Bowl season!", "Gary, is that your cousin?", "Yeti spotted!", "He waved! He waved!", "Hi, big guy!", "Do NOT feed him!", "Choo choo, chumps!", "SUPER MODE!", "FULL SHRED!", "WINNER!", "YOU LIVED!", "3", "2", "1", "SEND IT!", "Next land x2", "Next land x3", "Drop in, baby!", "Brain Freeze", "Neon Nowhere", "Blossom Bowl", "Midnight Ramen", "Holy Cheese", "Fondue O’Clock", "Whiteout", "Lantern Pass", "GOAT PATH!", "ICE PIPE!", "BACK ALLEY!", "MONKEY PATH!", "BAMBOO CHUTE!", "NOODLE ALLEY!", "COW PATH!", "GOAT EXPRESS!", "BANK SHORTCUT!", "YETI WAY!", "ICEFALL ALLEY!", "Trick winner!", "Double winner!", "Blocked!", "New challenger!", "Double knockdown!","Crystal Crater","Moon Base Party","CHEESE CHUTE!","DARK SIDE!","AIRLOCK ALLEY!","It is cheese! It is all cheese!","Put the cow down!","Houston, we have no brakes!","One small flip for man!","Bubbly Bowl","Ritzy Row","VALET LANE!","TRUST FUND DROP!","SERVICE ENTRANCE!","Don’t touch anything!","No ski boots in the mall!","That poodle has a pilot!","Forty-eight dollars for cocoa!","Even the snow has a butler!","Mind the fur! Mind the fur!","Nice coat, moneybags!"]:A[t]=(t,'ANN')
SAY={"Crystal Crater":"Crystal Crater! Do not lick the crystals!","Moon Base Party":"Moon base party! Shoes optional, oxygen is not!","DARK SIDE!":"The dark side! Ooh, spooky!","CHEESE CHUTE!":"The cheese chute!","AIRLOCK ALLEY!":"Airlock Alley! Hold your breath!","One small flip for man!":"One small flip for man, one giant oops for your kneecaps!","It is cheese! It is all cheese!":"It is cheese! It is ALL cheese!","Ouch.exe!":"Ouch! Dot E X E!","Slappy has no bones! Wheee!":"Slappy has no bones! Wheeeee!","Don’t touch anything!":"Don't touch anything! You can't afford it!","Bubbly Bowl":"Bubbly Bowl!","Ritzy Row":"Ritzy Row! Fix your hair!","Blocked!":"Blocked! Nice try, cupcake!","Double knockdown!":"Two for one special!","New challenger!":"New challenger! Fresh meat!","3":"Three!","2":"Two!","1":"One!","SEND IT!":"Send iiit!","Butter!":"Ohhh, butter!","Smooth!":"Smoooth.","Filthy!":"That is filthy!","Clean!":"So clean.","Knockdown!":"Knock... down!","Lights out!":"Lights... out!","Yard sale!":"Yard sale, baby!","Next land x2":"Next landing, double!","Next land x3":"Next landing, triple!","SUPER MODE!":"Super mode! Hide the furniture!","FULL SHRED!":"Full shred! Somebody call a lawyer!","WINNER!":"We have a winner! Hot cocoa for everybody!","YOU LIVED!":"Hey, you lived! I owe somebody five bucks!","Do NOT feed him!":"Do not feed him!","Illegal in 9 states!":"Illegal in nine states!","Trick winner!":"You win the trick contest! Try to act surprised.","Double winner!":"Race and tricks! Leave something for the rest of us!","Okay, okay!":"Okay! Okay!","Boop!":"Boop!"}
R={'Shredder':["Shredder, homey!","I didn’t even stretch, homey!","That’s how we do it!","Ow. My dreads!","Shredder wins, baby!"],
'Wanda':["Boogie on down!","Feel that groove!","Disco never died!","My hair! My hair!","Last dance, losers!"],
'Dex':["Two hundred twenty volts!","I can see through time!","More coffee! More coffee!","I regret nothing!","Did I blink? I never blink!"],
'Nana':["Move it, sweetie!","Nana’s still got it!","And I did that with two new hips!","Oh, fiddlesticks!","Who wants a cookie?"],
'Gary':["Yeti season!","Get that on camera!","Gary blurry AND beautiful!","Gary okay. Gary okay.","Tell the forest I won!"],
'Roxy':["Read the jacket!","Put that on my tombstone!","Eat my powder!","Worth it!","Never in doubt!"],
'Queso':["El Queso has arrived!","El Queso flies!","Extra cheese!","El Queso meant to do that!","The belt belongs to El Queso!"],
'Slappy':["Slappy is happy!","Beep boop, big scoop!","Slappy has no bones! Wheee!","Ouch.exe!","Slappy wins! Free batteries!"]}
for r,l in R.items():
    for t in l:A[t]=(t,r)
sr=24000
def lively(x,st,k,fm):
    x=x.astype(np.float64);f0,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=500,frame_period=5);sp=pw.cheaptrick(x,f0,t,sr);ap=pw.d4c(x,f0,t,sr);v=f0>0
    if v.sum()<5:return x
    m=np.log(f0[v]).mean();g=f0.copy();g[v]=np.exp(m+(np.log(f0[v])-m)*k+st*np.log(2)/12)
    if abs(fm-1)>.005:
        n=sp.shape[1];ix=np.clip(np.arange(n)/fm,0,n-1);sp=np.stack([np.interp(ix,np.arange(n),q) for q in sp])
    return pw.synthesize(np.clip(g,50,620),sp.copy(order='C'),ap,sr,5)
rng=np.random.default_rng(3);ir=np.zeros(int(sr*.32));ir[0]=1;tt=np.arange(len(ir))/sr;ir+=rng.normal(size=len(ir))*np.exp(-tt*17)*.028*(tt>.012);ir[int(.085*sr)]+=.17;ir[int(.17*sr)]+=.06
def fx(x,deep=0):
    x=sosfilt(butter(2,55 if deep else 95,'high',fs=sr,output='sos'),x)
    if deep:x=x+.75*sosfilt(butter(2,[75,210],'band',fs=sr,output='sos'),x)
    x=x+(.5 if deep else .35)*sosfilt(butter(2,[2200,5200],'band',fs=sr,output='sos'),x)
    e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same')+1e-9);x=x*np.minimum(6,(.12/np.maximum(e,.012))**.55);x/=np.abs(x).max()+1e-9
    g_=2.4 if deep else 1.9;x=np.tanh(x*g_)/np.tanh(g_);x=fftconvolve(x,ir)
    r=np.abs(x);th=.02*r.max();i=np.where(r>th)[0];x=x[max(0,i[0]-240):min(len(x),i[-1]+1500)].copy();n=1200;x[-n:]*=np.linspace(1,0,n);x[:100]*=np.linspace(0,1,100)
    return x/np.abs(x).max()*.92
out=[];meta={};pos=0;os.makedirs('w',exist_ok=True);rep=[]
def robo(x):
    # stepped pitch, metal ring and a couple of happy beeps
    x=x.astype(np.float64);f0,t=pw.harvest(x,sr,f0_floor=60,f0_ceil=600,frame_period=5);sp=pw.cheaptrick(x,f0,t,sr);ap=pw.d4c(x,f0,t,sr);v=f0>0;g=f0.copy();sc=np.array([0,3,5,7,10,12,15]);b=196.
    if v.any():
        n=16
        for i in range(0,len(g),n):
            q=v[i:i+n]
            if q.any():m=12*np.log2(np.median(g[i:i+n][q])/b);g[i:i+n][q]=b*2**(sc[np.argmin(abs(sc-m*1.9))]/12)
        x=pw.synthesize(g,sp.copy(order='C'),ap*.25,sr,5)
    n=np.arange(len(x))/sr;y=x*.72+x*np.sin(2*np.pi*62*n)*.42;d=int(.0065*sr);c=y.copy()
    for k,a in((1,.5),(2,.3),(3,.16)):c[d*k:]+=a*y[:-d*k]
    c=np.round(c/np.abs(c).max()*42)/42
    bp=lambda f,l:(lambda q:np.sign(np.sin(2*np.pi*f*q))*.16*np.minimum(1,np.minimum(q,l-q)/.006))(np.arange(int(l*sr))/sr);z=np.zeros(int(.025*sr));return np.concatenate([bp(880,.055),z,bp(1320,.07),z,c,z,bp(1760,.05),z,bp(1175,.09)])
for t,(s,who) in A.items():
    vo=ANN if who=='ANN' else W[who];say=SAY.get(s,s.title() if s.isupper() else s.replace('AND','and').replace('NOT','not')).replace('’',"'")
    import hashlib;c='w/'+hashlib.md5((who+say+('v2' if who in('ANN','Shredder') else '')).encode()).hexdigest()+'.npy'
    if os.path.exists(c):y=np.load(c)
    else:
        x,_=K.create(say,voice=vo[0],speed=vo[1],lang=vo[5]);y=lively(x,vo[2],vo[3],vo[4]);y=robo(y) if who=='Slappy' else y;y=fx(y,who in('ANN','Shredder','Gary'));np.save(c,y)
    f0,_t=pw.harvest(y.astype(np.float64),sr,f0_floor=60,f0_ceil=600);rep.append((who,say,round(len(y)/sr,2),int(np.median(f0[f0>0])) if (f0>0).any() else 0))
    meta[t]=[round(pos/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(sr*.12))];pos+=len(y)+int(sr*.12)
sf.write('voice.wav',np.concatenate(out).astype(np.float32),sr)
subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 56k voice.mp3',shell=True)
json.dump(dict(m=meta,r=R,l=LL,ko=KO,got=GOT),open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(A),'clips',round(pos/sr),'s',os.path.getsize('voice.mp3'));[print(*r) for r in rep]
