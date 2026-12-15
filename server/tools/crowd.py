# Sentetik stadyum tribünü (telifsiz): onlarca "ses teli" toplanır, ortak ünlü (formant) filtresinden geçer.
#   crowd_bed(dur)   : sürekli uğultu / konuşma mırıltısı
#   yeah(dur)        : gol sonrası İngiliz tribünü "YEEAAAH!" patlaması + alkış
#   ooh(dur)         : kaçan pozisyon / kurtarış sonrası "OOOOH"
import numpy as np
from scipy.signal import butter, sosfilt, iirpeak, tf2sos

SR = 48000
VOW = {'ee': (300, 2300, 3000), 'eh': (530, 1850, 2500), 'ah': (760, 1250, 2550), 'oh': (520, 880, 2400), 'oo': (330, 800, 2300)}


def _rng(seed): return np.random.default_rng(seed)


def _voices(dur, n, f0lo, f0hi, seed, onset=0.0, glide=0.0, jitter=0.012, gate=None):
    """n tane testere dişi kaynak (insan sesi teli); her birinin perdesi, başlangıcı ve titremesi farklı."""
    r = _rng(seed); N = int(SR * dur); t = np.arange(N) / SR; out = np.zeros(N, np.float32)
    for k in range(n):
        f0 = r.uniform(f0lo, f0hi)
        drift = np.interp(t, np.linspace(0, dur, 12), 1 + r.normal(0, jitter, 12))
        vib = 1 + 0.012 * np.sin(2 * np.pi * r.uniform(4.5, 6.5) * t + r.uniform(0, 6.3))
        f = f0 * drift * vib * (1 + glide * np.exp(-t / 0.25) * -1)  # glide>0: alttan yukarı kayarak başlar
        ph = np.cumsum(f) / SR + r.uniform()
        src = (2 * (ph % 1.0) - 1).astype(np.float32)
        on = r.uniform(0, onset) if onset else 0
        e = np.clip((t - on) / 0.06, 0, 1)
        if gate is not None: e = e * gate(r, t)
        out += src * e * r.uniform(0.5, 1.0)
    return out / np.sqrt(max(1, n))


def _formant(x, traj):
    """traj: [(zaman, ünlü)] — blok blok değişen 3 formantlı rezonatör."""
    N = len(x); blk = 960; out = np.zeros(N, np.float32)
    times = [a for a, _ in traj]; F = np.array([VOW[v] for _, v in traj], float)
    zis = [None, None, None]
    for i in range(0, N, blk):
        tt = i / SR; fr = [np.interp(tt, times, F[:, j]) for j in range(3)]
        seg = x[i:i + blk]; acc = np.zeros(len(seg), np.float32)
        for j, (f, g, q) in enumerate(zip(fr, (1.0, 0.7, 0.35), (5, 8, 10))):
            b, a = iirpeak(min(f, SR / 2 - 100), q, SR); sos = tf2sos(b, a)
            if zis[j] is None: zis[j] = np.zeros((sos.shape[0], 2))
            y, zis[j] = sosfilt(sos, seg, zi=zis[j]); acc += (y * g).astype(np.float32)
        out[i:i + blk] = acc
    return out


def _band(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x).astype(np.float32)


def _norm(x, peak): m = np.abs(x).max(); return (x / m * peak).astype(np.float32) if m > 0 else x


def _noise(dur, seed): return _rng(seed).standard_normal(int(SR * dur)).astype(np.float32)


def whistles(dur, n=6, seed=31):
    """Taraftar ıslıkları: kısa, yukarı kayan parlak tonlar."""
    r = _rng(seed); N = int(SR * dur); out = np.zeros(N, np.float32)
    for _ in range(n):
        at = r.uniform(0, max(0.1, dur - 0.8)); L = r.uniform(0.25, 0.7); m = int(SR * L); t = np.arange(m) / SR
        f = r.uniform(1800, 2600) * (1 + 0.25 * t / L) * (1 + 0.02 * np.sin(2 * np.pi * 14 * t))
        w = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / L) ** 0.6 * r.uniform(0.4, 1.0)
        i = int(at * SR); j = min(N, i + m); out[i:j] += w[:j - i].astype(np.float32)
    return out * 0.5


def drum(dur, bpm=126, seed=41):
    """Tribün davulu: BOM-BOM-(ara) ritmi."""
    N = int(SR * dur); out = np.zeros(N, np.float32); m = int(SR * 0.35); t = np.arange(m) / SR
    hit = (np.sin(2 * np.pi * (95 * np.exp(-t * 9) + 48) * t) * np.exp(-t * 11)).astype(np.float32)
    beat = 60 / bpm; k = 0; at = 0.0
    while at < dur:
        if k % 4 != 3:
            i = int(at * SR); j = min(N, i + m); out[i:j] += hit[:j - i] * (1.0 if k % 4 == 0 else 0.8)
        at += beat; k += 1
    return out


def crowd_bed(dur, level=0.09, seed=5):
    """Canlı stadyum havası: geniş parlak uğultu + arada uzak "HEY!" bağırışları, ıslık ve alkış. 6 sn'lik döngü."""
    L = 6.0; N0 = int(SR * L)
    air = _band(_noise(L, seed + 1), 300, 5000)
    chatter = _formant(_noise(L, seed + 2), [(0, 'eh'), (1.5, 'ah'), (3, 'ee'), (4.5, 'oh'), (L, 'eh')])
    t = np.arange(N0) / SR
    flutter = 0.75 + 0.25 * np.convolve(_rng(seed).uniform(0, 1, N0), np.ones(2400) / 2400, 'same')
    loop = _norm(air, 1.0) * 0.6 + _norm(chatter, 1.0) * 0.5 * flutter
    r = _rng(seed + 3)
    for _ in range(5):  # uzak "HEY!" / "COME ON!" bağırışları
        at = r.uniform(0.2, L - 0.8); d = r.uniform(0.35, 0.6)
        v = _voices(d, 8, 200, 380, int(r.integers(1e6)), jitter=0.03)
        sh = _formant(v * 0.4 + _noise(d, int(r.integers(1e6))) * 0.6, [(0, 'eh'), (d * 0.4, 'ey' if False else 'ee'), (d, 'ee')])
        sh = _norm(sh, 1.0) * np.sin(np.pi * np.arange(len(sh)) / len(sh)) ** 0.5 * r.uniform(0.25, 0.45)
        i = int(at * SR); loop[i:i + len(sh)] += sh[:N0 - i]
    loop += claps(L, 40, seed + 4) * 0.12 + whistles(L, 2, seed + 5) * 0.15
    fade = int(SR * 0.5); loop[:fade] *= np.linspace(0, 1, fade); loop[-fade:] *= np.linspace(1, 0, fade)
    N = int(SR * dur); out = np.zeros(N + N0, np.float32); step = int(SR * (L - 0.5))
    for i in range(0, N, step): out[i:i + N0] += loop
    tt = np.arange(N) / SR
    return _norm(out[:N] * (0.85 + 0.15 * np.sin(2 * np.pi * 0.09 * tt)), level)


def claps(dur, rate=180, seed=9):
    r = _rng(seed); N = int(SR * dur); out = np.zeros(N, np.float32)
    k = int(rate * dur); pos = r.uniform(0, dur, k); m = int(SR * 0.014)
    for p in pos:
        burst = _band(r.standard_normal(m).astype(np.float32), 1000, 6000) * np.exp(-np.arange(m) / (SR * 0.0035))
        i = int(p * SR); j = min(N, i + m); out[i:j] += burst[:j - i] * r.uniform(0.3, 1.0)
    return _norm(out, 1.0)


def yeah(dur=3.2, level=0.55, seed=11):
    """Gol: "YEEE-AAAH!" — yüzlerce kişinin coşkulu, nefesli bağırışı; ee→eh→aah, sonra alkış, ıslık, davul."""
    N = int(SR * dur); t = np.arange(N) / SR
    traj = [(0, 'ee'), (0.15, 'ee'), (0.32, 'eh'), (0.55, 'ah'), (dur, 'ah')]
    voiced = _formant(_voices(dur, 120, 230, 520, seed, onset=0.22, glide=0.22, jitter=0.05), traj)
    breathy = _formant(_noise(dur, seed + 1), traj)
    roar = _band(_noise(dur, seed + 2), 400, 6000)
    e = np.clip(t / 0.08, 0, 1) * (0.6 + 0.4 * np.exp(-np.maximum(0, t - 0.8) * 1.1)) * np.clip((dur - t) / 0.5, 0, 1)
    shout = (_norm(breathy, 1.0) * 0.7 + _norm(voiced, 1.0) * 0.35 + _norm(roar, 1.0) * 0.45) * e
    after = np.clip((t - 0.45) / 0.3, 0, 1) * np.clip((dur - t) / 0.5, 0, 1)
    mix = shout + (claps(dur, 260, seed + 3) * 0.32 + whistles(dur, 7, seed + 4) * 0.22 + drum(dur) * 0.35) * after
    return _norm(mix, level)


def ooh(dur=2.0, level=0.4, seed=13):
    """Kaçan pozisyon / kurtarış: hayıflanan "OOOOH" + ardından alkış."""
    N = int(SR * dur); t = np.arange(N) / SR
    traj = [(0, 'oh'), (0.5, 'oo'), (dur, 'oo')]
    s = _formant(_noise(dur, seed), traj) * 0.7 + _formant(_voices(dur, 60, 180, 340, seed, onset=0.12, glide=-0.15, jitter=0.05), traj) * 0.3
    e = np.clip(t / 0.1, 0, 1) * np.exp(-np.maximum(0, t - 0.6) * 1.8)
    return _norm(_norm(s, 1.0) * e + claps(dur, 120, seed + 1) * 0.25 * np.clip((t - 0.8) / 0.3, 0, 1) * np.clip((dur - t) / 0.4, 0, 1), level)


if __name__ == '__main__':  # test: python3 crowd.py out.wav
    import sys, wave
    parts = [crowd_bed(4.0) * 1.0]
    g = np.concatenate([crowd_bed(4.0), crowd_bed(3.2) + yeah(), crowd_bed(2.5) + ooh(2.5)])
    g = np.clip(g / max(1, np.abs(g).max() / 0.95), -1, 1)
    with wave.open(sys.argv[1], 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((g * 32767).astype('<i2').tobytes())
