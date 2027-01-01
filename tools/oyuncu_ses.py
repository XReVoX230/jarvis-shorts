"""Duygulu anlatim (Chatterbox, MIT). Her cumleden birkac deneme alir, Whisper ile yazi kontrolu yapip dogru ve en canlisini secer."""
import sys,json,re,os,difflib,numpy as np,torch,torchaudio as ta,librosa
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
c=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True); torch.set_num_threads(4)
m=ChatterboxTTS.from_pretrained(device='cpu'); wm=WhisperModel('small.en',device='cpu',compute_type='int8')
def norm(s): return re.sub(r"[^a-z0-9 ]","",s.lower().replace("100","one hundred").replace("10 ","ten ").replace("-"," ")).split()
rep={}
only=sys.argv[3]; PK,PN=(int(x) for x in sys.argv[4].split('/')) if len(sys.argv)>4 else (0,1)
ref=c['refs'][only]
if ref: m.prepare_conditionals(ref,exaggeration=.5)
for i,t in enumerate(c['beats']):
    if i%PN!=PK: continue
    C=[]
    for k in range(c['takes']):
        torch.manual_seed(100*i+k); w=m.generate(t,exaggeration=c['ex'][i],cfg_weight=c['cfgw'][i],temperature=.75)
        y=w.squeeze(0).numpy(); y,_=librosa.effects.trim(y,top_db=38); y=np.pad(y,int(.03*m.sr))
        y16=librosa.resample(y,orig_sr=m.sr,target_sr=16000); s=' '.join(x.text for x in wm.transcribe(y16,language='en')[0])
        r=difflib.SequenceMatcher(None,norm(t),norm(s)).ratio(); f=librosa.yin(y16,fmin=60,fmax=350,sr=16000); f=f[(f>65)&(f<340)]; st=float(np.std(12*np.log2(f/np.median(f)))) if len(f) else 0
        wps=len(t.split())/(len(y)/m.sr); C.append([r*10,r,st,wps,s,y])
    ms=np.median([z[2] for z in C])
    for z in C: z[0]-=.35*abs(z[2]-ms)+1.2*max(0,2.7-z[3])+1.2*max(0,z[3]-3.9)   # sade: ortalama tonlama, konuşma hızı
    if c.get('kizgin'):   # bağırış: yazı doğruysa en tiz ve en canlı deneme
        for z in C: y2=librosa.resample(z[5],orig_sr=m.sr,target_sr=16000); f=librosa.yin(y2,fmin=70,fmax=500,sr=16000); f=f[(f>75)&(f<480)]; z[0]=z[1]*10+12*np.log2(np.median(f)/130)*.25+.3*min(z[2],6)-1.2*max(0,1.8-z[3]) if len(f) else 0
    b=max(C,key=lambda z:z[0]); ta.save(f'{out}/{only}{i}.wav',torch.tensor(b[5])[None],m.sr,encoding='PCM_S',bits_per_sample=16); rep[i]=[round(b[1],2),round(b[2],2),round(b[3],2),b[4]]; print(i,rep[i],flush=True)
json.dump(rep,open(f'{out}/rapor_{only}_{PK}.json','w'),indent=1)
