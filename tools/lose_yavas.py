"""Kaybeden Kart yeniden zamanlama: çekim başına esneme -> plan.json (PC çizer) + yeni ses/altyazı/efekt zamanları"""
import json,wave,numpy as np,os
SH=[("Y",0,77,1),("Y",78,121,1),("Y",122,149,1),("C",150,165,1.45),("C",166,184,1.5),("C",185,208,1.6),("C",209,227,1.6),("D",228,246,1.45),("D",247,261,1.6),("D",262,284,1.3),("E",285,303,1.4),("E",304,326,1.3),("E",327,352,1.5),("F",353,381,1.25),("F",382,411,1.15),("F",412,444,1.15),("F",445,494,1.15),("G",495,501,0),("G",502,508,2.6),("G",509,515,2.6),("G",516,555,1.25),("G",556,590,1),("H",591,617,1.35),("H",618,636,0),("H",637,655,2.7),("H",656,689,1.2),("I",690,724,1.2),("I",725,760,1.1),("I",761,798,1.12),("J",799,815,1.6),("J",816,842,1.35),("J",843,881,1.2),("K",882,969,1)]
P=[];n=0;seg=[]
for S,a,b,k in SH:
    m=round((b-a+1)*k); seg.append((a,b,n,m,k))
    for i in range(m): P.append((n+i,S,a+(b-a)*i/max(1,m-1) if k!=1 else a+i,k))
    n+=m
def N(f):
    for a,b,s,m,k in seg:
        if f<=b+.999: return s+(f-a)*m/(b-a+1) if m else s
    return n
o='/home/claude/lose_full/'; d='/home/claude/lose_yavas/'; os.makedirs(d,exist_ok=True)
json.dump([p for p in P if p[1] not in 'YK' and not(p[1]=='G' and p[2]>=556)],open(d+'lose_plan.json','w')); json.dump(P,open(d+'tam.json','w'))
W=json.load(open(o+'words.json'))['words']; T=json.load(open(o+'timing.json'))['starts']; D=json.load(open(o+'durs.json')); st=[];nw=[];du=[]
for i,b in enumerate(W):
    w=wave.open(o+f'b{i}.wav'); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16); C=[[]]
    for q in b:
        C[-1].append(q)
        if q['w'][-1] in '.!?': C.append([])
    C=[c for c in C if c]; t0=N(T[i]*30)/30; pos=0; parts=[]; out=[]
    for j,c in enumerate(C):
        s=0 if j==0 else (C[j-1][-1]['e']+c[0]['s'])/2; e=len(x)/sr if j==len(C)-1 else (c[-1]['e']+C[j+1][0]['s'])/2
        at=max(pos, N((T[i]+s)*30)/30-t0) if j else 0
        if i in(0,1,10) : at=s
        parts.append((at,x[int(s*sr):int(e*sr)])); out+=[dict(w=q['w'],s=round(q['s']-s+at,3),e=round(q['e']-s+at,3)) for q in c]; pos=at+(e-s)
    y=np.zeros(int(pos*sr)+10,np.int16)
    for at,p in parts: k=int(at*sr); p=p.astype(float); f=min(200,len(p)//2); p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f); y[k:k+len(p)]+=p.astype(np.int16)[:len(y)-k]
    w=wave.open(d+f'b{i}.wav','w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes()); st.append(round(t0,3)); nw.append(out); du.append(round(pos,3))
    print(i,round(t0,2),'-',round(t0+pos,2),' '.join(q['w'] for q in out)[:60])
F=json.load(open(o+'sfx.json')); F['quiet']=[[round(N(a)),round(N(b)),g] for a,b,g in F['quiet']]
drop=lambda f:any(a<=f<=b and not m for a,b,s,m,k in seg); F['fx']=[[e[0],round(N(e[1]))]+e[2:] for e in F['fx'] if not drop(e[1]) or e[0]=='crowd']
json.dump(F,open(d+'sfx.json','w')); json.dump(dict(starts=st,end=n/30),open(d+'timing.json','w')); json.dump(dict(beats=D['beats'],words=nw),open(d+'words.json','w')); json.dump(dict(beats=D['beats'],durs=du,gaps=D['gaps']),open(d+'durs.json','w')); print('toplam',n,round(n/30,1),'cizilecek',len(json.load(open(d+'lose_plan.json'))))
