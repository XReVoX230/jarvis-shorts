# TRUE STORIES 2D — Drogba / Ivory Coast 2005 (Goal Lore). Orijinal çizim; arma/logo/yüz benzerliği yok.
# Zamanlar drogba/timing.json + words.json'dan okunur. Arka planda çalıştır: blender -b --python ts2_drogba.py
import json
D0 = r"C:\Users\burak\Desktop\Claude\ts2"
TM = json.load(open(D0 + r"\drogba2\timing.json")); WD = json.load(open(D0 + r"\drogba2\words.json"))["words"]
END_ = int(TM["end"] * 30)
src = open(D0 + r"\ts2_kaiser.py", encoding="utf-8").read().split("# ===== A:")[0].replace("END = 1298", f"END = {END_}").replace(r"\kaiser", r"\drogba2")
exec(src, globals())
def B(i): return int(TM["starts"][i] * 30) + 1 if i < len(TM["starts"]) else END + 1
def W(i, w, n=0):
    L = [x for x in WD[i] if x["w"].lower().strip(".,!?'") == w.lower()]
    return int((TM["starts"][i] + L[n]["s"]) * 30) + 1
for k_, c_ in dict(civ=(.98, .52, .1), cmr=(.1, .58, .3), egy=(.86, .16, .2), sud=(.92, .93, .95), gov=(.2, .36, .62), reb=(.6, .3, .22), cam=(.36, .4, .5)).items(): OUTFITS[k_] = dict(shirt=c_, hat=None, hatc=None, belt=None)
Toon.ARM["pray"] = ((.27, .8), (.055, 1.0)); Toon.ARM["mic"] = ((.33, .88), (.17, 1.13))
OR, GR, WH, RD, YE = (.98, .52, .1), (.1, .62, .36), (.98, .98, .96), (1, .35, .28), (1, .85, .2)
def civ(n, loc, k=0, num=None, **kw):
    return pl(n, loc, "civ", (3, 2, 3)[k % 3], (0, 2)[k % 2], num or (4, 5, 6, 8, 9)[k % 5])
def hero(n, loc):      # "sen": beyaz bantlı 7 numara
    t = pl(n, loc, "civ", 3, 0, 7); _bb(t, _stroke(n + "_band", [(-.33, H + .15), (-.12, H + .185), (.12, H + .185), (.33, H + .15)], .04, WH), (0, -.05, 0)); return t
def dro(n, loc):       # 11 numara: uzun siyah saç (genel çizim)
    t = pl(n, loc, "civ", 3, 2, 11); t.root.scale = (1.1,) * 3
    for sx in (-1, 1):
        for j in range(3): _bb(t, _stroke(f"{n}_lk{sx}{j}", [(sx * (.27 + .035 * j), H + .16), (sx * (.35 + .03 * j), H - .06), (sx * (.31 + .045 * j), H - .3)], .04, (.1, .08, .09)), (0, .012 + .002 * j, 0))
    return t
def soldier(n, loc, side):
    t = V2(n, loc, side, None, None, skin=3 if side == "gov" else 2, hair=0)
    c = (.16, .28, .5) if side == "gov" else (.42, .2, .15)
    _bb(t, _poly(n + "_hl", [(-.37, 0), (.37, 0), (.33, .16), (.18, .28), (-.18, .28), (-.33, .16)], c, .03), (0, -.05, H + .13)); return t
def rifle(n, loc, s=1.0, parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; PL(n + "a", [(-.6, .05), (-.6, -.1), (-.28, -.03), (.1, -.03), (.1, .06), (-.28, .06)], (.5, .3, .17), (0, 0, 0), .025, g); R(n + "b", .55, .045, (.3, .32, .36), (.36, -.004, .03), .02, g); R(n + "c", .09, .2, (.25, .26, .3), (-.08, -.006, -.12), .02, g); return g
def pray(t, f):
    t.arms("pray", f)
    for s_ in "LR": h = t.p["hand" + s_]; h.location.y = -.06; h.keyframe_insert("location", index=1, frame=f)
def kneel(t, f, d=7):
    z = t.root.scale[0] * .27; o = bpy.data.objects[t.name + "_shd"]
    keys(t.root, "location", [(f, 0.0), (f + d, -z)], 2); keys(o, "location", [(f, .012), (f + d, .283)], 2)
    for s_, sx in (("L", -1), ("R", 1)): t._leg(s_, (sx * .1, .27), (sx * .12, .03), f); t._leg(s_, (sx * .15, .3), (sx * .36, .31), f + d)
def live(n, loc, f0, f1=None, s=1.0):
    g = EM(n, loc); R(n + "b", .98, .4, (.88, .12, .15), (0, 0, 0), .045, g); T(n + "t", "LIVE", (.12, -.03, -.01), .26, WH, g, False); c = C(n + "d", .07, WH, (-.33, -.03, 0), 1, 1, 0, g); pulse(c, .35, 5); return show(g, f0, f1, s)
def tvcam(n, loc, s=1.0, d=1):       # d=1 sağa bakar
    g = EM(n, loc); g.scale = (s,) * 3
    for a in (-.32, 0, .32): S(f"{n}l{a}", [(0, 0), (a, -1.05)], .045, (.2, .21, .26), (0, .01, 0), g)
    R(n + "b", .8, .52, (.22, .24, .32), (0, 0, .2), .045, g); R(n + "o", .3, .32, (.14, .15, .2), (d * .52, .004, .2), .035, g); C(n + "g", .13, (.5, .82, .98), (d * .68, -.004, .2), .5, 1.1, .025, g)
    for k in (-1, 1): C(f"{n}r{k}", .19, (.3, .33, .42), (k * .2, .006, .56), 1, 1, .035, g)
    r_ = C(n + "e", .06, (1, .15, .15), (-d * .26, -.02, .33), 1, 1, .012, g); pulse(r_, .4, 5); return g
def mic(n, loc, s=1.0, parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; S(n + "s", [(0, 0), (0, -.3)], .045, (.15, .16, .2), (0, 0, 0), g); C(n + "h", .1, (.55, .58, .66), (0, -.01, .06), 1, 1.1, .025, g); R(n + "f", .2, .13, (.88, .12, .15), (0, -.02, -.12), .02, g); return g
def lockers(p, X, sh_=True):
    R(p + "bg", 40, 30, (.32, .62, .68), (X, 5, 5)); floor(p + "fl", X - 12, X + 12, -9, 5, 14, 8, (.8, .75, .68), (.74, .69, .62))
    for k in range(-4, 5):
        R(f"{p}lk{k}", 1.0, 2.7, ((.96, .62, .3), (.92, .55, .25))[k % 2], (X + k * 1.04, 4.6, 1.4), .035)
        for j in range(3): R(f"{p}lv{k}{j}", .5, .05, (.7, .38, .16), (X + k * 1.04, 4.58, 2.3 + j * .13), 0)
        if sh_ and k % 2: tee(f"{p}te{k}", (X + k * 1.04, 4.4, 1.3), OR, .8)
def tstand2(p, X, seed, cols):
    global CR
    o = CR; CR = cols; tstand(p, X, seed); CR = o
AFR = [OR, OR, GR, WH, (.98, .8, .2), (.2, .45, .9)]

# ===== A: hook, dizlerinin üstünde (X=0) =====
X = 0; w1 = W(0, "on"); wB = W(0, "Because"); wC = W(0, "Can")
lockers("A_", X); hA = hero("A_h", (X, -.55, 0)); ex(hA, "happy", 1, False); hA.arms("up", -6); hops(hA, 1, w1 - 12, 9, .26); kneel(hA, w1 - 4); pop(hA, w1 + 3); hA.eyes("dot", w1); hA.mouth("frown", w1); hA.brows("sad", w1); pray(hA, w1 + 3)
for k in range(4):
    t = civ(f"A_m{k}", (X + (-1.42, -.75, .78, 1.42)[k], (.1, .7, .7, .1)[k], 0), k); ex(t, "happy", 1, False); t.arms("up", -6); hops(t, 2 + k * 2, w1 - 11, 10, .22); kneel(t, w1 - 2 + k * 2); ex(t, "sad", w1 + k * 2); pray(t, w1 + 4 + k * 2)
confetti("A_cf", X, 4.4, 4.2, 1, w1 - 2, 50, 4); q = qmark("A_q", (X + .75, -.8, 2.0), W(0, "why"), .55, f_off=W(0, "begging") - 10); live("A_lv", (X - .95, -.7, 2.55), -10, W(0, "begging") - 12, .9)
for k in range(5):      # titreyen eller / ter
    o = PL(f"A_sw{k}", [(-.05, 0), (0, .13), (.05, 0), (0, -.06)], (.55, .85, 1), (0, 0, 0), .012); sx = (-1) ** k; f = W(0, "begging") - 8 + k * 4; keys(o, "location", [(f, (X + sx * .3, -.7, 1.45)), (f + 7, (X + sx * .5, -.7, 1.65)), (f + 18, (X + sx * .65, -.7, 1.0))]); show(o, f, f + 18)
V("A_t1", "WORLD CUP!", -12, w1 - 6, .5, YE, y=.47); V("A_t2", "ON YOUR KNEES?", w1, W(0, "begging") - 3, .38, y=.47); V("A_t3", "BEGGING?", W(0, "begging"), wB - 3, .5, RD, y=.47)

# ===== K: ülke savaşta (X=660) =====
X = 660
R("K_l", 10, 30, (.24, .46, .82), (X - 5, 5, 5)); R("K_r", 10, 30, (.86, .32, .26), (X + 5, 5.01, 5)); rays("K_ry", (X, 4.8, 1.6), 14, 14, (.95, .72, .3), 1, None, .05); floor("K_fl", X - 12, X + 12, -9, 4, 12, 7, (.86, .74, .52), (.8, .67, .46))
for sx, sd in ((-1, "gov"), (1, "reb")):
    for j in range(3):
        t = soldier(f"K_s{sx}{j}", (X + sx * (1.05 + .42 * j), .1 + .55 * j, 0), sd); ex(t, "angry", wB - 5, False); t.arm("R" if sx < 0 else "L", "point", wB - 4); t.arm("L" if sx < 0 else "R", "up", wB - 4); hops(t, wB + j * 3, wC + 80, 8, .18)
for k in range(5): hit(f"K_ht{k}", (X + (0, -.35, .4, -.1, .25)[k], -.4, (1.5, 2.1, 1.15, 2.4, 1.8)[k]), wB + 6 + k * 8, .75)
hK = hero("K_h", (X, -.6, -2.2)); ex(hK, "shock", wB - 4, False); keys(hK.root, "location", [(wC - 3, -2.2), (wC + 5, .16), (wC + 9, 0)], 2); hK.arms("shrug", wC); ex(hK, "angry", W(0, "stop")); hK.arms("point", W(0, "stop") - 2); [hK.hop(f, .15) for f in range(wC + 14, B(1), 9)]
V("K_t1", "AT WAR!", W(0, "war") - 3, wC - 4, .58, RD, y=.47); V("K_t2", "STOP IT?", wC + 4, B(1) - 3, .5, YE, y=.47)

# ===== B: ülke ikiye bölünmüş (X=60) =====
X = 60; f0 = B(1); fg = f0 + 8; fr = W(1, "Rebels")
R("B_bg", 40, 30, (.36, .74, .92), (X, 6, 5)); rays("B_ry", (X, 5.9, 2.2), 16, 18, (.44, .8, .96), 1, None, .02); floor("B_fl", X - 12, X + 12, -9, 5, 12, 7, (.86, .74, .52), (.8, .67, .46))
mp = EM("B_mp", (X, 1.2, 2.05)); mp.scale = (1.12,) * 3
MN = [(-1.0, .02), (-1.12, .4), (-.86, .72), (-.9, 1.02), (-.45, .96), (-.12, 1.1), (.2, .9), (.52, 1.02), (.95, .84), (1.08, .4), (1.0, .02), (.6, -.05), (.25, .07), (-.2, -.06), (-.62, .06)]
MS = [(-1.0, -.04), (-.62, 0), (-.2, -.12), (.25, .01), (.6, -.11), (1.0, -.04), (.88, -.4), (.94, -.82), (.4, -.8), (-.1, -.9), (-.55, -1.06), (-.9, -1.0), (-.84, -.6), (-1.08, -.34)]
n1 = PL("B_n", MN, OR, (0, 0, 0), .05, mp); s1 = PL("B_s", MS, OR, (0, .004, 0), .05, mp)
n2 = PL("B_n2", MN, (.88, .36, .28), (0, -.02, 0), .05, mp); s2 = PL("B_s2", MS, (.28, .5, .88), (0, -.016, 0), .05, mp); span(s2, fg); span(n2, fr)
for o, dz in ((n1, .13), (n2, .13), (s1, -.1), (s2, -.1)): keys(o, "location", [(fg - 8, 0), (fg, dz)], 2)
T("B_ns", "SOUTH", (0, -.06, -.55), .3, WH, mp); T("B_nn", "NORTH", (0, -.06, .6), .3, WH, mp); show(bpy.data.objects["B_ns"], fg + 2); show(bpy.data.objects["B_nn"], fr + 2); _wave_mod(mp, "rotation_euler", 1, .045, 13)
for sx, sd, ff in ((-1, "gov", fg), (1, "reb", fr)):
    t = soldier(f"B_s{sd}", (X + sx * 2.9, -.35, 0), sd); ex(t, "angry", f0 - 6, False); t.arms("hips", f0 - 6); t.walk(ff - 6, ff + 12, -sx * 1.85, 0, 4); t.arm("L" if sx > 0 else "R", "point", ff + 16); hops(t, ff + 20, B(2), 8, .16); hit(f"B_ht{sd}", (X, -.2, .75), ff + 16, .5)
V("B_t2", "GOVERNMENT", fg, fr - 4, .42, (.6, .8, 1), y=.47); V("B_t3", "REBELS", fr, B(2) - 3, .52, RD, y=.47)

# ===== C: tek forma (X=120) =====
X = 120; f0 = B(2); fo = W(2, "one")
R("C_l", 10, 30, (.28, .5, .88), (X - 5, 5, 5)); R("C_r", 10, 30, (.88, .36, .28), (X + 5, 5.01, 5)); floor("C_fl", X - 12, X + 12, -9, 4, 12, 7, G1, G2_)
bg = R("C_or", 20, 30, (1, .68, .2), (X, 4.7, 5)); span(bg, fo); r_ = rays("C_ry", (X, 4.6, 1.7), 14, 16, (1, .76, .32), fo, None, .05)
for k in range(4):
    sx = -1 if k < 2 else 1; x1 = (-.42, -1.2, .42, 1.2)[k]; t = (hero if k == 0 else (lambda n, l: civ(n, l, k)))(f"C_p{k}", (X + x1 + sx * 1.0, -.3 + .3 * (k % 2), 0)); ex(t, "neutral", f0 - 6, False); t.arms("hips", f0 - 6); t.walk(f0 + 3, fo - 6, -sx * 1.0, 0, 5); ex(t, "happy", fo - 3); t.arms("up", fo - 2); hops(t, fo + k * 2, B(3), 8, .28)
T("C_s", "SOUTH", (X - 1.0, 1.5, 2.5), .32, (.7, .85, 1)); T("C_n", "NORTH", (X + 1.0, 1.5, 2.5), .32, (1, .78, .7)); [show(bpy.data.objects[a], W(2, b), fo - 3) for a, b in (("C_n", "North"), ("C_s", "south"))]
te = tee("C_te", (X, .9, 2.55), OR, 1.9); show(te, fo, None, 1.9); _wave_mod(te, "rotation_euler", 1, .12, 9); sparkles("C_sp", (X, .8, 2.55), 1.2, 14, fo, B(3), seed=5, size=.1)
V("C_t1", "BOTH SIDES", f0 + 3, fo - 4, .44, y=.47); V("C_t2", "ONE SHIRT!", fo, B(3) - 3, .5, YE, y=.47)

# ===== D: Sudan 1-3 (X=180) =====
X = 180; f0 = B(3); f3 = W(3, "three"); fb = W(3, "But")
tstand2("D_", X, 5, AFR); pitch("D_", X); goal("D_g", X + .3, 3.0)
scoreb("D_sb", (X, 1.6, 2.75), [(f0 - 8, f3 - 1, "-", YE), (f3, None, "3 - 1", (.5, 1, .55))], 1.0, a="IVORY C.", b="SUDAN")
hD = hero("D_h", (X - .75, -.4, 0)); ex(hD, "angry", f0 - 6, False); hD.arms("hips", f0 - 6); kleg(hD, f0 + 14); ex(hD, "happy", f0 + 22); hD.arms("up", f0 + 22); hops(hD, f0 + 26, fb + 4, 8, .32)
b1 = make_ball("D_b", (X - .3, -.6, .19), 1.0, **BL); spin(b1, .3); keys(b1, "location", [(f0 + 13, (X - .3, -.6, .19)), (f0 + 22, (X + 1.2, 3.1, 1.25)), (f0 + 30, (X + 1.2, 3.2, .25))])
gkD = pl("D_gk", (X + .1, 2.6, 0), "sud", 3, 0, 1); ex(gkD, "shock", f0 - 6, False); gkD.arms("up", f0 + 12); hops(gkD, f0 + 14, fb, 10, .3)
for k in range(2): t = civ(f"D_m{k}", (X + (-1.6, 1.25)[k], (.4, .2)[k], 0), k); ex(t, "neutral", f0 - 6, False); t.arms("hips", f0 - 5); ex(t, "happy", f0 + 22 + k); t.arms("up", f0 + 23 + k); hops(t, f0 + 26 + k * 3, fb + 4, 9, .28)
V("D_t1", "GOAL!", f0 + 22, f3 - 3, .6, YE, y=.47); V("D_t2", "3 - 1!", f3, fb - 3, .56, (.5, 1, .55), y=.47)

# ===== L: radyo başında bekleyiş (X=720) =====
X = 720; fw = W(3, "win"); fout = W(3, "out")
R("L_bg", 40, 30, (.16, .2, .42), (X, 5, 5)); rays("L_ry", (X, 4.9, 1.3), 14, 16, (.2, .26, .52), 1, None, .03); floor("L_fl", X - 12, X + 12, -9, 5, 12, 7, (.24, .5, .34), (.2, .44, .3))
rd = EM("L_rd", (X, -.55, .55)); R("L_r1", 1.0, .62, (.85, .3, .25), (0, 0, 0), .05, rd); C("L_r2", .2, (.2, .2, .26), (-.24, -.02, -.02), 1, 1, .025, rd); C("L_r3", .1, (.5, .5, .58), (-.24, -.03, -.02), 1, 1, 0, rd); R("L_r4", .36, .15, (1, .9, .55), (.22, -.02, .12), .02, rd); S("L_r5", [(.38, .3), (.6, .95)], .025, (.75, .78, .84), (0, .01, 0), rd); _wave_mod(rd, "rotation_euler", 1, .07, 4)
for k in range(3): a_ = S(f"L_w{k}", [((.1 + .1 * k) * math.cos(b), (.1 + .1 * k) * math.sin(b)) for b in (.9, 1.25, 1.57, 1.9, 2.25)], .04, YE, (X, -.5, .95)); show(a_, fb + 4 + k * 3); _wave_mod(a_, "location", 2, .06, 7, k)
for k in range(3): t = (hero if k == 1 else (lambda n, l: civ(n, l, k)))(f"L_p{k}", (X + (-1.05, 0, 1.05)[k], (.2, .5, .2)[k], 0)); ex(t, "shock", fb - 6, False); t.arms("shrug", fb - 6); hops(t, fb + k * 3, B(4), 8, .16); ex(t, "sad", fout + k); t.arms("up", fout + k)
sweat("L_sw", X, fb, B(4))
V("L_t1", "CAMEROON?", fb, fout - 6, .46, (.5, 1, .55), y=.47); V("L_t2", "YOU'RE OUT!", fout - 3, B(4) - 2, .46, RD, y=.47)

# ===== E: penaltı (X=240) =====
X = 240; f0 = B(4); fs = W(4, "Final"); fp = W(4, "Penalty"); fh = W(5, "hits")
tstand2("E_", X, 9, [(.86, .16, .2), WH, (.2, .2, .24), (.86, .16, .2)]); pitch("E_", X); goal("E_g", X, 3.0)
show(scoreb("E_sb", (X, 1.6, 2.8), [(f0 - 8, None, "1 - 1", YE)], .95, a="EGYPT", b="CAMEROON"), f0 - 8, fp - 6, .95)
tk = pl("E_t", (X - 1.05, -.75, 0), "cmr", 3, 0, 3); ex(tk, "neutral", f0 - 6, False); tk.arms("hips", f0 - 6); hops(tk, f0 + 6, fp - 4, 9, .1); ex(tk, "angry", fp); tk.walk(fp + 6, fh - 12, .6, 0, 4); kleg(tk, fh - 5); ex(tk, "shock", fh + 5); tk.arms("up", fh + 5)
gk = pl("E_k", (X, 2.6, 0), "egy", 1, 0, 1); ex(gk, "shock", f0 - 6, False); [gk.arms(("up", "hips")[k % 2], f0 - 2 + k * 7) for k in range(max(2, (fh - f0) // 7))]; hops(gk, f0, fh - 6, 7, .16); keys(gk.root, "location", [(fh - 6, X), (fh + 3, X - .9)], 0)
b2 = make_ball("E_b", (X - .15, -.9, .19), 1.0, **BL); keys(b2, "location", [(fh - 6, (X - .15, -.9, .19)), (fh, (X + 1.85, 2.8, 1.15)), (fh + 9, (X + 2.6, .8, 1.9)), (fh + 18, (X + 3.6, -.6, .3))]); spin(b2, .2)
hit("E_ht", (X + 1.75, 2.5, 1.2), fh, 1.3); hit("E_ht2", (X + 1.55, 2.4, 1.5), fh + 5, .9)
ck = EM("E_ck", (X + 1.05, -.2, 2.2)); C("E_c1", .36, (.97, .96, .92), (0, 0, 0), 1, 1, .05, ck); S("E_c2", [(0, 0), (0, .24)], .03, (.85, .15, .15), (0, -.03, 0), ck); show(ck, fs, fp); spin(bpy.data.objects["E_c2"], .35); pulse(ck, .1, 5)
V("E_t1", "1 - 1", f0, fs - 3, .56, YE, y=.47); V("E_t2", "FINAL SECONDS", fs, fp - 3, .4, RD, y=.47); V("E_t3", "PENALTY!", fp, fh - 4, .5, RD, y=.47); V("E_t4", "THE POST!", fh, W(5, "Ivory") - 2, .52, YE, y=.47)

# ===== F: Dünya Kupası (X=300) =====
X = 300; f0 = W(5, "Ivory")
R("F_bg", 40, 30, (1, .62, .16), (X, 5, 5)); rays("F_ry", (X, 4.9, 1.9), 14, 16, (1, .72, .28), 1, None, .06); floor("F_fl", X - 12, X + 12, -9, 5, 12, 7, G1, G2_)
for k in range(5): t = (hero if k == 0 else (lambda n, l: civ(n, l, k)))(f"F_p{k}", (X + (0, -.95, .95, -1.45, 1.45)[k], (-.4, 0, 0, .7, .7)[k], 0)); ex(t, "happy", f0 - 6, False); t.arms("up", f0 - 6); hops(t, f0 - 2 + k * 2, B(6) + 4, 8, .36)
tr = trophy("F_tr", (X, .5, 2.55), 1.35); show(tr, f0 + 4, None, 1.35); _wave_mod(tr, "rotation_euler", 1, .14, 9); confetti("F_cf", X, 4.4, 4.4, f0, B(6), 80, 6); sparkles("F_sp", (X, .4, 2.55), 1.1, 12, f0 + 4, B(6), seed=3, size=.1)
V("F_t1", "IVORY COAST!", f0 + 2, B(6) - 3, .46, WH, y=.47)

# ===== G: soyunma odası, kamera (X=360) =====
X = 360; f0 = B(6); fc = W(6, "camera") - 6; fd = W(6, "Didier")
lockers("G_", X); confetti("G_cf", X, 4.4, 4.2, f0, fc + 10, 70, 8)
for k in range(4): t = (hero if k == 0 else (lambda n, l: civ(n, l, k)))(f"G_p{k}", (X + (-.35, .4, 1.1, 1.6)[k], (-.2, .3, -.1, .6)[k], 0)); ex(t, "happy", f0 - 6, False); t.arms("up", f0 - 6); hops(t, f0 + k * 3, fc, 8, .34); ex(t, "shock", fc + 6 + k); t.arms("hips", fc + 7 + k); hops(t, fc + 12 + k * 3, B(7), 10, .12)
[hit(f"G_ht{k}", (X + (-.9, .9, .1)[k], -.7, (2.0, 2.2, 2.4)[k]), f0 + 4 + k * 8, .6) for k in range(3)]
tc = tvcam("G_tc", (X - 3.2, -.5, 1.1), 1.0); keys(tc, "location", [(fc - 6, X - 3.2), (fc + 10, X - 1.3)], 0); live("G_lv", (X + .85, -.6, 2.5), fc + 8, None, .95)
V("G_t1", "PARTY!", f0, fc - 4, .56, YE, y=.47); V("G_t2", "LIVE ON TV", fc, fd - 3, .46, RD, y=.47)

# ===== M: mikrofon (X=780) =====
X = 780
R("M_bg", 40, 30, (.98, .5, .14), (X, 5, 5)); rays("M_ry", (X, 4.9, 1.7), 14, 16, (1, .6, .24), 1, None, .04); floor("M_fl", X - 12, X + 12, -9, 5, 12, 7, (.8, .75, .68), (.74, .69, .62))
dM = dro("M_d", (X, -.35, 0)); ex(dM, "neutral", fd - 6, False); dM.arms("hips", fd - 6); fm = W(6, "takes"); dM.arm("R", "mic", fm); mc = mic("M_mc", (.2, -.09, 1.2), 1.0, dM.bb); show(mc, fm - 2); talk(dM, fm + 8, B(7), "flat"); hops(dM, fd, B(7), 11, .1)
for k in range(2): t = civ(f"M_m{k}", (X + (-1.15, 1.15)[k], .6, 0), k + 1); ex(t, "neutral", fd - 6, False); t.arms("hips", fd - 5); hops(t, fd + 4 + k * 4, B(7), 12, .1)
V("M_t1", "DIDIER DROGBA", fd + 2, B(7) - 3, .38, WH, y=.47)

# ===== H: diz çöküyorlar (X=420) =====
X = 420; f0 = B(7); fk = W(7, "drops"); fpz = W(7, "Please"); fl = W(7, "Lay")
lockers("H_", X); live("H_lv", (X - 1.0, -.7, 2.55), f0 - 8, fpz - 5, .9)
P_ = [dro("H_d", (X, -.55, 0)), hero("H_h", (X - .85, -.15, 0))] + [civ(f"H_m{k}", (X + (.85, -1.5, 1.5, -.45, .5)[k], (-.15, .5, .5, .95, .95)[k], 0), k) for k in range(5)]
for i, t in enumerate(P_):
    ex(t, "neutral", f0 - 6, False); t.arms("hips", f0 - 6); hops(t, f0 - 2 + i, fk - 10, 8, .1); kneel(t, fk + i * 2); ex(t, "sad", fk + 2 + i * 2)
    if i: pray(t, fk + 8 + i * 2)
    [t.p["head"].keyframe_insert("scale", frame=fk) for _ in (0,)]
dH = P_[0]; dH.arm("R", "mic", fk - 4); dH.arm("L", "shrug", fk + 8); mic("H_mc", (.2, -.09, 1.2), 1.0, dH.bb); talk(dH, fpz, B(8) + 4, "frown"); [dH.arm("L", ("up", "shrug")[k % 2], fpz + k * 9) for k in range(max(1, (B(8) - fpz) // 9))]
V("H_t1", "ON THEIR KNEES", fk, fpz - 3, .38, y=.47); V("H_t2", "PLEASE!", fpz, fl - 3, .56, YE, y=.47)

# ===== N: silahları bırakın (X=840) =====
X = 840
R("N_l", 10, 30, (.28, .5, .88), (X - 5, 5, 5)); R("N_r", 10, 30, (.88, .36, .28), (X + 5, 5.01, 5)); floor("N_fl", X - 12, X + 12, -9, 4, 12, 7, (.86, .74, .52), (.8, .67, .46))
tv = EM("N_tv", (X, 1.0, 2.35)); R("N_t1", 1.7, 1.2, (.42, .28, .2), (0, 0, 0), .06, tv); R("N_t2", 1.42, .94, (1, .6, .24), (0, -.01, 0), .03, tv); [S(f"N_a{s_}", [(0, .6), (s_ * .4, 1.05)], .03, (.6, .62, .7), (0, .01, 0), tv) for s_ in (-1, 1)]
[(C(f"N_h{k}", .13, SKINS[3], (x, -.03, .06), 1, 1, .02, tv), C(f"N_b{k}", .13, OR, (x, -.025, -.2), 1, 1.1, .02, tv), C(f"N_c{k}", .13, (.12, .1, .1), (x, -.035, .14), 1, .5, 0, tv)) for k, x in enumerate((-.42, 0, .42))]; _wave_mod(tv, "rotation_euler", 1, .05, 7)
for sx, sd in ((-1, "gov"), (1, "reb")):
    t = soldier(f"N_s{sd}", (X + sx * .95, -.2, 0), sd); ex(t, "angry", fl - 6, False); t.arms("hold", fl - 6); fdp = W(7, "weapons") + (2 if sx > 0 else 0); ex(t, "shock", fl + 4); hops(t, fl, fdp - 4, 9, .12); ex(t, "sad", fdp + 2); t.arms("shrug", fdp + 2)
    r2 = rifle(f"N_r{sd}", (X + sx * .95, -.5, .85), .95); r2.scale = (.95 * -sx, .95, .95); keys(r2, "location", [(fdp - 1, .85), (fdp + 6, .12), (fdp + 9, .2), (fdp + 12, .12)], 2); keys(r2, "rotation_euler", [(fdp - 1, -.35 * -sx), (fdp + 6, 0)], 1); puff(f"N_pf{sd}", (X + sx * .95, -.55, .15), fdp + 5)
V("N_t1", "PUT THEM DOWN!", fl, B(8) - 3, .38, WH, y=.47)

# ===== I: ateşkes (X=480) =====
X = 480; f0 = B(8); fb2 = W(8, "But"); fce = W(8, "ceasefire")
R("I_bg", 40, 30, (.3, .34, .56), (X, 6, 5)); d2 = R("I_b2", 40, 30, (.45, .8, .97), (X, 5.8, 5)); span(d2, fb2); rays("I_ry", (X, 5.7, 2.3), 16, 18, (.56, .86, .99), fb2, None, .03); floor("I_fl", X - 12, X + 12, -9, 5, 12, 7, (.62, .74, .4), (.55, .68, .35))
for sx, sd in ((-1, "gov"), (1, "reb")):
    t = soldier(f"I_s{sd}", (X + sx * 1.25, -.2, 0), sd); ex(t, "angry", f0 - 6, False); t.arms("hips", f0 - 6); hops(t, f0 + (sx > 0) * 4, fb2 - 4, 9, .1); t.walk(fb2, fce - 8, -sx * .62, 0, 5); ex(t, "neutral", fb2); ex(t, "happy", fce); t.arm("R" if sx < 0 else "L", "point", fce - 4); t.arm("L" if sx < 0 else "R", "up", fce); hops(t, fce + 4, B(9) + 4, 9, .16)
cl = EM("I_cl", (X, .8, 2.3)); R("I_c1", 1.2, 1.2, WH, (0, 0, 0), .05, cl); R("I_c2", 1.2, .3, (.88, .15, .18), (0, -.01, .45), .03, cl); T("I_c3", "OCT\n2005", (0, -.03, -.14), .3, (.2, .2, .28), cl, False); show(cl, f0 - 6, fb2 - 2); cross("I_cx", (X, .5, 2.35), W(8, "night"), .55, fb2 - 2)
dv = EM("I_dv", (X, .4, 2.35)); C("I_d1", .3, WH, (0, 0, 0), 1.35, .75, .045, dv); C("I_d2", .17, WH, (.42, -.01, .2), 1, 1, .04, dv); PL("I_d3", [(-.05, 0), (.12, -.06), (-.05, -.1)], (1, .65, .15), (.6, .0, .22), .02, dv); C("I_d4", .03, (.1, .1, .12), (.47, -.03, .24), 1, 1, 0, dv); PL("I_d5", [(-.3, 0), (-.75, .2), (-.75, -.15)], WH, (-.05, .01, 0), .04, dv)
wg = EM("I_wg", (0, -.03, .05), dv); PL("I_d6", [(-.2, 0), (.2, 0), (.0, .62), (-.3, .6)], (.93, .96, 1), (0, 0, 0), .04, wg); _wave_mod(wg, "rotation_euler", 0, .8, 5); S("I_d7", [(.62, .12), (.85, 0), (1.0, .1)], .025, (.25, .6, .3), (0, -.03, 0), dv); show(dv, fb2 + 2); _wave_mod(dv, "location", 2, .12, 10); _wave_mod(dv, "location", 0, .15, 19)
V("I_t0", "OCTOBER 2005", f0 + 2, W(8, "It") - 3, .4, YE, y=.47); V("I_t1", "NOT THAT NIGHT", W(8, "It"), fb2 - 3, .38, RD, y=.47); V("I_t2", "CEASEFIRE!", fce - 3, B(9) - 3, .48, (.5, 1, .55), y=.47)

# ===== J: kapanış (X=540) =====
X = 540; f0 = B(9); ff = W(9, "knees"); fw = W(9, "And")
R("J_l", 10, 30, (1, .56, .14), (X - 5, 5, 5)); R("J_r", 10, 30, (.18, .55, .4), (X + 5, 5.01, 5)); S("J_m", [(0, -6), (0, 12)], .08, WH, (X, 4.8, 0)); hJ = hero("J_h", (X, -.3, 0)); J_ = [hJ] + [civ(f"J_p{k}", (X + (-.95, .95)[k], .35, 0), k) for k in range(2)]
for i, t in enumerate(J_): ex(t, "neutral", f0 - 6, False); t.arms("hips", f0 - 6); hops(t, f0, ff - 14, 9, .1); kneel(t, ff - 4 + i * 2); ex(t, "sad", ff + i * 2); pray(t, ff + 3 + i * 2); ex(t, "happy", W(9, "quiet") + i * 3)
hl = EM("J_hl", (X + .95, -.1, 1.85)); PL("J_h1", [(-.42, 0), (.42, 0), (.38, .2), (.2, .36), (-.2, .36), (-.38, .2)], (.34, .42, .26), (0, 0, 0), .045, hl); S("J_h2", [(-.46, 0), (.46, 0)], .045, (.26, .33, .2), (0, -.02, 0), hl); show(hl, fw); _wave_mod(hl, "rotation_euler", 1, .16, 7); S("J_f1", [(0, .34), (.03, .6), (0, .8)], .03, (.2, .6, .3), (0, .01, 0), hl); [C(f"J_f{k + 2}", .085, (1, .55, .65), (.1 * math.cos(k * 1.257), -.01, .84 + .1 * math.sin(k * 1.257)), 1, 1, .015, hl) for k in range(5)]; C("J_f8", .06, YE, (0, -.02, .84), 1, 1, .012, hl)
b3 = make_ball("J_b", (X - .95, -.1, 2.15), 1.7, **BL); show(b3, f0 + 3, None, 1.7); _wave_mod(b3, "rotation_euler", 1, .3, 9)
V("J_t1", "ONE TEAM", f0 + 2, fw - 3, .5, YE, y=.47); V("J_t2", "SILENCE.", fw + 6, None, .52, WH, y=.47); V("J_t3", "A TRUE FOOTBALL\nSTORY EVERY DAY", fw + 14, None, .17, WH, y=.35)

g_ = lambda a, b, X, *r: sh(a, b - 1, X, *r)
SHOTS = [
    g_(1, w1 - 5, 0, (.4, -5.4, 1.0), (0, -5.0, 1.6), (0, 0, 1.4)), g_(w1 - 5, W(0, "begging") - 4, 0, (-.6, -4.8, .6), (0, -4.3, 1.2), (0, -.3, 1.15)), g_(W(0, "begging") - 4, wB, 0, (.3, -3.7, 1.0), (0, -3.2, 1.2), (0, -.5, 1.15)),
    g_(wB, wC, 660, (.6, -5.6, .9), (0, -5.2, 1.6), (0, 0, 1.45)), g_(wC, B(1), 660, (-.6, -4.8, .8), (0, -4.3, 1.4), (0, -.3, 1.3)),
    g_(B(1), fr, 60, (-.8, -5.4, 1.1), (0, -5.1, 1.6), (-.1, .2, 1.55)), g_(fr, B(2), 60, (.8, -5.4, 1.1), (0, -5.1, 1.6), (.1, .2, 1.55)),
    g_(B(2), fo - 3, 120, (-.7, -5.6, 1.1), (0, -5.3, 1.6), (0, .1, 1.5)), g_(fo - 3, B(3), 120, (.6, -5.2, .9), (0, -4.9, 1.6), (0, .1, 1.5)),
    g_(B(3), f3 - 2, 180, (-.8, -5.6, 1.0), (.1, -5.2, 1.5), (.1, .4, 1.45)), g_(f3 - 2, fb, 180, (.6, -5.2, 1.3), (0, -4.9, 1.8), (0, .3, 1.65)), g_(fb, B(4), 720, (-.6, -5.2, 1.0), (0, -4.6, 1.4), (0, 0, 1.25)),
    g_(B(4), fp, 240, (.7, -5.9, 1.1), (0, -5.5, 1.7), (0, .5, 1.6)), g_(fp, fh - 7, 240, (-.9, -4.8, .7), (-.3, -4.2, 1.1), (-.2, .5, 1.15)), g_(fh - 7, W(5, "Ivory"), 240, (.5, -3.2, .9), (.9, -2.6, 1.2), (1.0, 2.6, 1.3)), g_(W(5, "Ivory"), B(6), 300, (.6, -5.6, .8), (0, -5.0, 1.7), (0, .1, 1.6)),
    g_(B(6), fc, 360, (-.7, -5.4, 1.0), (.1, -5.0, 1.6), (.15, 0, 1.45)), g_(fc, fd, 360, (.7, -5.6, 1.2), (0, -5.2, 1.6), (-.1, 0, 1.5)), g_(fd, B(7), 780, (-.5, -4.6, 1.0), (0, -3.9, 1.5), (0, 0, 1.4)),
    g_(B(7), fpz, 420, (.7, -5.6, 1.5), (0, -5.2, 1.4), (0, 0, 1.35)), g_(fpz, fl, 420, (-.4, -4.2, .8), (0, -3.3, 1.1), (0, -.5, 1.15)), g_(fl, B(8), 840, (.6, -5.6, 1.2), (0, -5.2, 1.6), (0, .1, 1.5)),
    g_(B(8), W(8, "It"), 480, (-.7, -5.6, 1.2), (0, -5.3, 1.6), (0, .1, 1.5)), g_(W(8, "It"), fb2, 480, (.6, -5.3, 1.2), (0, -5.0, 1.6), (0, .1, 1.5)), g_(fb2, B(9), 480, (.7, -5.4, 1.1), (0, -4.9, 1.7), (0, .1, 1.55)), g_(B(9), fw, 540, (-.6, -5.4, 1.2), (.1, -5.0, 1.5), (0, .1, 1.5)), g_(fw, W(9, "went"), 540, (.6, -5.3, 1.2), (0, -5.0, 1.6), (0, .1, 1.5)), g_(W(9, "went"), END + 1, 540, (-.4, -4.9, 1.3), (0, -5.3, 1.6), (0, .1, 1.5))]
SHOTS = amp_shots(split_shots(SHOTS, 45), .9, 1.2)
P0 = D0 + r"\drogba2\ts2_drogba.blend"; finalize(SHOTS, P0, shake=.012); print("CULL", cull(SHOTS)); bpy.ops.wm.save_as_mainfile(filepath=P0)
json.dump({"end": END, "shots": [list(s[:2]) for s in SHOTS]}, open(D0 + r"\drogba2\shots.json", "w"))
import sys as _s
if "--prev" in _s.argv:
    exec(open(D0 + r"\prev.py", encoding="utf-8").read(), globals()); prev(D0 + r"\drogba2\pv", sorted({int(a + (b - a) * .65) for a, b, *_ in SHOTS}), n=10, pct=20)
if "--render" in _s.argv:
    r = sc.render; r.image_settings.media_type = 'VIDEO'; r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'; r.use_file_extension = False; r.resolution_percentage = 100
    r.filepath = D0 + r"\drogba2\full.mp4"; bpy.ops.render.render(animation=True); print("RENDER BITTI")
