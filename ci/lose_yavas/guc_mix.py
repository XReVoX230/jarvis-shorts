import json,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt
# önce anlatımsız olmayan karışım, sonra sessizlik kapısı (konuşma hariç) + alt bas patlama
F=json.load(open('sfx.json')); T=json.load(open('timing.json')); subprocess.run(['python3','/home/claude/jarvis-shorts/tools/ts2_mix2.py','.','timing.json','sfx.json','m0.wav'],check=True)
w=wave.open('m0.wav'); sr=w.getframerate(); y=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
v=np.zeros(len(y))
for i,s in enumerate(T['starts']):
    q=wave.open(f'b{i}.wav'); a=np.frombuffer(q.readframes(q.getnframes()),np.int16)/32768.
    if q.getframerate()!=sr: a=np.interp(np.arange(int(len(a)*sr/q.getframerate()))*q.getframerate()/sr,np.arange(len(a)),a)
    j=int(s*sr); v[j:j+len(a)]+=a[:len(v)-j]
for a,b in F['sus']:
    i,j=int(a/30*sr),int(b/30*sr); f=int(.03*sr); g=np.ones(j-i)*.04; g[:f]=np.linspace(1,.04,f); vv=v[i:j]; k=(y[i:j]*vv).sum()/max(1e-9,(vv**2).sum()) if (vv**2).sum()>1e-4 else 0; y[i:j]=(y[i:j]-k*vv)*g+k*vv
    n=int(1.3*sr); t=np.arange(n)/sr; bas=.62*np.exp(-t*3.6)*np.sin(2*np.pi*(38*t+16*(1-np.exp(-t*9)))); rn=np.random.default_rng(int(a)); nz=sosfilt(butter(2,[60,900],'band',fs=sr,output='sos'),rn.normal(size=n))*np.exp(-t*6)*.5; m=min(n,len(y)-j); y[j:j+m]+=(bas+nz)[:m]*.75
y*=.93/np.abs(y).max(); w=wave.open('mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype(np.int16).tobytes()); print('ok',len(y)/sr)
