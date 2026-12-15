# Anlatıcı sesine duygu efekti. Kullanım: python3 voicefx.py in.wav out.wav mood
#   calm   : olduğu gibi
#   uneasy : hafif yakın oda yankısı, biraz kısık
#   whisper: fısıltı (perdeli sesi azaltıp sesin zarfıyla şekillenen nefesli gürültü) + yakın mikrofon
#   panic  : titreyen ses (tremolo) + sonuna kesik nefes
#   shock  : cümleden önce ani nefes alma (gasp)
#   mystery/build/hype: futbol anlatıcısı (sır anlatır gibi / merak / heyecan)
import sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

def rd(p):
    with wave.open(p) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        a = np.frombuffer(w.readframes(n), dtype='<i2').astype(np.float32) / 32768
    return (a.reshape(-1, ch).mean(1) if ch > 1 else a), sr

def wr(p, a, sr):
    a = np.clip(a, -1, 1)
    with wave.open(p, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 32767).astype('<i2').tobytes())

def band(x, lo, hi, sr): return sosfilt(butter(2, [lo, min(hi, sr / 2 - 200)], 'bandpass', fs=sr, output='sos'), x).astype(np.float32)
def hp(x, f, sr): return sosfilt(butter(2, f, 'highpass', fs=sr, output='sos'), x).astype(np.float32)

def envelope(x, sr, ms=15):
    k = max(1, int(sr * ms / 1000)); return np.convolve(np.abs(x), np.ones(k) / k, 'same').astype(np.float32)

def room(x, sr, wet=0.18):
    out = x.copy()
    for d, g in ((0.023, 0.5), (0.037, 0.35), (0.061, 0.25), (0.089, 0.15)):
        i = int(d * sr); out[i:] += x[:-i] * g * wet / 0.5
    return out

def breath(sr, dur=0.45, inhale=True, vol=0.18, seed=3):
    r = np.random.default_rng(seed); n = int(sr * dur); t = np.arange(n) / sr
    b = band(r.standard_normal(n).astype(np.float32), 900, 4200, sr)
    e = np.sin(np.pi * t / dur) ** (1.5 if inhale else 0.8)
    if inhale: e *= np.linspace(0.6, 1.0, n)
    return (b / (np.abs(b).max() + 1e-6) * e * vol).astype(np.float32)

def main():
    x, sr = rd(sys.argv[1]); out = sys.argv[2]; mood = (sys.argv[3] if len(sys.argv) > 3 else 'calm').lower()
    peak = np.abs(x).max() + 1e-6
    if mood == 'whisper':
        env = envelope(x, sr) / (envelope(x, sr).max() + 1e-6)
        nz = band(np.random.default_rng(1).standard_normal(len(x)).astype(np.float32), 700, 6500, sr)
        nz = nz / (np.abs(nz).max() + 1e-6)
        y = hp(x, 380, sr) / peak * 0.42 + nz * env * 0.5 + band(x, 2500, 7000, sr) / peak * 0.6
        y = room(y, sr, 0.08) * 0.75
        y = np.concatenate([breath(sr, 0.35, True, 0.1), np.zeros(int(sr * 0.05), np.float32), y])
    elif mood == 'panic':
        t = np.arange(len(x)) / sr
        y = x / peak * (1 + 0.16 * np.sin(2 * np.pi * 7.5 * t)) * 0.95
        y = np.concatenate([y, np.zeros(int(sr * 0.08), np.float32), breath(sr, 0.28, False, 0.16, 5), breath(sr, 0.3, True, 0.16, 6)])
    elif mood == 'shock':
        y = np.concatenate([breath(sr, 0.32, True, 0.3, 7), np.zeros(int(sr * 0.12), np.float32), x / peak * 0.95])
    elif mood == 'mystery':  # sır verir gibi: yakın, hafif kısık, sıcak oda
        y = room(hp(x, 90, sr) / peak * 0.85, sr, 0.1)
    elif mood == 'hype':     # heyecan: daha parlak ve önde
        y = (x / peak + band(x, 2000, 7000, sr) / peak * 0.35)
        y = np.tanh(y * 1.6) / np.tanh(1.6) * 0.97
    elif mood == 'arena':    # spiker: önde, parlak, sıkıştırılmış + stadyum yankısı
        y = (x / peak + band(x, 1800, 7000, sr) / peak * 0.4)
        y = np.tanh(y * 2.0) / np.tanh(2.0) * 0.95
        tail = np.zeros(len(y) + int(sr * 0.5), np.float32); tail[:len(y)] = y
        for dd, g in ((0.045, 0.22), (0.09, 0.16), (0.14, 0.11), (0.21, 0.07), (0.3, 0.04)):
            i = int(dd * sr); tail[i:i + len(y)] += band(y, 300, 5000, sr) * g
        y = tail
    elif mood in ('build', 'calm_fb'):
        y = x / peak * 0.92
    elif mood == 'uneasy':
        y = room(x / peak * 0.88, sr, 0.14)
    else:
        y = x / peak * 0.92
    wr(out, y.astype(np.float32), sr)

if __name__ == '__main__':
    main()
