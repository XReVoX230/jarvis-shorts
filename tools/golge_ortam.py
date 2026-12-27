import wave,numpy as np
w=wave.open('m0.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(10**9),'<i2').astype(np.float32)/32768;n=len(a);t=np.arange(n)/sr;rg=np.random.default_rng(3)
def env(x0,x1,fi=.4,fo=.4): return np.clip((t-x0/30)/fi,0,1)*np.clip((x1/30-t)/fo,0,1)
ch=np.zeros(n,np.float32)
for fr,p,r in((4200,0,.55),(4650,.21,.71),(3900,.4,.93)): ch+=np.sin(2*np.pi*fr*t)*(((t+p)%r)<.16)*np.clip(np.sin(2*np.pi*31*t),0,1)*.011
a+=ch*(env(606,850)+.35*env(850,1100)+.8*env(1291,1640,.6,1))
nz=rg.normal(size=n).astype(np.float32);k=np.exp(-np.arange(400)/70);k/=k.sum();wd=np.convolve(nz,k,'same');a+=wd*.077*(.6+.4*np.sin(t*1.3))*(env(606,1238,1,.3)+1.3*env(1262,1292,.1,.1))
dr=np.sin(2*np.pi*46*t)+.6*np.sin(2*np.pi*69.3*t+np.sin(t*2))+.3*np.sin(2*np.pi*92.7*t);a+=dr*(.03*env(660,850,1,.3)+.05*env(850,1100,1,.05)+.075*env(1101,1215,.05,.8))
for b in list(range(862,1100,24))+list(range(1140,1210,24)):
    for d,g in((0,.24),(6,.16)):
        i=int((b+d)/30*sr);m=int(.16*sr);tt=np.arange(m)/sr;a[i:i+m]+=np.sin(2*np.pi*(62-120*tt)*tt)*np.exp(-tt*22)*g
i=int(1103/30*sr);m=int(1.3*sr);tt=np.arange(m)/sr;a[i:i+m]+=np.sin(2*np.pi*(34*tt+40*(1-np.exp(-tt*5))/5))*np.exp(-tt*2.6)*.55
# dede temasi: yumusak muzik kutusu (kendi bestemiz), 1239'dan sona
def note(fr,at,L=1.8,g=.05):
    i=int(at*sr)
    if i>=n: return
    m=min(n-i,int(L*sr));tt=np.arange(m)/sr;a[i:i+m]+=(np.sin(2*np.pi*fr*tt)+.35*np.sin(2*np.pi*fr*3*tt)*np.exp(-tt*6)+.25*np.sin(2*np.pi*fr*2*tt)*np.exp(-tt*3))*np.exp(-tt*2.4)*np.clip(tt*200,0,1)*g
C=[(261.6,329.6,392.0),(220.0,261.6,329.6),(174.6,220.0,261.6),(196.0,246.9,293.7)]
mel=[659.3,587.3,523.3,587.3,659.3,784.0,659.3,523.3,440.0,523.3,587.3,523.3,493.9,587.3,784.0,1046.5]
st=1239/30;bt=.42;j=0
while st+j*bt<n/sr-.3:
    at=st+j*bt; c=C[(j//8)%4]; end=at>1500/30
    note(c[(0,1,2,1)[j%4]],at,1.6,.034 if at<1291/30 else .042)
    if j%2==0: note(mel[(j//2)%16],at,2.2,.05 if at<1361/30 else .062)
    if j%8==0:
        for f_ in c: 
            i=int(at*sr);m=min(n-i,int(3.5*sr));tt=np.arange(m)/sr;a[i:i+m]+=np.sin(2*np.pi*f_/2*tt+.3*np.sin(tt*5))*np.clip(tt*1.2,0,1)*np.clip((3.5-tt)*1.2,0,1)*.02
    j+=1
a=a/abs(a).max()*.92;o=wave.open('mix.wav','wb');o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes((a*32767).astype('<i2').tobytes())
