# Sese duygu: python3 ses_duygu.py <ses_klasoru> <plan.json> <cikti_klasoru>
# plan: {"beat": [{"t":[s,e], "pitch":1.0, "formant":1, "whisper":0-1, "tremble":0-1, "low":0-1, "double":0-1, "room":0-1, "echo":0-1, "gain":1, "tel":0}]}
# Süre değişmez (oda/yankı kuyruğu hariç), altyazı kaymaz.
import sys, json, wave, subprocess, os, shutil, tempfile
import numpy as np
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
from scipy.linalg import solve_toeplitz
D, PL, O = sys.argv[1:4]; os.makedirs(O, exist_ok=True); rg = np.random.default_rng(4)
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(10**9), '<i2').astype(np.float32)/32768; return a, w.getframerate()
def wr(p, a, sr):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1)*32767).astype('<i2').tobytes()); w.close()
def rb(a, sr, p, keep=True):
    if abs(p-1) < .003: return a.copy()
    t = tempfile.mkdtemp(); wr(t+'/i.wav', a, sr); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', t+'/i.wav', '-af', f"rubberband=pitch={p}:formant={'preserved' if keep else 'shifted'}:transients=smooth:pitchq=quality", '-ar', str(sr), t+'/o.wav'], check=True); b, _ = rd(t+'/o.wav'); shutil.rmtree(t); return np.pad(b, (0, max(0, len(a)-len(b))))[:len(a)]
def whisper(a, sr, od=26):
    """LPC zarfı + gürültü kaynağı = fısıltı"""
    N = int(.03*sr); H = N//4; w = np.hanning(N); x = np.pad(np.append(a[0], a[1:]-.95*a[:-1]), (N, N)); y = np.zeros(len(x)); ns = rg.normal(size=len(x)); nm = np.zeros(len(x))+1e-6
    for i in range(0, len(x)-N, H):
        f = x[i:i+N]*w; r = np.correlate(f, f, 'full')[N-1:N+od]; nm[i:i+N] += w**2
        if r[0] < 1e-6: continue
        r[0] *= 1.0005; c = solve_toeplitz(r[:od], r[1:od+1]); g = np.sqrt(max(1e-12, r[0]-c@r[1:od+1])/(w**2).sum()); y[i:i+N] += lfilter([g], np.r_[1, -c], ns[i:i+N])*w*w
    y = lfilter([1], [1, -.75], y/nm*1.0)[N:N+len(a)]; e = lambda q: np.sqrt((q**2).mean()+1e-9); y = sosfilt(butter(2, 180, 'hp', fs=sr, output='sos'), y); return (y*e(a)/e(y)).astype(np.float32)
def tremble(a, sr, d):
    n = len(a); t = np.arange(n)/sr; q = np.arange(n)+sr*.0011*d*(np.sin(2*np.pi*6.3*t)+.5*np.sin(2*np.pi*9.1*t+1)); return np.interp(q, np.arange(n), a)*(1-.28*d*(.5+.5*np.sin(2*np.pi*6.3*t+.7)))
def room(a, sr, m, sec=.9, dark=2600):
    k = int(sec*sr); ir = rg.normal(size=k)*np.exp(-np.arange(k)/sr*5.5/sec); ir[:int(.012*sr)] = 0; ir = sosfilt(butter(1, dark, fs=sr, output='sos'), ir); ir /= np.sqrt((ir**2).sum()); return fftconvolve(a, ir)*m*.55
P = json.load(open(PL)); 
for f in sorted(os.listdir(D)):
    if not (f.startswith('b') and f.endswith('.wav') and f[1:-4].isdigit()): continue
    a, sr = rd(D+'/'+f); segs = P.get(f[1:-4]); out = np.zeros(len(a)+int(1.6*sr), np.float32)
    if not segs: wr(O+'/'+f, a, sr); continue
    cov = np.zeros(len(a)); fd = int(.012*sr)
    for s in segs:
        t0, t1 = s.get('t', [0, len(a)/sr]); i, j = max(0, int(t0*sr)), min(len(a), int(t1*sr)); m = np.zeros(len(a)); m[i:j] = 1; m = np.convolve(m, np.ones(fd)/fd, 'same') if (i > 0 or j < len(a)) else m; cov += m
        v = rb(a, sr, s.get('pitch', 1), not s.get('shift')); 
        if s.get('whisper'): q = s['whisper']; v = v*(1-q)+whisper(a, sr)*q*1.15
        if s.get('tremble'): v = tremble(v, sr, s['tremble'])
        if s.get('low'): v = v+rb(a, sr, .62, False)*s['low']
        if s.get('double'): z = rb(a, sr, s.get('pitch', 1)*.965); dl = int(.024*sr); v = v+np.pad(z, (dl, 0))[:len(a)]*s['double']
        v = v*m*s.get('gain', 1); out[:len(a)] += v
        if s.get('room'): r = room(v, sr, s['room']); out[:min(len(out), len(r))] += r[:len(out)]
        if s.get('echo'):
            for k in range(1, 4): d = int(.23*sr*k); e = sosfilt(butter(1, 2200, fs=sr, output='sos'), v)*s['echo']*.55**k; out[d:d+len(e)] += e[:len(out)-d]
    out[:len(a)] += a*np.clip(1-cov, 0, 1); n = len(a)+int((.9 if any(s.get('room') or s.get('echo') for s in segs) else 0)*sr); out = out[:n]; out[-int(.03*sr):] *= np.linspace(1, 0, int(.03*sr)); g = a.std()/max(1e-6, out[:len(a)].std()); out = out*g; T = .7; h = np.abs(out) > T; out[h] = np.sign(out[h])*(T+(.97-T)*np.tanh((np.abs(out[h])-T)/(.97-T))); wr(O+'/'+f, out, sr)
print('ok')
