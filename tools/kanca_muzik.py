# Özgün "kanca" müzik: ilk anda başlayan, çözülmeyen kısa motif; katman katman artar, hikâyeyle durur, sonu başa bağlanır.
# python kanca_muzik.py <plan.json> <cikti.wav>   plan: {"sure":s,"bolum":[[bas,bit,{"mod":"minor|major","kay":yarim_ton,"kat":["motif","bas","vurus","tik","alt","yatak","kalp","yuksel"],"g":1.0}],...],"vurus":[sn,...]}
import sys, json, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from hikaye_muzik import pluck, f, save, SR
from scipy.signal import fftconvolve, butter, sosfilt
MOT = dict(minor=[62, 69, 65, 70, 69, 65, 64, 69, 62, 69, 65, 72, 70, 65, 64, 61], major=[62, 69, 66, 71, 69, 66, 64, 69, 62, 69, 66, 73, 71, 66, 64, 61])
def bed(P):
    T = P["sure"]; n = int(T*SR); t = np.arange(n)/SR; o = np.zeros(n); wet = np.zeros(n); r = np.random.default_rng(4); E = P.get("adim", .25); uz = 1+1.2*(E > .3)
    def put(a, x, g, w=.0):
        j = int(a*SR)
        if 0 <= j < n: x = x[:n-j]; o[j:j+len(x)] += g*x; wet[j:j+len(x)] += g*w*x
    def kick(hz=48, d=.28): q = np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(hz*q+6*(1-np.exp(-q*38))))*np.exp(-q*13)
    for a, b, c in P["bolum"]:
        K = c["kat"]; G = c.get("g", 1.); M = MOT[c.get("mod", "minor")]; N = int(round((b-a)/E)); sh = c.get("kay", 0)
        for i in range(N):
            x = a+i*E; up = sh+(i//8 if "yuksel" in K else 0); m = M[i % 16]+up; ac = 1.25 if i % 4 == 0 else .8
            if "motif" in K: put(x, pluck(m+12, .9*uz, 'piyano' if uz > 1 else 'pizz'), .30*G*ac, .5); put(x, pluck(m, 1.1*uz, 'piyano'), .13*G*ac, .5)
            if "motif_az" in K and i % 2 == 0: put(x, pluck(m+12, 1.6, 'piyano'), .20*G*ac, .9)
            if "bas" in K and i % 8 in (0, 3, 6): put(x, pluck([38, 38, 34, 33][(i//8) % 4]+up, .7, 'gitar'), .42*G)
            if "vurus" in K and i % 4 == 0: put(x, kick(), .55*G)
            if "tik" in K: q = np.arange(int(.04*SR))/SR; put(x, r.normal(size=len(q))*np.exp(-q*140), (.10 if i % 2 else .05)*G)
            if "kalp" in K and i % 4 in (0, 1): put(x, kick(42, .35), (.75 if i % 4 == 0 else .45)*G)
        e = np.clip((t-a)/.25, 0, 1)*np.clip((b-t)/.12, 0, 1)
        if "alt" in K: o += .30*G*e*np.sin(2*np.pi*36.7*t)
        if "yatak" in K:
            ch = (50, 57, 62, 66) if c.get("mod") == "major" else (50, 57, 62, 65)
            for m in ch: o += .07*G*e*(np.sin(2*np.pi*f(m+.05)*t)+np.sin(2*np.pi*f(m-.05)*t))
        if "tel" in K: o += .09*G*e*(np.sin(2*np.pi*f(81)*t+3*np.sin(2*np.pi*5*t)*.2)+.6*np.sin(2*np.pi*f(82)*t))
        if "yuksel" in K: q = np.clip((t-a)/(b-a), 0, 1); o += .10*G*e*q**2*np.sin(2*np.pi*np.cumsum(220+440*q**2)/SR)
    for a in P.get("vurus", []):
        q = np.arange(int(1.4*SR))/SR; put(a, np.sin(2*np.pi*(36*q+7*(1-np.exp(-q*10))))*np.exp(-q*3)+.25*r.normal(size=len(q))*np.exp(-q*22), .9, .3)
    ir = np.random.default_rng(2).normal(size=int(1.1*SR))*np.exp(-np.arange(int(1.1*SR))/SR*5); ir /= np.sqrt((ir**2).sum()); o += .5*fftconvolve(wet, ir)[:n]
    for a, b in P.get("sus", []): o *= 1-np.clip((t-a)/.03, 0, 1)*np.clip((b-t)/.02, 0, 1)
    o = sosfilt(butter(2, 6500, fs=SR, output='sos'), o); w = o[np.abs(o) > 1e-3]; return o/np.sqrt((w**2).mean())
if __name__ == '__main__': save(sys.argv[2], .16*bed(json.load(open(sys.argv[1]))))
