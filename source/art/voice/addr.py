# record a new rider's five lines without touching the rest: shout, two big tricks, wipeout, win
from lab import *
import mixdown as M,subprocess
from kokoro_onnx import Kokoro
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;v=V('am_michael')*.6+V('am_puck')*.4
R=[('Juannie’s on fire!','Wahnee is on fire!'),('Too hot to handle!','Too hot to handle!'),('Do you smell smoke? That’s me!',"Do you smell smoke? That's me!"),('It’s fine! My head is always on fire!',"It's fine! My head is always on fire!"),('Somebody get marshmallows!','Woo! Somebody get marshmallows!')]
o=json.load(open('voice.json'));w,_=sf.read('voice.wav');sr=24000;out=[w];o['r']['Juannie']=[k for k,_ in R]
for k,t in R:
    if k in o['m']:continue
    best=None
    for sp in(1.0,1.08,1.16):
        x,_=K.create(t,voice=v,speed=sp,lang='en-us');s=stats(x,sr)
        if best is None or s['sd']>best[0]:best=(s['sd'],x,sp,s)
    y=M.polish(best[1].astype(float),False);print(k,round(len(y)/sr,1),best[2],best[3],asr(np.asarray(y,'f'),sr));o['m'][k]=[round(sum(map(len,out))/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(.12*sr))];sf.write(f'aud/jn{len(out)}.wav',y,sr)
sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 64k voice.mp3',shell=True)
json.dump(o,open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
