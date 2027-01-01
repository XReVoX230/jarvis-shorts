#!/bin/bash
# son.sh <klasör> <çıktı> "ANAHTARLAR" [maxrate] [eq]   : full.mp4 + mix.wav -> altyazılı, dereceli, sesi oturmuş video
set -e; cd "$1"; J=/home/claude/jarvis-shorts
python3 $J/tools/ts2_subs.py timing.json durs.json subs.ass "$3" --words=words.json --max=1 >/dev/null; sed -i 's/Anton,92,/Anton,142,/; s/pos(540,1240)/pos(540,1390)/' subs.ass
python3 - <<'P'
L=open('subs.ass',encoding='utf-8').read().split('\n');s=lambda t:sum(float(x)*m for x,m in zip(t.split(':'),(3600,60,1)));p=None
for i,l in enumerate(L):
    if l.startswith('Dialogue'):
        f=l.split(',',9)
        if p is not None:
            g=L[p].split(',',9)
            if s(f[1])<s(g[2]): g[2]=f[1]; L[p]=','.join(g)
        p=i
open('subs.ass','w',encoding='utf-8').write('\n'.join(L))
P
[ -n "$BALON" ] && python3 $J/tools/balon.py subs.ass "$BALON" "$1"
python3 $J/tools/motion_qa.py full.mp4 | tail -3; python3 $J/tools/ts2_grade.py full.mp4 graded.mp4 | tail -1
ffmpeg -y -v error -i graded.mp4 -i mix.wav -vf "${5:-eq=gamma=1.1:saturation=1.16},ass=subs.ass" -af "loudnorm=I=-14:TP=-1.0,volume=${VOL:-2}dB,alimiter=limit=0.87:attack=3:release=60:level=false,aresample=48000" -c:v libx264 -crf 18 -maxrate ${4:-5000k} -bufsize 10000k -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$2"
ffprobe -v error -show_entries stream=nb_frames:format=duration,size -of csv=p=0 "$2"; ffmpeg -i "$2" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
