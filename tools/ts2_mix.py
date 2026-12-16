# TRUE STORIES 2.0 test sesi: anlatım + müzik + efektler. python3 tools/ts2_mix.py <ses_klasoru> <timing.json> <cikti.wav>
import json, os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'server', 'tools'))
from arcade import SR, read_wav
import mix3d as M
d, tj, out = sys.argv[1], sys.argv[2], sys.argv[3]
T = json.load(open(tj)); FPS = 30
n = int(SR * (T['end'] + 0.3)); mix = np.zeros(n, np.float32)
def put(a, at, g=1.0):
    i = int(at * SR); j = min(n, i + len(a))
    if j > i: mix[i:j] += a[:j - i] * g
voice = np.zeros(n, np.float32)
for i, st in enumerate(T['starts']):
    v = read_wav(f"{d}/b{i}.wav"); j = min(n, int(st * SR) + len(v)); voice[int(st * SR):j] += v[:j - int(st * SR)]
mus = M.story_music(T['end'] + 0.3) * 0.55
# müzik: soru anında kıs (beklenti), cevapta geri gel
t = np.arange(n) / SR; q0, q1 = T['starts'][7], T['starts'][8]
g = np.ones(n, np.float32); g[(t > q0 + 0.9) & (t < q1)] = 0.15
# konuşurken müziği alçalt (ducking)
envv = np.convolve(np.abs(voice), np.ones(int(SR * 0.15)) / int(SR * 0.15), mode='same')
duck = 1 - 0.55 * np.clip(envv / 0.05, 0, 1)
mix += mus * g * duck
mix += voice * 1.0
for st in T['starts'][1:]: put(M.swoosh(), st - 0.12, 1.0)
for i in range(7): put(M.pop(), (244 + i * 11 + 9) / FPS, 0.8)          # tanklar şişiyor
for k in range(3): put(M.pop(), (530 + k * 18) / FPS, 0.7)              # yamalar
put(M.thud(), 817 / FPS, 1.2)                                           # TOP SECRET damgası
put(M.boing(), 100 / FPS, 0.9)                                          # tank sallanıyor
put(M.ticks(1.3), q0 + 1.0, 1.5)                                        # tahmin süresi
put(M.kaching(), q1 + 0.1, 1.0)                                         # cevap
mix = mix / max(1e-6, np.abs(mix).max()) * 0.92
with wave.open(out, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', len(mix) / SR)
