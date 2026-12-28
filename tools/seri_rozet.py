"""subs.ass'a seri rozeti + kapanış ekler. python3 seri_rozet.py subs.ass SÜRE "SERİ ADI" BÖLÜM"""
import sys
p,d,name,ep=sys.argv[1],float(sys.argv[2]),sys.argv[3],int(sys.argv[4]); t=open(p,encoding='utf-8').read().rstrip('\n').split('\n')
st=[l for l in t if l.startswith('Dialogue')][0].split(',')[3]; f=lambda s:f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
b=r"\fs58\bord5\shad0\3c&H000000&"
t+=[f"Dialogue: 5,{f(.9)},{f(4.2)},{st},,0,0,0,,{{\\an7\\pos(60,205){b}\\c&H4DD3FF&\\fad(150,200)}}{name}\\N{{\\c&HFFFFFF&}}EPISODE {ep}",
    f"Dialogue: 5,{f(d-1.7)},{f(d)},{st},,0,0,0,,{{\\an8\\pos(540,215){b}\\fs74\\c&HFFFFFF&\\fad(120,0)}}EPISODE {ep+1} IS COMING\\N{{\\c&H4DD3FF&}}SUBSCRIBE"]
open(p,'w',encoding='utf-8').write('\n'.join(t)+'\n')
