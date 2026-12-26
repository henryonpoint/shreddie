# Chan: young, easy, already smiling
from lab import *
import mixdown as M,subprocess
from kokoro_onnx import Kokoro
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;sr=24000;ID='Chan';v=V('am_michael')
R=[('Bet Bet','bˈɛt, bˈɛt!'),('Touchdown, baby!','Touchdown, baby!'),('First and ten!','First and ten! Let’s go!'),('I’m a doctor. I’m fine.',"I'm a doctor. I'm fine. I'm fine!"),('Tailgate at my place!','Woo! Tailgate at my place!')]
o=json.load(open('voice.json'));w,_=sf.read('voice.wav');out=[w];o['r'][ID]=[k for k,_ in R]
for k,t in R:
    best=None
    for sp in(1.,) if k=='Bet Bet' else (.98,1.06,1.14):
        x,_=K.create(t,voice=v,speed=sp,lang='en-us',is_phonemes=k=='Bet Bet');s=stats(x,sr)
        if best is None or s['sd']>best[0]:best=(s['sd'],x,sp)
    y=M.polish(best[1].astype(float),False);print(k,round(len(y)/sr,2),best[2],stats(y,sr),asr(np.asarray(y,'f'),sr));o['m'][k]=[round(sum(map(len,out))/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(.12*sr))]
sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 64k voice.mp3',shell=True);json.dump(o,open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
