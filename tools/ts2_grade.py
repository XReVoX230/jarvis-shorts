# Son renk: parlama (bloom) + hafif sıcak ton + doygunluk + vinyet. python3 tools/ts2_grade.py girdi.mp4 cikti.mp4
import subprocess, sys, cv2, numpy as np
src, out = sys.argv[1:3]; _c = cv2.VideoCapture(src); W, H = (1920, 1080) if _c.get(3) > _c.get(4) else (1080, 1920); _c.release()   # yön girdiden
yy, xx = np.mgrid[0:H, 0:W]
vig = np.clip(1 - 0.16 * (((xx - W/2)/(W/2))**2 * .6 + ((yy - H/2)/(H/2))**2 * .5), 0, 1); vig3 = cv2.merge([(vig * 255).astype(np.uint8)] * 3)
x = np.arange(256) / 255.; s = np.clip(x + 0.10 * (x - .5) * (1 - np.abs(2*x - 1)) * 2, 0, 1)
lut = np.stack([np.clip(s * k * 255 + o, 0, 255) for k, o in ((0.985, 1), (1.0, 0), (1.02, 1))], 1).astype(np.uint8).reshape(256, 1, 3)   # BGR
thr = np.clip((np.arange(256) - 190) * 1.6, 0, 255).astype(np.uint8)
d = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
n = 0
while True:
    b = d.stdout.read(W * H * 3)
    if len(b) < W * H * 3: break
    f = np.frombuffer(b, np.uint8).reshape(H, W, 3)
    hi = cv2.LUT(cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA), thr)
    bl = cv2.addWeighted(cv2.GaussianBlur(hi, (0, 0), 8), .5, cv2.GaussianBlur(hi, (0, 0), 22), .5, 0)
    f = cv2.addWeighted(f, 1.0, cv2.resize(bl, (W, H)), 0.28, 0)
    g = cv2.cvtColor(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    f = cv2.multiply(cv2.LUT(cv2.addWeighted(f, 1.12, g, -0.12, 0), lut), vig3, scale=1 / 255.)
    e.stdin.write(f.tobytes()); n += 1
e.stdin.close(); e.wait(); print("kare", n)
