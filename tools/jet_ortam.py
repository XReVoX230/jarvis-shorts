"""jet uğultusu + kahkaha/oda kalabalığı. python3 jet_ortam.py m0.wav mix.wav '[[f0,f1,ses]..jet]' '[[f0,f1,ses]..kahkaha]'"""
import wave,sys,json,numpy as np
from numpy.fft import rfft,irfft
w=wave.open(sys.argv[1]);sr=w.getframerate();a=np.frombuffer(w.readframes(10**9),'<i2').astype(np.float32)/32768;n=len(a);t=np.arange(n)/sr;rg=np.random.default_rng(3)
def band(lo,hi):
    X=rfft(rg.normal(size=n));f=np.fft.rfftfreq(n,1/sr);X*=np.exp(-((np.log(np.maximum(f,1))-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2);y=irfft(X,n);return y/np.std(y)
r=band(90,420);h=band(1500,3500)
for f0,f1,g in json.loads(sys.argv[3]): e=np.clip((t-f0/30)/.25,0,1)*np.clip((f1/30-t)/.5,0,1);a+=(r+.25*h)*e*g
for f0,f1,g in json.loads(sys.argv[4]):
    for k in range(5):
        p=[105,140,190,230,260][k];o=rg.uniform(0,.2);T=f0/30+o
        while T<f1/30-.12:
            i=int(T*sr);m=int(.11*sr);tt=np.arange(m)/sr;fr=p*(1.25-1.6*tt);ph=2*np.pi*np.cumsum(fr)/sr;s=sum(np.sin(q*ph)/q**.5*np.exp(-((q*fr-800)/450)**2) for q in range(1,12));s=s+.25*rg.normal(size=m);e=np.sin(np.pi*tt/.11);j=min(m,n-i);a[i:i+j]+=(s*e*g)[:j];T+=rg.uniform(.16,.21)
a=a/abs(a).max()*.92;o=wave.open(sys.argv[2],'wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((a*32767).astype('<i2').tobytes())
