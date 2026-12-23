# announcer D, the British showman: every announcer line; riders keep their original clips
from lab import *
import mixdown as M,subprocess,difflib
from kokoro_onnx import Kokoro
K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;v=V('bm_george')*.5+V('bm_fable')*.5
src=open('gen.py').read();i=src.index('SAY={');ns={};exec(src[i:src.index('\n',i)],ns);SAY=ns['SAY'];SAY.update({"SEND IT!":"Send it!","Knockdown!":"Knockdown!","Lights out!":"Lights out!"})
o=json.load(open('voice_v1.json'));w,_=sf.read('voice_v1.wav');ALT={'CHEESE CHUTE!':['Take the cheese chute!','Down the cheese chute!','Ah, the cheese chute!'],'It is cheese! It is all cheese!':['Good heavens, it is cheese! All of it is cheese!','It really is cheese! It is all cheese!'],'BAMBOO CHUTE!':['Down the bamboo chute!'],'COW PATH!':['Follow the cow path!'],'GOAT PATH!':['Follow the goat path!'],'MONKEY PATH!':['Follow the monkey path!'],'Fondue O’Clock':["It's fondue o'clock!"]};rd={t for l in o['r'].values() for t in l};sr=24000;out=[];m={};pos=0;bad=[]
nm=lambda t:re.sub('[^a-z0-9]','',t.lower())
for k,(p,l) in o['m'].items():
    if k in rd:y=w[int(p*sr):int((p+l)*sr)]
    else:
        t=SAY.get(k,k.title() if k.isupper() else k.replace('NOT','not')).replace('’',"'");best=None
        for t,sp in[(t_,sp) for t_ in ALT.get(k,[t]) for sp in(1.08,1.0,.94)]:
            x,_=K.create(t,voice=v,speed=sp,lang='en-gb');y_=M.polish(resample(x,int(len(x)*2**(.8/12))).astype(float),True);h=asr(np.asarray(y_,'f'),sr);r=difflib.SequenceMatcher(None,nm(h),nm(t)).ratio()
            if best is None or r>best[0]+.03:best=(r,y_,h,t)
            if r>.93:break
        y=best[1]
        if best[0]<.9:bad.append((round(best[0],2),best[3],best[2],round(len(y)/sr,1)))
    m[k]=[round(pos/sr,3),round(len(y)/sr,3)];g=int(.12*sr);out+=[y,np.zeros(g)];pos+=len(y)+g
sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 64k voice.mp3',shell=True)
o['m']=m;json.dump(o,open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
print('DONE',len(m),round(pos/sr),max((q[1],k) for k,q in m.items()));[print('LOW',*b,sep=' | ') for b in bad]
