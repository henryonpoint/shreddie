# Big H: deep, slow, a little gravel
from lab import *
import mixdown as M,subprocess,sys
from kokoro_onnx import Kokoro
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;sr=24000;ID='BigH'
v=V('am_onyx')*.65+V('am_fenrir')*.35
def deep(x,st=-1.8):
    sf.write('/tmp/h.wav',x,sr);subprocess.run(f'ffmpeg -y -loglevel error -i /tmp/h.wav -af rubberband=pitch={2**(st/12)}:formant=shifted -ar {sr} /tmp/h2.wav',shell=True,check=True);y,_=sf.read('/tmp/h2.wav')
    # gravel: a slow rasp that follows half the pitch, only where he is actually talking
    f,t=pw.harvest(y,sr,f0_floor=45,f0_ceil=300,frame_period=5);F=np.interp(np.arange(len(y))/sr,t,f);ph=np.cumsum(F/2)/sr*2*np.pi;return y*(1+.20*np.sin(ph)*(F>0))
R=[('Fuggedaboudit!',None),('That’s how it’s done. Capisce?',"That's how it's done. Capeesh?"),('Didn’t spill a drop!',"Ha! Didn't spill a drop!"),('Nobody saw that. Nobody.','Nobody saw that. ... Nobody.'),('Who’s the boss? El Jefe!',"Who's the boss? El Heffay!")]
if __name__=='__main__':
    if len(sys.argv)>1:
        for i,(t,ph) in enumerate([('Fuh-geddah-bowdit!',0),('fəɡˌɛɾəbˈWɾɪt!',1),('fˌʌɡˌɛɾəbˈWdɪt!',1),('Forget about it!',0)]):
            for sp in(.9,1.05):
                x,_=K.create(t,voice=v,speed=sp,lang='en-us',is_phonemes=bool(ph));y=M.polish(deep(x.astype(float)),False);print(t,sp,round(len(y)/sr,2),stats(y,sr),asr(np.asarray(y,'f'),sr))
        sys.exit()
    o=json.load(open('voice.json'));w,_=sf.read('voice.wav');out=[w];o['r'][ID]=[k for k,_ in R]
    for k,t in R:
        best=None
        for sp in(.88,.96,1.04):
            x,_=K.create(t or 'fˌʌɡˌɛɾəbˈWɾɪt!',voice=v,speed=sp,lang='en-us',is_phonemes=t is None);s=stats(x,sr)
            if best is None or s['sd']>best[0]:best=(s['sd'],x,sp)
        y=M.polish(deep(best[1].astype(float)),False);print(k,round(len(y)/sr,1),best[2],stats(y,sr),asr(np.asarray(y,'f'),sr));o['m'][k]=[round(sum(map(len,out))/sr,3),round(len(y)/sr,3)];out+=[y,np.zeros(int(.12*sr))]
    sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 64k voice.mp3',shell=True);json.dump(o,open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
