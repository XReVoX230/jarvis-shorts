"""Film anlatimi: beat sesleri + duraklar + kisik sentez yayli zemin (telifsiz). film_mix.py <dir> <cfg> <out.wav>"""
import sys,json,wave,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
d,cfg,out=sys.argv[1:]; cf=json.load(open(cfg)); g=cf['gaps']; vol=cf.get('vol',[1]*len(g)); X=[np.zeros(0)]; st=[]; t=1.2; P=[]
for i in range(len(g)):
    w=wave.open(f'{d}/b{i}.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.
    if w.getnchannels()==2: a=a[::2]
    q=a[np.abs(a)>.02]; a=a*(.11/np.sqrt((q**2).mean()))*vol[i]; k=int(.012*sr); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k)
    P.append((t,a)); st.append(round(t,2)); t+=len(a)/sr+g[i]
n=int((t+2)*sr); v=np.zeros(n)
for s,a in P: k=int(s*sr); v[k:k+len(a)]+=a
rng=np.random.default_rng(3); T=np.arange(n)/sr
ir=rng.normal(size=int(1.8*sr))*np.exp(-np.arange(int(1.8*sr))/sr*3.6); ir=sosfilt(butter(2,[250,3500],'band',fs=sr,output='sos'),ir); ir/=np.sqrt((ir**2).sum())
wet=fftconvolve(v,ir)[:n]; v2=v+.17*wet
f=lambda m:440*2**((m-69)/12)
CH=[(38,57,62,65),(34,53,58,65),(41,53,60,65),(36,55,60,64)]; L=6.0; m=np.zeros(n)
for c in range(int(n/sr/L)+1):
    s=c*L; e=np.clip((T-s+1)/2.2,0,1)*np.clip((s+L+1.4-T)/2.2,0,1); e=e*e*(3-2*e)
    if not e.any(): continue
    for note in CH[c%4]:
        for det in(-.06,0,.07):
            for h in range(1,7): m+=e*np.sin(2*np.pi*f(note+det)*h*T+rng.uniform(0,6.28)+.6*np.sin(2*np.pi*4.7*T+note)*.15*h)/h**1.7
m=sosfilt(butter(2,1500,fs=sr,output='sos'),m); m=m+.5*fftconvolve(m,ir)[:n]; m/=np.sqrt((m**2).mean())
env=np.sqrt(fftconvolve(v**2,np.ones(int(.35*sr))/int(.35*sr),'same').clip(0)); duck=1-.45*np.clip(env/.05,0,1)
arc=np.interp(T/T[-1],[0,.1,.45,.62,.8,.93,1],[.5,.8,.8,1.25,.8,1.15,0])
rms=np.sqrt((v[np.abs(v)>.01]**2).mean()); y=v2+m*rms*.17*duck*arc
y*=.89/np.abs(y).max(); w=wave.open(out,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype(np.int16).tobytes()); print(round(n/sr,1),st)
