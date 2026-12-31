"""iki ses için zaman planı: çekimler ana (a) sürede çizildi; b'de sondan kırpılır"""
import json,wave,numpy as np,os,re
T=json.load(open('/home/claude/jarvis-shorts/ci/oyuncu_key.json'))['beats'][:4]
SH=[(0,72),(73,112),(113,161),(162,203),(204,275),(276,348),(349,402),(403,431),(432,515)]
def rd(p): w=wave.open(p); sr=w.getframerate(); return np.frombuffer(w.readframes(w.getnframes()),np.int16)[::w.getnchannels()]/32768,sr
def parca(x,sr):
    h=int(.02*sr); e=np.array([np.sqrt((x[k:k+h]**2).mean()) for k in range(0,len(x)-h,h)]); q=e>e.max()*.06; s=[]
    for k,v in enumerate(q):
        if v:
            if s and k-s[-1][1]<=8: s[-1][1]=k+1
            else: s.append([k,k+1])
    return [(a*.02,b*.02) for a,b in s if b-a>4],e
CU=dict(a=dict(st=[.15,3.8,6.85,11.7],len=[73,40,49,42,72,73,54,29,84]),b=dict(st=[.15,3.2,6.1,10.75],len=[56,36,45,42,68,72,49,29,77]))
for v in 'ab':
    c=CU[v]; os.makedirs(v,exist_ok=True); W=[]; du=[]
    for i in range(4):
        x,sr=rd(f'/home/claude/oy2_{v}/b{i}.wav'); sg,e=parca(x,sr); sen=[q.split() for q in re.split(r'(?<=[.?!]) ',T[i])]
        if len(sg)==len(sen)+1: sen=[q.split() for q in re.split(r'(?<=[.?!,]) ',T[i])]
        if len(sg)!=len(sen): # parça sayısı tutmuyorsa tek blok harf oranı
            print(v,i,'parca',sg,len(sen)); sg=[(sg[0][0],sg[-1][1])]; sen=[sum(sen,[])]
        L=[]
        for (a,b),ws in zip(sg,sen):
            wt=[len(re.sub(r'[^a-z]','',w.lower()))+1.6+(2.2 if w[-1] in ',' else 0) for w in ws]; t=a; k=(b-a)/sum(wt)
            for w,g in zip(ws,wt): L.append(dict(w=w,s=round(t,3),e=round(t+g*k*.97,3))); t+=g*k
        W.append(L); y=(x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.11).clip(-1,1)*32767; w=wave.open(f'{v}/b{i}.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.astype(np.int16).tobytes()); du.append(round(len(x)/sr,3)); print(v,i,c['st'][i],round(c['st'][i]+len(x)/sr,2),[round(c['st'][i]+a,2) for a,b in sg])
    n=sum(c['len']); acc=np.cumsum([0]+c['len']); print(v,'kesme',[round(q/30,2) for q in acc]); json.dump(dict(starts=c['st'],end=n/30),open(f'{v}/timing.json','w')); json.dump(dict(beats=T,words=W),open(f'{v}/words.json','w')); json.dump(dict(beats=T,durs=du,gaps=[.3]*4),open(f'{v}/durs.json','w'))
    P=[SH[i][0]+j for i in range(9) for j in range(c['len'][i])]; json.dump(P,open(f'{v}/plan.json','w'))
    N=lambda f: next(acc[i]+min(f-a,c['len'][i]-1) for i,(a,b) in enumerate(SH) if a<=f<=b)
    fx=[["roar",0,.5,2.4],["crowd",0,.55,(acc[2])/30],["thud",0,.8],["whoosh",N(73),1.0]]+[["thud",N(f),.35] for f in range(76,161,10)]+[["whoosh",N(113),.6],["swoosh",N(162),.6],["pop",N(176),.5],["birds",N(204),.45,(c['len'][4]+c['len'][5])/30],["swish",N(240),.5],["boing",N(251),.5],["pop",N(265),.5],["whoosh",N(312),.6],["whoosh",N(328),.8],["thud",N(334),1.2],["boing",N(338),.5]]+[["thud",N(f),1.1] for f in (355,364,373)]+[["kaching",N(384),.35],["swish",N(403),.4]]+[["knock",N(f),.7] for f in (448,456,464)]+[["boing",N(476),.6],["pop",N(490),.4],["birds",N(403),.35,3]]
    json.dump(dict(fps=30,music=.3,swoosh_beats=False,quiet=[[int(acc[3]),int(acc[4]),.4]],fx=[[int(q) if isinstance(q,np.integer) else q for q in e] for e in fx]),open(f'{v}/sfx.json','w'))
