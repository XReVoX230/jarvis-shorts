s=open('subs.ass',encoding='utf-8').read().rstrip();st=s.split('Style: ')[1].split(',')[0]
L=s.split('\n');t=lambda v:sum(float(x)*m for x,m in zip(v.split(':'),(3600,60,1)))
# kızgın açılışın balonları 1.2 sn'de kesilsin
for i,l in enumerate(L):
    if l.startswith('Dialogue: 5'):
        f=l.split(',',9)
        if t(f[1])<1.1: f[2]='0:00:01.20'; L[i]=','.join(f)
L.append(f"Dialogue: 6,0:00:01.20,0:00:02.30,{st},,0,0,0,,{{\\an5\\pos(540,330)\\fs92\\1c&H3CD7FF&\\3c&H000000&\\bord9\\shad0\\fscx60\\fscy60\\t(0,100,\\fscx100\\fscy100)}}10 SECONDS EARLIER")
open('subs.ass','w',encoding='utf-8').write('\n'.join(L)+'\n')
