"""stat uğultusu, tezahürat, düdük, havlama. python3 saha_ortam.py m0.wav mix.wav '[[f0,f1,ses,yukselme]...]' '[dudukler]' '[havlamalar]' """
import wave,sys,json,numpy as np
from numpy.fft import rfft,irfft
w=wave.open(sys.argv[1]);sr=w.getframerate();a=np.frombuffer(w.readframes(10**9),'<i2').astype(np.float32)/32768;n=len(a);t=np.arange(n)/sr;rg=np.random.default_rng(5)
def band(lo,hi):
    X=rfft(rg.normal(size=n));f=np.fft.rfftfreq(n,1/sr);X*=np.exp(-((np.log(np.maximum(f,1))-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2);y=irfft(X,n);return (y/np.std(y)).astype(np.float32)
lowc=band(250,900);hi=band(700,2600);mod=1+.35*np.interp(t,np.arange(0,t[-1]+1,.23),rg.normal(size=len(np.arange(0,t[-1]+1,.23))))
for f0,f1,g,up in json.loads(sys.argv[3]):
    e=np.clip((t-f0/30)/max(.05,up),0,1)*np.clip((f1/30-t)/.35,0,1); a+=(lowc*.7+hi*.5)*mod*e*g
for f0,L in json.loads(sys.argv[4]):
    i=int(f0/30*sr);m=int(L*sr);tt=np.arange(m)/sr;a[i:i+m]+=np.sin(2*np.pi*2900*tt+7*np.sin(2*np.pi*28*tt))*np.clip(tt*60,0,1)*np.clip((L-tt)*30,0,1)*.07
for f0,g in json.loads(sys.argv[5]):
    i=int(f0/30*sr);m=int(.17*sr);tt=np.arange(m)/sr;fr=430*np.exp(-tt*5)+150*np.sin(np.pi*tt/.17);p=2*np.pi*np.cumsum(fr)/sr;s=sum(np.sin(k*p)/k**.7*np.exp(-((k*fr-900)/700)**2) for k in range(1,9));a[i:i+m]+=(s+.25*rg.normal(size=m))*np.sin(np.pi*np.clip(tt/.17,0,1))**.6*g
a=a/abs(a).max()*.92;o=wave.open(sys.argv[2],'wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((a*32767).astype('<i2').tobytes())
