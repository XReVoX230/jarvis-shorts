# "Sen hakemsin" ses tasarımı: müzik yok, sahadasın. python saha_mix.py <ses_klasoru> <plan.json> <cikti.wav>  (timing.json ses klasöründe)
# plan: {"kalabalik":[[sn,seviye]..], "bogukluk":[[a,b]..], "adim":[[a,b,aralik,g]..], "nefes":[[a,b,aralik,g]..], "kalp":[[a,b,aralik_bas,aralik_son,g]..], "olay":[[ad,sn,g]..]}
import sys, json, os, wave, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'server', 'tools')); import mix3d as M
from arcade import SR, read_wav
from scipy.signal import butter, sosfilt, fftconvolve
D, pj, out = sys.argv[1:4]; T = json.load(open(D+'/timing.json')); P = json.load(open(pj)); n = int(SR*(T['end']+.3)); t = np.arange(n)/SR; r = np.random.default_rng(8)
bp = lambda x, a, b, o=2: sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, c, o=3: sosfilt(butter(o, c, fs=SR, output='sos'), x)
W = np.zeros(n)
def put(b, a, at, g=1.):
    i = max(0, int(at*SR)); j = min(n, i+len(a))
    if j > i: b[i:j] += np.asarray(a[:j-i])*g
q = lambda d: np.arange(int(d*SR))/SR
# tribün: uğultu + binlerce ses + ara ara tek bağırışlar
def crowd():
    nz = r.normal(size=n); x = .9*bp(nz, 250, 900)+.5*bp(r.normal(size=n), 900, 2200)+.5*lp(r.normal(size=n), 220); lfo = lambda f, s: .5+.5*np.sin(2*np.pi*f*t+s); x *= .65+.25*lfo(.37, 1)+.2*lfo(.91, 2); c = M.crowd_voices(n/SR+.1)[:n]; x = x/np.sqrt((x**2).mean())+.9*c/np.sqrt((c**2).mean()+1e-9)
    return x/np.sqrt((x**2).mean())
K = crowd(); lv = np.interp(t, *zip(*P['kalabalik'])); W += K*lv
def step(): a = q(.11); return bp(r.normal(size=len(a)), 300, 2600)*np.exp(-a*55)*.9+np.sin(2*np.pi*(70*a+2*np.exp(-a*60)))*np.exp(-a*38)*.9
def breath(ic): d = .34 if ic else .42; a = q(d); e = np.sin(np.pi*a/d)**1.6; return bp(r.normal(size=len(a)), 900 if ic else 500, 4200 if ic else 2400)*e
def kick(): a = q(.16); return np.sin(2*np.pi*(95*a+5*(1-np.exp(-a*55))))*np.exp(-a*26)*1.3+bp(r.normal(size=len(a)), 1200, 5000)*np.exp(-a*130)*.9
def slap(): a = q(.22); return bp(r.normal(size=len(a)), 500, 3800)*np.exp(-a*48)*1.4+np.sin(2*np.pi*120*a)*np.exp(-a*26)*1.3
def post(): a = q(1.1); return sum(g*np.sin(2*np.pi*f*a)*np.exp(-a*k) for f, g, k in ((612, .6, 4), (1490, .4, 6), (2710, .25, 9)))*.6
def net(): a = q(.45); return bp(r.normal(size=len(a)), 1500, 7000)*np.exp(-a*9)*(1-np.exp(-a*60))*(.6+.4*np.sin(2*np.pi*34*a))
def fly(): a = q(.75); f = 300+900*(a/.75)**2; nz = r.normal(size=len(a)); return bp(nz, 300, 1800)*(a/.75)**2.2*1.3+.12*np.sin(2*np.pi*np.cumsum(f)/SR)*(a/.75)**2
def whistle(d=.7):
    a = q(d); tr = 1+.5*np.sign(np.sin(2*np.pi*38*a))*.5; x = (np.sin(2*np.pi*2850*a+3*np.sin(2*np.pi*38*a))+.6*np.sin(2*np.pi*3020*a))*tr+.25*bp(r.normal(size=len(a)), 2400, 3600); return x*np.clip(a/.015, 0, 1)*np.clip((d-a)/.04, 0, 1)*.34
def roar(d=3.2): a = q(d); x = bp(r.normal(size=len(a)), 300, 1500)+.6*bp(r.normal(size=len(a)), 1500, 3200); v = M.roar_voices(d); m = min(len(a), len(v)); x = x[:m]/x.std()*.16+v[:m]/(v.std()+1e-9)*.13; a = a[:m]; return x*np.clip(a/.18, 0, 1)*np.exp(-np.clip(a-.9, 0, None)*1.25)
def boo(d=2.6): a = q(d); x = np.zeros(len(a)); [x.__iadd__(np.sin(2*np.pi*np.cumsum(f0*(1-.12*a/d)+3*np.sin(2*np.pi*5*a+f0))/SR)+.5*np.sin(4*np.pi*np.cumsum(f0*(1-.12*a/d))/SR)) for f0 in r.uniform(105, 210, 34)]; return lp(x, 900)/x.std()*.13*np.sin(np.pi*a/d)**.7
def ring(d=2.4): a = q(d); return .05*np.sin(2*np.pi*4300*a)*np.exp(-a*1.3)
def hb(): a = q(.3); return np.sin(2*np.pi*(46*a+5*(1-np.exp(-a*32))))*np.exp(-a*13)
def tick(): a = q(.06); return bp(r.normal(size=len(a)), 1800, 6000)*np.exp(-a*120)+.4*np.sin(2*np.pi*1900*a)*np.exp(-a*90)
G = dict(vurus=kick, sut=kick, bacak=slap, direk=post, file=net, gelis=fly, duduk=whistle, uzunduduk=lambda: whistle(1.15), gol=roar, yuh=boo, cinlama=ring, tik=tick, kus=lambda: M.birds(3.4)*.9, top_dus=lambda: kick()*.5)
S = np.zeros(n)
for a, b, d, g in P.get('adim', []):
    x = a; i = 0
    while x < b: put(S, step(), x, g*(1 if i % 2 else .82)*r.uniform(.85, 1.1)); x += d*r.uniform(.96, 1.04); i += 1
for a, b, d, g in P.get('nefes', []):
    x = a; i = 0
    while x < b: z = breath(i % 2 == 0); put(S, z/np.abs(z).max(), x, g*(1 if i % 2 else .75)); x += d; i += 1
far = {'gol', 'yuh', 'uzunduduk', 'kus'}; B_ = np.zeros(n)
for nm, at, g in P['olay']: put(W if nm in far else S, G[nm](), at, g)
# dışarısı boğuklaşır, sadece kalp ve nefes kalır
m = np.zeros(n); [np.maximum(m, np.clip((t-a)/.12, 0, 1)*np.clip((b-t)/.1, 0, 1), out=m) for a, b in P.get('bogukluk', [])]
W = W*(1-m)+lp(W, 320)*1.1*m; ir = r.normal(size=int(.9*SR))*np.exp(-q(.9)*6.5); ir /= np.sqrt((ir**2).sum()); W += .18*fftconvolve(S, ir)[:n]*(1-m)
H = np.zeros(n)
for a, b, d0, d1, g in P.get('kalp', []):
    x = a
    while x < b: put(H, hb(), x, g); put(H, hb(), x+.2, g*.6); x += d0+(d1-d0)*(x-a)/(b-a)
V = np.zeros(n); [put(V, read_wav(f'{D}/b{i}.wav'), s) for i, s in enumerate(T['starts'])]
v = np.sqrt((V[np.abs(V) > .02]**2).mean()); e = np.convolve(np.abs(V), np.ones(int(.12*SR))/int(.12*SR), 'same'); dk = np.clip(e/.05, 0, 1); 
# oyuncu bağırışları: "bagir": [[no, sn, seviye, yazi, renk]..]  (ses klasörü/oy/b<no>.wav), anlatıcı konuşurken geri çekilir
Y = np.zeros(n)
for no, at, g, *_ in P.get('bagir', []):
    y = read_wav(f'{D}/oy/b{no}.wav'); y = bp(y, 260, 6000); y = np.tanh(y/np.abs(y).max()*2.2); y = .85*y+.25*bp(y, 1600, 4200); y = np.concatenate([y, np.zeros(int(.5*SR))]); y += .5*fftconvolve(y, ir*np.exp(-q(.9)*6))[:len(y)]; put(Y, y/np.sqrt((y[np.abs(y) > .05]**2).mean()), at, g)
x = Y*v*(1-.6*dk)+V+W*v*(1-.5*dk)+S*v*2.2*(1-.25*dk)+H*v*2.6
x = np.tanh(x/np.abs(x).max()*1.35)*.9; x *= np.clip((t[-1]-t)/.15, 0, 1)
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print('ok', round(n/SR, 2))
