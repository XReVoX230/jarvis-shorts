# Özgün gerilim müziği (kendi notalarımız): sakin yatak -> derin bas girer -> 1 sn tam sessizlik -> patlayarak döner.
# python gerilim_muzik.py <sure> <bas_girisi> <sessizlik> <cikti.wav>
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
def bed(T, sub_at, mute_at, seed=11, tur='gerilim'):
    n = int(T*SR); t = np.arange(n)/SR; r = np.random.default_rng(seed); o = np.zeros(n)
    f = lambda m: 440*2**((m-69)/12); rise = lambda a, d: np.clip((t-a)/d, 0, 1)
    # yavaş değişen kapalı akorlar (re - mi bemol - la - si bemol çevresi)
    ch = [(38, 45, 53, 57), (39, 46, 51, 58), (37, 45, 52, 57), (38, 46, 53, 56)]; L = 5.2; kutu = .16; adim = [1.3, .65, 1.95, 1.3]; notalar = [74, 69, 75, 70, 68, 74, 63, 69]; bas = .55; kalp = .9
    if tur == 'karanlik': ch = [(33, 40, 46, 52), (32, 39, 46, 51), (34, 40, 45, 53), (31, 38, 45, 50)]; L = 7.5; kutu = .05; adim = [2.6, 3.9]; notalar = [62, 57, 63, 56]; bas = .8; kalp = 1.1
    if tur == 'kutu': ch = [(45, 52, 57, 60), (44, 50, 56, 59), (41, 48, 57, 60), (40, 47, 56, 62)]; L = 4.8; kutu = .34; adim = [.6, .6, 1.2]; notalar = [81, 76, 72, 80, 77, 71, 76, 69, 74, 80, 75, 71]; bas = .35; kalp = .6
    for k in range(int(T/L)+1):
        a = k*L; e = np.clip((t-a+1.2)/1.6, 0, 1)*np.clip((a+L+.6-t)/1.6, 0, 1)
        if e.max() == 0: continue
        for m in ch[k % 4]:
            for d in (-.07, .06): o += .10*e*(np.sin(2*np.pi*f(m+d)*t+r.random()*6)+.35*np.sin(4*np.pi*f(m+d)*t)+.12*np.sin(6*np.pi*f(m+d)*t))*(1+.15*np.sin(2*np.pi*.23*t+m))
    # seyrek, akordu bozuk kutu notaları
    g = np.zeros(n); x = .8; seq = notalar; i = 0
    while x < T-1:
        m = seq[i % len(seq)]; j = int(x*SR); q = np.arange(min(n-j, int(1.8*SR)))/SR; w = f(m)*(1+.004*np.sin(2*np.pi*4.5*q))
        g[j:j+len(q)] += kutu*np.exp(-q*3.2)*(np.sin(2*np.pi*np.cumsum(w)/SR)+.3*np.sin(2*np.pi*2.76*f(m)*q)*np.exp(-q*7)); x += adim[i % len(adim)]; i += 1
    # nefes gibi rüzgar
    nz = sosfilt(butter(2, [180, 700], 'band', fs=SR, output='sos'), r.normal(size=n)); o += .22*nz*(.5+.5*np.sin(2*np.pi*.11*t)**2)
    ir = np.random.default_rng(2).normal(size=int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*3.6); ir /= np.sqrt((ir**2).sum()); o = o+g+.45*fftconvolve(g+.3*o, ir)[:n]
    # derin bas + kalp atışı, sonradan girer ve hızlanır
    sb = bas*np.sin(2*np.pi*36.7*t)+.3*np.sin(2*np.pi*38.1*t); o += sb*rise(sub_at, 2.5)*(.75+.25*np.sin(2*np.pi*.5*t)); x = sub_at+1
    while x < T:
        for dx, gg in ((0, 1.), (.26, .6)):
            j = int((x+dx)*SR); q = np.arange(max(0, min(n-j, int(.35*SR))))/SR; o[j:j+len(q)] += gg*kalp*np.sin(2*np.pi*(44*q+5*(1-np.exp(-q*30))))*np.exp(-q*13)
        x += max(.72, 1.25-.03*(x-sub_at))
    if mute_at: # önce yükselen gıcırtı, sonra tam sessizlik, sonra vuruş
        q = np.clip((t-(mute_at-2.2))/2.2, 0, 1); o += .22*q**2*np.sin(2*np.pi*np.cumsum(300+900*q**2)/SR)*(t < mute_at)*(1+.4*np.sin(2*np.pi*13*t)); o *= 1-(np.clip((t-mute_at)/.04, 0, 1)*np.clip((mute_at+1.0-t)/.02, 0, 1))
        j = int((mute_at+1.0)*SR); q = np.arange(max(0, min(n-j, 2*SR)))/SR; o[j:j+len(q)] += 1.5*np.sin(2*np.pi*(33*q+6*(1-np.exp(-q*9))))*np.exp(-q*2.2)+.5*r.normal(size=len(q))*np.exp(-q*16)
    return o/np.sqrt((o**2).mean())
def save(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    a = sys.argv; m = bed(float(a[1]), float(a[2]), float(a[3]), tur=a[5] if len(a) > 5 else 'gerilim'); save(a[4], .1*m)
