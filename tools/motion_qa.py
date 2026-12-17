# Akıcılık kontrolü: videonun hareket miktarını Ricks referansıyla kıyaslar.
# Kullanım: python3 tools/motion_qa.py video.mp4   (çıkış kodu 1 = geçmedi)
import subprocess, sys, numpy as np
REF = dict(ort=16.0, durgun=2.6, uzun=0.8, kesme=2.9)   # @RicksClips3000 "Why Samurai Feared The Flying Thunder"
LIM = dict(ort=10.0, durgun=8.0, uzun=1.0, kesme=1.5)    # geçme eşikleri
def motion(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", "fps=6,scale=48:86", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 86, 48, 3).astype(np.float32)
    return np.abs(np.diff(a, axis=0)).mean(axis=(1, 2, 3))
m = motion(sys.argv[1]); dur = len(m) / 6
run = best = 0
for x in m:
    run = run + 1 if x < 4 else 0; best = max(best, run)
s = dict(ort=float(m.mean()), durgun=float((m < 3).mean() * 100), uzun=best / 6, kesme=float(sum(1 for i in range(len(m)) if m[i] > max(22, 2.2 * np.median(m[max(0,i-6):i+7]))) / dur * 10))
ok = s["ort"] >= LIM["ort"] and s["durgun"] <= LIM["durgun"] and s["uzun"] <= LIM["uzun"] and s["kesme"] >= LIM["kesme"]
print(f"ort hareket {s['ort']:.1f} (Ricks {REF['ort']}) | durgun %{s['durgun']:.1f} (Ricks %{REF['durgun']}) | en uzun durgun {s['uzun']:.1f}sn (Ricks {REF['uzun']}) | kesme/10sn {s['kesme']:.1f} (Ricks {REF['kesme']})")
print("GEÇTİ ✅" if ok else "GEÇMEDİ ❌")
sys.exit(0 if ok else 1)
