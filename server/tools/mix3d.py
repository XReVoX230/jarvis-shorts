# 3D gerilim bölümünün sesi: ambiyans + olay efektleri + seslendirme. Kullanım: python3 mix3d.py spec.json out.wav
import json, math, os, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arcade import SR, bell, lowpass, read_wav
import crowd as CR

rs = np.random.default_rng(17)
def tone(f, dur, vol, f2=None):
    t = np.arange(int(SR * dur)) / SR; fr = f if f2 is None else np.linspace(f, f2, len(t))
    return (np.sin(2 * np.pi * np.cumsum(fr) / SR) * vol).astype(np.float32)
def env(x, a=0.01, r=0.2):
    n = len(x); t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, (n / SR - t) / max(r, 1e-4)); return (x * e.clip(0)).astype(np.float32)
def noise(dur, k=20, vol=0.1): return (lowpass(rs.standard_normal(int(SR * dur)).astype(np.float32), k) * vol)

def drone(dur):
    t = np.arange(int(SR * dur)) / SR
    lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t)
    x = (np.sin(2 * np.pi * 55 * t) * 0.05 + np.sin(2 * np.pi * 58.3 * t) * 0.04 + np.sin(2 * np.pi * 110.5 * t) * 0.015) * lfo
    return (x + noise(dur, 60, 0.05)).astype(np.float32)

def creak(): return env(tone(320, 1.2, 0.07, 170) * (0.6 + 0.4 * np.sin(np.arange(int(SR * 1.2)) / SR * 2 * np.pi * 23)) + noise(1.2, 8, 0.03), 0.05, 0.3)
def knock(): return env(tone(70, 0.18, 0.35, 45) + noise(0.18, 30, 0.25), 0.002, 0.12)
def buzz(dur=0.6): return env(np.sign(np.sin(2 * np.pi * 120 * np.arange(int(SR * dur)) / SR)).astype(np.float32) * 0.02 + noise(dur, 2, 0.01), 0.01, 0.05)
def vibrate():
    a = np.concatenate([env(np.sign(tone(150, 0.35, 1)) * 0.06, 0.01, 0.02), np.zeros(int(SR * 0.15), np.float32)])
    return np.concatenate([a, a, bell(988, 0.4, 0.06)])
def stinger():
    d = 2.2; t = np.arange(int(SR * d)) / SR; sw = np.minimum(1, t / 1.2)
    x = (np.sin(2 * np.pi * 73 * t) + np.sin(2 * np.pi * 77.8 * t) + 0.5 * np.sin(2 * np.pi * 103.8 * t)) * 0.06 * sw
    x += np.sin(2 * np.pi * (1700 + 40 * np.sin(2 * np.pi * 6 * t)) * t) * 0.012 * sw
    return env(x.astype(np.float32), 0.05, 0.6)
def heartbeat(dur):
    out = np.zeros(int(SR * dur), np.float32); k = 0.0
    while k < dur - 0.4:
        for off, v in ((0, 0.4), (0.22, 0.28)):
            b = env(tone(58, 0.14, v, 40), 0.004, 0.1); i = int((k + off) * SR); out[i:i + len(b)] += b[:max(0, len(out) - i)]
        k += 0.85
    return out
def ticks(dur):
    out = np.zeros(int(SR * dur), np.float32)
    for k in range(int(dur)):
        b = env(noise(0.02, 1, 0.05), 0.001, 0.015); i = int(k * SR); out[i:i + len(b)] += b[:max(0, len(out) - i)]
    return out
def crickets(dur):
    t = np.arange(int(SR * dur)) / SR
    return (np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 28 * t) > 0.6) * (np.sin(2 * np.pi * 0.8 * t) > 0) * 0.006).astype(np.float32)

def delay(x, sec=0.38, fb=0.45, taps=4):
    out = x.copy(); d = int(sec * SR)
    for k in range(1, taps + 1):
        g = fb ** k; out[d * k:] += x[:len(x) - d * k] * g if d * k < len(x) else 0
    return out

def horror_music(dur, seed=3):
    # Yavaş, minör, ürkütücü fon: koyu pad akorları + seyrek "müzik kutusu" notaları + yankı
    r = np.random.default_rng(seed); n = int(SR * dur); out = np.zeros(n, np.float32)
    def add(a, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(a))
        if j > i: out[i:j] += a[:j - i] * g
    chords = [[110.0, 130.8, 164.8], [87.3, 110.0, 130.8], [73.4, 87.3, 110.0], [82.4, 103.8, 123.5]]  # Am F Dm E
    t, k = 0.0, 0
    while t < dur:
        for f in chords[k % 4]:
            seg = 5.0; tt = np.arange(int(SR * seg)) / SR
            sw = np.sin(np.pi * tt / seg) ** 1.5
            add(((np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * f * 2.003 * tt)) * sw * 0.035).astype(np.float32), t)
        t += 4.0; k += 1
    box = [440.0, 523.3, 659.3, 698.5, 830.6, 880.0, 1046.5]   # A minör + G#
    t = 0.8
    while t < dur - 0.5:
        f = box[r.integers(len(box))]
        add(bell(f, 2.2, 0.045), t)
        if r.random() < 0.35: add(bell(f * 0.5, 2.5, 0.03), t + 0.02)
        t += r.choice([1.2, 1.6, 2.0, 2.4])
    return lowpass(delay(out), 3)

def crowd(dur, level=0.06):
    x = noise(dur, 14, 1.0); t = np.arange(len(x)) / SR
    return (x * (0.7 + 0.3 * np.sin(2 * np.pi * 0.11 * t)) * level).astype(np.float32)
def roar(dur=3.0):
    x = noise(dur, 6, 1.0); t = np.arange(len(x)) / SR
    e = np.minimum(1, t / 0.25) * np.exp(-np.maximum(0, t - 0.8) * 1.3)
    return (x * e * 0.32).astype(np.float32)
def whistle(): return env(tone(2800, 0.5, 0.08) * (1 + 0.3 * np.sin(np.arange(int(SR * .5)) / SR * 2 * np.pi * 30)), 0.02, 0.1)
def thud(): return env(tone(110, 0.12, 0.5, 50) + noise(0.12, 4, 0.2), 0.002, 0.08)
def swish(): return env(noise(0.35, 2, 0.12), 0.02, 0.2)
def doc_music(dur, seed=4):
    # neşeli spor müziği: majör akorlar (I-V-vi-IV), 120 bpm, pluck melodisi + hafif davul
    n = int(SR * dur); out = np.zeros(n, np.float32)
    def add(a, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(a))
        if j > i: out[i:j] += a[:j - i] * g
    chords = [[261.6, 329.6, 392.0], [196.0, 246.9, 293.7], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6]]  # C G Am F
    beat = 0.5; t, k = 0.0, 0
    tk = np.arange(int(SR * 0.25)) / SR; kick = (np.sin(2 * np.pi * (110 * np.exp(-tk * 20) + 45) * tk) * np.exp(-tk * 14)).astype(np.float32)
    hat = (lowpass(rs.standard_normal(int(SR * 0.04)).astype(np.float32), 1) * np.exp(-np.arange(int(SR * 0.04)) / (SR * 0.008))).astype(np.float32)
    while t < dur:
        ch = chords[(k // 4) % 4]
        if k % 4 == 0:
            for f in ch: add(bell(f, 1.8, 0.022), t)
            add(bell(ch[0] / 2, 1.0, 0.06), t)
        add(bell(ch[(k * 2) % 3] * 2, 0.35, 0.03), t + beat / 2)   # pluck arpej
        add(kick, t, 0.22 if k % 2 == 0 else 0.0); add(hat, t + beat / 2, 0.05)
        t += beat; k += 1
    return out

def football_main(spec, out):
    beats = spec['beats']; total = sum(b['dur'] for b in beats)
    mix = np.zeros(int(SR * (total + 1)), np.float32)
    def put(a, at, g=1.0):
        i = int(max(0, at) * SR); j = min(len(mix), i + len(a)); mix[i:j] += a[:j - i] * g
    # tribün: konuşma sırasında hafif kısılır (ducking), gol anlarında "YEAAH" patlaması
    bed = CR.crowd_bed(total + 0.5, 0.14)
    duck = np.ones(len(bed), np.float32); tt = 0.0
    for b in beats:
        if b.get('audio'): duck[int((tt + 0.1) * SR):int((tt + b['dur'] - 0.3) * SR)] = 0.6
        tt += b['dur']
    put(bed * lowpass(duck, 4800)[:len(bed)], 0); put(doc_music(total + 0.5), 0, 0.7); put(whistle(), 0.1)
    t = 0.0
    for b in beats:
        d, a = b['dur'], b.get('action', 'shot')
        if a in ('shot', 'keeper_goal', 'save', 'wide'): put(thud(), t + d * 0.44)
        if a in ('shot', 'keeper_goal'): put(swish(), t + d * 0.62); put(CR.yeah(min(3.4, d + 0.8), 0.5), t + d * 0.62)
        if a in ('save', 'wide'): put(CR.ooh(2.2, 0.38), t + d * 0.62)
        if a == 'header': put(thud(), t + d * 0.45); put(swish(), t + d * 0.63); put(CR.yeah(min(3.4, d + 0.8), 0.5), t + d * 0.63)
        if a in ('celebrate', 'trophy'): put(CR.yeah(d, 0.32, seed=21), t); put(CR.claps(d) * 0.12, t)
        if a == 'crowd': put(CR.yeah(d, 0.25, seed=23), t)
        if a == 'dribble':
            for k in range(6): put(thud() * 0.4, t + k * d / 6)
        if b.get('audio') and os.path.exists(b['audio']): put(read_wav(b['audio']), t + 0.15, 1.15)
        t += d
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)[:int(SR * total)]
    with wave.open(out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

def story_music(dur, seed=6):
    # açıklayıcı çizgi film müziği: neşeli majör (C-Am-F-G), 112 bpm, ukulele tarzı pluck + bas + hafif davul/el çırpma
    n = int(SR * dur); out = np.zeros(n, np.float32)
    def add(a, at, g=1.0):
        i = int(at * SR); j = min(n, i + len(a))
        if j > i: out[i:j] += a[:j - i] * g
    def pluck(f, d=0.22, v=0.04):
        t = np.arange(int(SR * d)) / SR
        return ((np.sin(2 * np.pi * f * t) + 0.5 * np.sin(4 * np.pi * f * t) + 0.25 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 14) * v).astype(np.float32)
    tk = np.arange(int(SR * 0.2)) / SR
    kick = (np.sin(2 * np.pi * (120 * np.exp(-tk * 25) + 50) * tk) * np.exp(-tk * 16) * 0.18).astype(np.float32)
    clap = (lowpass(rs.standard_normal(int(SR * 0.08)).astype(np.float32), 1) * np.exp(-np.arange(int(SR * 0.08)) / (SR * 0.015)) * 0.05).astype(np.float32)
    chords = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]
    mel = [0, 1, 2, 1, 2, 1, 0, 2]
    beat = 60 / 112 / 2; t, k = 0.0, 0
    while t < dur:
        ch = chords[(k // 8) % 4]
        if k % 2 == 0: add(pluck(ch[mel[(k // 2) % 8]] * 2), t)
        if k % 8 in (0, 3, 6): add(pluck(ch[0] / 2, 0.3, 0.06), t)
        if k % 4 == 0: add(kick, t)
        if k % 8 == 4: add(clap, t)
        if k % 16 == 14: add(pluck(ch[2] * 4, 0.15, 0.02), t)
        t += beat; k += 1
    return out

def pop():  # nesne belirince
    t = np.arange(int(SR * 0.09)) / SR
    return (np.sin(2 * np.pi * (300 + 900 * t / 0.09) * t) * np.exp(-t * 40) * 0.25).astype(np.float32)

def boing():  # zıplama/sevinç
    t = np.arange(int(SR * 0.45)) / SR
    f = 180 * (1 + 0.5 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4)) * (1 + t * 0.6)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) * 0.12).astype(np.float32)

def kaching():  # para / ödül
    t = np.arange(int(SR * 0.7)) / SR
    bell2 = (np.sin(2 * np.pi * 2093 * t) + 0.6 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 6) * 0.08
    clink = np.zeros_like(t); clink[:int(SR * 0.06)] = lowpass(rs.standard_normal(int(SR * 0.06)).astype(np.float32), 1) * 0.12
    out = np.zeros(len(t), np.float32); out += clink.astype(np.float32); d = int(SR * 0.12); out[d:] += bell2[:len(t) - d].astype(np.float32)
    return out

def swoosh(d=0.28):  # kesme geçişi
    x = rs.standard_normal(int(SR * d)).astype(np.float32); t = np.arange(len(x)) / SR
    hp = x - lowpass(x, 6)
    return (hp * np.sin(np.pi * t / d) ** 2 * 0.09).astype(np.float32)

def birds(dur, seed=8):
    r = np.random.default_rng(seed); n = int(SR * dur); out = np.zeros(n, np.float32)
    for _ in range(int(dur * 0.8)):
        at = r.uniform(0, max(0.1, dur - 0.4)); f = r.uniform(2500, 4200)
        for q in range(int(r.integers(2, 5))):
            c = env(tone(f * (1 + 0.05 * q), 0.07, 0.025, f * 1.25), 0.005, 0.03); i = int((at + q * 0.1) * SR); j = min(n, i + len(c)); out[i:j] += c[:j - i]
    return out

def coins(dur):
    n = int(SR * dur); out = np.zeros(n, np.float32); r = np.random.default_rng(3)
    for _ in range(int(dur * 6)):
        c = env(tone(r.uniform(2800, 4200), 0.12, 0.03) + tone(r.uniform(5000, 6500), 0.08, 0.015), 0.001, 0.1); i = int(r.uniform(0, dur - 0.15) * SR); out[i:i + len(c)] += c
    return out

def whoosh(): x = noise(0.4, 3, 0.2); t = np.arange(len(x)) / SR; return (x * np.sin(np.pi * t / 0.4) ** 2).astype(np.float32)

def story_main(spec, out):
    beats = spec['beats']; total = sum(b['dur'] for b in beats)
    long = spec.get('w', 720) > spec.get('h', 1280)  # yatay uzun video: efektler daha seyrek, kulak yorulmasın
    mix = np.zeros(int(SR * (total + 1)), np.float32)
    def put(a, at, g=1.0):
        i = int(max(0, at) * SR); j = min(len(mix), i + len(a)); mix[i:j] += a[:j - i] * g
    music = story_music(total + 0.5)
    duck = np.ones(len(music), np.float32); tt = 0.0
    for b in beats:
        if b.get('audio'): duck[int((tt + 0.1) * SR):int((tt + b['dur'] - 0.3) * SR)] = 0.5
        tt += b['dur']
    put(music * lowpass(duck, 4800)[:len(music)], 0, 0.85)
    t = 0.0
    for i, b in enumerate(beats):
        d, a, s = b['dur'], b.get('action', 'wide'), b.get('set', 'town')
        # ortam (hafif)
        if s in ('town', 'farm', 'camp'): put(birds(d), t, 0.35)
        if s == 'city': put(noise(d, 40, 0.015), t)
        if s == 'harbor': put(noise(d, 60, 0.025), t)
        if a in ('crowd', 'announce', 'dance'): put(CR.crowd_bed(d, 0.05, seed=int(t * 10) + 3), t)
        # kesmeler: sahne başı ve iki açılı sahnenin ortası
        if i > 0: put(swoosh(), t - 0.08, 0.6 if long else 1.0)
        if d >= 3.2 and not (i == 0) and not long: put(swoosh(0.22), t + d / 2 - 0.06, 0.8)
        # olaya göre çizgi film efektleri
        if a == 'announce': put(pop(), t + d * 0.15)
        if a == 'breed':
            for k in range(6): put(pop(), t + d * (0.05 + k * 0.07), 0.8)
        if a in ('money', 'reward'): put(kaching(), t + d * (0.5 if a == 'reward' else 0.1)); put(coins(d) * 0.6, t)
        if a in ('release', 'flood'): put(CR.ooh(1.8, 0.22, seed=17), t + d * 0.25)
        if a == 'flood': put(lowpass(noise(d, 1, 1.0), 60) * 2.0, t)
        if a in ('dance', 'crowd') and not (long and b.get('kind') != 'reveal' and i % 3): put(boing(), t + 0.3, 0.8)
        if a == 'think': put(bell(1046.5, 0.25, 0.05), t + 0.2); put(bell(1318.5, 0.25, 0.04), t + 0.35)
        if a in ('chase', 'flee', 'animals') and b.get('creature') == 'bird': put(birds(d, 12), t, 1.2)
        if b.get('card') and b.get('kind') != 'reveal': put(pop(), t + 0.03, 0.7)
        if b.get('kind') == 'question':
            put(bell(880, 0.6, 0.08), t + 0.1); put(bell(1318.5, 0.8, 0.07), t + 0.3)
            for q in range(3): put(bell(660, 0.15, 0.05), t + d - 2.4 + q * 0.7)  # düşünme sayacı
        if b.get('kind') == 'reveal':
            for q, f in enumerate((523.3, 659.3, 784.0, 1046.5)): put(bell(f, 0.9, 0.07), t + 0.05 + q * 0.09)
            put(CR.claps(1.6, 90, 3) * 0.15, t + 0.4)
        if b.get('audio') and os.path.exists(b['audio']): put(read_wav(b['audio']), t + 0.12, 1.1)
        t += d
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)[:int(SR * total)]
    with wave.open(out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

def doc_music(dur, seed=9):
    # belgesel altlığı: yavaş, gizemli pad (Am-F-C-G), hafif nabız; anlatımın altında kalır
    n = int(SR * dur); out = np.zeros(n, np.float32); t = np.arange(n) / SR
    chords = [[110.0, 130.8, 164.8], [87.3, 110.0, 130.8], [130.8, 164.8, 196.0], [98.0, 123.5, 146.8]]
    seg = 6.0
    for k in range(int(dur / seg) + 2):
        i0, i1 = int(k * seg * SR), min(n, int((k + 1.3) * seg * SR))
        if i0 >= n: break
        tt = np.arange(i1 - i0) / SR; env = np.minimum(1, tt / 1.5) * np.minimum(1, (tt[-1] - tt + 1e-3) / 1.8)
        for f in chords[k % 4]:
            for det in (0.998, 1.002):
                out[i0:i1] += (np.sin(2 * np.pi * f * det * tt) * 0.012 * env).astype(np.float32)
    pulse = (np.sin(2 * np.pi * 55 * t) * np.exp(-(t % 1.6) * 6) * 0.03).astype(np.float32)
    return lowpass(out, 3) + pulse

def doc_main(spec, out):
    beats = spec['beats']; total = sum(b['dur'] for b in beats)
    mix = np.zeros(int(SR * (total + 1)), np.float32)
    def put(a, at, g=1.0):
        i = int(max(0, at) * SR); j = min(len(mix), i + len(a)); mix[i:j] += a[:j - i] * g
    music = doc_music(total + 0.5)
    duck = np.ones(len(music), np.float32); tt = 0.0
    for b in beats:
        if b.get('audio'): duck[int((tt + 0.1) * SR):int((tt + b['dur'] - 0.3) * SR)] = 0.55
        tt += b['dur']
    put(music * lowpass(duck, 4800)[:len(music)], 0, 1.0)
    t = 0.0
    for i, b in enumerate(beats):
        if i > 0: put(swoosh(0.35), t - 0.1, 0.25)
        if b.get('kind') == 'reveal':
            for q, f in enumerate((440.0, 523.3, 659.3)): put(bell(f, 1.2, 0.05), t + 0.05 + q * 0.12)
        if b.get('audio') and os.path.exists(b['audio']): put(read_wav(b['audio']), t + 0.12, 1.1)
        t += b['dur']
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)[:int(SR * total)]
    with wave.open(out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

def main():
    spec = json.load(open(sys.argv[1])); out = sys.argv[2]
    if spec.get('mode') == 'football': return football_main(spec, out)
    if spec.get('mode') == 'story': return story_main(spec, out)
    if spec.get('mode') == 'doc': return doc_main(spec, out)
    beats = spec['beats']; total = sum(b['dur'] for b in beats)
    mix = np.zeros(int(SR * (total + 1)), np.float32)
    def put(a, at, g=1.0):
        i = int(max(0, at) * SR); j = min(len(mix), i + len(a)); mix[i:j] += a[:j - i] * g
    put(drone(total + 0.5), 0, 0.8)
    music = horror_music(total + 0.5)
    # konuşma sırasında müziği kıs (ducking)
    duck = np.ones(len(music), np.float32); tt = 0.0
    for b in beats:
        if b.get('audio') and b.get('kind') != 'choice':
            i, j = int((tt + 0.1) * SR), int((tt + b['dur'] - 0.4) * SR); duck[i:j] = 0.55
        tt += b['dur']
    duck = lowpass(duck, 2400)
    put(music * duck[:len(music)], 0, 0.9)
    t = 0.0
    for b in beats:
        d, ev, s = b['dur'], b.get('event', 'none'), b.get('set', 'bedroom')
        if s == 'bedroom': put(ticks(d), t, 0.8)
        if s == 'hallway': put(buzz(d) * 0.35, t)
        if s == 'forest_night': put(crickets(d), t)
        if s in ('street_night', 'forest_night'): put(noise(d, 120, 0.06), t)
        if ev == 'phone_buzz' or b.get('phone_text'): put(vibrate(), t + 0.05)
        if ev == 'door_open': put(creak(), t + 0.1)
        if ev == 'knock':
            for k in (0.2, 0.35, 0.5): put(knock(), t + d * k)
        if ev == 'figure': put(stinger(), t + d * 0.25); put(heartbeat(d * 0.7), t + d * 0.3, 0.8)
        if ev in ('flicker', 'lights_out'): put(buzz(0.5), t + 0.1); put(buzz(0.3), t + d * 0.3)
        if b.get('kind') == 'choice': put(heartbeat(d), t, 0.9)
        if b.get('audio') and os.path.exists(b['audio']): put(read_wav(b['audio']), t + 0.15, 1.0)
        t += d
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)[:int(SR * total)]
    with wave.open(out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    main()

# --- yumuşak kalabalık sesleri (21 Ara): beyaz gürültü cızırtısı yerine bant geçiren, grup grup dalgalanan uğultu ---
def _band(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-3
    w = (1 / (1 + (f / hi) ** 4)) * ((f / lo) ** 2 / (1 + (f / lo) ** 2))
    return np.fft.irfft(X * w, len(x)).astype(np.float32)
def crowd_soft(dur, level=0.05, seed=7):
    r = np.random.default_rng(seed); n = int(SR * dur); t = np.arange(n) / SR; out = np.zeros(n, np.float32)
    for k in range(6):
        g = _band(r.standard_normal(n).astype(np.float32), 140 + k * 30, 700 + k * 90)
        am = 0.6 + 0.4 * np.sin(2 * np.pi * r.uniform(0.15, 0.9) * t + r.uniform(0, 6))
        out += g * am
    chat = _band(r.standard_normal(n).astype(np.float32), 350, 1800) * (0.5 + 0.5 * np.sin(2 * np.pi * 4.3 * t)) * 0.25
    out += chat
    fade = np.minimum(1, np.minimum(t / 0.4, (dur - t) / 0.5)).clip(0, 1)
    out = out / (np.sqrt(np.mean(out ** 2)) + 1e-9) * level * fade
    return out.astype(np.float32)
def roar_soft(dur=2.5, seed=11):
    x = crowd_soft(dur, 0.09, seed); t = np.arange(len(x)) / SR
    e = np.minimum(1, t / 0.35) * np.exp(-np.maximum(0, t - 0.9) * 1.1)
    return (x * (0.4 + 0.9 * e)).astype(np.float32)
def whistle_soft():
    out = []
    for d in (0.12, 0.3):
        tt = np.arange(int(SR * d)) / SR
        w = np.sin(2 * np.pi * 2300 * tt + 3 * np.sin(2 * np.pi * 28 * tt)) * 0.035
        e = np.minimum(1, np.minimum(tt / 0.015, (d - tt) / 0.04)).clip(0, 1)
        out += [(w * e).astype(np.float32), np.zeros(int(SR * 0.07), np.float32)]
    return np.concatenate(out)

# --- insan sesli kalabalık (21 Ara v2): onlarca "ses telinden" (gırtlak darbesi + ünlü formantları) oluşan taraftar sesi ---
def _formant(x, fc, bw):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X * np.exp(-0.5 * ((f - fc) / bw) ** 2), len(x)).astype(np.float32)
def crowd_voices(dur, level=0.06, seed=5, cheer=0.0, nv=48):
    r = np.random.default_rng(seed); n = int(SR * dur); t = np.arange(n) / SR
    src = np.zeros(n, np.float32)
    for v in range(nv):
        f0 = r.uniform(95, 260) * (1 + cheer * 0.35)
        glide = 1 + 0.06 * np.sin(2 * np.pi * r.uniform(0.1, 0.5) * t + r.uniform(0, 6)) + cheer * 0.12 * np.minimum(1, t / 0.6)
        jit = 1 + 0.01 * np.sin(2 * np.pi * r.uniform(4, 7) * t)
        ph = np.cumsum(f0 * glide * jit) / SR
        saw = (2 * (ph % 1) - 1).astype(np.float32)
        # her ses kendi zamanında bağırıp susar
        on = np.zeros(n, np.float32); k = int(r.uniform(0, 0.6) * SR)
        while k < n:
            L = int(r.uniform(0.25, 1.3) * SR); a = r.uniform(0.4, 1.0)
            seg = np.sin(np.linspace(0, np.pi, min(L, n - k))) ** 0.7 * a
            on[k:k + len(seg)] += seg.astype(np.float32); k += L + int(r.uniform(0.0, 0.6) * SR)
        src += saw * on
    vow = 0.5 + 0.5 * np.sin(2 * np.pi * 0.23 * t)   # "aaa" ile "ooo" arasında gezinir
    out = _formant(src, 700, 160) * (0.6 + 0.4 * vow) + _formant(src, 500, 130) * (1 - 0.5 * vow) + _formant(src, 1150, 220) * 0.55 + _formant(src, 2500, 350) * 0.12
    out += _band(r.standard_normal(n).astype(np.float32), 200, 900) * 0.25 * np.sqrt(np.mean(out ** 2))
    fade = np.minimum(1, np.minimum(t / 0.3, (dur - t) / 0.5)).clip(0, 1)
    return (out / (np.sqrt(np.mean(out ** 2)) + 1e-9) * level * fade).astype(np.float32)
def roar_voices(dur=2.5, seed=13):
    x = crowd_voices(dur, 0.1, seed, cheer=1.0, nv=64); t = np.arange(len(x)) / SR
    e = np.minimum(1, t / 0.3) * np.exp(-np.maximum(0, t - 1.0) * 0.9)
    return (x * (0.35 + 0.9 * e)).astype(np.float32)
