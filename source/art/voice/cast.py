# auditions: every line gets several takes from the acting model, the liveliest take that says the right words wins
import sys,hashlib,difflib,time
from lab import *
from acts import ACT
from kokoro_onnx import Kokoro
part=int(sys.argv[1]);src=open('gen.py').read();i=src.index("R={'Shredder'");ns={};exec(src[i:src.index('for r,l in R.items()',i)],ns);R=ns['R']
os.makedirs('takes',exist_ok=True)
down=lambda x,st:resample(x,int(len(x)*2**(-st/12))).astype(np.float32)
def refs():
    if os.path.exists('refs.npz'):return dict(np.load('refs.npz'))
    K=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');V=K.get_voice_style;mix=lambda **k:sum(V(n)*w for n,w in k.items());o={}
    W={'Shredder':(mix(am_onyx=.7,am_fenrir=.3),1.1,-2.6),'Wanda':(mix(af_bella=.7,af_kore=.3),1.1,0),'Dex':(mix(am_puck=.8,am_liam=.2),1.2,1.5),'Nana':(mix(bf_emma=.7,bf_isabella=.3),.95,1.8),'Gary':(mix(am_onyx=.7,am_adam=.3),1.1,-4),'Roxy':(mix(af_nova=.5,af_sky=.5),1.15,0),'Queso':(mix(em_alex=.75,em_santa=.25),1.05,-1)}
    for k,(v,sp,st) in W.items():o[k]=np.concatenate([np.concatenate([down(K.create(t.replace('’',"'"),voice=v,speed=sp,lang='en-us')[0],st),np.zeros(2400,'f')]) for t in R[k][:4]])[:24000*9]
    X=pocket();txt="Ohhh my goodness! Did you see that?! Are you kidding me?! Wooo! That was filthy! Somebody call his mother!"
    for n,rf in(('A0','lab/ref3.5.wav'),('A1','lab/ref2.0.wav')):
        r=sf.read(rf)[0].astype('f');b=None
        for sd in(range(1,6) if n=='A0' else(0,1,5)):
            x,s=gen(X,txt,r,24000,temperature=.9,seed=sd);q=stats(x,s);ok=difflib.SequenceMatcher(None,norm(asr(x,s)),norm(txt)).ratio();print(n,sd,q,round(ok,2),flush=True)
            if ok>.8 and q['med']<130 and(b is None or q['sd']>b[0]):b=(q['sd'],x)
        o[n]=b[1];o[n+'r']=r
    np.savez('refs.npz',**o);return o
SOFT={'oh','ooh','oooh','ohh','ohhh','whoa','woo','whoo','mmm','mm','hmm','wow','ah','ahh','ha','haha','hey','uh','um','aww','ooooh','eww','brrr','shhh','psst','pow','boom','bam','yikes','ouch','yeah','no'}
norm=lambda t:' '.join(re.sub(r"[^a-z0-9' ]",' ',t.lower().replace('-',' ')).split())
core=lambda t:' '.join(w for w in norm(t).split() if w not in SOFT and not re.fullmatch(r'(o+h*|wo+h?|m+|ha+|a+h+)',w))
if __name__=='__main__':
    F=refs()
    if part<0:sys.exit()
    J=[('ANN',k,j,t) for k,l in ACT.items() for j,t in enumerate(l)]+[(r,t,0,t.replace('’',"'")) for r,l in R.items() if r!='Slappy' for t in l]
    X=pocket();res={}
    for n,(who,k,j,t) in enumerate(J):
        if n%2!=part:continue
        out=f'takes/{hashlib.md5((who+t).encode()).hexdigest()[:12]}'
        if os.path.exists(out+'.json'):continue
        c=core(t) or norm(t);C=[];best=None;t0=time.time()
        def take(q):
            rk=(['A0','A1','A0r','A0','A1','A1r','A0','A1'][q%8] if who=='ANN' else who);x,s=gen(X,t,F[rk],24000,temperature=[.85,.85,.8,1.,.7,.7,.9,.6][q%8],seed=11+q*7+n);m=stats(x,s);d=len(x)/s;w=len(t.split())
            sc=min(m['sd'],7)+.12*min(m['rng'],24)+.25*m['edb']-max(0,d-w*.5-1.0)*2.5-max(0,(m['med']-185)/12 if who=='ANN' else 0);return sc,q,x,s,m,d
        for rnd in((0,4),(4,8),(8,12)):
            C=sorted([take(q) for q in range(*rnd)],key=lambda a:-a[0])
            for sc,q,x,s,m,d in C:
                h=asr(x,s);a=core(h);a2=c.replace("'",'');ok=difflib.SequenceMatcher(None,a.replace("'",'').replace(' ',''),a2.replace(' ','')).ratio()
                if best is None or ok*10+sc*.3>best[0]:best=(ok*10+sc*.3,ok,q,x,s,m,d,h)
                if ok>=.9:best=(99,ok,q,x,s,m,d,h);break
            if best[1]>=.9:break
        _,ok,q,x,s,m,d,h=best;np.save(out+'.npy',x);json.dump(dict(who=who,k=k,j=j,t=t,ok=ok,q=q,m={a:float(b) for a,b in m.items()},d=d,h=h),open(out+'.json','w'))
        print(n,who,round(ok,2),q,int(m['med']),float(m['sd']),round(d,1),'|',t,'|',h,'|',round(time.time()-t0,1),flush=True)
