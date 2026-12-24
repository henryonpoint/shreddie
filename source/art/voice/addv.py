# add announcer lines to the finished voice file without touching the rest
from lab import *
import mixdown as M,subprocess
from kokoro_onnx import Kokoro
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;v=V('bm_george')*.5+V('bm_fable')*.5
A={'The Nope': 'Welcome to The Nope!', 'Hot Sauce': 'Hot Sauce! Mind the lava!', 'BAD IDEA!': 'Bad idea!', 'WORSE IDEA!': 'Ooh, worse idea!', 'CHICKEN RUN!': 'Chicken run!', 'Hot sauce!': 'Hot sauce!', 'Spicy landing ahead!': 'Spicy landing ahead!', 'Oh no no no no!': 'Oh no, no, no, no, no!', 'Tell my mother I was brave!': 'Tell my mother I was brave!'}
o=json.load(open('voice.json'));w,_=sf.read('voice.wav');sr=24000;out=[w]
for k,t in A.items():
    if k in o['m']:continue
    x,_=K.create(t,voice=v,speed=1.08,lang='en-gb');y=M.polish(resample(x,int(len(x)*2**(.8/12))).astype(float),True);print(k,round(len(y)/sr,1),asr(np.asarray(y,'f'),sr))
    o['m'][k]=[round(sum(map(len,out))/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(.12*sr))]
sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 64k voice.mp3',shell=True)
json.dump(o,open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
