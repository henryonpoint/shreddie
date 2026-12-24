import sys
# record a new rider's five lines without touching the rest: shout, two big tricks, wipeout, win
from lab import *
import mixdown as M,subprocess
from kokoro_onnx import Kokoro
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;ID=sys.argv[1];VO={'Juannie':V('am_michael')*.6+V('am_puck')*.4,'Ollie':V('am_echo')*.45+V('am_liam')*.55,'Gaku':V('am_eric')*.6+V('am_michael')*.4};v=VO[ID];GONE={'Ollie':'Dex'}.get(ID)
RR={'Juannie':[('Juannie’s on fire!','Wahnee is on fire!'),('Too hot to handle!','Too hot to handle!'),('Do you smell smoke?',"Do you smell smoke? That's me!"),('My head is on fire!',"It's fine! My head is always on fire!"),('Somebody get marshmallows!','Woo! Somebody get marshmallows!')],
'Ollie':[('Surf’s up, snow’s down!',"Surf's up! Snow's down!"),('Gnarly, dude!','Gnarly, dude! Soooo gnarly!'),('That wave had trees!','Whoa! That wave had trees in it!'),('Who put a floor there?','Duuude. Who put a floor there?'),('I won? No way! Tacos!','Wait, I won? No way! Tacos!')],
'Gaku':[('The doctor is in!','The doctor... is in!'),('Clear! And send it!','Clear! And send it!'),('Vitals look gnarly!','Oh yeah! Vitals look gnarly!'),('Is there a doctor?','Is there a doctor? Oh. Right.'),('Doctor’s orders: go fishing!',"Doctor's orders: go fishing!")]};R=RR[ID]
o=json.load(open('voice.json'));w,_=sf.read('voice.wav');sr=24000;out=[w];o['r'][ID]=[k for k,_ in R]
if GONE and GONE in o['r']:
    for k in o['r'].pop(GONE):o['m'].pop(k,None)
for k,t in R:
    if k in o['m']:continue
    best=None
    for sp in((1.0,1.08,1.16) if ID!='Ollie' else (.92,1.,1.08)):
        x,_=K.create(t,voice=v,speed=sp,lang='en-us');s=stats(x,sr)
        if best is None or s['sd']>best[0]:best=(s['sd'],x,sp,s)
    y=M.polish(best[1].astype(float),False);print(k,round(len(y)/sr,1),best[2],best[3],asr(np.asarray(y,'f'),sr));o['m'][k]=[round(sum(map(len,out))/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(.12*sr))];sf.write(f'aud/{ID}{len(out)}.wav',y,sr)
sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 64k voice.mp3',shell=True)
json.dump(o,open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
