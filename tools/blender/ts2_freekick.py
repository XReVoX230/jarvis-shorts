# TRUE STORIES 2D — "Why He Kicked Away Brazils Free Kick" (Goal Lore). Orijinal çizim; arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1321
os.makedirs(D + r"\freekick", exist_ok=True)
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
def scoreb(n, loc, states, s=1.0, a="BRAZIL", b="ZAIRE", parent=None):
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
# ===== A: onların topu (X=0) =====
X = 0
tstand("A_", X); pitch("A_", X); goal("A_g", X - .2, 3.0)
hA = hero("A_h", (X - .15, -.55, 0)); ex(hA, "angry", 1, False); hA.arms("up", -6); kleg(hA, 2); hA.hop(1, .22)
ball = make_ball("A_b", (X + .35, -.8, .19), 1.05, **BL); spin(ball, .3); keys(ball, "location", [(-3, (X + .35, -.8, .19)), (3, (X + .7, -.7, .8)), (18, (X + 1.9, 1.5, 3.6)), (59, (X + 2.6, 3, 4.2)), (60, (X + .75, -.8, .19))])
bA = [bra(f"A_r{k}", (X + (1.15, 1.95)[k], (-.3, .3)[k], 0), k) for k in range(2)]
for k, t in enumerate(bA): ex(t, "shock", 1, False); t.arms("up" if k else "shrug", -6); hops(t, 6 + k * 4, 58, 12, .16); ex(t, "smug", 118 + k * 4); t.arms("hips", 118 + k * 4); hops(t, 124 + k * 6, 206, 15, .09)
wA = [zai(f"A_z{k}", (X + (-1.95, -1.4, -.85)[k], .55, 0), k) for k in range(3)]
for k, t in enumerate(wA): ex(t, "shock", 1, False); t.arms("hips", -6); hops(t, 9 + k * 5, 58, 17, .1); ex(t, "sad", 66 + k * 3); t.arms("shrug", 70 + k * 3); hops(t, 76 + k * 4, 206, 19, .07)
ex(hA, "smug", 30); hA.arms("hips", 32); hops(hA, 20, 56, 11, .14); ex(hA, "shock", 79); hA.arms("up", 80); hops(hA, 80, 116, 9, .14); ex(hA, "sad", 100); ex(hA, "neutral", 174); hA.arms("shrug", 176); hops(hA, 178, 206, 10, .14); qmark("A_q", (X + .3, -.8, 2.05), 176, .5, f_off=206)
sA = scoreb("A_sb", (X, 1.0, 2.85), [(-12, None, "2 - 0", (1, .85, .2))], .95); pulse(sA, .04, 13)
hm = home("A_hm", (X, -.9, 1.9), .8); show(hm, 88, 121, .8); _wave_mod(hm, "rotation_euler", 1, .09, 9); [show(S(f"A_x{k}", [(-.8, .15 + .6 * (k < 0)), (.8, .15 + .6 * (k > 0))], .13, (.92, .2, .2), (0, -.1, .3), hm), 98 + (k > 0) * 4, 121) for k in (-1, 1)]
V("A_t1", "NOT HIS BALL!", -12, 48, .44, (1, .35, .28), y=.47); V("A_t2", "LOSE BY 4?", 74, 90, .44, (1, .85, .2), y=.47); V("A_t3", "NO HOME", 98, 120, .48, (1, .35, .28), y=.47); V("A_t4", "FREE KICK", 150, 174, .44, y=.47)

# ===== B: barajdan fırlıyor (X=60) =====
X = 60
tstand("B_", X, 5); pitch("B_", X); goal("B_g", X - .4, 3.0)
hB = hero("B_h", (X - 1.35, -.3, 0)); ex(hB, "angry", 202, False); hB.walk(207, 236, 1.45, 0, 3); kleg(hB, 243); hB.hop(242, .24); hB.arms("up", 243); ex(hB, "smug", 254); hB.arms("hips", 256); hops(hB, 258, 291, 10, .16)
for k in range(3): t = zai(f"B_z{k}", (X + (-2.0, -1.7, -1.1)[k] + (.0, -.02, .15)[k], .55, 0), k); ex(t, "neutral", 202, False); t.arms("hips", 202); ex(t, "shock", 214 + k * 3); hops(t, 216 + k * 4, 291, 12, .1); t.arms("up", 246 + k * 2)
for k in range(2): t = bra(f"B_r{k}", (X + (1.2, 1.85)[k], (-.1, .5)[k], 0), k); ex(t, "smug", 202, False); t.arms("hips", 202); ex(t, "shock", 244 + k * 3); t.arms(("shrug", "up")[k], 245 + k * 3); hops(t, 246 + k * 4, 291, 10, .18)
bB = make_ball("B_b", (X + .5, -.6, .19), 1.05, **BL); keys(bB, "location", [(243, (X + .5, -.6, .19)), (252, (X + 1.1, 0, 2.0)), (268, (X + 1.6, 3, 4.4)), (291, (X + 2, 6, 6))]); spin(bB, .3)
V("B_t1", "WAIT...", 212, 238, .44, (1, 1, 1), y=.47); V("B_t2", "BOOT!", 243, 272, .6, (1, .85, .2), y=.47)

hit("B_ht", (X + .5, -.75, .4), 243, .55)
# ===== C: dünya gülüyor (X=120) =====
X = 120
R("C_bg", 40, 30, (.16, .2, .46), (X, 5, 5)); rays("C_ry", (X, 4.9, 1.8), 14, 16, (.21, .26, .56), 1, None, .03)
gl = EM("C_gl", (X, 1.2, 1.55)); C("C_g1", 1.35, (.3, .62, .92), (0, 0, 0), 1, 1, .07, gl); PL("C_g2", [(-.95, .55), (-.45, .95), (-.2, .6), (-.45, .2), (-.85, .15)], (.4, .76, .42), (0, -.02, 0), .02, gl); PL("C_g3", [(.05, .4), (.55, .5), (.7, .05), (.35, -.65), (.1, -.1)], (.4, .76, .42), (0, -.02, 0), .02, gl); PL("C_g4", [(-.7, -.2), (-.35, -.25), (-.4, -.85), (-.65, -.6)], (.4, .76, .42), (0, -.02, 0), .02, gl); _wave_mod(gl, "rotation_euler", 1, .12, 9)
for k in range(5): t = V2(f"C_f{k}", (X + (-1.75, -1.0, 0, 1.0, 1.75)[k], (-.3, -.75, -1.0, -.75, -.3)[k], 0), ("fa", "fb", "fc", "gre", "bar")[k], None, None, skin=k % 4, hair=k % 3, scale=.9); ex(t, "happy", 286, False); t.arms(("up", "hips")[k % 2], 288); hops(t, 294 + k * 3, 386, 8, .2)
for k in range(5): o = T(f"C_ha{k}", "HA!", (X + (-1.3, 1.25, -.5, .8, -1.5)[k], -.2, (2.7, 2.6, 3.15, 3.2, 3.3)[k]), .3, (1, .9, .4)); o.rotation_euler[1] = (-.3, .25, .15, -.2, .3)[k]; show(o, 300 + k * 6, 340)
bk = EM("C_bk", (X, -.4, 2.75)); R("C_b1", 1.5, 1.0, (.85, .25, .25), (0, 0, 0), .055, bk); T("C_b2", "RULES", (0, -.03, .12), .34, (1, .95, .8), bk, False); T("C_b3", "???", (0, -.03, -.26), .26, (1, .85, .3), bk, False); show(bk, 341); _wave_mod(bk, "rotation_euler", 1, .1, 10)
V("C_t1", "HA HA HA", 310, 338, .46, y=.47); V("C_t2", "NO IDEA?", 344, 385, .44, (1, .35, .28), y=.47)
# ===== D: gayet iyi biliyor (X=180) =====
X = 180
R("D_bg", 40, 30, (.12, .5, .34), (X, 5, 5)); rays("D_ry", (X, 4.9, 1.7), 14, 16, (.17, .58, .4), 1, None, .035); floor("D_fl", X - 12, X + 12, -9, 5, 12, 7, G1, G2_)
hD = hero("D_h", (X, 0, 0)); ex(hD, "neutral", 380, False); hD.arms("hips", 381); ex(hD, "smug", 394); hD.arm("R", "up", 395); hops(hD, 390, 448, 11, .16); ex(hD, "happy", 424); sparkles("D_sp", (X, -.3, 1.6), .9, 14, 400, 448, seed=5, size=.09); V("D_t1", "HE KNEW", 398, 447, .52, (.5, 1, .55), y=.47)
# ===== E: gerçek (X=240) =====
X = 240
R("E_bg", 40, 30, (.95, .5, .2), (X, 5, 5)); C("E_sun", 1.9, (1, .95, .8), (X, 4.9, 2.4), 1, 1, .05); rays("E_ry", (X, 4.95, 2.4), 16, 18, (1, .62, .28), 1, None, .025); floor("E_fl", X - 12, X + 12, -9, 5, 12, 7, (.86, .62, .36), (.8, .56, .32))
hE = hero("E_h", (X - .85, 0, 0)); bE = bra("E_b", (X + .85, 0, 0), 0); tE = trophy("E_t", (X, -.1, 1.0), 1.15); _wave_mod(tE, "rotation_euler", 1, .14, 10); None
for k, t in enumerate((hE, bE)): ex(t, ("smug", "neutral")[k], 442, False); t.arms("hips", 444); hops(t, 452 + k * 6, 569, 13, .15); ex(t, ("happy", "shock")[k], 505); t.arms(("up", "shrug")[k], 507)
V("E_t1", "TRUE STORY", 456, 482, .42, (1, 1, 1), y=.47); V("E_t2", "ZAIRE 1974", 485, 568, .46, (1, .9, .3), y=.47)

# ===== F: başkanın hediyeleri (X=300) =====
X = 300
R("F_sky", 60, 30, (.55, .82, .96), (X, 12, 6)); [palm(f"F_p{k}", X + (-3.0, 2.6)[k], 6, 1.3, .4 * (-1) ** k) for k in range(2)]; floor("F_fl", X - 14, X + 14, -9, 6, 16, 8, (.8, .66, .42), (.75, .61, .38)); R("F_cp", 1.2, 14, (.8, .16, .2), (X, 0, .012), 0).rotation_euler = (0, 0, 0)
pF = V2("F_p", (X + .65, .1, 0), "pres", "coat", None, skin=3, hair=0); ex(pF, "smug", 564, False); pF.arms("hips", 566); hops(pF, 576, 670, 14, .1); ex(pF, "happy", 588); pF.arms("up", 589); pF.arm("L", "point", 612); hF = hero("F_h", (X - .75, 0, 0)); ex(hF, "neutral", 564, False); hF.arms("hips", 566); ex(hF, "shock", 614); hF.arms("up", 638); ex(hF, "greedy", 640); hops(hF, 578, 636, 14, .1); hops(hF, 640, 674, 9, .24)
h1 = home("F_hm", (X - 1.15, 3.0, .1), 1.5); show(h1, 638, None, 1.5); c1 = car("F_cr", (X + .1, -1.1, 0), .85); show(c1, 643, None, .85); keys(c1, "location", [(643, (X + 3.0, -1.1, 0)), (656, (X + .1, -1.1, 0))])
V("F_t1", "HE LOVED YOU", 590, 622, .4, (1, .6, .7), y=.47); V("F_t2", "HOUSE + CAR", 640, 670, .42, y=.47)
# ===== G: 9-0 (X=360) =====
X = 360
R("G_bg", 40, 30, (.26, .3, .4), (X, 5, 5)); floor("G_fl", X - 12, X + 12, -9, 5, 12, 7, (.3, .46, .34), (.27, .42, .31)); bd = EM("G_bd", (X, 2.0, 2.4)); R("G_bb", 2.9, 1.6, (.07, .08, .12), (0, 0, 0), .08, bd); R("G_bi", 2.7, 1.4, (.13, .15, .22), (0, -.01, 0), 0, bd); T("G_ba", "YUGOSLAVIA", (-.55, -.03, .45), .2, (.6, .8, 1), bd, False); T("G_bs", "ZAIRE", (.85, -.03, .45), .2, (.5, 1, .6), bd, False); counter("G_n", (0, -.04, -.16), [(670 + i * 3, 673 + i * 3 if i < 9 else 760, f"{i} - 0") for i in range(10)], .62, (1, .4, .3), bd); pulse(bd, .04, 9)
for k in range(3): t = hero("G_h", (X, -.2, 0)) if k == 1 else zai(f"G_z{k}", (X + (k - 1) * .95, .1, 0), k); ex(t, "shock", 666, False); t.arms("up", 668); ex(t, "sad", 698 + k * 3); t.arms("shrug", 700 + k * 3); hops(t, 674 + k * 3, 742, 10, .12)
for k in range(22): d_ = S(f"G_r{k}", [(0, 0), (-.05, -.3)], .022, (.65, .75, .9), (0, 0, 0)); x_ = X - 2 + (k * .73) % 4; keys(d_, "location", [(670 + (k * 5) % 11 + j * 11 + q, (x_, -.5, 3.8 - 4.0 * q / 10)) for j in range(7) for q in (0, 10)])
V("G_t1", "9 - 0?!", 700, 741, .5, (1, .35, .28), y=.47)

# ===== H: muhafızlar (X=420) =====
X = 420
R("H_bg", 40, 30, (.36, .42, .4), (X, 5, 5)); floor("H_fl", X - 12, X + 12, -9, 5, 14, 8, (.62, .6, .58), (.56, .54, .53)); [R(f"H_lk{k}", 1.0, 2.6, ((.3, .62, .42), (.26, .55, .37))[k % 2], (X + k * 1.04, 4.6, 1.35), .035) for k in range(-4, 5)]
for k in range(2): t = guard(f"H_g{k}", (X + (1.75, 2.45)[k], (.2, -.1)[k], 0), k); ex(t, "angry", 736, False); t.walk(738 + k * 3, 766 + k * 3, -1.0, 0, 4); t.arms("hips", 786); hops(t, 790 + k * 7, 889, 17, .07); [t.hop(f, .22) for f in (835, 862)]
for k in range(3): t = hero("H_h", (X - .75, -.3, 0)) if k == 2 else zai(f"H_z{k}", (X + (-2.0, -1.4)[k], .2, 0), k); ex(t, "neutral", 736, False); t.arms("hips", 738); ex(t, "shock", 764 + k * 3); t.arms("up", 766 + k * 3); hops(t, 768 + k * 4, 889, 12, .1); ex(t, "sad", 850 + k * 3); t.arms("shrug", 852 + k * 3)
pp = EM("H_pp", (X, 1.2, 2.55)); R("H_p1", 1.7, 1.15, (.99, .97, .9), (0, 0, 0), .055, pp); T("H_p2", "LOSE BY 4", (0, -.03, .24), .28, (.2, .2, .3), pp, False); o = T("H_p3", "NO HOME", (0, -.03, -.2), .34, (.88, .15, .15), pp, False); show(o, 847); show(pp, 779); _wave_mod(pp, "rotation_euler", 1, .07, 11)
V("H_t1", "THE GUARDS", 762, 780, .42, (1, .35, .28), y=.47); V("H_t2", "DON'T COME HOME", 852, 888, .36, (1, .35, .28), y=.47)

# ===== I: zaman lazım (X=480) =====
X = 480
tstand("I_", X, 9); pitch("I_", X); goal("I_g", X - .5, 3.0)
sI = scoreb("I_sb", (X, 1.0, 2.8), [(885, None, "2 - 0", (1, .4, .3))], .95); show(sI, 886, 938); ckw = EM("I_ckw", (X, .6, 2.4)); ck = EM("I_ck", (0, 0, 0), ckw); C("I_c1", .62, (.97, .96, .92), (0, 0, 0), 1, 1, .07, ck); T("I_c2", "10:00", (0, -.03, -.02), .3, (.85, .15, .15), ck, False); show(ckw, 922, 980); pulse(ck, .1, 8)
hI = hero("I_h", (X - .55, -.4, 0)); ex(hI, "shock", 884, False); hI.arms("shrug", 886); hops(hI, 894, 950, 12, .1); ex(hI, "angry", 956); hI.arms("hips", 957); hI.walk(966, 982, .5, 0, 3); kleg(hI, 988); hI.hop(987, .28); hI.arms("up", 988); ex(hI, "smug", 1000); hI.arms("hips", 1010); hops(hI, 1002, 1048, 10, .16)
bI = make_ball("I_b", (X + .4, -.7, .19), 1.05, **BL); keys(bI, "location", [(988, (X + .4, -.7, .19)), (998, (X + .6, -.2, 2.4)), (1014, (X + .5, 1.5, 4.6)), (1048, (X + .2, 9, 8))]); spin(bI, .3)
for k in range(2): t = bra(f"I_r{k}", (X + (1.15, 1.85)[k], (-.1, .5)[k], 0), k); ex(t, "smug", 884, False); t.arms("hips", 886); hops(t, 892 + k * 7, 986, 15, .08); ex(t, "shock", 990 + k * 3); t.arms("up", 992 + k * 3); hops(t, 994 + k * 3, 1048, 10, .2)
for k in range(2): t = zai(f"I_z{k}", (X + (-1.9, -1.35)[k], .5, 0), k); ex(t, "sad", 884, False); t.arms("hips", 886); hops(t, 896 + k * 5, 986, 16, .07); ex(t, "shock", 991); hops(t, 994, 1048, 11, .12)
V("I_t1", "10 MINUTES", 921, 950, .42, y=.47); V("I_t2", "BUY TIME!", 962, 986, .46, (1, .85, .2), y=.47); V("I_t3", "BOOOOT!", 988, 1040, .52, (1, .85, .2), y=.47)

hit("I_ht", (X + .4, -.85, .4), 988, .55)
# ===== J: sarı kart + bir gol (X=540) =====
X = 540
R("J_bg", 40, 30, (.2, .52, .34), (X, 5, 5)); rays("J_ry", (X, 4.9, 1.7), 14, 16, (.25, .6, .4), 1, None, .03); floor("J_fl", X - 12, X + 12, -9, 5, 12, 7, G1, G2_)
rJ = referee("J_r", (X + .65, 0, 0)); ex(rJ, "angry", 1044, False); rJ.arm("L", "hips", 1046); rJ.arm("R", "up", 1056); rJ.hop(1057, .24); hops(rJ, 1064, 1084, 9, .1); hJ = hero("J_h", (X - .8, 0, 0)); ex(hJ, "neutral", 1044, False); hJ.arms("shrug", 1047); hops(hJ, 1050, 1084, 10, .14); ex(hJ, "smug", 1066)
yc = R("J_yc", .42, .58, (1, .86, .12), (X + .98, -.3, 1.95), .04); show(yc, 1057); _wave_mod(yc, "rotation_euler", 1, .15, 7); V("J_t1", "YELLOW!", 1058, 1083, .5, (1, .86, .15), y=.47)
X = 600
tstand("K_", X, 13); pitch("K_", X); goal("K_g", X, 1.8); bK = bra("K_b", (X - .7, -.8, 0), 0); ex(bK, "angry", 1080, False); kleg(bK, 1095); bK.hop(1094, .14); ex(bK, "happy", 1106); bK.arms("up", 1107); hops(bK, 1108, 1157, 10, .18)
kK = V2("K_k", (X + .1, 1.4, 0), "zgk", "knit", skin=3, hair=0); ex(kK, "shock", 1080, False); kK.arms("up", 1082); keys(kK.root, "location", [(1095, (X + .1, 1.4, 0)), (1102, (X - .5, 1.4, .15)), (1112, (X - .5, 1.4, 0))]); hK = hero("K_h", (X + 1.25, -.4, 0)); ex(hK, "shock", 1080, False); hK.arms("up", 1082); ex(hK, "sad", 1104); hK.arms("shrug", 1106); ex(hK, "happy", 1122); hK.arms("up", 1123); hops(hK, 1124, 1157, 8, .24)
b2 = make_ball("K_bl", (X - .25, -1.0, .19), 1.05, **BL); keys(b2, "location", [(1095, (X - .25, -1.0, .19)), (1101, (X + .4, .6, 1.0)), (1107, (X + .7, 1.95, 1.2)), (1115, (X + .7, 1.9, .19))]); spin(b2, .2); sK = scoreb("K_sb", (X, 1.0, 2.8), [(1080, 1106, "2 - 0", (1, .85, .2)), (1107, None, "3 - 0", (1, .85, .2))], .95); pulse(sK, .05, 10)
V("K_t1", "ONLY ONE!", 1120, 1156, .46, (.5, 1, .55), y=.47)
# ===== L: eve (X=660) =====
X = 660
R("L_sky", 60, 30, (.55, .82, .96), (X, 12, 6)); [palm(f"L_p{k}", X + (-3.0, 2.8)[k], 6, 1.3, .4 * (-1) ** k) for k in range(2)]; floor("L_fl", X - 14, X + 14, -9, 6, 16, 8, (.8, .66, .42), (.75, .61, .38)); home("L_hm", (X, 3.0, 0), 1.7); confetti("L_cf", X, 4.4, 4.2, 1160, 1224, 70, 5)
for k in range(3): t = hero("L_h", (X, -.3, 0)) if k == 1 else zai(f"L_z{k}", (X + (k - 1) * 1.0, .1, 0), k); ex(t, "happy", 1152, False); t.arms("up", 1154); hops(t, 1158 + k * 3, 1224, 9, .28)
V("L_t1", "3 - 0", 1159, 1176, .56, (1, .85, .2), y=.47); V("L_t2", "GOING HOME!", 1179, 1223, .44, (.5, 1, .55), y=.47)
# ===== M: soru (X=720) =====
X = 720
R("M_l", 10, 30, (.9, .32, .3), (X - 5, 5, 5)); R("M_r", 10, 30, (.2, .62, .42), (X + 5, 5.01, 5)); S("M_m", [(0, -6), (0, 12)], .08, (1, 1, 1), (X, 4.8, 0)); hM = hero("M_h", (X, .2, 0)); ex(hM, "neutral", 1218, False); hM.arms("shrug", 1220); hops(hM, 1228, END - 2, 11, .15); ex(hM, "shock", 1257); ex(hM, "smug", 1279); hM.arms("hips", 1280); bM = make_ball("M_b", (X + .55, -.2, .19), 1.1, **BL); spin(bM, .1)
yq = R("M_yc", .42, .6, (1, .86, .12), (X - 1.0, .6, 1.95), .04); show(yq, 1254); _wave_mod(yq, "rotation_euler", 1, .16, 9); lb = EM("M_lb", (X + 1.0, .6, 2.0)); C("M_l1", .3, (1, .9, .3), (0, 0, 0), 1, 1, .045, lb); R("M_l2", .24, .2, (.6, .62, .68), (0, .01, -.35), .035, lb); [S(f"M_l{k + 3}", [(.42 * math.cos(k * .785), .42 * math.sin(k * .785)), (.58 * math.cos(k * .785), .58 * math.sin(k * .785))], .04, (1, .95, .6), (0, 0, 0), lb) for k in range(-1, 6)]; show(lb, 1278); _wave_mod(lb, "rotation_euler", 1, .12, 8)
V("M_t1", "STUPID?", 1254, 1276, .5, (1, 1, 1), y=.47); V("M_t2", "GENIUS?", 1278, None, .52, (1, .85, .2), y=.47); V("M_t3", "A TRUE FOOTBALL\nSTORY EVERY DAY", 1262, None, .17, (1, 1, 1), y=.35)

SHOTS = [
    sh(1, 60, 0, (.4, -5.0, .8), (-.1, -5.3, 1.6), (.15, 0, 1.2), (.1, .2, 1.5)), sh(61, 120, 0, (-.8, -5.2, 1.3), (.1, -4.8, 1.7), (-.1, 0, 1.4), (0, 0, 1.6)), sh(121, 173, 0, (1.2, -5.4, .7), (.3, -5.4, 1.5), (.2, .1, 1.2), (.1, .2, 1.5)), sh(174, 206, 0, (-.3, -4.0, 1.3), (0, -3.2, 1.5), (-.05, -.5, 1.4)),
    sh(207, 241, 60, (-1.0, -5.2, .8), (.4, -4.8, 1.2), (-.7, 0, 1.15), (.1, 0, 1.2)), sh(242, 290, 60, (.9, -5.0, .8), (.1, -5.4, 1.7), (.3, 0, 1.3), (.3, 0, 1.7)),
    sh(291, 340, 120, (-.6, -5.8, 1.2), (.1, -5.2, 1.9), (0, 0, 1.6), (0, 0, 1.8)), sh(341, 385, 120, (.7, -5.0, 1.5), (0, -5.2, 2.0), (0, 0, 1.8)), sh(386, 447, 180, (-.5, -4.0, 1.1), (.1, -3.2, 1.5), (0, 0, 1.35)),
    sh(448, 504, 240, (.7, -4.9, 1.0), (-.1, -4.5, 1.5), (0, 0, 1.35)), sh(505, 568, 240, (-.8, -5.2, 1.5), (.1, -4.2, 1.4), (0, 0, 1.4)),
    sh(569, 630, 300, (-.7, -4.8, 1.1), (.1, -4.3, 1.5), (0, 0, 1.35)), sh(631, 669, 300, (.8, -5.6, 1.2), (0, -5.8, 1.7), (0, .5, 1.4)), sh(670, 704, 360, (-.6, -5.6, 1.2), (.1, -5.2, 1.7), (0, .4, 1.6)), sh(705, 741, 360, (.7, -6.6, 1.0), (0, -6.2, 1.7), (0, .4, 1.6)),
    sh(742, 800, 420, (-.8, -5.4, 1.1), (.2, -5.2, 1.6), (-.1, 0, 1.4), (0, 0, 1.6)), sh(801, 844, 420, (.7, -5.0, 1.4), (.1, -4.9, 1.7), (0, .2, 1.6)), sh(845, 888, 420, (-.6, -6.2, 1.3), (0, -5.8, 1.7), (-.05, .4, 1.6)),
    sh(889, 951, 480, (-.8, -5.4, 1.1), (.1, -5.2, 1.7), (-.1, .1, 1.4), (0, .2, 1.65)), sh(952, 987, 480, (.6, -4.0, .8), (.1, -3.8, 1.2), (-.1, -.3, 1.2)), sh(988, 1047, 480, (-.7, -4.8, .7), (.2, -5.6, 1.5), (.2, 0, 1.3), (.1, .2, 1.8)),
    sh(1048, 1083, 540, (.6, -4.4, 1.1), (0, -4.0, 1.6), (0, 0, 1.4)), sh(1084, 1116, 600, (-.7, -5.4, 1.1), (.2, -5.4, 1.6), (.1, .2, 1.35)), sh(1117, 1156, 600, (1.2, -5.8, .9), (.5, -5.6, 1.6), (.5, .1, 1.35), (.4, .2, 1.6)),
    sh(1157, 1223, 660, (.8, -5.4, .9), (0, -5.2, 1.6), (0, .2, 1.4), (0, .3, 1.6)), sh(1224, 1256, 720, (-.4, -3.9, 1.2), (.1, -3.6, 1.4), (0, .2, 1.35)), sh(1257, END, 720, (.5, -4.0, 1.2), (0, -4.6, 1.6), (0, .2, 1.4), (0, .2, 1.6)),
]
SHOTS = amp_shots(split_shots(SHOTS, 45), .9, 1.2)
finalize(SHOTS, D + r"\freekick\ts2_freekick.blend", shake=.012)
ncull = cull(SHOTS); bpy.ops.wm.save_as_mainfile(filepath=D + r"\freekick\ts2_freekick.blend")
result = {"cull": ncull, "objects": len(bpy.data.objects), "shots": len(SHOTS)}
