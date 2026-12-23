import numpy as np,json,subprocess,soundfile as sf,os,sys,pyworld as pw
from kokoro_onnx import Kokoro
from scipy.signal import butter,sosfilt,fftconvolve
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style
print(len(K.get_voices()))
mix=lambda **k:sum(V(n)*w for n,w in k.items())
# voice, speed, pitch shift (semitones), how lively the pitch swings, formant scale
ANN=(mix(am_fenrir=.6,am_michael=.4),1.12,-.5,1.45,1.0,'en-us')
W={'Shredder':(mix(am_onyx=.55,am_fenrir=.45),1.05,-1,1.4,.97,'en-us'),'Wanda':(mix(af_bella=.7,af_kore=.3),1.05,0,1.45,1.,'en-us'),'Dex':(mix(am_puck=.8,am_liam=.2),1.28,1.5,1.5,1.03,'en-us'),
'Nana':(mix(bf_emma=.7,bf_isabella=.3),.98,2.2,1.45,1.05,'en-us'),'Gary':(mix(am_onyx=.7,am_adam=.3),.95,-3.5,1.3,.88,'en-us'),'Roxy':(mix(af_nova=.5,af_sky=.5),1.15,-.5,1.4,1.,'en-us'),'Queso':(mix(em_alex=.75,em_santa=.25),1.0,-1,1.5,.97,'en-us')}
A={}
for t in ["Okay, okay!","Butter!","Smooth!","That’s tidy!","Clean!","Oh my days!","Filthy!","Somebody film that!","Disrespectful!","Call your mom!","Too much sauce!","Shut it down!","Illegal in 9 states!","The mountain quit!","Who raised you?!","Refund the laws of physics!","Absolutely stupid!","Yard sale!","Ragdoll city!","That was a bone!","Snow angel, no angel!","Walk it off!","Gravity says hi!","Move it!","Boop!","Excuse you!","Get off my hill!","Greasy grind!","Rail thing!","Sparks fly!","Off the wall!","Surf’s up!","Bowl season!","Gary, is that your cousin?","Yeti spotted!","He waved! He waved!","Hi, big guy!","Do NOT feed him!","Choo choo, chumps!","SUPER MODE!","FULL SHRED!","WINNER!","YOU LIVED!","3","2","1","SEND IT!","Next land x2","Next land x3","Drop in, baby!","Brain Freeze","Neon Nowhere","Blossom Bowl","Midnight Ramen","Holy Cheese","Fondue O’Clock","Whiteout","Lantern Pass","GOAT PATH!","ICE PIPE!","BACK ALLEY!","MONKEY PATH!","BAMBOO CHUTE!","NOODLE ALLEY!","COW PATH!","GOAT EXPRESS!","BANK SHORTCUT!","YETI WAY!","ICEFALL ALLEY!","Trick winner!","Double winner!","Knockdown!","Lights out!","Nap time!","Take a seat!","Delivered!","Blocked!","Payback!","Watch your back!","New challenger!","Double knockdown!"]:A[t]=(t,'ANN')
SAY={"3":"Three!","2":"Two!","1":"One!","SEND IT!":"Send it!","Next land x2":"Next landing, double!","Next land x3":"Next landing, triple!","SUPER MODE!":"Super mode! Go crazy!","FULL SHRED!":"Full shred! Unstoppable!","WINNER!":"We have a winner!","YOU LIVED!":"Hey! You lived!","Do NOT feed him!":"Do not feed him!","Illegal in 9 states!":"Illegal in nine states!","Trick winner!":"And you win the trick contest!","Double winner!":"Race and tricks! You took it all!","Okay, okay!":"Okay! Okay!","Boop!":"Boop!"}
R={'Shredder':["Shredder, homey!","Too easy, homey!","That’s how we do it!","Ow. My dreads!","Shredder wins, baby!"],
'Wanda':["Boogie on down!","Feel that groove!","Disco never died!","My hair! My hair!","Last dance, losers!"],
'Dex':["Two hundred twenty volts!","I can see through time!","More coffee! More coffee!","I regret nothing!","Did I blink? I never blink!"],
'Nana':["Move it, sweetie!","Nana’s still got it!","Watch and learn, dearie!","Oh, fiddlesticks!","Who wants a cookie?"],
'Gary':["Yeti season!","Get that on camera!","Gary goes big!","Gary okay. Gary okay.","Tell the forest I won!"],
'Roxy':["Read the jacket!","Louder!","Eat my powder!","Worth it!","Never in doubt!"],
'Queso':["El Queso has arrived!","El Queso flies!","Extra cheese!","El Queso meant to do that!","The belt belongs to El Queso!"]}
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
def fx(x):
    x=sosfilt(butter(2,95,'high',fs=sr,output='sos'),x);x=x+.35*sosfilt(butter(2,[2200,5200],'band',fs=sr,output='sos'),x)
    e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same')+1e-9);x=x*np.minimum(6,(.12/np.maximum(e,.012))**.55);x/=np.abs(x).max()+1e-9
    x=np.tanh(x*1.9)/np.tanh(1.9);x=fftconvolve(x,ir)
    r=np.abs(x);th=.02*r.max();i=np.where(r>th)[0];x=x[max(0,i[0]-240):min(len(x),i[-1]+1500)].copy();n=1200;x[-n:]*=np.linspace(1,0,n);x[:100]*=np.linspace(0,1,100)
    return x/np.abs(x).max()*.92
out=[];meta={};pos=0;os.makedirs('w',exist_ok=True);rep=[]
for t,(s,who) in A.items():
    vo=ANN if who=='ANN' else W[who];say=SAY.get(s,s.title() if s.isupper() else s).replace('’',"'")
    import hashlib;c='w/'+hashlib.md5((who+say).encode()).hexdigest()+'.npy'
    if os.path.exists(c):y=np.load(c)
    else:
        x,_=K.create(say,voice=vo[0],speed=vo[1],lang=vo[5]);y=fx(lively(x,vo[2],vo[3],vo[4]));np.save(c,y)
    f0,_t=pw.harvest(y.astype(np.float64),sr,f0_floor=60,f0_ceil=600);rep.append((who,t,round(len(y)/sr,2),int(np.median(f0[f0>0])) if (f0>0).any() else 0))
    meta[t]=[round(pos/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(sr*.12))];pos+=len(y)+int(sr*.12)
sf.write('voice.wav',np.concatenate(out).astype(np.float32),sr)
subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 56k voice.mp3',shell=True)
json.dump(dict(m=meta,r=R),open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(A),'clips',round(pos/sr),'s',os.path.getsize('voice.mp3'));[print(*r) for r in rep]
