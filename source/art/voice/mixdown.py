# finish the winning takes: light booth polish only, no vocoder, then pack them into one file
import sys;sys.path.insert(0,'.')
import numpy as np,json,glob,hashlib,soundfile as sf,subprocess,os
from scipy.signal import butter,sosfilt
from acts import ACT
sr=24000;old=json.load(open('voice_v1.json'));ow,_=sf.read('voice_v1.wav');T={}
for f in glob.glob('takes/*.json'):j=json.load(open(f));T[(j['who'],j['k'],j['t'])]=(j,np.load(f[:-5]+'.npy').astype(np.float64))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def trim(x,th=.018):
    e=np.sqrt(np.convolve(x*x,np.ones(240)/240,'same'));i=np.where(e>th*e.max()*1.4)[0];return x[max(0,i[0]-360):min(len(x),i[-1]+1700)].copy()
def polish(x,ann):
    x=sosfilt(butter(2,60 if ann else 90,'high',fs=sr,output='sos'),x);x=trim(x)
    # squeeze dead air inside the line so jokes land on time
    e=np.sqrt(np.convolve(x*x,np.ones(480)/480,'same'));q=e<.02*e.max();out=[];i=0
    while i<len(x):
        if q[i]:
            j=i
            while j<len(x) and q[j]:j+=1
            n=j-i;k=min(n,int(.26*sr))
            if n>k:h=k//2;a=x[i:i+h].copy();b=x[j-(k-h):j].copy();m=min(240,h);a[-m:]*=np.linspace(1,0,m);b[:m]*=np.linspace(0,1,m);out+=[a,b]
            else:out.append(x[i:j])
            i=j
        else:
            j=i
            while j<len(x) and not q[j]:j+=1
            out.append(x[i:j]);i=j
    x=np.concatenate(out)
    x=x+(.5*bp(x,80,190) if ann else 0)+.32*bp(x,2400,5600)
    e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same')+1e-9);r=e.max();x=x*np.minimum(3,(.5*r/np.maximum(e,.06*r))**.32)
    x/=np.abs(x).max();x=np.tanh(1.55*x)/np.tanh(1.55)
    d=np.zeros(len(x)+int(.2*sr));d[:len(x)]=x
    if ann:
        w=sosfilt(butter(1,[300,3200],'band',fs=sr,output='sos'),x)
        for t,g in((.092,.11),(.171,.05)):k=int(t*sr);d[k:k+len(x)]+=w*g
    n=int(.12*sr);d[-n:]*=np.linspace(1,0,n);d[:120]*=np.linspace(0,1,120);rms=np.sqrt((d*d).mean());return d*min(.17/rms,.95/np.abs(d).max())
if __name__=='__main__':
 out=[];m={};a={};pos=0
 def add(D,k,y):
     global pos;D[k]=[round(pos/sr,3),round(len(y)/sr,3)];g=int(.12*sr);out.extend([y,np.zeros(g)]);pos+=len(y)+g
 miss=[];rd={t:r for r,l in old['r'].items() for t in l}
 for k,(p,l) in old['m'].items():
     who=rd.get(k,'ANN');ts=ACT[k] if who=='ANN' else [k.replace('’',"'")]
     n=0
     if who!='Slappy':
         for t in ts:
             q=T.get((who,k,t))
             if q is None or (q[0]['ok']<.72 and '220' not in q[0]['h']):miss.append((who,t,q and (round(q[0]['ok'],2),q[0]['h'])));continue
             add(a if n else m,k,polish(q[1],who in('ANN','Shredder','Gary')));n+=1
     if not n:add(m,k,ow[int(p*sr):int((p+l)*sr)])
 sf.write('voice.wav',np.concatenate(out).astype('f'),sr);subprocess.run('ffmpeg -y -loglevel error -i voice.wav -ac 1 -b:a 56k voice.mp3',shell=True)
 json.dump(dict(m=m,a=a,r=old['r'],l=old['l'],ko=old['ko'],got=old['got']),open('voice.json','w'),ensure_ascii=False,separators=(',',':'))
 print(len(m),len(a),round(pos/sr),'s',os.path.getsize('voice.mp3'),'longest',sorted(((v[1],k) for k,v in {**a,**m}.items()),reverse=True)[:6]);[print('MISS',*q) for q in miss]
