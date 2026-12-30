import json,wave,numpy as np,os,shutil
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32), w.getframerate()
def wr(p,x,sr): w=wave.open(p,'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.clip(-32768,32767).astype(np.int16).tobytes()); w.close()
def quiet(x,sr,a,b):   # a-b sn arasında en sessiz nokta
    n=int(.02*sr); c=[(np.abs(x[i:i+n]).mean(),i+n//2) for i in range(int(a*sr),int(b*sr),n//4)]; return min(c)
S='/home/claude/samoaq'
def build(src,out,plan,segs):
    os.makedirs(out,exist_ok=True); W=json.load(open(src+'/words.json'))['words']; QW=json.load(open(S+'/words.json'))['words']; durs=[];words=[];starts=[]
    for k,(b,fr,cut) in enumerate(plan):
        x,sr=rd(f'{S if b<0 else src}/b{-b-1 if b<0 else b}.wav'); ws=[dict(w) for w in (QW[-b-1] if b<0 else W[b])]
        if cut:
            (a0,a1),(b0,b1)=cut; q0,c0=quiet(x,sr,a0,a1); T0=c0/sr
            if b0 is None: x=x[:c0]; ws=[w for w in ws if w['s']<T0-.01]
            else: q1,c1=quiet(x,sr,b0,b1); T1=c1/sr; x=np.concatenate([x[:c0],x[c1:]]); ws=[w for w in ws if w['s']<T0-.01]+[{**w,**{q:w[q]-(T1-T0) for q in ('s','e') if q in w}} for w in ws if w['s']>=T1-.05]
            f=int(.006*sr); x[-f:]*=np.linspace(1,0,f); print(b,'kesim',T0,'sessizlik',q0, b0 and q1)
        wr(f'{out}/b{k}.wav',x,sr); durs.append(len(x)/sr); words.append(ws); starts.append(fr/30)
    json.dump({'durs':durs,'gaps':[0]*len(durs)},open(out+'/durs.json','w')); json.dump({'words':words},open(out+'/words.json','w'),ensure_ascii=False)
    # segs: (set, eski ilk, eski son)
    off=0;M=[]
    for s,a,b in segs: M.append((a,b,off-a)); off+=b-a+1
    json.dump({'starts':starts,'end':off/30},open(out+'/timing.json','w')); print(out,off/30,'sn',sum(len(w) for w in words),'kelime')
    for i,(s,d) in enumerate(zip(starts,durs)): print(i,round(s*30),round((s+d)*30), 'sonraki', round(starts[i+1]*30) if i+1<len(starts) else off, ' '.join(w['w'] for w in words[i]))
    return M
def remap(M,f): 
    for a,b,o in M:
        if a<=f<=b: return f+o
def sfx(src,M,out,extra):
    d=json.load(open(src)); fx=[[e[0],remap(M,e[1]),*e[2:]] for e in d['fx'] if remap(M,e[1]) is not None]; d['fx']=sorted(fx+[[n,remap(M,f),*r] for n,f,*r in extra],key=lambda e:e[1]); d['quiet']=[[remap(M,a),remap(M,b),g] for a,b,g in d['quiet'] if remap(M,a) is not None and remap(M,b) is not None]; json.dump(d,open(out+'/sfx.json','w'))
J='/home/claude/jarvis-shorts/ci/'

seg=[('A',0,101),('B',102,223),('C',224,321),('H',755,796),('E',476,583),('F',584,670),('G',671,754),('I',901,1099),('S',1201,1300)]
off={};o=0
for s,a,b in seg: off[s]=o; o+=b-a+1
M=build('/home/claude/samoa5','/home/claude/samoa5o',[(0,off['A'],None),(1,off['B'],None),(2,off['C'],None),(7,off['H'],((1.0,1.41),(None,None))),(4,off['E'],None),(5,off['F'],None),(6,off['G'],None),(8,off['I'],None),(-1,off['S'],None)],seg)
sfx(J+'ts2_samoa_sfx.json',M,'/home/claude/samoa5o',[("pop",1243,.8),("whoosh",1246,.6),("pop",1264,.9),("pop",1275,.9),("boing",1278,.5)])
d=json.load(open('/home/claude/samoa5o/durs.json')); d['beats']=[' '.join(x['w'] for x in w) for w in json.load(open('/home/claude/samoa5o/words.json'))['words']]; json.dump(d,open('/home/claude/samoa5o/durs.json','w'),ensure_ascii=False)
