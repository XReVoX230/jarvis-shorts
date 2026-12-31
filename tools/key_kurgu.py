"""Eğri Anahtar tam kurgu: plan (kare listesi) + ses + efekt + film müziği. key_kurgu.py <klasör: b*.wav, words.json, durs.json>"""
import json,sys,os,wave,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','server','tools'))
import mix3d as M
from arcade import SR,read_wav
d=sys.argv[1]
ST=[.15,3.35,6.2,10.85,15.85,20.4,25.0,28.5,32.0,35.05,39.25,42.87,46.75,49.35,53.5,57.0]
CUT=[(0,'A',0),(1.95,'A',73),(3.2,'P',0),(6.05,'C',204),(8.42,'C',276),(10.75,'D',349),(12.3,'E',403),(13.25,'E',432),(15.72,'P',85),(18.79,'P',177),(20.3,'Q',0),(21.55,'H',0),(22.6,'H',35),(24.8,'N',0),(26.25,'N',45),(28.38,'W',0),(30.2,'W',55),(31.86,'A',28),(33.3,'B',113),(34.93,'K',0),(37.06,'K',64),(39.1,'V',0),(42.7,'G',0),(44.7,'G',60),(46.63,'T',0),(47.75,'T',35),(49.27,'T',81),(50.95,'T',131),(53.4,'T',206),(54.9,'T',252),(56.9,'F',8),(58.3,'F',53)]
END=60.9; fr=lambda t:round(t*30); P=[]
SON=dict(A={0:72,73:112,28:72},P={0:84,85:176,177:224},C={204:275,276:348},D={349:402},E={403:431,432:515},Q={0:54},H={0:34,35:100},N={0:44,45:108},W={0:54,55:104},B={113:161},K={0:63,64:128},V={0:112},G={0:59,60:118},T={0:34,35:80,81:130,131:205,206:251,252:312},F={8:52,53:134})
for i,(t,S,f) in enumerate(CUT):
    n=fr(CUT[i+1][0] if i+1<len(CUT) else END)-fr(t); mx=SON[S][f]-f+1
    if n>mx: print('UZUN',S,f,n,mx)
    P+=[(S,min(f+j,SON[S][f])) for j in range(n)]
json.dump(P,open(d+'/plan.json','w')); json.dump(dict(starts=ST,end=len(P)/30),open(d+'/timing.json','w'))
def Z(S,f):   # sahne karesinin videodaki saniyesi
    for i,(t,s,a) in enumerate(CUT):
        if s==S and a<=f<=SON[S][a]: return t+(f-a)/30
FX=[('roar',0,.5,2.4),('crowd',0,.6,3.2),('thud',0,1.0),('whoosh',1.9,1.0),('swoosh',3.1,.8),('birds',3.2,.4,7.5),('swish',Z('C',240),.5),('boing',Z('C',251),.4),('pop',Z('C',265),.4),('whoosh',Z('C',312),.5),('whoosh',Z('C',328),.7),('thud',Z('C',334),1.2),('boing',Z('C',338),.35)]
FX+=[('thud',Z('D',f),1.0) for f in(355,364,373)]+[('kaching',Z('D',384),.25)]+[('knock',Z('E',f),.6) for f in(448,456,464)]+[('boing',Z('E',476),.4),('birds',15.72,.35,4.4),('swish',Z('P',120),.3),('kaching',Z('Q',18),.3),('roar',Z('Q',18),.3,1.2)]
FX+=[('thud',Z('H',f),.9) for f in(7,17,27)]+[('swish',Z('H',47),.4),('knock',Z('H',54),.6),('knock',Z('N',2),1.0),('knock',Z('N',6),1.0),('whoosh',Z('N',14),.4),('swish',Z('N',72),.4),('whoosh',Z('W',74),1.0),('thud',Z('W',76),1.3),('swish',Z('W',55),.5)]
FX+=[('crowd',31.86,.6,1.6),('roar',31.86,.35,1.4),('whoosh',33.25,1.0)]+[('thud',33.3+.33*i,.35) for i in range(5)]+[('swish',Z('K',6),.7),('roar',Z('K',9),.55,1.9),('thud',Z('K',13),.9),('whoosh',Z('K',64),.6),('thud',Z('K',66),.7),('swoosh',Z('V',50),.4),('pop',Z('V',66),.4),('birds',Z('V',80),.45,3.2),('whoosh',Z('G',8),.6),('thud',Z('G',30),.5),('swoosh',Z('T',35),.4)]+[('kaching',Z('T',129+10*i+10),.28) for i in range(1,7)]+[('thud',Z('T',129+10*i+10),.3) for i in range(1,7)]+[('kaching',Z('T',272),.4),('whoosh',56.8,.7),('swoosh',58.25,.6),('pop',Z('F',53),.3)]
n=int(SR*(END+.05)); v=np.zeros(n)
for i,s in enumerate(ST):
    a=np.asarray(read_wav(f'{d}/b{i}.wav'),float); q=a[np.abs(a)>.02]; a=a*(.11/np.sqrt((q**2).mean()))*{7:1.06,8:1.08,11:.95,14:.96}.get(i,1); k=int(.012*SR); a[:k]*=np.linspace(0,1,k); a[-k:]*=np.linspace(1,0,k); j=int(s*SR); m=min(len(a),n-j); v[j:j+m]+=a[:m]
rng=np.random.default_rng(3); T=np.arange(n)/SR; ir=rng.normal(size=int(1.8*SR))*np.exp(-np.arange(int(1.8*SR))/SR*3.6); ir=sosfilt(butter(2,[250,3500],'band',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum()); f_=lambda m:440*2**((m-69)/12)
# yaylı zemin: (başlangıç, akor); hatıralar majör, gece minör, sabah açılıyor
CH=[(0,(38,45,57,62,65)),(3.2,(41,48,57,60,65)),(7.2,(36,48,55,60,64)),(10.75,(34,46,53,58,62)),(15.72,(41,53,57,60,69)),(20.3,(34,46,58,62,65)),(22.6,(38,50,57,62,65)),(24.8,(34,46,53,58,61)),(28.4,(38,50,57,62,65)),(31.86,(34,46,58,62,65)),(33.3,(36,48,55,60,64)),(34.93,(38,50,57,62,69)),(37.06,(31,43,55,58,62)),(39.1,(34,46,53,58,62)),(41.2,(36,48,55,60,64)),(42.7,(41,53,57,60,65)),(46.63,(38,50,57,62,65)),(49.27,(34,46,53,58,62)),(51,(31,43,55,58,62)),(53.4,(36,48,55,60,64)),(55,(41,53,60,65,69)),(56.9,(34,46,58,62,65)),(58.3,(41,53,60,65,72)),(END+2,None)]
m=np.zeros(n)
for (s,ns),(e,_) in zip(CH,CH[1:]):
    g=np.clip((T-s+.35)/.9,0,1)*np.clip((e+.5-T)/.9,0,1); g=g*g*(3-2*g); ix=np.nonzero(g)[0]
    if not len(ix): continue
    a,b=ix[0],ix[-1]+1; t=T[a:b]; w=np.zeros(b-a)
    for note in ns:
        for det in(-.06,.05):
            for h in range(1,7): w+=np.sin(2*np.pi*f_(note+det)*h*t+rng.uniform(0,6.28)+.6*np.sin(2*np.pi*4.7*t+note)*.15*h)/h**1.6
    m[a:b]+=g[a:b]*w
# piyano benzeri kırık akor
for (s,ns),(e,_) in zip(CH,CH[1:]):
    seq=[ns[2]+12,ns[3]+12,ns[4]+12,ns[3]+12]; t=s; k=0
    while t<min(e,END)-.05:
        j=int(t*SR); L=min(n-j,int(1.1*SR)); q=np.arange(L)/SR; f=f_(seq[k%4]); m[j:j+L]+=5.5*np.exp(-q*4.2)*(np.sin(2*np.pi*f*q)+.35*np.sin(4*np.pi*f*q)+.12*np.sin(6*np.pi*f*q))*np.clip(q/.006,0,1); t+=.42; k+=1
m=sosfilt(butter(2,2600,fs=SR,output='sos'),m); m=m+.55*fftconvolve(m,ir)[:n]; m/=np.sqrt((m**2).mean())
env=np.sqrt(fftconvolve(v**2,np.ones(int(.3*SR))/int(.3*SR),'same').clip(0)); duck=1-.42*np.clip(env/.05,0,1); arc=np.interp(T,[0,1,3.2,5,20,24,28,31.8,35,37,39.5,42.7,46.6,51,55,58.3,END-.35,END],[.9,1.0,.7,.75,.85,.6,.8,1.35,1.4,.7,.75,1.1,.8,.8,1.1,1.4,1.1,.55]); rms=np.sqrt((v[np.abs(v)>.01]**2).mean())
y=v+.13*fftconvolve(v,ir)[:n]+m*rms*.16*duck*arc
# yürek atışı gibi davul: kaçış ve dönüş koşusu
for t in list(np.arange(0,3.1,.46))+list(np.arange(30.3,37.0,.46)):
    j=int(t*SR); L=min(n-j,int(.5*SR)); q=np.arange(L)/SR; y[j:j+L]+=.16*np.exp(-q*9)*np.sin(2*np.pi*(58*q+9*np.exp(-q*22)))
GEN=dict(pop=M.pop,boing=M.boing,kaching=M.kaching,swoosh=M.swoosh,whoosh=M.whoosh,thud=M.thud,swish=M.swish,knock=M.knock); amb=np.zeros(n)
for e in FX:
    a=np.asarray(M.birds(e[3]) if e[0]=='birds' else M.crowd_voices(e[3])*1.5 if e[0]=='crowd' else M.roar_voices(e[3]) if e[0]=='roar' else GEN[e[0]](),float); j=max(0,int(e[1]*SR)); L=min(len(a),n-j); (amb if e[0] in('birds','crowd','roar') else y)[j:j+L]+=a[:L]*e[2]*.62
y+=amb*(1-.55*np.clip(env/.05,0,1)); y*=.9/np.abs(y).max(); w=wave.open(d+'/mix.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes()); print('ok',len(P),round(len(P)/30,2))
