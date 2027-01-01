# TRUE STORIES 2D genel miks: anlatım + müzik (ducking) + efekt listesi.
# python3 tools/ts2_mix2.py <ses_klasoru> <timing.json> <sfx.json> <cikti.wav>
# sfx.json: {"fps":30, "quiet":[[f0,f1,gain],...], "fx":[["pop", frame, gain], ["birds", f0, gain, sure_sn], ...]}
import json, os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'server', 'tools'))
from arcade import SR, read_wav
import mix3d as M
d, tj, sj, out = sys.argv[1:5]
T = json.load(open(tj)); FX = json.load(open(sj)); FPS = FX.get("fps", 30)
n = int(SR * (T['end'] + 0.3)); mix = np.zeros(n, np.float32)
amb = np.zeros(n, np.float32)   # tribün/ortam sesleri: anlatıcı konuşurken kısılır
def put(a, at, g=1.0, buf=None):
    buf = mix if buf is None else buf
    i = max(0, int(at * SR)); j = min(n, i + len(a))
    if j > i: buf[i:j] += a[:j - i] * g
voice = np.zeros(n, np.float32)
for i, st in enumerate(T['starts']):
    v = read_wav(f"{d}/b{i}.wav"); i0 = int(st * SR); j = min(n, i0 + len(v)); voice[i0:j] += v[:j - i0]
mus = M.story_music(T['end'] + 0.3) * FX.get("music", 0.5)
if len(sys.argv) > 5:   # hazır müzik dosyası: sesin `music_db` altında
    q = read_wav(sys.argv[5])[:n]; q = np.pad(q, (0, n - len(q))); rv = np.sqrt((voice[np.abs(voice) > .02] ** 2).mean()); rq = np.sqrt((q[np.abs(q) > 1e-3] ** 2).mean()); mus = (q / rq * rv * 10 ** (FX.get("music_db", -10) / 20)).astype(np.float32); FX["quiet"] = []
t = np.arange(n) / SR; g = np.ones(n, np.float32)
for f0, f1, gg in FX.get("quiet", []): g[(t > f0 / FPS) & (t < f1 / FPS)] = gg
envv = np.convolve(np.abs(voice), np.ones(int(SR * 0.15)) / int(SR * 0.15), mode='same')
duck = 1 - (0.25 if len(sys.argv) > 5 else 0.55) * np.clip(envv / 0.05, 0, 1)
mix += mus * g * duck + voice
def siren(dur):
    tt = np.arange(int(SR * dur)) / SR; f = np.where((tt * 2.5) % 1 < 0.5, 880, 660)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.06).astype(np.float32)
GEN = {"pop": M.pop, "boing": M.boing, "kaching": M.kaching, "swoosh": M.swoosh, "whoosh": M.whoosh, "thud": M.thud,
       "whistle": M.whistle_soft, "swish": M.swish, "knock": M.knock}
DUR = {"birds": M.birds, "crowd": lambda d: M.crowd_voices(d) * 1.5, "ticks": M.ticks, "siren": siren}
for e in FX["fx"]:
    name, fr, gain = e[0], e[1], e[2]
    if name in DUR: put(DUR[name](e[3]), fr / FPS, gain, amb)
    elif name == "roar": put(M.roar_voices(e[3] if len(e) > 3 else 2.5), fr / FPS, gain, amb)
    else: put(GEN[name](), fr / FPS, gain)
mix += amb * (1 - 0.65 * np.clip(envv / 0.05, 0, 1))
if FX.get("swoosh_beats", True):
    for st in T['starts'][1:]: put(M.swoosh(), st - 0.12, 0.9)
mix = mix / max(1e-6, np.abs(mix).max()) * 0.92
with wave.open(out, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', round(len(mix) / SR, 2))
