import sherpa_onnx as so,numpy as np,soundfile as sf,pyworld as pw,re,json,os
from scipy.signal import resample_poly,resample
P='m/sherpa-onnx-pocket-tts-int8-2026-01-26/';Q='m/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';Wh='m/sherpa-onnx-whisper-small.en/small.en-'
def pocket():return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(pocket=so.OfflineTtsPocketModelConfig(lm_flow=P+'lm_flow.int8.onnx',lm_main=P+'lm_main.int8.onnx',encoder=P+'encoder.onnx',decoder=P+'decoder.int8.onnx',text_conditioner=P+'text_conditioner.onnx',vocab_json=P+'vocab.json',token_scores_json=P+'token_scores.json'),num_threads=1,provider='cpu')))
def tonic():return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=Q+'duration_predictor.int8.onnx',text_encoder=Q+'text_encoder.int8.onnx',vector_estimator=Q+'vector_estimator.int8.onnx',vocoder=Q+'vocoder.int8.onnx',tts_json=Q+'tts.json',unicode_indexer=Q+'unicode_indexer.bin',voice_style=Q+'voice.bin'),num_threads=1,provider='cpu')))
_r=None
def asr(x,sr):
    global _r
    if _r is None:_r=so.OfflineRecognizer.from_whisper(encoder=Wh+'encoder.int8.onnx',decoder=Wh+'decoder.int8.onnx',tokens=Wh+'tokens.txt',num_threads=1)
    s=_r.create_stream();s.accept_waveform(sr,np.asarray(np.pad(x,(sr//4,sr//2)),np.float32));_r.decode_stream(s);return s.result.text.strip()
def stats(x,sr):
    x=np.asarray(x,np.float64);f,t=pw.harvest(x,sr,f0_floor=55,f0_ceil=600,frame_period=5);v=f[f>0]
    if len(v)<8:return dict(med=0,sd=0,rng=0,edb=0)
    s=12*np.log2(v/np.median(v));h=int(.02*sr);e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);e=20*np.log10(e/e.max()+1e-4);e=e[e>-35]
    return dict(med=round(np.median(v)),sd=round(s.std(),2),rng=round(np.percentile(s,95)-np.percentile(s,5),1),edb=round(e.std(),1))
def gen(tts,text,ref=None,rsr=24000,sid=0,steps=8,speed=1.,**ex):
    g=so.GenerationConfig();g.num_steps=steps;g.sid=sid;g.speed=speed
    if ref is not None:g.reference_audio=np.asarray(ref,np.float32);g.reference_sample_rate=rsr
    for k,v in ex.items():g.extra[k]=str(v)
    a=tts.generate(text,g);return np.array(a.samples,np.float32),a.sample_rate
