# fin.sh <id> : QA, renk, altyazı+ses, kontrol sayfası
set -e; id=$1; J=/home/claude/jarvis-shorts; cd /home/claude/$id
F=/mnt/user-data/uploads/Claude/ts2/$id/full.mp4
for i in $(seq 30); do ffprobe -v error -show_entries format=duration -of csv=p=0 $F 2>/dev/null && break; sleep 2; done
cp $F full.mp4; python3 $J/tools/motion_qa.py full.mp4 | tail -6
python3 $J/tools/ts2_grade.py full.mp4 graded.mp4 | tail -1
O=/mnt/user-data/outputs/$2.mp4
ffmpeg -y -v error -i graded.mp4 -i mix.wav -vf "ass=subs.ass" -af 'loudnorm=I=-14:TP=-1.0,volume=2.6dB,alimiter=limit=0.87:attack=3:release=60:level=false,aresample=48000' -c:v libx264 -crf 21 -maxrate 4000k -bufsize 8000k -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $O
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $O
ffmpeg -y -v error -i $O -vf "fps=2/3,scale=200:-1,tile=10x4" -frames:v 1 sheet.jpg
