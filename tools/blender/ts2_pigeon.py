# TRUE STORIES 2D — "Why They Locked 3 Pigeons Inside a Bomb" (Lorebyte). Orijinal çizim.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"; END = 1395
os.makedirs(D + r"\pigeon", exist_ok=True)
for f_ in ("ts2_story.py", "ts2_plus.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())
stext_v = stext
exec(open(D + r"\ts2_long.py", encoding="utf-8").read(), globals())
stext = stext_v; sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; cam.data.lens = 30
for k_, c_ in dict(s1=(.5, .52, .32), s2=(.42, .5, .4), s3=(.6, .52, .34), nav=(.16, .22, .42), wh=(.95, .95, .97)).items(): OUTFITS[k_] = dict(shirt=c_, hat=None, hatc=None, belt=(.3, .2, .12))
def man(n, loc, o="s1", hat=None, sk=0, hr=1, face="neutral", f=1, kit="coat"): t = V2(n, loc, o, kit, hat, skin=sk, hair=hr); ex(t, face, f, False); return t
def hops(t, a, b, st, h): [t.hop(f, h) for f in range(a, b, st)]
ORG = lambda p, X, c, c2: (R(p + "bg", 40, 30, c, (X, 5, 5)), rays(p + "ry", (X, 4.9, 1.8), 14, 16, c2, 1, None, .03))
V = stext

OUTFITS["lab"] = dict(shirt=(.95, .96, .98), hat=None, hatc=None, belt=None); OUTFITS["gen"] = dict(shirt=(.42, .46, .3), hat=None, hatc=None, belt=(.3, .22, .12))
GR = [((.62, .66, .76), (.45, .5, .62), (.35, .68, .58)), ((.86, .84, .82), (.66, .63, .62), (.72, .5, .75)), ((.6, .47, .42), (.46, .34, .31), (.85, .62, .4))]
FAT0 = {}
class Pig:      # güvercin; root > sallanma > kafa; d=+1 sağa bakar
    def __init__(self, n, loc, k=0, s=1.0, d=1, cap=(.9, .25, .22), parent=None, body=True):
        a, b, c = GR[k % 3]; self.n = n; self.d = d; self.root = EM(n, loc, parent); self.root.scale = (s,) * 3; B = self.bb = EM(n + "_bb", (0, 0, 0), self.root); q = lambda pts: [(x * d, z) for x, z in (pts if d > 0 else pts[::-1])]
        for sx in (-.07, .1): S(f"{n}_lg{sx}", [(sx * d, .2), (sx * d, .02), ((sx + .1) * d, .02)], .035, (.95, .5, .3), (0, .02, 0), self.root)
        PL(n + "_tl", q([(-.3, .42), (-.68, .3), (-.66, .16), (-.28, .26)]), b, (0, .02, 0), .03, B); C(n + "_b", .36, a, (0, 0, .46), 1.08, .86, .04, B); PL(n + "_w", q([(.14, .56), (-.12, .62), (-.44, .36), (-.12, .28), (.1, .36)]), b, (0, -.03, 0), .025, B); [S(f"{n}_ws{i}", [((-.34 + .1 * i) * d, .38), ((-.12 + .08 * i) * d, .46)], .03, tuple(x * .7 for x in b), (0, -.045, 0), B) for i in range(2)]
        PL(n + "_nk", q([(.02, .6), (.34, .56), (.38, .92), (.1, .92)]), c, (0, -.01, 0), .03, B)
        H_ = self.hd = EM(n + "_hd", (.2 * d, -.03, .98), B); C(n + "_h", .24, a, (.04 * d, 0, .04), 1, 1, .035, H_); PL(n + "_bk", q([(.22, .09), (.5, 0), (.22, -.07)]), (1, .72, .25), (.0, -.01, 0), .025, H_); C(n + "_cr", .05, (.97, .97, .95), (.26 * d, -.02, .08), 1, .8, .012, H_)
        for i, x in enumerate((-.02, .15)): C(f"{n}_e{i}", .095, (1, 1, 1), (x * d, -.03 - .005 * i, .1), 1, 1.1, .018, H_)
        self.pu = [C(f"{n}_p{i}", .042, (.08, .08, .1), ((x + .02) * d, -.05, .1), 1, 1, 0, H_) for i, x in enumerate((-.02, .15))]; self.br = S(n + "_br", [(-.11 * d, .015), (.24 * d, -.015)], .032, (.12, .12, .15), (0, -.085, .2), H_)
        if cap: PL(n + "_cp", [(-.24, .06), (-.2, .22), (0, .31), (.2, .22), (.24, .06)], cap, (.02 * d, -.06, .06), .03, H_); [C(f"{n}_gg{i}", .075, (.6, .88, 1), ((-.05 + .17 * i) * d, -.075, .27), 1, 1, .022, H_) for i in range(2)]
    def ex(self, m, f): z, p = dict(ok=(0, 1), shock=(.05, .55), angry=(-.02, 1), sad=(.02, .9), sly=(-.04, 1.1))[m]; r = dict(ok=0, shock=0, angry=.32, sad=-.3, sly=0)[m] * self.d; keys(self.br, "location", [(f - 3, self._z if hasattr(self, "_z") else (0, -.085, .2)), (f, (0, -.085, .2 + z))]); self._z = (0, -.085, .2 + z); r0 = getattr(self, "_r", 0); keys(self.br, "rotation_euler", [(f - 3, (0, r0, 0)), (f, (0, r, 0))]); self._r = r; p0 = getattr(self, "_p", 1); [keys(o, "scale", [(f - 3, (p0,) * 3), (f, (p,) * 3)]) for o in self.pu]; self._p = p
    def peck(self, f, amt=.34): x, y, z = .2 * self.d, -.03, .98; keys(self.hd, "location", [(f - 6, (x, y, z)), (f - 3, (x - .1 * self.d, y, z + .06)), (f, (x + amt * self.d, y, z - .08)), (f + 5, (x, y, z))]); keys(self.bb, "rotation_euler", [(f - 6, (0, 0, 0)), (f, (0, .16 * self.d, 0)), (f + 5, (0, 0, 0))])
    def hop(self, f, h=.2): keys(self.bb, "location", [(f, (0, 0, 0)), (f + 4, (0, 0, h)), (f + 8, (0, 0, 0))])
    def hops(self, a, b, st, h=.12): [self.hop(f, h) for f in range(a, b, st)]
    def go(self, f0, f1, p0, p1): keys(self.root, "location", [(f0, p0), (f1, p1)]); self.hops(f0, f1 - 6, 8, .1)
def sci(n, loc, k=0, face="neutral", f=1, o="lab"):      # bilim insanı: beyaz önlük, gözlük
    t = V2(n, loc, o, "coat", None, skin=(0, 1, 3, 0)[k % 4], hair=(1, 0, 2, 0)[k % 4]); ex(t, face, f, False)
    if o == "lab": [_bb(t, _stroke(f"{n}_gl{sx}", [(.095 * math.cos(a * .5236), .095 * math.sin(a * .5236)) for a in range(13)], .022, (.12, .12, .15)), (sx * .13, -.075, H + .03)) for sx in (-1, 1)]
    return t
def ship(n, loc, s=1.0, parent=None): g = EM(n, loc, parent); g.scale = (s,) * 3; PL(n + "h", [(-1.2, .22), (-1.0, -.18), (.95, -.18), (1.3, .26)], (.42, .47, .55), (0, 0, 0), .045, g); R(n + "a", .95, .26, (.6, .65, .72), (0, .005, .33), .035, g); R(n + "b", .42, .26, (.68, .73, .8), (-.05, .01, .58), .035, g); R(n + "c", .14, .36, (.8, .3, .28), (-.38, .012, .62), .03, g); [S(f"{n}g{k}", [(x, .32), (x + .32, .42)], .05, (.3, .34, .4), (0, -.01, 0), g) for k, x in enumerate((.5, .78))]; return g
def cross(n, loc, r=.42, rgb=(.95, .2, .2), parent=None): g = EM(n, loc, parent); S(n + "o", [(r * math.cos(a * math.pi / 14), r * math.sin(a * math.pi / 14)) for a in range(29)], .045, rgb, (0, 0, 0), g); [S(f"{n}l{k}", p, .04, rgb, (0, 0, 0), g) for k, p in enumerate(([(-r * 1.35, 0), (-r * .4, 0)], [(r * .4, 0), (r * 1.35, 0)], [(0, -r * 1.35), (0, -r * .4)], [(0, r * .4), (0, r * 1.35)]))]; return g
def bomb(n, loc, s=1.0, rot=0.0, parent=None, win=False):      # burnu aşağıda
    g = EM(n, loc, parent); g.scale = (s,) * 3; g.rotation_euler = (0, rot, 0); BC = (.36, .44, .4)
    for sx in (-1, 1): PL(f"{n}f{sx}", [(sx * .3, 3.0), (sx * 1.15, 3.95), (sx * 1.15, 3.2), (sx * .55, 2.35)][::sx], (.85, .3, .25), (0, .03, 0), .05, g)
    PL(n + "b", [(-1.0 * math.sin(a), 1.05 - 1.05 * math.cos(a)) for a in [k * math.pi / 2 / 7 for k in range(8)]][::-1] + [(1.0 * math.sin(a), 1.05 - 1.05 * math.cos(a)) for a in [k * math.pi / 2 / 7 for k in range(1, 8)]] + [(.95, 2.3), (.35, 3.45), (-.35, 3.45), (-.95, 2.3)], BC, (0, 0, 0), .07, g); R(n + "s", 1.5, .13, (.98, .8, .2), (0, -.02, 2.62), 0, g)
    if win: R(n + "w", 1.72, 1.12, (.13, .16, .2), (0, -.03, 1.62), .06, g)
    return g
def sky(p, X, c=(.45, .74, .95), up=True, n=16):
    R(p + "sk", 60, 40, c, (X, 12, 5))
    for k in range(n): o = S(f"{p}sp{k}", [(0, 0), (0, .9)], .045, (.85, .95, 1), (0, 0, 0)); x_ = X - 2.4 + (k * 1.37) % 4.8; o.location.x = x_; o["spd"] = 1; globals().setdefault("_SP", []).append((o, x_, k))
def streak(p, X, f0, f1):
    for o, x_, k in [q for q in _SP if q[0].name.startswith(p + "sp")]: keys(o, "location", [(f0 + (k * 5) % 13 + j * 13 + q, (x_, 3 + (k % 3), -2.4 + 8.6 * q / 12)) for j in range(-1, (f1 - f0) // 13 + 1) for q in (0, 12)])
def screen(n, loc, w=1.7, h=1.3, parent=None): g = EM(n, loc, parent); R(n + "f", w + .2, h + .2, (.3, .33, .38), (0, .01, 0), .05, g); R(n + "s", w, h, (.55, .85, .8), (0, -.01, 0), 0, g); return g
def splash(n, x, y, f, s=1.0): return [(lambda o, k: (show(o, f, f + 15, 1, 3), keys(o, "location", [(f, (x, y, 0)), (f + 6, (x + (k - 2) * .24 * s, y, (1.15 - .28 * abs(k - 2)) * s)), (f + 15, (x + (k - 2) * .4 * s, y, -.2))])))(C(f"{n}{k}", .2 * s, (.9, .97, 1), (x, y, 0), 1, 1.2, .025), k) for k in range(5)]
def lab(p, X, c=(.38, .52, .56), c2=(.34, .47, .51)): R(p + "bg", 40, 30, c, (X, 5, 5)); R(p + "tl", 40, 1.5, c2, (X, 4.9, .7), .04); floor(p + "fl", X - 12, X + 12, -9, 5, 14, 8, (.78, .77, .72), (.71, .7, .66)); R(p + "sh", 3.0, .1, (.55, .4, .28), (X - .2, 4.7, 3.0), .03); [R(f"{p}bt{k}", .22, .42 + .1 * (k % 2), ((.9, .5, .35), (.5, .8, .6), (.95, .8, .4), (.55, .6, .9))[k % 4], (X - 1.4 + .6 * k, 4.6, 3.3), .03) for k in range(5)]
def table(n, X, y, z=.85, w=1.5): R(n + "t", w, .12, (.6, .42, .28), (X, y, z), .04); [R(f"{n}l{k}", .1, z, (.5, .34, .22), (X + k * (w / 2 - .12), y + .02, z / 2), .03) for k in (-1, 1)]
CK = lambda n, loc, parent=None: S(n, [(-.18, 0), (-.05, -.15), (.22, .2)], .09, (.3, .9, .45), loc, parent)
XX = lambda n, loc, parent=None: [S(f"{n}{k}", [(-.17, -.17 * k), (.17, .17 * k)], .09, (.98, .25, .25), loc, parent) for k in (-1, 1)]

# ===== A: bombanın içinde 3 güvercin (X=0) =====
X = 0
sky("A_", X); streak("A_", X, 1, 194); [_wave_mod(C(f"A_cl{k}", .7, (1, 1, 1), (X + (-2.0, 2.2, -1.2)[k], 8, (1.0, 3.2, 5)[k]), 2, .6, 0), "location", 0, .3, 40, k) for k in range(3)]
bA = bomb("A_b", (X, .3, -.15), 1.12, 0, None, True); _wave_mod(bA, "rotation_euler", 1, .055, 13); _wave_mod(bA, "location", 0, .05, 9)
P = [Pig(f"A_p{k}", ((-.62, .42, -.12)[k], (-.08, -.08, -.16)[k], (1.2, 1.2, 1.03)[k]), (1, 2, 0)[k], (.66, .66, .72)[k], 1, ((.3, .55, .9), (.98, .8, .2), (.9, .25, .22))[k], bA) for k in range(3)]
for k, p in enumerate(P): p.ex("shock", 1); p.hops(1 + k * 3, 60, 9, .1); p.ex("angry" if k < 2 else "shock", 62 + k * 3); p.hops(64 + k * 4, 80, 9, .08); p.ex("sad" if k < 2 else "shock", 118 + k * 2); p.hops(120 + k * 3, 152, 8, .13); p.ex("ok", 156)
P[2].peck(88, .2); P[2].peck(98, .2); P[0].hops(158, 192, 11, .06); P[1].hops(161, 192, 12, .06); P[2].ex("sad", 162); P[2].hops(164, 192, 10, .1)
xg = EM("A_xg", (X + .5, -.6, 1.0)); XX("A_xx", (0, 0, 0), xg); show(xg, 95, 117, 1.1); bang("A_bn", (X, -.9, 1.5), 134, 1.9); rd = R("A_rd", 40, 30, (.9, .25, .22), (X, 11.5, 5)); show(rd, 118, 152); qmark("A_q", (X + .5, -.7, 2.55), 158, .55, f_off=194)
V("A_t1", "3 PIGEONS!", -12, 60, .5, (1, .9, .3), y=.47); V("A_t2", "PECK WRONG...", 84, 112, .42, y=.47); V("A_t3", "LOSE THE WAR", 118, 151, .42, (1, .9, .3), y=.47); V("A_t4", "WHY THEM?", 158, 194, .48, (1, 1, 1), y=.47)

# ===== B: bombalar ıskalıyor (X=60) =====
X = 60
R("B_sk", 60, 30, (.98, .72, .48), (X, 14, 8)); C("B_sn", 1.5, (1, .92, .65), (X + 1.4, 13.8, 5.2), 1, 1, 0); floor("B_wt", X - 18, X + 18, -10, 11, 1, 14, (.2, .48, .66), (.18, .44, .61)); shB = ship("B_sh", (X, 1.2, .55), 1.25); _wave_mod(shB, "rotation_euler", 1, .06, 23); _wave_mod(shB, "location", 2, .05, 17)
for k, (x_, y_, f) in enumerate(((-1.5, .4, 216), (1.45, .2, 234), (-.9, -.6, 250), (.95, -.8, 264), (0, -1.0, 280), (-1.5, .1, 294))): b_ = bomb(f"B_b{k}", (X + x_, y_, 5), .32); keys(b_, "location", [(f - 18, (X + x_ + .3, y_, 4.6)), (f, (X + x_, y_, -.2)), (f + 1, (X + x_, y_, -3))]); show(b_, f - 18, f + 1, .32, 1); splash(f"B_s{k}_", X + x_, y_, f)
V("B_t1", "WORLD WAR TWO", 200, 230, .4, y=.47); V("B_t2", "MISSED!", 234, 250, .54, (1, .35, .28), y=.47); V("B_t3", "MISSED!", 253, 272, .62, (1, .35, .28), y=.47); V("B_t4", "NO STEERING", 286, 312, .42, y=.47)

# ===== C: gemi resmi, yem (X=120) =====
X = 120
lab("C_", X); table("C_tb", X, -.2, .8, 2.4); sC = sci("C_s", (X + 1.0, .6, 0), 0, "smug", 306); sC.arms("hips", 308); hops(sC, 316, 344, 11, .12); sC.arm("L", "up", 345); hops(sC, 350, 458, 13, .1); ex(sC, "happy", 384); sC.arms("up", 385)
pC = Pig("C_p", (X - .85, -.4, .86), 0, 1.05, 1, None); pC.ex("ok", 306); pC.hops(314, 344, 10, .08); pC.ex("shock", 346); pC.hops(350, 364, 8, .1); pC.ex("ok", 366); [pC.peck(f, .5) for f in (374, 390, 420, 430, 442, 450)]; pC.ex("sly", 398)
for f, k in ((400, 1.12), (425, 1.32), (433, 1.5), (446, 1.8), (454, 2.05)):      # yedikçe şişer
    bd = [o for o in bpy.data.objects if o.name == "C_p_b"]
    for o in bd: keys(o, "scale", [(f - 4, tuple(getattr(pC, "_s", {}).get(o.name, tuple(o.scale)))), (f, tuple(v * q for v, q in zip(FAT0.setdefault(o.name, tuple(o.scale)), (k, 1, 1 + (k - 1) * .75)))), (f + 3, tuple(v * q for v, q in zip(FAT0[o.name], (k * .95, 1, (1 + (k - 1) * .75) * .97))))]); pC.__dict__.setdefault("_s", {})[o.name] = tuple(v * q for v, q in zip(FAT0[o.name], (k * .95, 1, (1 + (k - 1) * .75) * .97)))
cd = EM("C_cd", (X + .15, -.35, 1.62)); R("C_c1", 1.0, .82, (.98, .97, .92), (0, 0, 0), .05, cd); ship("C_c2", (0, -.03, -.05), .34, cd); show(cd, 338); _wave_mod(cd, "rotation_euler", 1, .06, 12)
for k in range(12): g_ = C(f"C_g{k}", .055, (1, .82, .25), (0, 0, 0), 1, 1, .015); f = (394, 397, 400, 403, 422, 425, 428, 431, 444, 447, 450, 453)[k]; show(g_, f, None, 1, 2); keys(g_, "location", [(f, (X + .3, -.5, 2.3)), (f + 9, (X - .1 + .09 * (k % 5) - .3, -.6, .9 + .02 * (k // 5)))])
V("C_t1", "SEE THE SHIP?", 338, 366, .4, y=.47); V("C_t2", "PECK!", 370, 386, .56, (1, .85, .2), y=.47); V("C_t3", "FOOD!", 394, 414, .56, (.5, 1, .55), y=.47); V("C_t4", "AGAIN!", 418, 436, .54, y=.47); V("C_t5", "TOO FAT?!", 444, 458, .56, (1, .85, .2), y=.47)

# ===== D: burundaki kokpit (X=180) =====
X = 180
R("D_bg", 40, 30, (.2, .25, .27), (X, 5, 5)); [S(f"D_rb{k}", [(-6, z), (6, z)], .09, (.3, .37, .38), (X, 4.9, 0)) for k, z in enumerate((.4, 1.5, 2.6, 3.7))]; [C(f"D_rv{k}", .06, (.5, .58, .58), (X - 2.2 + (k % 6) * .88, 4.8, .4 + 1.1 * (k // 6)), 1, 1, .015) for k in range(24)]; R("D_fl", 6, 1.1, (.32, .38, .38), (X, .5, .1), .05)
pD = Pig("D_p", (X - .75, -.4, .62), 0, 1.15, 1, (.9, .25, .22)); pD.ex("shock", 452); pD.hops(462, 500, 8, .08); pD.ex("angry", 508); [pD.peck(f, .55) for f in (512, 519, 528, 537)]; [S(f"D_st{k}", p, .075, (.55, .35, .2), (X - .75, -.62, .62)) for k, p in enumerate(([(-.42, .3), (.42, .62)], [(-.42, .62), (.42, .3)]))]
sD = screen("D_sc", (X + .75, .1, 1.62), 1.25, 1.6); shD = ship("D_sh", (.25, -.03, -.1), .42, sD); cross("D_cx", (0, -.05, 0), .3, (.95, .2, .2), sD); keys(shD, "location", [(452, (.35, -.03, -.1)), (516, (.32, -.03, -.1)), (519, (.2, -.03, -.08)), (528, (.1, -.03, -.05)), (539, (0, -.03, 0))]); _wave_mod(shD, "rotation_euler", 1, .08, 9)
V("D_t1", "STRAPPED IN!", 465, 500, .42, (1, .35, .28), y=.47); V("D_t2", "PECK LEFT", 508, 540, .46, y=.47)
X = 840
sky("E_", X, (.4, .7, .95)); streak("E_", X, 535, 582); bE = bomb("E_b", (X + .5, 0, .7), .72); keys(bE, "rotation_euler", [(541, (0, 0, 0)), (552, (0, .75, 0)), (560, (0, .6, 0))]); keys(bE, "location", [(541, (X + .7, 0, .8)), (582, (X - .75, 0, .55))]); aE = PL("E_ar", [(.5, .14), (0, .14), (0, .34), (-.55, 0), (0, -.34), (0, -.14), (.5, -.14)], (1, .85, .2), (X - .9, -.3, 2.6), .04); show(aE, 552); _wave_mod(aE, "location", 0, .1, 6)
V("E_t1", "TURN LEFT!", 552, 582, .48, (1, .85, .2), y=.47)

# ===== F: iki oy lazım (X=300) =====
X = 300
R("F_bg", 40, 30, (.22, .3, .52), (X, 5, 5)); rays("F_ry", (X, 4.9, 1.7), 14, 16, (.27, .36, .6), 1, None, .03); floor("F_fl", X - 12, X + 12, -9, 5, 12, 7, (.36, .42, .6), (.32, .38, .55))
F_ = [Pig(f"F_p{k}", (X - 1.12 + 1.05 * k, -.1 - .1 * (k == 1), 0), (1, 0, 2)[k], .92, 1, ((.3, .55, .9), (.9, .25, .22), (.98, .8, .2))[k]) for k in range(3)]
for k, p in enumerate(F_): p.ex("shock", 578); p.hops(584 + k * 3, 616, 9, .16); p.ex(("angry", "angry", "sly")[k], 620); p.peck(630 + k * 7, .25); p.peck(648 + k * 5, .25); p.hops(664 + k, 671, 8, .1); b_ = EM(f"F_v{k}", (X - 1.0 + 1.05 * k, .2, 1.95)); C(f"F_vb{k}", .36, (.97, .96, .92), (0, 0, 0), 1, 1, .05, b_); (CK if k < 2 else XX)(f"F_vk{k}", (0, -.04, 0), b_); show(b_, 632 + k * 7)
V("F_t1", "WRONG?!", 594, 616, .5, (1, .35, .28), y=.47); V("F_t2", "2 VOTES WIN", 640, 671, .44, (.5, 1, .55), y=.47)

# ===== G: Amerika 1944 (X=360) =====
X = 360
R("G_bg", 40, 30, (.95, .5, .2), (X, 5, 5)); rays("G_ry", (X, 4.9, 1.9), 16, 18, (1, .62, .28), 1, None, .03); floor("G_fl", X - 12, X + 12, -9, 5, 12, 7, (.86, .62, .36), (.8, .56, .32)); R("G_pd", 1.1, .7, (.95, .93, .88), (X, 0, .35), .05); T("G_ts", "TOP", (X, -.06, .5), .2, (.85, .15, .15), None, False); T("G_tt", "SECRET", (X, -.06, .24), .2, (.85, .15, .15), None, False); pG = Pig("G_p", (X - .05, -.1, .7), 0, 1.2, 1, (.9, .25, .22)); pG.ex("sly", 666); pG.hops(674, 790, 11, .16); pG.ex("ok", 754)
g1 = sci("G_s", (X + 1.25, .3, 0), 0, "smug", 666); g1.arms("hips", 667); hops(g1, 678, 790, 13, .13); ex(g1, "happy", 755); g1.arms("up", 756); g2 = sci("G_g", (X - 1.3, .3, 0), 1, "neutral", 666, "gen"); g2.arms("hips", 667); hops(g2, 682, 790, 14, .1); ex(g2, "shock", 756); g2.arms("shrug", 757)
V("G_t1", "AMERICA 1944", 676, 745, .42, y=.47); V("G_t2", "TRUE STORY", 755, 792, .46, (1, 1, 1), y=.47)

# ===== H: büyük deney (X=420) =====
X = 420
lab("H_", X); table("H_tb", X - .75, -.3, .7, 1.2); pH = Pig("H_p", (X - .95, -.45, .77), 0, 1.0, 1, (.9, .25, .22)); sH = screen("H_sc", (X + .6, .3, 1.85), 1.75, 1.55); cH = EM("H_cx0", (0, -.05, 0), sH); cross("H_cx", (0, 0, 0), .3, (.95, .2, .2), cH); shH = ship("H_sh", (0, -.03, 0), .42, sH)
M_ = [(786, -.4, .3), (845, -.4, .3), (853, -.4, .3), (864, .42, -.25), (904, .42, -.25), (915, -.35, -.35), (962, -.35, -.35)]; keys(shH, "location", [(f, (x, -.03, z)) for f, x, z in M_]); keys(cH, "location", [(845, (-.4, -.05, .3)), (870, (-.4, -.05, .3)), (884, (.42, -.05, -.25)), (922, (.42, -.05, -.25)), (938, (-.35, -.05, -.35)), (1000, (-.35, -.05, -.35))])
pH.ex("ok", 786); pH.hops(796, 840, 10, .08); pH.ex("shock", 852); pH.ex("angry", 868); [pH.peck(f, .6) for f in (884, 892)]; pH.ex("shock", 906); pH.ex("angry", 920); [pH.peck(f, .6) for f in (938, 947, 956)]; [show(o, f, f + 18, 1.3) for f, o in ((884, CK("H_k1", (X + 1.25, -.3, 2.75))), (938, CK("H_k2", (X + 1.25, -.31, 2.75))))]
w1 = [sci(f"H_w{k}", (X + (-1.7, 1.75)[k], (.8, -.2)[k], 0), k + 1, "neutral", 786, ("lab", "gen")[k]) for k in range(2)]
for k, t in enumerate(w1): t.arms("hips", 787); hops(t, 798 + k * 5, 964, 13, .1); ex(t, "shock", 888 + k * 3); t.arms("up", 889 + k * 3)
V("H_t1", "THE BIG TEST", 800, 845, .42, y=.47); V("H_t2", "IT MOVES!", 852, 880, .46, y=.47); V("H_t3", "PECK!", 883, 901, .56, (1, .85, .2), y=.47); V("H_t4", "AGAIN!", 904, 926, .52, y=.47); V("H_t5", "RIGHT ON IT!", 935, 964, .42, (.5, 1, .55), y=.47)

# ===== I: çalışıyor ama... (X=480) =====
X = 480
lab("I_", X, (.42, .44, .5), (.37, .39, .45)); lg = C("I_lg", .24, (.3, .95, .45), (X, 2.0, 2.75), 1, 1, .05); gw = soft("I_gw", 3, 3, (.4, 1, .5), .5, (X, 1.9, 2.75)); show(gw, 964, 990); show(lg, 964)
W_ = [sci(f"I_w{k}", (X + (-1.6, -.8, .85, 1.65)[k], (.1, .7, .7, .1)[k], 0), k, "neutral", 960, ("lab", "gen", "lab", "gen")[k]) for k in range(4)]; pI = Pig("I_p", (X, -.6, 0), 0, 1.05, 1, (.9, .25, .22)); pI.ex("sly", 960); pI.hops(965, 990, 8, .25); pI.ex("sad", 996); pI.hops(1006, 1083, 15, .07)
for k, t in enumerate(W_): t.arms("up", 964 + k); hops(t, 966 + k, 984, 9, .14); t.arms("hips", 988 + k * 2); ex(t, "neutral", 988 + k); hops(t, 1000 + k * 6, 1024, 22, .05); ex(t, ("smug", "shock", "angry", "smug")[k], 1026 + k * 3); t.arms(("shrug", "up", "hips", "shrug")[k], 1028 + k * 3); hops(t, 1030 + k * 3, 1083, 10, .14)
th = EM("I_th", (X, .5, 2.6)); [C(f"I_tc{k}", r_, (1, 1, 1), (x, .01, z), 1.1, .85, .045, th) for k, (x, z, r_) in enumerate(((-.55, 0, .42), (.55, 0, .42), (0, .12, .55)))]; R("I_tf", 1.3, .7, (1, 1, 1), (0, 0, .02), 0, th); bomb("I_tb", (.3, -.03, -.25), .15, .5, th); Pig("I_tp", (-.35, -.04, -.22), 0, .42, 1, (.9, .25, .22), th); show(th, 1027); _wave_mod(th, "location", 2, .05, 11)
V("I_t1", "IT WORKS!", 966, 986, .5, (.5, 1, .55), y=.47); V("I_t2", "SILENCE...", 994, 1024, .46, (1, 1, 1), y=.47); V("I_t3", "PIGEONS?!", 1054, 1083, .5, (1, .35, .28), y=.47)

# ===== J: iptal (X=540) =====
X = 540
R("J_bg", 40, 30, (.3, .34, .42), (X, 5, 5)); floor("J_fl", X - 12, X + 12, -9, 5, 12, 7, (.44, .46, .52), (.4, .42, .48)); pp = EM("J_pp", (X, .8, 2.05)); R("J_p1", 1.9, 1.9, (.97, .95, .88), (0, 0, 0), .06, pp); T("J_p2", "PROJECT PIGEON", (0, -.03, .7), .2, (.2, .2, .28), pp, False); bomb("J_p3", (0, -.04, -.62), .3, 0, pp); st = EM("J_st", (0, -.12, -.1), pp); st.rotation_euler = (0, .22, 0); R("J_s1", 1.95, .5, (.88, .15, .15), (0, 0, 0), .03, st); T("J_s2", "CANCELLED", (0, -.03, -.01), .32, (1, 1, 1), st, False); show(st, 1084, None, 1, 3); _wave_mod(pp, "rotation_euler", 1, .05, 14)
pJ = Pig("J_p", (X + .3, -.7, 0), 0, 1.0, -1, (.9, .25, .22)); pJ.ex("ok", 1078); pJ.ex("shock", 1086); pJ.hop(1086, .3); pJ.ex("sad", 1108); pJ.go(1112, 1166, (X + .3, -.7, 0), (X - 1.5, -.7, 0))
for k in range(18): d_ = S(f"J_r{k}", [(0, 0), (-.05, -.3)], .022, (.65, .75, .9), (0, 0, 0)); x_ = X - 2 + (k * .73) % 4; keys(d_, "location", [(1090 + (k * 5) % 11 + j * 11 + q, (x_, -.9, 4.0 - 4.2 * q / 10)) for j in range(7) for q in (0, 10)])
V("J_t1", "CANCELLED!", 1084, 1112, .48, (1, .35, .28), y=.47); V("J_t2", "0 MISSIONS", 1136, 1168, .46, (1, 1, 1), y=.47)

# ===== K: altı yıl sonra (X=600) =====
X = 600
lab("K_", X, (.55, .42, .36), (.5, .38, .32)); table("K_tb", X - .55, -.3, .8, 1.5); pK = Pig("K_p", (X - .85, -.45, .87), 0, 1.05, 1, None); pK.ex("sad", 1162); pK.hops(1172, 1230, 14, .06); pK.ex("shock", 1234); pK.hops(1238, 1268, 8, .14); pK.ex("angry", 1270); [pK.peck(f, .55) for f in (1278, 1288, 1298, 1307)]
sK = sci("K_s", (X + 1.25, .5, 0), 0, "neutral", 1162); sK.arms("hips", 1163); _bb(sK, _poly("K_bd", [(-.2, .02), (.2, .02), (.14, -.2), (0, -.28), (-.14, -.2)], (.9, .9, .9), .02), (0, -.08, H - .2)); hops(sK, 1174, 1216, 12, .1); sK.arm("R", "up", 1219); hops(sK, 1224, 1276, 12, .1); ex(sK, "shock", 1279); sK.arms("up", 1280); hops(sK, 1282, 1313, 8, .24)
c2 = EM("K_cd", (X + .2, -.4, 1.7)); R("K_c1", 1.0, .82, (.98, .97, .92), (0, 0, 0), .05, c2); ship("K_c2", (0, -.03, -.05), .34, c2); cross("K_c3", (0, -.05, 0), .24, (.95, .2, .2), c2); show(c2, 1221); _wave_mod(c2, "rotation_euler", 1, .06, 12); sparkles("K_sp", (X + .2, .6, 2.7), 1.0, 12, 1280, 1313, seed=4, size=.1); cl = EM("K_ck", (X + .55, 1.5, 2.75)); C("K_k1", .42, (.97, .96, .92), (0, 0, 0), 1, 1, .055, cl); hn = S("K_k2", [(0, 0), (0, .3)], .05, (.15, .15, .2), (0, -.04, 0), cl); linear(hn, "rotation_euler", 1, .5); show(cl, 1166, 1222)
V("K_t1", "6 YEARS LATER", 1174, 1216, .4, y=.47); V("K_t2", "THE TARGET?", 1236, 1268, .42, y=.47); V("K_t3", "REMEMBERED!", 1278, 1313, .42, (.5, 1, .55), y=.47)

# ===== L: soru (X=660) =====
X = 660
sky("L_", X, (.42, .72, .95)); streak("L_", X, 1310, END); bL = bomb("L_b", (X, .3, -1.25), 1.1); _wave_mod(bL, "rotation_euler", 1, .05, 13); pL = Pig("L_p", (0, -.3, 2.2), 0, 1.0, 1, (.9, .25, .22), bL); R("L_sd", .8, .16, (.6, .4, .26), (0, -.28, 2.16), .035, bL); pL.ex("sly", 1308); pL.hops(1318, 1342, 9, .1); pL.ex("shock", 1344); pL.ex("sly", 1370); pL.hops(1346, END - 8, 9, .16); qmark("L_q", (X + 1.0, -.5, 2.3), 1372, .5)
V("L_t1", "TRUST HIM?", 1342, None, .48, (1, .9, .3), y=.47); V("L_t2", "A STRANGE TRUE\nSTORY EVERY DAY", 1346, None, .17, (1, 1, 1), y=.36)

SHOTS = [
    sh(1, 60, 0, (.3, -5.8, 1.6), (0, -5.0, 1.8), (0, .3, 1.75), (0, .3, 1.7)), sh(61, 117, 0, (-.5, -3.9, 1.5), (.1, -3.5, 1.6), (0, .2, 1.55)), sh(118, 153, 0, (.6, -5.4, 1.5), (0, -5.6, 1.8), (0, .3, 1.75)), sh(154, 194, 0, (-.4, -3.8, 1.5), (.1, -3.1, 1.6), (.05, .2, 1.65)),
    sh(195, 252, 60, (.8, -5.4, 1.4), (0, -5.2, 1.9), (0, .8, 1.2)), sh(253, 311, 60, (-.8, -5.0, 1.2), (.1, -5.6, 1.9), (0, .6, 1.15)),
    sh(312, 366, 120, (-.6, -5.2, 1.4), (.1, -5.0, 1.8), (0, .1, 1.45)), sh(367, 414, 120, (.5, -4.2, 1.3), (0, -4.0, 1.6), (-.15, -.2, 1.5)), sh(415, 457, 120, (-.5, -4.6, 1.4), (0, -4.0, 1.6), (-.1, -.1, 1.45)),
    sh(458, 505, 180, (.6, -5.0, 1.3), (0, -4.6, 1.6), (0, 0, 1.45)), sh(506, 540, 180, (-.5, -4.6, 1.4), (.1, -4.3, 1.7), (.05, 0, 1.5)), sh(541, 581, 840, (.4, -5.6, 1.5), (0, -5.4, 1.9), (0, 0, 1.75)),
    sh(582, 625, 300, (-.6, -5.0, .9), (.1, -4.8, 1.3), (0, 0, 1.15)), sh(626, 670, 300, (.6, -5.2, 1.1), (0, -4.9, 1.5), (0, 0, 1.3)),
    sh(671, 750, 360, (-.7, -5.2, 1.1), (.1, -4.8, 1.6), (0, .1, 1.4)), sh(751, 792, 360, (.5, -4.2, 1.2), (0, -3.9, 1.6), (0, 0, 1.45)),
    sh(793, 846, 420, (-.7, -5.4, 1.3), (.1, -5.2, 1.7), (0, .1, 1.5)), sh(847, 902, 420, (.5, -4.8, 1.4), (0, -4.6, 1.7), (.05, 0, 1.6)), sh(903, 963, 420, (-.5, -5.0, 1.4), (.1, -4.4, 1.7), (.05, 0, 1.6)),
    sh(964, 991, 480, (.6, -5.4, 1.1), (0, -5.2, 1.6), (0, .2, 1.45)), sh(992, 1023, 480, (0, -4.6, 1.3), (0, -4.3, 1.4), (0, .2, 1.3)), sh(1024, 1082, 480, (-.6, -5.4, 1.4), (.1, -5.2, 1.8), (0, .2, 1.6)),
    sh(1083, 1118, 540, (.4, -4.8, 1.4), (0, -4.5, 1.7), (0, .2, 1.6)), sh(1119, 1167, 540, (-.6, -5.2, 1.1), (-.2, -4.9, 1.4), (-.15, 0, 1.4)),
    sh(1168, 1220, 600, (.6, -5.2, 1.3), (0, -4.9, 1.7), (.05, .1, 1.5)), sh(1221, 1272, 600, (-.5, -4.6, 1.4), (.1, -4.3, 1.7), (0, 0, 1.5)), sh(1273, 1312, 600, (.5, -4.6, 1.4), (0, -4.8, 1.7), (0, 0, 1.55)),
    sh(1313, 1341, 660, (-.4, -4.0, 1.5), (.1, -3.8, 1.7), (0, 0, 1.7)), sh(1342, END, 660, (.4, -5.0, 1.4), (0, -5.0, 1.8), (0, 0, 1.75)),
]
SHOTS = amp_shots(split_shots(SHOTS, 45), .9, 1.2)
finalize(SHOTS, D + r"\pigeon\ts2_pigeon.blend", shake=.012)
ncull = cull(SHOTS); bpy.ops.wm.save_as_mainfile(filepath=D + r"\pigeon\ts2_pigeon.blend")
result = {"cull": ncull, "objects": len(bpy.data.objects), "shots": len(SHOTS)}
