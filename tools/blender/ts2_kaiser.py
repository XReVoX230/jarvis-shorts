# TRUE STORIES 2D — "Why Nobody Knew He Couldnt Play Football" (Goal Lore). Orijinal çizim; arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1298
os.makedirs(D + r"\kaiser", exist_ok=True)
for f_ in ("ts2_story.py", "ts2_plus.py", "ts2_football.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())
for k_, c_ in dict(bar=(0.9, 0.2, 0.24), gre=(0.2, 0.45, 0.9), kb=(0.98, 0.8, 0.2), kg=(0.2, 0.75, 0.5), suit=(0.25, 0.28, 0.42), refb=(0.14, 0.14, 0.18), fa=(0.95, 0.6, 0.2), fb=(0.3, 0.65, 0.6), fc=(0.7, 0.45, 0.8)).items(): OUTFITS[k_] = dict(shirt=c_, hat=None, hatc=None, belt=None)
G1, G2_ = (0.38, 0.72, 0.36), (0.32, 0.64, 0.32); CR = [(0.9, 0.2, 0.24), (0.98, 0.8, 0.2), (0.2, 0.45, 0.9), (0.95, 0.95, 0.95), (0.95, 0.55, 0.65), (0.3, 0.65, 0.6)]
BL = dict(rgb=(0.98, 0.98, 0.98), patch=(0.12, 0.12, 0.16)); GOLD = dict(rgb=(1, 0.82, 0.2), patch=(0.75, 0.5, 0.08))
def pl(n, loc, o, sk=2, hr=2, num=None):
    t = V2(n, loc, o, "foot", skin=sk, hair=hr)
    if num: _bb(t, bpy.data.objects[T(n + "_no", str(num), (0, 0, 0), 0.17, (1, 1, 1), None, False).name], (0, -0.02, 0.8))
    return t
def hero(n, loc):   # "sen": sarı bantlı defans
    t = pl(n, loc, "bar", 2, 2, 5); b = _bb(t, _stroke(n + "_band", [(-0.33, H + 0.15), (-0.12, H + 0.185), (0.12, H + 0.185), (0.33, H + 0.15)], 0.035, (1, 0.82, 0.15)), (0, -0.05, 0)); return t
def palm(n, X, y, s=1.0, lean=0.4):
    g = EM(n, (X, y, 0)); g.scale = (s,) * 3; S(n + "_t", [(0, 0), (lean * .3, 1.6), (lean, 3.2)], 0.17, (0.62, 0.45, 0.28), (0, 0, 0), g); h = EM(n + "_h", (lean, -0.02, 3.2), g)
    for k in range(7): a = math.radians(-20 + k * 37); PL(f"{n}_l{k}", [(0, 0), (0.6 * math.cos(a), 0.6 * math.sin(a) + .18), (1.35 * math.cos(a), 1.2 * math.sin(a) - .12), (0.6 * math.cos(a), 0.6 * math.sin(a) - .1)], (0.2, 0.62 + .04 * (k % 2), 0.32), (0, -k * .004, 0), 0.03, h)
    _wave_mod(h, "rotation_euler", 1, 0.08, 34, X); return g
def tstand(p, X, seed=3):
    R(p + "sky", 90, 40, (0.42, 0.76, 0.98), (X, 20, 9)); C(p + "sun", 1.3, (1, 0.93, 0.55), (X + 5, 19.8, 11), 1, 1, 0)
    for k in range(4): c = C(f"{p}cl{k}", 0.9, (1, 1, 1), (X - 8 + k * 5, 19.5, 9 + (k % 2) * 1.6), 2.2, 0.6, 0); _wave_mod(c, "location", 0, 0.8, 90, k)
    for k, x in enumerate((-8.5, -4.6, 4.4, 8.8)): palm(f"{p}pm{k}", X + x, 11, 2.0, 0.5 * (-1) ** k)
    R(p + "st", 44, 3.3, (0.75, 0.68, 0.6), (X, 8.6, 1.5), 0.02); crowd(p + "cr", X, 7.0, -11, 11, 5, 0.95, seed, 0.44, CR); R(p + "wall", 44, 0.8, (0.98, 0.95, 0.88), (X, 6.9, 0.4), 0.03)
    for k in range(-5, 6): R(f"{p}ad{k}", 3.4, 0.56, ((0.95, 0.4, 0.35), (0.98, 0.78, 0.25), (0.25, 0.6, 0.9))[k % 3], (X + k * 3.7, 6.85, 0.42), 0.02)
def scoreb(n, loc, states, s=1.0, a="HOME", b="AWAY", parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; R(n + "_b", 2.5, 1.15, (0.1, 0.12, 0.2), (0, 0, 0), 0.05, g); R(n + "_i", 2.34, 0.99, (0.16, 0.19, 0.3), (0, -0.006, 0), 0, g)
    T(n + "_a", a, (-0.62, -0.02, 0.3), 0.2, (0.5, 0.72, 1), g, False); T(n + "_c", b, (0.62, -0.02, 0.3), 0.2, (1, 0.5, 0.5), g, False)
    for i, (f0, f1, tx, c) in enumerate(states): o = T(f"{n}_s{i}", tx, (0, -0.03, -0.14), 0.56, c, g, False); show(o, f0, f1, 1.0, 4)
    return g
def pitch(p, X): floor(p + "pt", X - 22, X + 22, -14, 7, 1, 14, G1, G2_)
def kick(b, f, p0, p1, p2, d=9): keys(b, "location", [(f, p0), (f + d // 2, p1), (f + d, p2)])

def kleg(t, f, d=1):   # şut: geri al, vur, indir
    t._leg("R", (0.1, 0.27), (0.12, 0.03), f - 12); t._leg("R", (0.2, 0.34), (-0.05, 0.22), f - 5); t._leg("R", (0.24, 0.42), (0.42, 0.4), f); t._leg("R", (0.1, 0.27), (0.12, 0.03), f + 9)
def trophy(n, loc, s=1.0, parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; PL(n + "c", [(-0.3, 0.4), (0.3, 0.4), (0.17, -0.1), (-0.17, -0.1)], (1, 0.82, 0.2), (0, 0, 0), 0.035, g); R(n + "s", 0.09, 0.2, (0.9, 0.7, 0.15), (0, 0.004, -0.18), 0.02, g); R(n + "b", 0.38, 0.12, (0.5, 0.32, 0.2), (0, 0, -0.32), 0.025, g)
    for sx in (-1, 1): S(f"{n}h{sx}", [(sx * .27, .32), (sx * .46, .22), (sx * .2, .02)], 0.045, (1, 0.82, 0.2), (0, 0.003, 0), g)
    return g
def referee(n, loc):
    t = pl(n, loc, "refb", 2, 2); w = EM(n + "_w", (0.0, -0.05, 0.93), t.bb); C(n + "_wb", 0.055, (0.98, 0.8, 0.2), (0, 0, 0), 1, 1, 0.012, w); return t
def counter(n, loc, vals, size, rgb, parent=None):   # hızlı sayaç
    for i, (f0, f1, tx) in enumerate(vals): o = T(f"{n}{i}", tx, loc, size, rgb, parent, False); span(o, f0, f1)

OUTFITS["zai"] = dict(shirt=(.12, .62, .32), hat=None, hatc=None, belt=None); OUTFITS["zgk"] = dict(shirt=(.2, .45, .85), hat=None, hatc=None, belt=None); OUTFITS["bra"] = dict(shirt=(1, .84, .16), hat=None, hatc=None, belt=None); OUTFITS["pres"] = dict(shirt=(.3, .3, .36), hat=None, hatc=None, belt=(.8, .65, .2))
def hero(n, loc): t = pl(n, loc, "zai", 3, 0, 2); _bb(t, _stroke(n + "_band", [(-.33, H + .15), (-.12, H + .185), (.12, H + .185), (.33, H + .15)], .035, (1, .82, .15)), (0, -.05, 0)); return t
def zai(n, loc, k=0): return pl(n, loc, "zai", 3 if k % 2 else 2, k % 2, 4 + k)
def bra(n, loc, k=0): return pl(n, loc, "bra", (2, 0, 3)[k % 3], (0, 1, 2)[k % 3], 10 + k)
def hops(t, a, b, st, h): [t.hop(f, h) for f in range(a, b, st)]
def guard(n, loc, k=0):
    t = V2(n, loc, "suit", "coat", None, skin=3 if k % 2 else 2, hair=0)
    for sx in (-1, 1): _bb(t, _poly(f"{n}_g{sx}", [(-.1, .06), (.1, .06), (.08, -.07), (-.08, -.07)], (.05, .05, .07), .012), (sx * .12, -.07, H + .03))
    _bb(t, _stroke(n + "_gb", [(-.05, 0), (.05, 0)], .02, (.05, .05, .07)), (0, -.075, H + .05)); return t
def home(n, loc, s=1.0, parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; R(n + "b", 1.5, 1.05, (.96, .84, .62), (0, 0, .52), .045, g); PL(n + "r", [(-.95, 0), (.95, 0), (0, .75)], (.85, .33, .26), (0, -.01, 1.05), .045, g); R(n + "d", .32, .6, (.5, .3, .18), (-.3, -.02, .3), .025, g); R(n + "w", .36, .34, (.55, .8, .95), (.36, -.02, .62), .03, g); return g
def car(n, loc, s=1.0):
    g = EM(n, loc); g.scale = (s,) * 3; PL(n + "b", [(-1.0, .22), (-.95, .55), (-.55, .65), (-.35, 1.0), (.35, 1.0), (.6, .65), (.98, .52), (1.0, .22)], (.25, .7, .38), (0, 0, 0), .045, g); PL(n + "w", [(-.42, .66), (-.27, .9), (.27, .9), (.45, .66)], (.7, .9, .98), (0, -.01, 0), .025, g)
    for sx in (-1, 1): C(f"{n}t{sx}", .22, (.12, .12, .14), (sx * .58, -.02, .22), 1, 1, .02, g); C(f"{n}u{sx}", .09, (.8, .8, .85), (sx * .58, -.03, .22), 1, 1, 0, g)
    return g
V = stext

def hit(n, loc, f, s=1.0):      # vuruş yıldızı
    g = EM(n, loc); [PL(f"{n}{k}", [((r1 if a % 2 else r0) * math.cos(a * math.pi / 9), (r1 if a % 2 else r0) * math.sin(a * math.pi / 9)) for a in range(18)], c, (0, -.01 * k, 0), .03 * (k == 0), g) for k, (r0, r1, c) in enumerate(((.62, .32, (1, .82, .15)), (.36, .2, (1, 1, .9))))]
    return show(g, f, f + 8, s, 2)
OUTFITS["kai"] = dict(shirt=(.96, .5, .14), hat=None, hatc=None, belt=None); OUTFITS["opp"] = dict(shirt=(.5, .32, .78), hat=None, hatc=None, belt=None)
def kai(n, loc, sun=False):      # "sen": turuncu forma, beyaz bant, altın kolye
    t = pl(n, loc, "kai", 2, 2, 9); _bb(t, _stroke(n + "_band", [(-.33, H + .15), (-.12, H + .185), (.12, H + .185), (.33, H + .15)], .04, (1, 1, 1)), (0, -.05, 0)); _bb(t, _stroke(n + "_ch", [(-.14, .98), (0, .86), (.14, .98)], .025, (1, .84, .2)), (0, -.03, 0)); return t
def mate(n, loc, k=0): return pl(n, loc, "kai", (0, 3, 1)[k % 3], (0, 1, 1)[k % 3], 4 + k)
def boss(n, loc):      # kulübün patronu: fötr şapka, gözlük
    t = V2(n, loc, "suit", "coat", None, skin=1, hair=0, scale=1.12); DK = (.1, .1, .14)
    for sx in (-1, 1): _bb(t, _poly(f"{n}_g{sx}", [(-.1, .06), (.1, .06), (.08, -.07), (-.08, -.07)], DK, .012), (sx * .12, -.07, H + .03))
    _bb(t, _stroke(n + "_gb", [(-.05, 0), (.05, 0)], .02, DK), (0, -.075, H + .05)); _bb(t, _poly(n + "_h1", [(-.27, 0), (.27, 0), (.22, .27), (.06, .23), (-.06, .23), (-.22, .27)], (.2, .2, .27), .02), (0, -.06, H + .2)); _bb(t, _poly(n + "_h2", [(-.47, .03), (.47, .03), (.4, -.05), (-.4, -.05)], (.16, .16, .22), .02), (0, -.07, H + .2)); _bb(t, _stroke(n + "_h3", [(-.25, 0), (.25, 0)], .05, (.85, .2, .2)), (0, -.075, H + .26)); return t
def tee(n, loc, rgb, s=1.0, parent=None): g = EM(n, loc, parent); g.scale = (s,) * 3; PL(n + "t", [(-.2, -.3), (.2, -.3), (.2, .08), (.36, 0), (.44, .16), (.2, .32), (.08, .27), (-.08, .27), (-.2, .32), (-.44, .16), (-.36, 0), (-.2, .08)], rgb, (0, 0, 0), .03, g); return g
def toyphone(n, loc, s=1.0):      # renkli oyuncak telefon
    g = EM(n, loc); g.scale = (s,) * 3; R(n + "b", .62, 1.15, (.98, .36, .5), (0, 0, 0), .05, g); R(n + "a", .12, .42, (.3, .75, .95), (.2, .01, .75), .035, g); R(n + "s", .44, .26, (.7, .95, .75), (0, -.02, .34), .025, g)
    for k in range(9): C(f"{n}k{k}", .065, ((1, .85, .2), (.35, .8, .45), (.35, .6, .98))[k % 3], (-.17 + .17 * (k % 3), -.02, .06 - .17 * (k // 3)), 1, 1, .012, g)
    return g
def pivot(t):      # tüm gövdeyi (bb altını) döndürebilmek için ara eksen
    if not hasattr(t, "pv"):
        ch = list(t.bb.children); t.pv = EM(t.root.name + "_pv", (0, 0, 0), t.bb)
        for c in ch: c.parent = t.pv
    return t.pv
def fallover(t, f, x, y, d=1): keys(t.root, "location", [(f - 1, (x, y, 0)), (f + 4, (x, y, .35)), (f + 7, (x, y, .3))]); keys(pivot(t), "rotation_euler", [(f - 1, (0, 0, 0)), (f + 6, (0, 1.45 * d, 0)), (f + 9, (0, 1.32 * d, 0))])
def bubble(n, loc, w, h, tx, size, rgb, f0, f1, d=1): g = EM(n, loc); R(n + "b", w, h, (1, 1, 1), (0, 0, 0), .05, g); PL(n + "p", [(-.12, 0), (.12, 0), (-.1 * d, -.3)], (1, 1, 1), (-.25 * d, -.01, -h / 2 + .02), 0, g); T(n + "t", tx, (0, -.03, -.03), size, rgb, g, False); show(g, f0, f1); return g
def sweat(n, X, f0, f1):
    for k in range(6): o = PL(f"{n}{k}", [(-.05, 0), (0, .13), (.05, 0), (0, -.06)], (.55, .85, 1), (0, 0, 0), .012); sx = (-1) ** k; keys(o, "location", [(f0 + k * 3 + j * 18 + q, (X + sx * (.3 + .35 * q / 17), -.5, 1.75 + .3 * math.sin(q / 17 * 3.14) - .5 * q / 17)) for j in range((f1 - f0) // 18) for q in (0, 6, 17)]); show(o, f0 + k * 3, f1)

# ===== A: 10 kulüp, sıfır futbol (X=0) =====
X = 0
tstand("A_", X); pitch("A_", X); goal("A_g", X - .2, 3.0)
S("A_rp", [(-3.2, 3.2), (-1.5, 3.02), (0, 2.96), (1.5, 3.02), (3.2, 3.2)], .035, (.95, .95, .95), (X, 1.0, 0)); TC = [(.9, .2, .24), (.98, .8, .2), (.2, .45, .9), (.96, .96, .96), (.2, .62, .36), (.5, .32, .78), (.12, .13, .18), (.95, .55, .65), (.3, .72, .75), (.96, .5, .14)]
for k in range(10): q_ = tee(f"A_te{k}", (X + (-1.6 + (k % 5) * .8), .95 - .02 * (k // 5), 2.72 - .56 * (k // 5)), TC[k], .82); _wave_mod(q_, "rotation_euler", 1, .12, 9 + k % 3, k); keys(q_, "location", [(124 + k, q_.location[:]), (134 + k, (q_.location[0], .95, -1.2))])
hA = kai("A_h", (X - .5, -.45, 0)); ex(hA, "shock", 1, False); hA.arms("up", -6); hops(hA, 1, 46, 9, .24)
ball = make_ball("A_b", (X + .55, -.8, .19), 1.15, **BL); spin(ball, .3); keys(ball, "location", [(-3, (X + 1.0, -.8, .19)), (22, (X + .15, -.8, .19)), (44, (X + .6, -.8, .19)), (62, (X + .1, -.8, .19)), (74, (X + .1, -.8, .19)), (88, (X + .75, -.8, .19)), (100, (X + .25, -.85, .19))])
ex(hA, "smug", 50); hA.arms("hips", 50); kleg(hA, 71); ex(hA, "shock", 74); hA.arms("up", 73); keys(hA.root, "location", [(71, (X - .5, -.45, 0))]); fallover(hA, 76, X + .45, -.45, -1); keys(hA.pv, "rotation_euler", [(96, (0, -1.32, 0)), (102, (0, 0, 0))]); keys(hA.root, "location", [(96, (X + .45, -.45, .3)), (102, (X - .55, -.45, 0))])
hA.arms("shrug", 104); hops(hA, 104, 150, 9, .16); ex(hA, "sad", 126); ex(hA, "smug", 153); hA.arm("R", "up", 158); hops(hA, 154, 195, 10, .16)
for k in range(3): t = mate(f"A_m{k}", (X + (-1.75, 1.25, 1.85)[k], (.3, .25, -.05)[k], 0), k); ex(t, "happy", 1, False); t.arms("up", -6); hops(t, 3 + k * 4, 72, 11, .15); ex(t, "neutral", 78 + k * 2); t.arms("hips", 78 + k * 2); hops(t, 84 + k * 4, 195, 14, .08); ex(t, "smug", 150 + k * 3)
dg = EM("A_dg", (X + .25, -.95, .95)); PL("A_d1", [(-.34, -.26), (.34, -.26), (0, .34)], (1, .82, .15), (0, 0, 0), .05, dg); T("A_d2", "!", (0, -.03, -.03), .4, (.1, .1, .14), dg, False); show(dg, 98, 150); _wave_mod(dg, "location", 2, .06, 7); qmark("A_q", (X + .45, -.8, 2.05), 153, .5, f_off=195)
V("A_t1", "10 CLUBS!", -12, 48, .5, (1, .85, .2), y=.47); V("A_t2", "CAN'T PLAY!", 58, 92, .46, (1, .35, .28), y=.47); V("A_t3", "DON'T TOUCH IT", 98, 122, .38, y=.47); V("A_t4", "LOSE IT ALL", 126, 151, .44, (1, .35, .28), y=.47); V("A_t5", "NOBODY KNOWS", 162, 195, .38, y=.47)

# ===== B: ilk antrenman (X=60) =====
X = 60
R("B_sk", 60, 30, (.5, .82, .96), (X, 14, 8)); [palm(f"B_p{k}", X + (-3.2, 2.9)[k], 9, 1.6, .4 * (-1) ** k) for k in range(2)]; pitch("B_", X); [PL(f"B_c{k}", [(-.16, 0), (.16, 0), (.03, .4), (-.03, .4)], (1, .5, .12), (X - 1.7 + k * .85, 1.0, 0), .03) for k in range(5)]
hB = kai("B_h", (X - 1.5, -.4, 0)); ex(hB, "smug", 190, False); hB.arms("hips", 191); hops(hB, 197, 218, 9, .14); ex(hB, "angry", 220); hB.walk(221, 256, 1.45, 0, 5); ex(hB, "shock", 260); hB.arms("up", 261); hB.hop(261, .3); ex(hB, "sad", 270); hB.arms("shrug", 271); hB.hop(273, .12); keys(hB.root, "location", [(276, (X - .05, -.4, 0))]); fallover(hB, 282, X - .7, -.4, 1); hit("B_ht", (X + .2, -.9, .45), 260, .5)
for k in range(3): t = mate(f"B_m{k}", (X + (-.9, .75, 1.55)[k], (1.5, 1.4, 1.1)[k], 0), k); ex(t, "neutral", 190, False); t.arms("hips", 191); hops(t, 196 + k * 3, 260, 9, .14); ex(t, "shock", 262 + k * 2); t.arms("up", 263 + k * 2); hops(t, 285 + k * 4, 334, 11, .14); ex(t, "sad", 296)
tl = EM("B_tl", (X, .6, 2.45)); R("B_t0", 2.3, .72, (.97, .96, .92), (0, 0, 0), .055, tl); T("B_tx", "INJURED", (-.35, -.03, -.02), .3, (.85, .16, .16), tl, False); show(tl, 286); counter("B_n", (.78, -.03, -.02), [(286 + i * 6, 292 + i * 6 if i < 6 else 334, f"x{i + 1}") for i in range(7)], .34, (.15, .15, .2), tl)
V("B_t1", "FIRST DAY", 204, 232, .44, y=.47); V("B_t2", "OWWW!", 261, 284, .56, (1, .35, .28), y=.47); V("B_t3", "EVERY TIME", 298, 333, .44, (1, .85, .2), y=.47)

# ===== C: oyuncak telefon (X=120) =====
X = 120
R("C_bg", 40, 30, (.3, .55, .62), (X, 5, 5)); floor("C_fl", X - 12, X + 12, -9, 5, 14, 8, (.78, .74, .68), (.72, .68, .62)); [R(f"C_lk{k}", 1.0, 2.6, ((.95, .6, .3), (.9, .54, .26))[k % 2], (X + k * 1.04, 4.6, 1.35), .035) for k in range(-4, 5)]
hC = kai("C_h", (X - .45, -.2, 0)); ex(hC, "neutral", 328, False); hC.arms("hips", 330); ph = toyphone("C_ph", (X + .15, -.5, 1.42), .62); _wave_mod(ph, "rotation_euler", 1, .16, 4); ex(hC, "smug", 343); hC.arm("L", "up", 342); hops(hC, 338, 412, 10, .14); ex(hC, "happy", 392)
for k in range(3): a_ = S(f"C_rg{k}", [(.3 * math.cos(b), .45 * math.sin(b)) for b in (-.7, -.35, 0, .35, .7)], .05, (1, .9, .35), (X + .35 + .2 * k, -.5, 1.5)); [show(a_, f, f + 6, 1, 2) for f in ()]; show(a_, 344 + k * 3, 374)
bubble("C_bb", (X + .75, .3, 2.5), 1.7, .62, "EUROPE?", .32, (.15, .3, .7), 391, 413)
for k in range(2): t = mate(f"C_m{k}", (X + (-1.6, 1.45)[k], .5, 0), k); ex(t, "neutral", 328, False); t.arms("hips", 330); hops(t, 336 + k * 5, 412, 13, .08); ex(t, "shock", 384 + k * 4); t.arms("up", 385 + k * 4)
X = 660
R("Q_bg", 40, 30, (1, .82, .25), (X, 5, 5)); rays("Q_ry", (X, 4.9, 1.7), 14, 16, (1, .72, .2), 1, None, .06); p2 = toyphone("Q_ph", (X + .1, 0, 1.55), 1.55); _wave_mod(p2, "rotation_euler", 1, .2, 6); hQ = kai("Q_h", (X - 1.05, .5, 0)); ex(hQ, "smug", 410, False); hQ.arms("shrug", 411); hops(hQ, 414, 461, 9, .2); ex(hQ, "happy", 434); [show(T(f"Q_b{k}", "BEEP!", (X + (.95, 1.1, -.9)[k], -.3, (2.35, .9, 2.6)[k]), .26, (.2, .3, .8)), 420 + k * 9) for k in range(3)]
V("C_t1", "RING RING!", 351, 376, .42, (1, .9, .35), y=.47); V("C_t2", "BIG CLUBS", 380, 411, .44, y=.47); V("Q_t1", "IT'S A TOY!", 430, 460, .46, (1, .35, .28), y=.47)

# ===== D: Brezilya, Kaiser (X=180) =====
X = 180
R("D_bg", 40, 30, (.98, .55, .32), (X, 12, 5)); C("D_sn", 1.9, (1, .88, .5), (X, 11.8, 3.4), 1, 1, .05); rays("D_ry", (X, 11.9, 3.4), 16, 20, (1, .64, .38), 1, None, .025); [C(f"D_hl{k}", 2.2, (.36, .3, .5), (X - 4.6 + k * 3.1, 11 - .1 * k, .1), (.8, 1.2, .7, 1.1)[k], 1.1, .05) for k in range(4)]; [palm(f"D_p{k}", X + (-2.8, 2.5)[k], 5, 1.3, .4 * (-1) ** k) for k in range(2)]; floor("D_fl", X - 14, X + 14, -9, 9, 16, 8, (.95, .84, .6), (.9, .78, .54))
hD = kai("D_h", (X, -.3, 0)); ex(hD, "smug", 455, False); hD.arms("hips", 456); hops(hD, 463, 575, 11, .16); ex(hD, "happy", 499); hD.arms("up", 500); ex(hD, "smug", 540); hD.arms("hips", 542)
for k in range(4): t = V2(f"D_f{k}", (X + (-1.75, -1.0, 1.0, 1.75)[k], (.1, .6, .6, .1)[k], 0), ("fa", "fb", "fc", "gre")[k], None, None, skin=k % 4, hair=k % 3, scale=.95); ex(t, "neutral", 455, False); t.arms("hips", 456); hops(t, 462 + k * 3, 496, 10, .12); ex(t, "happy", 498 + k); t.arms("up", 499 + k); hops(t, 502 + k * 3, 575, 8, .24)
cr_ = PL("D_cr", [(-.32, 0), (.32, 0), (.38, .36), (.17, .17), (0, .42), (-.17, .17), (-.38, .36)], (1, .84, .2), (X, -.42, 1.72), .035); show(cr_, 505); _wave_mod(cr_, "location", 2, .06, 9); sparkles("D_sp", (X, 1.2, 2.7), 1.2, 16, 505, 575, seed=5, size=.1); confetti("D_cf", X, 4.4, 4.2, 512, 575, 50, 5)
V("D_t1", "BRAZIL, 1980s", 470, 496, .4, y=.47); V("D_t2", "KAISER!", 499, 574, .56, (1, .85, .2), y=.47)

# ===== E: 0-2 ve gangster (X=240) =====
X = 240
tstand("E_", X, 5); pitch("E_", X); sE = scoreb("E_sb", (X, 1.6, 2.75), [(570, 604, "0 - 1", (1, .85, .2)), (605, None, "0 - 2", (1, .4, .3))], 1.0); pulse(sE, .05, 9)
hE = kai("E_h", (X - .7, -.35, 0)); ex(hE, "smug", 570, False); hE.arms("hips", 571); hops(hE, 577, 604, 9, .1); ex(hE, "shock", 607); hE.arms("up", 608); hops(hE, 608, 640, 8, .18); ex(hE, "neutral", 644); hE.arms("shrug", 645); hops(hE, 648, 680, 12, .1); ex(hE, "shock", 684); hE.arms("up", 685); hops(hE, 686, 717, 7, .28)
for k in range(2): t = mate(f"E_m{k}", (X + (-1.75, -1.3)[k], (.2, .7)[k], 0), k); ex(t, "sad", 570, False); t.arms("shrug", 571); hops(t, 578 + k * 4, 717, 12, .1)
bE = boss("E_b", (X + 3.0, -.3, 0)); ex(bE, "angry", 570, False); bE.arms("hips", 571); bE.walk(632, 658, -2.15, 0, 4); hops(bE, 662, 680, 9, .1); bE.arm("L", "point", 681); bE.arm("R", "point", 681); bE.hop(683, .24); hops(bE, 692, 717, 8, .16)
V("E_t1", "LOSING!", 604, 632, .5, (1, .35, .28), y=.47); V("E_t2", "GANGSTER", 657, 680, .48, y=.47); V("E_t3", "YOU'RE ON!", 684, 716, .46, (1, .35, .28), y=.47)

# ===== F: ısınma, saniyeler kaldı (X=300) =====
X = 300
tstand("F_", X, 11); pitch("F_", X); R("F_ln", 40, .16, (1, 1, 1), (X, .55, .03), 0).rotation_euler = (0, 0, 0); hF = kai("F_h", (X, -.5, 0)); ex(hF, "shock", 712, False); hF.arms("hips", 713); [hF.arms(("up", "hips")[k % 2], 717 + k * 7) for k in range(13)]; hops(hF, 717, 808, 7, .2); sweat("F_sw", X, 722, 808)
ckw = EM("F_ckw", (X, 1.0, 2.75)); ck = EM("F_ck", (0, 0, 0), ckw); C("F_c1", .62, (.97, .96, .92), (0, 0, 0), 1, 1, .07, ck); show(ckw, 757); pulse(ck, .1, 6); counter("F_n", (0, -.03, -.03), [(757 + i * 9, 766 + i * 9 if i < 5 else 808, str(5 - i)) for i in range(6)], .72, (.88, .15, .15), ck)
for sx in (-1, 1): t = V2(f"F_r{sx}", (X + sx * 1.6, .9, 0), "opp", "foot", skin=2, hair=1); ex(t, "smug", 712, False); t.arms("hips", 713); hops(t, 720 + sx * 3, 808, 11, .12)
V("F_t1", "ALL EYES ON YOU", 727, 756, .34, y=.47); V("F_t2", "THINK! THINK!", 762, 807, .4, (1, .35, .28), y=.47)

# ===== G: taraftara dalış (X=360) =====
X = 360
R("G_sky", 60, 30, (.42, .76, .98), (X, 12, 8)); pitch("G_", X); R("G_sb", 40, 1.2, (.75, .68, .6), (X, 3.4, 2.6), .03); crowd("G_cr", X, 3.0, -5, 5, 3, .95, 8, .44, CR)
for k in range(4): t = V2(f"G_f{k}", (X + (.05, .7, 1.35, 1.95)[k], (.75, .55, .75, .55)[k], .25), ("fc", "fb", "fa", "fc")[k], None, None, skin=(1, 3, 0, 2)[k], hair=k % 3); ex(t, "angry", 803, False); t.arms("up", 804); hops(t, 808 + k * 2, 895, 7, .2)
[S(f"G_fn{k}", [(-6, 0), (6, 0)], .05, (.75, .78, .82), (X + 1, .2, .35 + .32 * k)) for k in range(3)]; [S(f"G_fp{k}", [(0, 0), (0, 1.05)], .06, (.65, .68, .74), (X - 1.0 + k * .8, .19, 0)) for k in range(5)]
hG = kai("G_h", (X - 2.0, -.45, 0)); ex(hG, "angry", 803, False); hG.walk(808, 842, 1.7, 0, 6); hG.arms("up", 846); hG.hop(847, .6); ex(hG, "shock", 858); hops(hG, 860, 895, 6, .3)
for k in range(9): c_ = C(f"G_d{k}", .36, ((.96, .94, .88), (.88, .85, .78))[k % 2], (X + .25 + .55 * math.cos(k * .7), -.85 - .01 * k, .75 + .42 * math.sin(k * .7)), 1, 1, .04); show(c_, 862 + k % 3, 895, 1, 3); _wave_mod(c_, "location", 2, .12, 4 + k % 3, k)
[hit(f"G_ht{k}", (X + (.1, .75, -.2, .5)[k], -1.0, (1.4, .8, .7, 1.6)[k]), 863 + k * 7, .5) for k in range(4)]
V("G_t1", "HEY, YOU!", 817, 850, .46, y=.47); V("G_t2", "FIGHT!!", 862, 893, .6, (1, .35, .28), y=.47)

# ===== H: kırmızı kart (X=420) =====
X = 420
R("H_bg", 40, 30, (.2, .52, .34), (X, 5, 5)); rays("H_ry", (X, 4.9, 1.7), 14, 16, (.25, .6, .4), 1, None, .04); floor("H_fl", X - 12, X + 12, -9, 5, 12, 7, G1, G2_)
rH = referee("H_r", (X + .7, 0, 0)); ex(rH, "angry", 890, False); rH.arm("L", "hips", 891); rH.arm("R", "up", 896); rH.hop(897, .3); hops(rH, 906, 974, 10, .14); hH = kai("H_h", (X - .8, 0, 0)); ex(hH, "shock", 890, False); hH.arms("up", 891); hops(hH, 898, 914, 8, .16); ex(hH, "smug", 918); hH.arms("hips", 919); hops(hH, 922, 974, 9, .2); ex(hH, "happy", 942)
yc = R("H_yc", .46, .64, (.92, .14, .16), (X + 1.02, -.3, 2.0), .045); show(yc, 897); _wave_mod(yc, "rotation_euler", 1, .16, 7); S("H_ln", [(0, 0), (0, 0.01)], .01, (1, 1, 1), (X, 1, 0)); None
V("H_t1", "RED CARD!", 897, 916, .5, (1, .3, .28), y=.47); V("H_t2", "NEVER PLAYED!", 924, 973, .4, (.5, 1, .55), y=.47)

# ===== I: patron öfkeli (X=480) =====
X = 480
R("I_bg", 40, 30, (.42, .3, .34), (X, 5, 5)); floor("I_fl", X - 12, X + 12, -9, 5, 14, 8, (.62, .56, .54), (.56, .5, .49)); [R(f"I_lk{k}", 1.0, 2.6, ((.95, .6, .3), (.9, .54, .26))[k % 2], (X + k * 1.04, 4.6, 1.35), .035) for k in range(-4, 5)]
hI = kai("I_h", (X - .8, -.1, 0)); ex(hI, "neutral", 968, False); hI.arms("hips", 969); hops(hI, 976, 1000, 10, .1); ex(hI, "shock", 1002); hI.arms("up", 1003); hops(hI, 1004, 1026, 7, .16); ex(hI, "sad", 1029); hI.arms("shrug", 1030); hops(hI, 1034, 1126, 11, .12); ex(hI, "happy", 1088); hI.arms("up", 1089)
bI = boss("I_b", (X + 2.7, -.1, 0)); ex(bI, "angry", 968, False); bI.arms("hips", 969); bI.walk(976, 1000, -1.9, 0, 4); bI.arms("up", 1004); hops(bI, 1004, 1040, 7, .22); ex(bI, "shock", 1052); bI.arms("shrug", 1053); hops(bI, 1056, 1084, 12, .1); ex(bI, "sad", 1080); ex(bI, "happy", 1096); bI.arms("up", 1097); hops(bI, 1098, 1126, 8, .2)
[show(S(f"I_an{k}", [(.12 * math.cos(b), .12 * math.sin(b)) for b in (.3 + k * 2.1, 1.0 + k * 2.1, 1.7 + k * 2.1)], .05, (1, .3, .25), (X + (.35, 1.3, 1.2)[k], -.4, (2.0, 2.05, 1.6)[k])), 1003 + k * 2, 1044) for k in range(3)]
bubble("I_b1", (X - .55, .4, 2.45), 2.3, .62, "THEY INSULTED YOU", .22, (.85, .15, .15), 1044, 1076, 1); hr = PL("I_hr", [(0, -.42), (.5, .08), (.38, .42), (0, .22), (-.38, .42), (-.5, .08)], (.95, .25, .35), (X, .3, 2.5), .05); show(hr, 1088); [show(PL(f"I_hs{k}", [(0, -.16), (.2, .04), (.14, .18), (0, .1), (-.14, .18), (-.2, .04)], (.98, .45, .55), (X + (-1.1, 1.15, -.75, .8)[k], .2, (2.2, 2.3, 2.85, 2.9)[k]), .025), 1092 + k * 4) for k in range(4)]
V("I_t1", "FURIOUS!", 1004, 1030, .5, (1, .35, .28), y=.47); V("I_t2", "LIKE A FATHER", 1086, 1125, .4, (1, .65, .75), y=.47)

# ===== J: yeni sözleşme (X=540) =====
X = 540
R("J_bg", 40, 30, (.24, .4, .78), (X, 5, 5)); rays("J_ry", (X, 4.9, 1.9), 14, 16, (.3, .47, .86), 1, None, .03); floor("J_fl", X - 12, X + 12, -9, 5, 12, 7, (.3, .34, .56), (.26, .3, .5)); hJ = kai("J_h", (X - .85, 0, 0)); bJ = boss("J_b", (X + .85, 0, 0)); confetti("J_cf", X, 4.4, 4.2, 1158, 1213, 60, 6)
for k, t in enumerate((hJ, bJ)): ex(t, ("smug", "happy")[k], 1120, False); t.arms("hips", 1121); hops(t, 1128 + k * 4, 1158, 10, .12); ex(t, "happy", 1160); t.arms("up", 1161); hops(t, 1162 + k * 3, 1213, 8, .26)
pp = EM("J_pp", (X, .6, 2.55)); R("J_p1", 1.45, 1.75, (.99, .97, .9), (0, 0, 0), .055, pp); T("J_p2", "CONTRACT", (0, -.03, .55), .26, (.2, .2, .3), pp, False); [S(f"J_l{k}", [(-.5, 0), (.5 - .2 * (k == 2), 0)], .04, (.7, .7, .72), (0, -.03, .25 - .2 * k), pp) for k in range(3)]; show(pp, 1140); _wave_mod(pp, "rotation_euler", 1, .07, 11); o = T("J_p3", "SIGNED", (0, -.05, -.5), .32, (.15, .62, .3), pp, False); show(o, 1167)
V("J_t1", "THE STORY GOES", 1128, 1156, .34, y=.47); V("J_t2", "NEW CONTRACT!", 1160, 1212, .38, (.5, 1, .55), y=.47)

# ===== K: soru (X=600) =====
X = 600
R("K_l", 10, 30, (.9, .32, .3), (X - 5, 5, 5)); R("K_r", 10, 30, (.22, .45, .85), (X + 5, 5.01, 5)); S("K_m", [(0, -6), (0, 12)], .08, (1, 1, 1), (X, 4.8, 0)); hK = kai("K_h", (X, .2, 0)); ex(hK, "neutral", 1208, False); hK.arms("shrug", 1210); hops(hK, 1215, END - 2, 10, .17); ex(hK, "smug", 1232); ex(hK, "happy", 1256); hK.arms("up", 1257); bK = make_ball("K_b", (X + .6, -.2, .19), 1.1, **BL); spin(bK, .1)
p3 = toyphone("K_ph", (X - 1.05, .6, 1.95), .62); show(p3, 1232, None, .62); _wave_mod(p3, "rotation_euler", 1, .16, 7); lb = EM("K_lb", (X + 1.0, .6, 2.0)); C("K_l1", .3, (1, .9, .3), (0, 0, 0), 1, 1, .045, lb); R("K_l2", .24, .2, (.6, .62, .68), (0, .01, -.35), .035, lb); [S(f"K_l{k + 3}", [(.42 * math.cos(k * .785), .42 * math.sin(k * .785)), (.58 * math.cos(k * .785), .58 * math.sin(k * .785))], .04, (1, .95, .6), (0, 0, 0), lb) for k in range(0, 5)]; show(lb, 1255); _wave_mod(lb, "rotation_euler", 1, .12, 8)
V("K_t1", "CONMAN?", 1232, 1253, .5, (1, 1, 1), y=.47); V("K_t2", "GENIUS?", 1255, None, .52, (1, .85, .2), y=.47); V("K_t3", "A TRUE FOOTBALL\nSTORY EVERY DAY", 1238, None, .17, (1, 1, 1), y=.35)

SHOTS = [
    sh(1, 50, 0, (.4, -5.4, 1.0), (0, -5.2, 1.7), (.05, .2, 1.45), (0, .2, 1.55)), sh(51, 97, 0, (-.7, -5.0, .8), (.1, -4.8, 1.3), (-.1, 0, 1.2)), sh(98, 123, 0, (.6, -4.0, .5), (.1, -3.7, .9), (.0, -.6, .95)), sh(124, 152, 0, (-.6, -5.4, 1.4), (.1, -5.2, 1.7), (0, .2, 1.5)), sh(153, 195, 0, (-.5, -4.4, 1.3), (-.1, -3.8, 1.5), (-.15, -.4, 1.4)),
    sh(196, 258, 60, (-.7, -5.4, 1.0), (.1, -5.0, 1.4), (-.3, 0, 1.2), (0, 0, 1.2)), sh(259, 285, 60, (.7, -4.2, .8), (.1, -4.0, 1.2), (.05, -.3, 1.15)), sh(286, 333, 60, (-.6, -5.2, 1.5), (.1, -5.0, 1.7), (.05, .2, 1.4)),
    sh(334, 378, 120, (.6, -4.2, 1.2), (0, -3.9, 1.5), (-.1, -.2, 1.35)), sh(379, 412, 120, (-.7, -5.2, 1.2), (.1, -4.9, 1.6), (0, .1, 1.5)), sh(413, 460, 660, (.6, -5.2, 1.3), (0, -4.6, 1.6), (0, 0, 1.5)),
    sh(461, 497, 180, (-.8, -5.4, 1.2), (.1, -5.0, 1.5), (0, .2, 1.4)), sh(498, 540, 180, (.6, -4.4, 1.1), (0, -4.2, 1.6), (0, -.2, 1.5)), sh(541, 574, 180, (-.5, -3.6, 1.5), (.1, -3.2, 1.6), (0, -.3, 1.5)),
    sh(575, 631, 240, (.7, -5.6, 1.2), (0, -5.2, 1.7), (-.2, .3, 1.55)), sh(632, 680, 240, (-.8, -5.4, 1.1), (.1, -5.0, 1.5), (.05, 0, 1.35)), sh(681, 716, 240, (.6, -4.6, 1.2), (0, -4.3, 1.5), (.05, -.3, 1.35)),
    sh(717, 756, 300, (-.7, -5.2, .9), (.1, -4.7, 1.4), (0, 0, 1.4)), sh(757, 807, 300, (.5, -5.0, 1.2), (0, -4.6, 1.7), (0, .1, 1.6)), sh(808, 845, 360, (-.9, -5.4, 1.1), (.1, -5.2, 1.4), (-.1, 0, 1.25)), sh(846, 893, 360, (.8, -4.8, 1.0), (.2, -4.6, 1.5), (.25, 0, 1.3)),
    sh(894, 918, 420, (.6, -4.4, 1.1), (.1, -4.2, 1.6), (.1, 0, 1.45)), sh(919, 973, 420, (-.8, -5.0, 1.2), (0, -4.6, 1.5), (0, 0, 1.4)),
    sh(974, 1026, 480, (.8, -5.4, 1.1), (0, -5.0, 1.5), (.05, 0, 1.4)), sh(1027, 1078, 480, (-.7, -5.2, 1.4), (.1, -5.0, 1.7), (0, .1, 1.6)), sh(1079, 1125, 480, (.6, -5.4, 1.4), (0, -5.0, 1.8), (0, .1, 1.65)),
    sh(1126, 1158, 540, (-.7, -5.4, 1.2), (.1, -5.2, 1.7), (0, .2, 1.55)), sh(1159, 1212, 540, (.7, -5.6, 1.3), (0, -5.2, 1.8), (0, .2, 1.6)), sh(1213, 1231, 600, (-.4, -3.9, 1.2), (.1, -3.7, 1.4), (0, .2, 1.35)), sh(1232, END, 600, (.5, -4.4, 1.3), (0, -4.7, 1.7), (0, .2, 1.4), (0, .2, 1.6)),
]
SHOTS = amp_shots(split_shots(SHOTS, 45), .9, 1.2)
finalize(SHOTS, D + r"\kaiser\ts2_kaiser.blend", shake=.012)
ncull = cull(SHOTS); bpy.ops.wm.save_as_mainfile(filepath=D + r"\kaiser\ts2_kaiser.blend")
result = {"cull": ncull, "objects": len(bpy.data.objects), "shots": len(SHOTS)}
