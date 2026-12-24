# TRUE STORIES 2D — "Why a Prince Cancelled a World Cup Goal" (Goal Lore). Orijinal çizim; arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1494
os.makedirs(D + r"\prince", exist_ok=True)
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
def scoreb(n, loc, states, s=1.0, a="FRANCE", b="KUWAIT", parent=None):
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

OUTFITS["robe"] = dict(shirt=(.97, .96, .92), hat=None, hatc=None, belt=None)
def prince(n, loc, **kw):      # uydurma karakter: uzun beyaz elbise, örtü, siyah halka
    t = V2(n, loc, "robe", None, None, skin=1, hair=0, **kw)
    _bb(t, _poly(n + "_sc", [(-.38, .2), (-.3, .36), (0, .43), (.3, .36), (.38, .2), (.46, -.42), (.3, -.5), (-.3, -.5), (-.46, -.42)], (.98, .97, .94), .03), (0, .03, H))
    _bb(t, _poly(n + "_ft", [(-.33, .13), (-.27, .3), (0, .39), (.27, .3), (.33, .13), (0, .19)], (.98, .97, .94), .02), (0, -.05, H)); _bb(t, _stroke(n + "_ag", [(-.31, .2), (-.12, .265), (.12, .265), (.31, .2)], .034, (.08, .08, .1)), (0, -.06, H))
    _bb(t, _poly(n + "_rb", [(-.2, .5), (.2, .5), (.33, -.38), (-.33, -.38)], (.97, .96, .92), .03), (0, -.012, .5)); _bb(t, _stroke(n + "_go", [(0, .46), (0, .05)], .018, (.85, .68, .25)), (0, -.03, .5))
    return t
def kuw(n, loc, k=0): return pl(n, loc, "gre", 1 + k % 2, k % 3, 3 + k)
def fra(n, loc, k=0): return pl(n, loc, "bar", (0, 2, 3)[k % 3], k % 3, 8 + k)
def whistle(n, loc, s=1.0, parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; C(n + "c", .26, (.95, .75, .15), (0, 0, 0), 1, 1, .04, g); PL(n + "m", [(-.05, .26), (.62, .26), (.62, .06), (.2, .02)], (.95, .75, .15), (0, .004, 0), .04, g); C(n + "h", .1, (.2, .15, .1), (0, -.01, 0), 1, 1, 0, g); return g
def hops(t, a, b, st, h): [t.hop(f, h) for f in range(a, b, st)]

# ===== A: prens sahada (X=0) =====
X = 0
tstand("A_", X); pitch("A_", X); goal("A_g", X, 3.0)
r0 = referee("A_r", (X - .75, -.4, 0)); ex(r0, "shock", 1, False); r0.arms("shrug", -4); hops(r0, 10, 90, 16, .1); hops(r0, 100, 180, 17, .06)
p0 = prince("A_p", (X + 1.15, -.5, 0)); ex(p0, "angry", 1, False); p0.arm("R", "up", -4); p0.arm("L", "point", -4); p0.walk(1, 34, -.4, 0, 5); hops(p0, 40, 92, 13, .1); p0.walk(100, 136, -.1, 0, 6); ex(p0, "smug", 104); ex(p0, "angry", 150); p0.arm("L", "point", 151); [p0.hop(f, .22) for f in (150, 169, 184)]; hops(p0, 196, 232, 12, .08)
sA = scoreb("A_sb", (X, 1.0, 2.75), [(-12, 45, "4 - 1", (1, .85, .2)), (45, None, "4 - 1", (1, .85, .2))], .95); pulse(sA, .05, 13)
A2 = [kuw(f"A_k{k}", (X + (-1.9, 1.9)[k], .8, 0), k) for k in range(2)]
for k, t in enumerate(A2): ex(t, "neutral", 1, False); t.arms("hips", -4); hops(t, 8 + k * 5, 180, 21, .08); ex(t, "angry", 182); t.walk(186, 228, (-1.6, 1.4)[k], 0, 6)
ex(r0, "sad", 186); ex(r0, "neutral", 228); qmark("A_q", (X - .1, -.6, 1.95), 229, .5, f_off=245); r0.arms("shrug", 230); hops(r0, 231, 245, 9, .12)
stext("A_t1", "CANCEL IT!", -12, 40, .5, (1, .35, .28), y=.47); stext("A_t2", "A PRINCE?!", 104, 144, .44, y=.47); stext("A_t3", "OR ELSE...", 182, 224, .42, (1, .35, .28), y=.47)

# ===== B: bir dakika önce (X=60) =====
X = 60
tstand("B_", X, 5); pitch("B_", X)
ck = EM("B_ck", (X, -.2, 1.75)); C("B_c1", .75, (.97, .96, .92), (0, 0, 0), 1, 1, .08, ck); h_ = S("B_c2", [(0, 0), (0, .55)], .06, (.9, .2, .2), (0, -.05, 0), ck); spin(h_, -.45); S("B_c3", [(0, 0), (.3, .1)], .07, (.15, .15, .2), (0, -.04, 0), ck); show(ck, 246, 283, 1, 3); pulse(ck, .06, 9)
B3 = [fra("B_f0", (X - .8, -.1, 0), 0), fra("B_f1", (X, .3, 0), 1), kuw("B_k0", (X + .85, 0, 0), 1)]
for k, t in enumerate(B3):
    ex(t, ("happy", "smug", "sad")[k], 240, False); t.arms(("up", "hips", "shrug")[k], 240); hops(t, 286 + k * 4, 350, 13, .18 if k < 2 else .07)
    ex(t, "angry", 354 + k); t.walk(357 + k * 2, 394, 1.5 if k < 2 else 1.1, 0, 4)
sB = scoreb("B_sb", (X, 1.0, 2.75), [(286, None, "3 - 1", (.4, .95, .5))], .95); show(sB, 286); _wave_mod(sB, "rotation_euler", 1, .05, 12)
bB = make_ball("B_b", (X - .3, -.4, .19), 1, **BL); keys(bB, "location", [(355, (X - .3, -.4, .19)), (366, (X + .3, -.4, .4)), (378, (X + .9, -.4, .19)), (394, (X + 1.8, -.4, .3))]); spin(bB, .25)
stext("B_t0", "1 MINUTE EARLIER", 248, 282, .34, (1, 1, 1), y=.45); stext("B_t1", "ATTACK!", 360, 393, .46, (1, .85, .2), y=.47)

# ===== C: düdük, donma, gol (X=120) =====
X = 120
tstand("C_", X, 7); pitch("C_", X); goal("C_g", X, 1.8)
C3 = [kuw(f"C_k{k}", (X + (-1.05, .15, 1.15)[k], .3 - .25 * (k % 2), 0), k) for k in range(3)]
for k, t in enumerate(C3): ex(t, "angry", 388, False); t.arms("hips", 388); hops(t, 395 + k * 2, 440, 10, .14); ex(t, "shock", 446 + k * 5); t.arms("shrug", 447 + k * 5); ex(t, "neutral", 474 + k * 2); t.arms("hips", 476)
wh = whistle("C_wh", (X, -.4, 2.3), 1.25); show(wh, 407, 446, 1.25, 3); _wave_mod(wh, "rotation_euler", 1, .3, 4)
for k in range(3): rg = S(f"C_w{k}", [((.75 + k * .28) * math.cos(a * .2 - .6), (.75 + k * .28) * math.sin(a * .2 - .6)) for a in range(7)], .05, (1, 1, 1), (X + .3, -.35, 2.4)); show(rg, 410 + k * 5, 444)
for k in range(3):
    fz = EM(f"C_fz{k}", (X + (-1.05, .15, 1.15)[k], .25 - .25 * (k % 2) - .3, .95)); S(f"C_fa{k}", [(-.43, -.98), (.43, -.98), (.43, .98), (-.43, .98), (-.43, -.98)], .05, (.55, .88, 1), (0, 0, 0), fz)
    [S(f"C_fb{k}{q}", [(-.3 + q * .22, .5 - q * .3), (-.1 + q * .22, .8 - q * .3)], .035, (.85, .97, 1), (0, -.01, 0), fz) for q in range(3)]; show(fz, 470 + k * 4); _wave_mod(fz, "location", 0, .02, 5, k)
fC = fra("C_f", (X - 3.2, -.9, 0), 0); ex(fC, "smug", 388, False); fC.walk(480, 510, 2.8, 0, 4); kleg(fC, 517); fC.hop(516, .14); ex(fC, "happy", 524); fC.arms("up", 526); hops(fC, 528, 548, 9, .24)
bC = make_ball("C_b", (X - 2.8, -1.1, .19), 1, **BL); keys(bC, "location", [(482, (X - 2.8, -1.1, .19)), (510, (X - .05, -1.1, .19)), (517, (X - .05, -1.1, .19)), (523, (X + .6, .4, 1.2)), (529, (X + .6, 2.0, 1.3)), (536, (X + .6, 1.95, .19))]); spin(bC, .25)
sC = scoreb("C_sb", (X, 1.0, 2.8), [(480, 527, "3 - 1", (1, .85, .2)), (528, None, "4 - 1", (.4, .95, .5))], .95); show(sC, 470); confetti("C_cf", X, 4.2, 4.2, 528, 549, 40, 3)
stext("C_t1", "TWEEET!", 409, 442, .5, (1, .85, .2), y=.47); stext("C_t2", "FROZEN", 461, 484, .46, (.6, .9, 1), y=.47); stext("C_t3", "GOAL!", 517, 548, .52, (.5, 1, .55), y=.47)

# ===== D: benim düdüğüm değil (X=180) =====
X = 180
R("D_bg", 40, 30, (.16, .48, .4), (X, 5, 5)); rays("D_ry", (X, 4.9, 1.7), 14, 16, (.22, .56, .47), 1, None, .03); floor("D_fl", X - 12, X + 12, -9, 5, 12, 7, G1, G2_)
rD = referee("D_r", (X, 0, 0)); ex(rD, "neutral", 542, False); rD.arms("shrug", 550); ex(rD, "shock", 572); rD.arms("up", 573); hops(rD, 552, 606, 11, .16)
wD = whistle("D_w", (X + .75, -.3, 1.0), .75); _wave_mod(wD, "rotation_euler", 1, .2, 9); xs_ = [S(f"D_x{k}", [(-.4, .4 * k), (.4, -.4 * k)], .1, (.92, .2, .2), (X + .8, -.45, 1.05)) for k in (-1, 1)]; [show(q, 573 + i * 4) for i, q in enumerate(xs_)]
stext("D_t1", "NOT ME!", 571, 603, .5, (1, .85, .2), y=.47)
# ===== E: tribündeki düdük (X=240) =====
X = 240
R("E_sky", 60, 30, (.42, .76, .98), (X, 12, 6)); [R(f"E_s{k}", 40, .8, ((.75, .68, .6), (.68, .61, .54))[k % 2], (X, 4 - k * .9, 2.6 - k * .72), .03) for k in range(4)]
for j in range(3):
    for k in range(7):
        if (j, k) == (1, 3): continue
        t = V2(f"E_f{j}{k}", (X - 2.7 + k * .9 + .3 * (j % 2), 3.7 - j * .9, 2.4 - j * .72 - .15), ("fa", "fb", "fc", "gre", "bar")[(j * 2 + k) % 5], None, None, skin=(j + k) % 4, hair=(k + 2 * j) % 3, scale=.8); ex(t, "neutral", 600, False); hops(t, 606 + (k * 5 + j * 3) % 12, 660, 14, .1); ex(t, "shock", 634 + (k + j) % 7)
fn = V2("E_fan", (X + .3, 2.78, 1.55), "fa", None, None, skin=0, hair=2, scale=.8); ex(fn, "greedy", 600, False); fn.arm("R", "up", 602); fn.arm("L", "up", 602); hops(fn, 605, 660, 9, .2); wE = whistle("E_w", (X + .42, 2.3, 2.72), .5); _wave_mod(wE, "rotation_euler", 1, .3, 5)
rgE = S("E_rg", [(.72 * math.cos(a * math.pi / 12), .8 * math.sin(a * math.pi / 12)) for a in range(25)], .07, (1, .2, .2), (X + .3, 1.9, 2.4)); show(rgE, 624); pulse(rgE, .1, 8)
stext("E_t1", "HIM!", 624, 660, .56, (1, .35, .28), y=.47)

# ===== F: öfkeli oyuncular (X=300) =====
X = 300
tstand("F_", X, 9); pitch("F_", X); rF = referee("F_r", (X, -.1, 0)); ex(rF, "neutral", 655, False); rF.arms("shrug", 657); ex(rF, "shock", 690); hops(rF, 664, 720, 12, .12)
for k in range(4):
    t = kuw(f"F_k{k}", (X + (-2.6, -1.9, 1.9, 2.6)[k], (-.5, .3, .3, -.5)[k], 0), k); ex(t, "angry", 655, False); t.walk(661 + k, 688 + k, (1.45, 1.1, -1.1, -1.45)[k], 0, 4); t.arm("R", "up", 690 + k * 2); t.arm("L", "up" if k % 2 else "point", 691 + k * 2); hops(t, 692 + k * 3, 720, 9, .2)
stext("F_t1", "NO GOAL!!", 676, 719, .46, (1, .35, .28), y=.47)

# ===== G: tribündeki prens (X=360) =====
X = 360
R("G_bg", 40, 30, (.32, .16, .36), (X, 5, 5)); [R(f"G_cu{k}", 1.0, 8, ((.62, .12, .2), (.52, .09, .17))[k % 2], (X - 4 + k * 1.0, 4.8, 3), .03) for k in range(9)]; floor("G_fl", X - 12, X + 12, -9, 5, 12, 7, (.55, .16, .2), (.5, .13, .17))
PL("G_ch", [(-.62, 0), (.62, 0), (.62, 1.5), (.4, 1.95), (0, 2.12), (-.4, 1.95), (-.62, 1.5)], (.9, .7, .2), (X, 1.0, .05), .05); PL("G_c2", [(-.46, .1), (.46, .1), (.46, 1.42), (.28, 1.76), (0, 1.9), (-.28, 1.76), (-.46, 1.42)], (.7, .14, .22), (X, .97, .05), .02)
pG = prince("G_p", (X, .6, .1)); ex(pG, "neutral", 714, False); pG.arms("hips", 715); hops(pG, 724, 766, 15, .06); ex(pG, "angry", 750); ex(pG, "shock", 740, False); pG.hop(770, .4); ex(pG, "angry", 770); pG.arm("R", "up", 771); keys(pG.root, "location", [(768, (X, .6, .1)), (778, (X, -.2, 0))]); hops(pG, 784, 850, 12, .14); pG.arm("R", "point", 800); pG.arms("hips", 826); ex(pG, "smug", 816)
for k, sx in enumerate((-1, 1)): gd = V2(f"G_g{k}", (X + sx * 1.15, .5, 0), "suit", "coat", None, skin=1, hair=0); ex(gd, "neutral", 714, False); gd.arms("hips", 715); hops(gd, 730 + k * 7, 850, 24, .05); ex(gd, "shock", 774 + k * 3)
cr_ = [sparkles("G_sp", (X, -.3, 1.4), 1.0, 12, 818, 852, seed=4, size=.09)]
stext("G_t1", "THE PRINCE", 759, 794, .42, (1, .85, .2), y=.47); stext("G_t2", "THE BOSS", 814, 851, .46, (1, .85, .2), y=.47)

# ===== H: konuşma ve iptal (X=420) =====
X = 420
tstand("H_", X, 11); pitch("H_", X); rH = referee("H_r", (X - .7, -.4, 0)); ex(rH, "neutral", 846, False); rH.arms("hips", 848); hops(rH, 858, 1000, 19, .05); ex(rH, "shock", 872); ex(rH, "neutral", 928); ex(rH, "sad", 960); rH.arms("shrug", 962); ex(rH, "neutral", 990)
pH = prince("H_p", (X + 3.6, -.5, 0)); ex(pH, "angry", 846, False); pH.walk(853, 898, -2.9, 0, 5); pH.arm("L", "point", 904); pH.arm("R", "up", 906); hops(pH, 904, 998, 11, .13); ex(pH, "smug", 1006); pH.arms("hips", 1008); hops(pH, 1012, 1040, 11, .16)
for k in range(3): bl = EM(f"H_bb{k}", (X + .2 - .12 * k, -.6, 2.15 + .1 * k)); C(f"H_bc{k}", .42, (1, 1, 1), (0, 0, 0), 1.25, .8, .04, bl); T(f"H_bt{k}", ("!!!", "?!", "NO GOAL")[k], (0, -.03, 0), (.34, .34, .2)[k], (.8, .15, .15), bl, False); show(bl, (905, 922, 942)[k], (921, 941, 966)[k], 1, 3)
kH = [kuw(f"H_k{k}", (X + (-1.9, 1.95)[k], .9, 0), k) for k in range(2)]
for k, t in enumerate(kH): ex(t, "angry", 846, False); t.arms("hips", 848); hops(t, 860 + k * 8, 1000, 23, .07); ex(t, "happy", 1008 + k * 3); t.arms("up", 1010 + k * 3); hops(t, 1012 + k * 3, 1040, 9, .26)
rH.arms("up", 1002); ex(rH, "angry", 1002); hops(rH, 1002, 1040, 9, .2)
sH = scoreb("H_sb", (X, 1.0, 2.8), [(846, 1019, "4 - 1", (1, .85, .2)), (1020, None, "3 - 1", (1, .4, .3))], .95); xh = [S(f"H_x{k}", [(-1.0, .4 * k), (1.0, -.4 * k)], .12, (.92, .2, .2), (X, .8, 2.75)) for k in (-1, 1)]; [show(q, 1004 + i * 4, 1019) for i, q in enumerate(xh)]; pulse(sH, .04, 11)
stext("H_t3", "CANCELLED!", 1003, 1039, .46, (1, .35, .28), y=.47)

# ===== I: İspanya 1982 (X=480) =====
X = 480
R("I_bg", 40, 30, (.95, .5, .2), (X, 5, 5)); C("I_sun", 1.9, (1, .85, .3), (X, 4.9, 2.4), 1, 1, .05); rays("I_ry", (X, 4.95, 2.4), 16, 18, (1, .62, .28), 1, None, .025); floor("I_fl", X - 12, X + 12, -9, 5, 12, 7, (.86, .62, .36), (.8, .56, .32))
rI = referee("I_r", (X - .8, 0, 0)); pI = prince("I_p", (X + .8, 0, 0)); tI = trophy("I_t", (X, -.1, 1.0), 1.15); _wave_mod(tI, "rotation_euler", 1, .14, 10); sparkles("I_sp", (X, -.3, 1.1), .8, 16, 1042, 1156, seed=6, size=.09)
for k, t in enumerate((rI, pI)): ex(t, ("shock", "smug")[k], 1034, False); t.arms(("shrug", "hips")[k], 1036); hops(t, 1044 + k * 6, 1156, 13, .15); ex(t, ("sad", "happy")[k], 1100); t.arms(("hips", "up")[k], 1102)
stext("I_t1", "TRUE STORY", 1047, 1080, .42, (1, 1, 1), y=.47); stext("I_t2", "SPAIN 1982", 1083, 1155, .46, (1, .9, .3), y=.47)

# ===== J: yine gol (X=540) =====
X = 540
tstand("J_", X, 13); pitch("J_", X); goal("J_g", X, 1.8)
fJ = fra("J_f", (X - .9, -.8, 0), 0); ex(fJ, "angry", 1150, False); hops(fJ, 1158, 1196, 11, .1); kleg(fJ, 1207); fJ.hop(1206, .14); ex(fJ, "happy", 1218); fJ.arms("up", 1219); hops(fJ, 1220, 1270, 9, .24)
f2 = fra("J_f2", (X - 1.7, .1, 0), 1); ex(f2, "neutral", 1150, False); f2.arms("hips", 1152); hops(f2, 1160, 1206, 13, .08); ex(f2, "happy", 1220); f2.arms("up", 1221); hops(f2, 1223, 1270, 10, .22)
kJ = V2("J_k", (X + .15, 1.4, 0), "kb", "knit", skin=1, hair=0); ex(kJ, "neutral", 1150, False); kJ.arms("up", 1152); hops(kJ, 1160, 1206, 10, .1); ex(kJ, "shock", 1212); keys(kJ.root, "location", [(1206, (X + .15, 1.4, 0)), (1214, (X - .55, 1.4, .15)), (1224, (X - .55, 1.4, 0))])
bJ = make_ball("J_b", (X - .45, -1.0, .19), 1, **BL); keys(bJ, "location", [(1207, (X - .45, -1.0, .19)), (1213, (X + .4, .6, 1.1)), (1219, (X + .75, 1.95, 1.25)), (1227, (X + .75, 1.9, .19))]); spin(bJ, .2)
pJ = prince("J_p", (X + 1.35, -.3, 0)); ex(pJ, "smug", 1150, False); pJ.arms("hips", 1152); hops(pJ, 1158, 1206, 12, .1); ex(pJ, "shock", 1218); pJ.arms("up", 1219); ex(pJ, "sad", 1244); pJ.arms("shrug", 1246); hops(pJ, 1222, 1270, 12, .1)
sJ = scoreb("J_sb", (X, 1.0, 2.8), [(1148, 1234, "3 - 1", (1, .85, .2)), (1235, None, "4 - 1", (.4, .95, .5))], .95); pulse(sJ, .04, 12); confetti("J_cf", X, 4.2, 4.2, 1218, 1270, 50, 8)
stext("J_t1", "GOAL. AGAIN.", 1208, 1234, .42, (.5, 1, .55), y=.47); stext("J_t2", "4 - 1 ANYWAY", 1240, 1269, .4, (1, .85, .2), y=.47)

# ===== K: ceza (X=600) =====
X = 600
R("K_bg", 40, 30, (.24, .3, .5), (X, 5, 5)); rays("K_ry", (X, 4.9, 1.7), 14, 16, (.3, .37, .6), 1, None, .03); floor("K_fl", X - 12, X + 12, -9, 5, 12, 7, (.5, .46, .56), (.45, .41, .51))
pK = prince("K_p", (X - .2, 0, 0)); ex(pK, "smug", 1264, False); pK.arms("hips", 1266); hops(pK, 1272, 1314, 11, .12); ex(pK, "shock", 1294); pK.arms("up", 1295)
pp = EM("K_pp", (X + .78, -.3, 1.7)); R("K_p1", .85, 1.1, (.99, .97, .9), (0, 0, 0), .045, pp); T("K_p2", "FINE", (0, -.03, .22), .27, (.85, .15, .15), pp, False); [S(f"K_l{k}", [(-.28, 0), (.28, 0)], .022, (.5, .5, .55), (0, -.03, -.05 - k * .13), pp) for k in range(3)]; show(pp, 1290); _wave_mod(pp, "rotation_euler", 1, .12, 8)
for k in range(6): o = C(f"K_co{k}", .12, (1, .82, .2), (X - .2, -.2, 1.0), 1, 1, .025); show(o, 1296 + k * 2); keys(o, "location", [(1296 + k * 2, (X - .2, -.2, 1.0)), (1304 + k * 2, (X - 1.0 + k * .35, -.4, 2.3)), (1318 + k * 2, (X - 1.5 + k * .55, -.5, .1))])
X = 660
R("M_bg", 40, 30, (.42, .45, .5), (X, 5, 5)); floor("M_fl", X - 12, X + 12, -9, 5, 12, 7, (.36, .5, .38), (.32, .45, .34)); [S(f"M_rn{k}", [(0, 0), (-.05, -.22)], .02, (.75, .82, .92), (X - 1.9 + (k * .37) % 3.8, 1.5, 3.0)) for k in ()]
rM = referee("M_r", (X, 0, 0)); ex(rM, "neutral", 1308, False); rM.arms("shrug", 1314); hops(rM, 1316, 1366, 12, .14); ex(rM, "sad", 1340); wM = whistle("M_w", (X + .7, -.3, 1.3), .8); keys(wM, "location", [(1338, (X + .7, -.3, 1.3)), (1350, (X + .7, -.3, 2.2)), (1362, (X + .65, -.3, .3)), (1367, (X + .65, -.3, .45)), (1372, (X + .65, -.3, .3))]); spin(wM, .1); rM.walk(1366, 1392, -.55, 0, 6); hops(rM, 1394, 1409, 7, .08)
xm = [S(f"M_x{k}", [(-.45, .45 * k), (.45, -.45 * k)], .1, (.92, .2, .2), (X + .65, -.5, .4)) for k in (-1, 1)]; [show(q, 1376 + i * 4) for i, q in enumerate(xm)]
stext("K_t1", "FINED!", 1293, 1313, .48, (1, .35, .28), y=.47); stext("M_t1", "AND YOU?", 1318, 1338, .44, (1, 1, 1), y=.47); stext("M_t2", "NEVER AGAIN", 1344, 1408, .42, (1, .35, .28), y=.47)

# ===== L: soru (X=720) =====
X = 720
R("L_l", 10, 30, (.2, .5, .85), (X - 5, 5, 5)); R("L_r", 10, 30, (.95, .45, .25), (X + 5, 5.01, 5)); S("L_m", [(0, -6), (0, 12)], .08, (1, 1, 1), (X, 4.8, 0)); rL = referee("L_rf", (X - .6, .2, 0)); pL = prince("L_p", (X + .65, .2, 0))
ex(rL, "neutral", 1404, False); rL.arms("shrug", 1406); hops(rL, 1412, END - 2, 12, .13); ex(pL, "angry", 1404, False); pL.arm("L", "point", 1406); pL.arm("R", "hold", 1406); hops(pL, 1417, END - 2, 11, .15); ex(rL, "shock", 1440); rL.arms("up", 1456); ex(rL, "angry", 1456); ex(pL, "shock", 1460)
stext("L_t0", "BE HONEST...", 1411, 1438, .36, (1, 1, 1), y=.47); stext("L_t1", "SAY NO?", 1440, None, .52, (1, .85, .2), y=.47); stext("L_t3", "A TRUE FOOTBALL\nSTORY EVERY DAY", 1448, None, .17, (1, 1, 1), y=.36)

SHOTS = [
    sh(1, 50, 0, (.4, -4.9, 1.0), (-.1, -4.6, 1.5), (.1, .2, 1.35), (.05, .2, 1.55)), sh(51, 93, 0, (-.9, -4.4, 1.2), (.2, -4.7, 1.7), (0, .2, 1.35), (0, .4, 1.7)), sh(94, 148, 0, (1.3, -3.9, .7), (.6, -3.3, 1.2), (.5, -.2, 1.25)), sh(149, 180, 0, (.2, -3.4, 1.4), (.6, -2.9, 1.5), (.55, -.4, 1.35)), sh(181, 228, 0, (-.7, -5.4, 1.3), (.2, -5.6, 1.6), (0, .2, 1.35)), sh(229, 245, 0, (-.5, -3.2, 1.4), (-.7, -2.8, 1.5), (-.65, -.4, 1.45)),
    sh(246, 284, 60, (.3, -4.2, 1.5), (-.1, -3.6, 1.7), (0, 0, 1.75)), sh(285, 353, 60, (-.9, -5.2, 1.0), (.2, -5.0, 1.6), (0, .3, 1.35), (0, .3, 1.65)), sh(354, 393, 60, (-.4, -4.8, .8), (1.2, -4.6, 1.2), (0, 0, 1.1), (1.0, 0, 1.2)),
    sh(394, 443, 120, (.8, -5.0, 1.1), (0, -4.6, 1.7), (0, .2, 1.4), (0, .2, 1.65)), sh(444, 483, 120, (-.8, -4.8, 1.3), (.3, -4.4, 1.4), (0, .2, 1.15)), sh(484, 548, 120, (-1.2, -5.4, 1.0), (.3, -5.4, 1.7), (-.3, .2, 1.2), (.1, .4, 1.65)),
    sh(549, 603, 180, (-.6, -4.2, 1.2), (.4, -3.6, 1.5), (.2, 0, 1.25)), sh(604, 660, 240, (-.8, -3.8, 2.2), (.4, -1.5, 2.6), (0, 3, 2.1), (.3, 3, 2.3)),
    sh(661, 719, 300, (.9, -5.4, 1.0), (-.2, -4.6, 1.5), (0, .1, 1.3), (0, .1, 1.4)), sh(720, 769, 360, (-.7, -4.8, 1.2), (.1, -3.6, 1.5), (0, .5, 1.4)), sh(770, 852, 360, (1.0, -4.2, .7), (-.2, -4.4, 1.4), (0, 0, 1.3)),
    sh(853, 904, 420, (1.2, -5.0, .8), (.3, -4.8, 1.4), (.9, -.2, 1.2), (.1, -.2, 1.4)), sh(905, 950, 420, (-.6, -4.4, 1.4), (.2, -3.9, 1.6), (0, -.3, 1.45)), sh(951, 1000, 420, (-.2, -3.6, 1.3), (-.6, -2.5, 1.45), (-.6, -.4, 1.4), (-.7, -.4, 1.42)), sh(1001, 1039, 420, (.5, -5.4, 1.1), (0, -5.0, 1.8), (0, .2, 1.4), (0, .4, 1.8)),
    sh(1040, 1081, 480, (-.7, -4.8, 1.0), (.2, -4.4, 1.5), (0, 0, 1.3)), sh(1082, 1155, 480, (.9, -5.4, 1.6), (0, -4.0, 1.4), (0, 0, 1.45), (0, 0, 1.3)),
    sh(1156, 1217, 540, (-1.0, -5.6, 1.0), (.2, -5.2, 1.4), (-.1, .3, 1.25), (0, .4, 1.45)), sh(1218, 1269, 540, (.9, -5.2, 1.3), (.1, -5.6, 1.8), (.1, .2, 1.5), (0, .4, 1.75)),
    sh(1270, 1313, 600, (-.6, -4.2, 1.2), (.4, -3.8, 1.5), (.15, 0, 1.4)), sh(1314, 1358, 660, (.7, -4.2, 1.2), (.1, -4.4, 1.4), (.2, 0, 1.25)), sh(1359, 1408, 660, (.5, -4.6, .8), (0, -4.2, 1.3), (.1, 0, 1.0), (0, 0, 1.1)),
    sh(1409, 1438, 720, (-.5, -4.2, 1.2), (.2, -3.9, 1.4), (0, .2, 1.35)), sh(1439, END, 720, (.5, -4.4, 1.2), (0, -4.7, 1.6), (0, .2, 1.45), (0, .2, 1.6)),
]
SHOTS = amp_shots(split_shots(SHOTS, 45), .9, 1.2)
finalize(SHOTS, D + r"\prince\ts2_prince.blend", shake=.012)
ncull = cull(SHOTS); bpy.ops.wm.save_as_mainfile(filepath=D + r"\prince\ts2_prince.blend")
result = {"cull": ncull, "objects": len(bpy.data.objects), "shots": len(SHOTS)}
