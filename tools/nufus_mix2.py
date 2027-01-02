# Nüfus 412 ses: karanlık fon + gündüz neşeli müzik + efekt. python3 nufus_mix.py (klasörde b*.wav, timing.json)
import sys,json,wave; import numpy as np
sys.path.insert(0,'/home/claude/jarvis-shorts/server/tools'); import mix3d as M
from arcade import SR, read_wav
VD=sys.argv[1] if len(sys.argv)>1 else "."
T=json.load(open('timing.json')); n=int(SR*(T['end']+.2)); t=np.arange(n)/SR; D=-9; F=lambda f:(f+D if f>=155 else f)/30
def put(b,a,f,g=1.):
    i=max(0,int(F(f)*SR)); j=min(n,i+len(a)); b[i:j]+=a[:j-i]*g
def env(a,b,fi=.5,fo=.5): return np.clip((t-F(a))/fi,0,1)*np.clip((F(b)-t)/fo,0,1)
V=np.zeros(n,np.float32)
for i,s in enumerate(T['starts']): a_=read_wav(f"{VD}/b{i}.wav"); j=int(s*SR); V[j:j+len(a_)]+=a_[:n-j]
hm=M.horror_music(n/SR+.1)[:n]; sm=M.story_music(n/SR+.1)[:n]; nrm=lambda x:x/np.sqrt((x**2).mean()+1e-9)
hm=nrm(hm); sm=nrm(sm); dr=nrm(np.sin(2*np.pi*46*t)+.6*np.sin(2*np.pi*69.3*t+np.sin(t*2))+.3*np.sin(2*np.pi*92.7*t))
mus=hm*.050*(env(0,160,.1,.3)+env(459,570,.3,.4)+.75*env(673,860,.6,.4)+env(861,1110,.4,.6)+.7*env(1111,1240,.8,.3)+.55*env(1303,1455,.8,.05)+1.1*env(1486,1660,.05,.1))
mus+=sm*.040*(env(161,458,.05,.3)+.8*env(571,672,.1,.3)+.9*env(1243,1302,.1,.4))
mus+=dr*(.035*env(459,570)+.03*env(720,860,2,.3)+.07*env(900,1022,2,.03)+.05*env(1456,1502,.05,.05)+.085*env(1503,1660,.02,.1))
cr=M.crickets(n/SR+.1)[:n]*(1.6*(env(0,160,.05,.2)+env(459,570)+env(861,1000,.4,.05)+.7*env(1066,1240)+.9*env(1303,1455,.4,.05)))
rg=np.random.default_rng(3); nz=rg.normal(size=n); k=np.exp(-np.arange(400)/70); k/=k.sum(); wd=np.convolve(nz,k,'same'); wd=wd*.05*(.6+.4*np.sin(t*1.3))*(env(0,160)+env(459,570)+1.2*env(861,1110)+.6*env(1111,1240)+.6*env(1303,1455)+1.3*env(1456,1660,.2,.1))
mus=mus+cr+wd
fx=np.zeros(n,np.float32); P=lambda nm,f,g,*a: put(fx,getattr(M,nm)(*a),f,g)
def step(f,g,hi=1): put(fx,M.env(M.tone(120*hi,.09,.5,60)+M.noise(.09,8,.35),.002,.07),f,g)
def clack(f,g=1): put(fx,M.env(M.noise(.05,2,.8)+M.tone(900,.05,.25,500),.001,.03),f,g); put(fx,M.thud(),f+1,g*.7)
def boom(f,g=.8):
    m=int(1.5*SR); q=np.arange(m)/SR; put(fx,(np.sin(2*np.pi*(34*q+40*(1-np.exp(-q*5))/5))*np.exp(-q*2.6)).astype(np.float32),f,g)
# A
clack(3,1.1); boom(4,.5); P('buzz',14,1.7,.2); boom(26,.5); P('buzz',39,1.8,.2); boom(51,.8); P('stinger',50,.8); P('swoosh',83,.3); boom(98,.45); P('buzz',112,1.6,.25); P('stinger',118,1.1); boom(119,.6)
# B C
P('swoosh',160,.5); P('pop',178,.6); P('swoosh',222,.4); clack(268,1.1); P('kaching',270,.7); P('swoosh',307,.4); clack(351,1.); P('boing',354,.4); P('swoosh',372,.4); [step(f,.5) for f in range(374,403,6)]; P('pop',411,.9); clack(426,1.1); P('kaching',429,.5)
# D
P('whoosh',458,.7); boom(459,.6); P('stinger',478,.7); P('swoosh',521,.4); [clack(f,.7) for f in (526,531,535,539,544,548)]; put(fx,M.knock(),553,1.1); put(fx,M.knock(),557,1.1)
# E
P('swoosh',570,.4); P('creak',592,1.3); P('pop',606,.4); P('swoosh',636,.4); P('pop',652,1.); P('boing',655,.7)
# F
for f in (696,703,710,717): put(fx,M.env(M.tone(1900,.09,.12,1700),.001,.08),f,1.); put(fx,M.knock(),f,.4)
put(fx,M.env(M.tone(1700,.5,.14,1650),.001,.45),728,1.2); put(fx,M.knock(),728,.7); boom(728,.45); P('stinger',846,1.)
# G adımlar: önce tek, sonra çift
[step(f,.55) for f in range(868,988,15)]; [step(f,.2+.45*(f-925)/70,.72) for f in range(929,994,14)]; step(994,.6); step(1004,.7,.7); boom(1005,.6)
hb=M.heartbeat(1.6); put(fx,hb,1008,.9)
# H
P('buzz',1055,2.2,.35); clack(1057,.6); P('stinger',1062,.7); boom(1066,.45)
P('swoosh',1243,.5); P('pop',1281,.8); P('swoosh',1302,.4)
# I
for f in (1456,1462,1468,1474,1480): P('buzz',f,1.7,.13)
P('buzz',1484,2.2,.3); clack(1503,1.5); boom(1503,1.); P('stinger',1520,.7); put(fx,M.heartbeat(3.2),1546,.75); P('stinger',1590,1.3); boom(1620,.9); P('buzz',1630,2.,.4)
e=np.convolve(np.abs(V),np.ones(int(SR*.15))/int(SR*.15),'same'); duck=1-.62*np.clip(e/.05,0,1); BG=mus*.72*duck+fx*.55*(1-.5*np.clip(e/.05,0,1)); mx=V+BG
mx[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR)); mx=mx/np.abs(mx).max()*.92
w=wave.open('mix.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mx*32767).astype('<i2').tobytes()); w.close()
from scipy.signal import butter,sosfilt
sos=butter(2,150,'hp',fs=SR,output='sos'); r=lambda x,a,b:20*np.log10(np.sqrt((sosfilt(sos,x)[int(F(a)*SR):int(F(b)*SR)]**2).mean())+1e-9); print('konusma/fon dB',[(a,round(float(r(V,a,b)-r(BG,a,b)),1)) for a,b in ((15,88),(225,306),(466,565),(719,761),(888,983),(1121,1189),(1310,1407),(1501,1535),(1562,1616))],round(n/SR,2))
