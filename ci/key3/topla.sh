set -e; cd /home/claude/key_v4; U=/mnt/user-data/uploads/Claude/ts2; mkdir -p kare sira
[ -f kare/M_0139.jpg ] || for S in P Q H N W K V G T F X Y Z R L M; do ffmpeg -v error -y -i $U/key2/p_$S.mp4 -q:v 1 -start_number $([ $S = Y ] && echo 60 || echo 0) kare/${S}_%04d.jpg; done
[ -f kare/E_0515.jpg ] || for x in A:0 B:113 C:204 D:349 E:403; do ffmpeg -v error -y -i $U/key/p_${x%%:*}.mp4 -q:v 1 -start_number ${x##*:} kare/${x%%:*}_%04d.jpg; done
python3 - <<'P'
import json,numpy as np
from PIL import Image,ImageDraw,ImageFont
import subprocess
FT=subprocess.run(['fc-match','-f','%{file}','Anton'],capture_output=True,text=True).stdout
from concurrent.futures import ProcessPoolExecutor
P=json.load(open('plan.json'))
def is_(a):
    i,(S,f)=a; im=np.asarray(Image.open(f'kare/{S}_{f:04d}.jpg'),float)/255
    g,c,sat=1,1,1
    if S=='K' and f>=64: g,sat=1.45,.85
    if S=='V': g=1.32-.27*min(1,max(0,(f-55)/45))
    if S=='W': g=1.12
    if S in 'TFQ' or (S=='K' and f<64): c=1.16; g=.93
    if S=='P': c=1.08
    if S=='R': c,g=1.16,.93
    if S=='M': g=1.12
    if S=='L': g=1.15
    if S=='X' and 75<=f<130: c=1.08
    im=im**(1/g); im=(im-.5)*c+.5; L=im.mean(2,keepdims=True); im=L+(im-L)*sat
    if 96<=i<104: k=(1-(i-96)/8)*.75; im=im*(1-k)+np.array([1,.86,.62])*k          # hatıraya geçiş: sıcak ışık
    if 88<=i<96: k=((i-88)/8)*.75; im=im*(1-k)+np.array([1,.86,.62])*k
    o_=Image.fromarray((im.clip(0,1)*255).astype('uint8'))
    if i>=len(P)-48:
        k=min(1,(i-len(P)+48)/6); D_=ImageDraw.Draw(o_); fs=int(150*(1.25-.25*k)); F_=ImageFont.truetype(FT,fs)
        for n_,tx in enumerate(('WHO KEPT','THE KEY?')): D_.text((540,330+fs*1.12*n_),tx,font=F_,fill=(255,215,64),stroke_width=9,stroke_fill=(18,8,24),anchor='mm')
    o_.save(f'sira/{i:04d}.jpg',quality=96)
if __name__=='__main__':
    with ProcessPoolExecutor() as e: list(e.map(is_,enumerate(P),chunksize=20))
P
ffmpeg -v error -y -framerate 30 -i sira/%04d.jpg -vf "scale=1080:1920:in_range=full:out_range=tv,format=yuv420p" -c:v libx264 -crf 12 -preset fast full.mp4 2>/dev/null
bash /home/claude/jarvis-shorts/tools/son.sh $PWD /mnt/user-data/outputs/oddpowers_egri_anahtar.mp4 "RAN PROMISE COME HAMMER DRAGON CROOKED TURNED PROMISED" 2200k 2>&1 | tail -6
