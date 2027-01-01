# oyuncu balonları: python balon.py subs.ass plan.json dur_klasoru  -> "bagir" yazılarını takım renginde ekler
import sys,json,wave
a,p,d=sys.argv[1:4];P=json.load(open(p)).get('bagir',[]);h=lambda s:f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}";C=dict(p=("&HF0609A&",300,-5),t=("&HA8C012&",770,5));o=[]
W=[x for x in P if len(x)>3 and x[3]]
for i,(no,t,g,tx,c) in enumerate(W):
    w=wave.open(f'{d}/oy/b{no}.wav');e=t+max(.75,w.getnframes()/w.getframerate()+.12)
    for z in W[i+1:]:
        if z[4]==c: e=min(e,z[1]);break
    k,x,r=C[c];fs=132 if len(tx)<13 else 112
    o.append(f"Dialogue: 5,{h(t)},{h(e)},Default,,0,0,0,,{{\\an5\\pos({x},1120)\\frz{-r}\\fnAnton\\fs{fs}\\1c&HFFFFFF&\\3c{k}\\bord11\\shad0\\fscx40\\fscy40\\t(0,90,\\fscx112\\fscy112)\\t(90,150,\\fscx100\\fscy100)}}{tx}")
s=open(a,encoding='utf-8').read().rstrip();st=s.split('Style: ')[1].split(',')[0];open(a,'w',encoding='utf-8').write(s+'\n'+'\n'.join(o).replace(',Default,',f',{st},')+'\n')
