from lab import *
import sys;sys.argv=["",9];from cast import core,norm
import difflib,sys
from acts import ACT
d=json.load(open('voice.json'));w,sr=sf.read('voice.wav');rd={t for l in d['r'].values() for t in l};L=[];S={'new':[],'old':[]}
for D,n in((d['m'],0),(d['a'],1)):
    for k,(p,l) in D.items():
        if k in rd:continue
        x=w[int(p*sr):int((p+l)*sr)].astype('f');h=asr(x,sr);t=ACT[k][n] if len(ACT[k])>n else ACT[k][0];r=difflib.SequenceMatcher(None,core(h).replace(' ','').replace("'",''),(core(t) or norm(t)).replace(' ','').replace("'",'')).ratio();m=stats(x,sr);L.append((r,k,n,t,h,l,int(m['med'])))
L.sort();print(len(L),'mean',np.mean([q[0] for q in L]));[print(round(q[0],2),*q[1:],sep=' | ') for q in L if q[0]<.85]
print('long',[q for q in L if q[5]>4]);print('high',[(q[1],q[2],q[6]) for q in L if q[6]>190])
