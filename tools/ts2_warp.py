# Sesi değişen videoyu yeniden çizmeden yeni zamana oturtur (cümle cümle hızlandırma).
# python3 ts2_warp.py eski/timing.json yeni/timing.json graded.mp4 cikti.mp4 eski_sfx.json yeni_sfx.json
import json,sys,subprocess,cv2,bisect
o,n=(json.load(open(x)) for x in sys.argv[1:3]); A=[0]+o['starts'][1:]+[o['end']]; B=[0]+n['starts'][1:]+[n['end']]
def mp(x,X,Y): i=min(max(bisect.bisect_right(X,x)-1,0),len(X)-2); return Y[i]+(x-X[i])*(Y[i+1]-Y[i])/(X[i+1]-X[i])
c=cv2.VideoCapture(sys.argv[3]); N=int(c.get(7)); W,H=int(c.get(3)),int(c.get(4)); M=int(B[-1]*30)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','12','-preset','veryfast','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
cur=-1; fr=None
for f in range(M):
    t=min(N-1,round(mp(f/30,B,A)*30))
    while cur<t:
        ok,x=c.read()
        if not ok: break
        fr=x; cur+=1
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
s=json.load(open(sys.argv[5])); g=lambda f:max(1,round(mp(f/30,A,B)*30))
for x in s['fx']: x[1]=g(x[1])
for q in s['quiet']: q[0],q[1]=g(q[0]),g(q[1])
json.dump(s,open(sys.argv[6],'w')); print('kare',M)
