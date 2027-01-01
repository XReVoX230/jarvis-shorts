# Özgün hikâye müziği (kendi notalarımız). python hikaye_muzik.py <sure> <cikti.wav> ruya|neseli|sicak [tohum]
import sys, wave, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
SR = 44100; f = lambda m: 440*2**((m-69)/12)
TUR = dict(ruya=dict(bpm=76, ak=[(50,57,61,66),(47,54,59,62),(43,50,59,64),(45,52,57,64)], skala=[74,76,78,81,83,86], nota=.20, yatak=.13, desen=[0,1.5,2.5], ses='piyano'),
 neseli=dict(bpm=104, ak=[(48,55,60,64),(45,52,57,60),(41,48,57,60),(43,50,55,59)], skala=[72,74,76,79,81,84], nota=.24, yatak=.05, desen=[0,.5,1.5,2,3], ses='pizz'),
 sicak=dict(bpm=84, ak=[(43,50,55,59),(48,52,55,64),(40,47,55,59),(45,50,54,60)], skala=[67,69,71,74,76,79], nota=.20, yatak=.09, desen=[0,1,2,2.5,3], ses='gitar'))
def pluck(m, d, s):
    q = np.arange(int(d*SR))/SR; w = 2*np.pi*f(m)*q
    if s == 'piyano': x = sum(a*np.sin(w*k*(1+.0003*k*k))*np.exp(-q*(1.5+.9*k)) for k, a in enumerate((1,.42,.2,.1,.05), 1))
    elif s == 'pizz': x = sum(a*np.sin(w*k)*np.exp(-q*(7+4*k)) for k, a in enumerate((1,.55,.3,.15), 1))
    else: x = sum(a*np.sin(w*k)*np.exp(-q*(2.6+1.3*k)) for k, a in enumerate((1,.6,.42,.25,.14,.08), 1))
    return x*np.clip(q/.006, 0, 1)*np.clip((d-q)/.05, 0, 1)
def bed(T, tur='ruya', seed=5):
    c = TUR[tur]; n = int(T*SR); t = np.arange(n)/SR; r = np.random.default_rng(seed); o = np.zeros(n); b = 60/c['bpm']; bar = 4*b
    def put(a, x, g):
        j = int(a*SR)
        if 0 <= j < n: x = x[:n-j]; o[j:j+len(x)] += g*x
    motif = [int(x) for x in r.integers(0, 6, 5)]
    for k in range(int(T/bar)+1):
        A = c['ak'][k % 4]; a = k*bar; e = np.clip((t-a+.7)/1.1, 0, 1)*np.clip((a+bar+.7-t)/1.1, 0, 1)
        for m in A:
            for d in (-.05, .05): o += c['yatak']*.5*e*(np.sin(2*np.pi*f(m+d)*t)+.25*np.sin(4*np.pi*f(m+d)*t))
        put(a, pluck(A[0]-(12 if A[0] > 46 else 0), 2.2, 'gitar'), c['nota']*.8)
        for i, p in enumerate(c['desen']): # eşlik
            put(a+p*b+r.normal()*.006, pluck(A[1+i % 3], 1.6, c['ses']), c['nota']*(.55+.15*r.random()))
        if k % 4 != 3: # ezgi: kısa cümle, arada nefes
            for i, p in enumerate((0, 1, 1.5, 3)):
                s = c['skala']; i2 = (motif[(i+k) % 5]+(k % 2)) % 6; want = s[i2]
                if p in (0, 3): want = min(s, key=lambda x: min(abs((x-y) % 12) if (x-y) % 12 < 7 else 12-(x-y) % 12 for y in A)*10+abs(x-s[i2]))
                put(a+p*b+r.normal()*.008, pluck(want, 2.0, c['ses']), c['nota']*(.85+.2*r.random()))
        if tur == 'neseli':
            for p in (1, 3): q = np.arange(int(.06*SR))/SR; put(a+p*b, r.normal(size=len(q))*np.exp(-q*90), .05)
    R = np.random.default_rng(2); ir = R.normal(size=int(1.8*SR))*np.exp(-np.arange(int(1.8*SR))/SR*3.2); ir /= np.sqrt((ir**2).sum())
    o = o+.32*fftconvolve(o, ir)[:n]; o = sosfilt(butter(2, 5200, fs=SR, output='sos'), o)
    return o/np.sqrt((o**2).mean())
def save(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    a = sys.argv; save(a[2], .12*bed(float(a[1]), a[3], int(a[4]) if len(a) > 4 else 5))
