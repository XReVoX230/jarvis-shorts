# TRUE STORIES 2D — "He Played the Final With a Broken Neck" (Goal Lore). Orijinal 2D, arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1609
exec(open(D + r"\ts2_story.py", encoding="utf-8").read(), globals())
def amp_shots(SH, minmove=0.9, k=1.5):
    out = []
    for f0, f1, p0, p1, t0, t1 in SH:
        P0, P1, T0 = Vector(p0), Vector(p1), Vector(t0)
        d = (P1 - P0) * k
        if d.length < minmove: d = d + (T0 - P0).normalized() * (minmove - d.length)
        out.append((f0, f1, tuple(P0), tuple(P0 + d), t0, t1))
    return out
def stext(name, body, f0, f1=None, size=0.3, rgb=(1, 0.85, 0.2), y=1.05):
    o = T(name, body, (0, 0, 0), size, rgb); o.parent = cam; o.location = (0, y, -3.0); o.rotation_euler = (0, 0, 0)
    lines = body.split("\n"); w = max(len(l) for l in lines) * size * 0.66
    s = min(1.0, 1.5 / max(w, 1e-3))
    return show(o, f0, f1, s)
def birds(name, X, z, n, seed=1, y=6):
    r = random.Random(seed)
    for i in range(n):
        b = S(f"{name}{i}", [(-0.18, 0.08), (0, 0), (0.18, 0.08)], 0.03, (0.15, 0.15, 0.18), (X - 10 + r.uniform(-3, 3), y, z + r.uniform(-1, 1.5)))
        linear(b, "location", 0, r.uniform(0.02, 0.04)); _wave_mod(b, "scale", 2, 0.6, 8, i)


OUTFITS["keeper"] = dict(shirt=(0.22, 0.45, 0.32), hat=None, hatc=None, belt=None)
OUTFITS["sky"] = dict(shirt=(0.5, 0.74, 0.95), hat=None, hatc=None, belt=None)
OUTFITS["white"] = dict(shirt=(0.95, 0.95, 0.95), hat=None, hatc=None, belt=None)
BERT = dict(skin=0, hair=3)

def show(o, f0, f1=None, s=1.0, d=7):
    o.scale = (0.001,) * 3; popin(o, f0, s, d)
    if f1: popout(o, f1, s)
    return o
def para_helmet(t):
    hat_poly(t, "ph", [(-0.28, 0), (0.28, 0), (0.25, 0.14), (0.14, 0.24), (0, 0.27), (-0.14, 0.24), (-0.25, 0.14)], (0.38, 0.4, 0.36), 0.12)
def tilt_on(t, f0, f1):
    c = [c for c in t.bb.constraints if c.type == 'LIMIT_ROTATION'][0]
    for f, v in ((f0 - 1, 1.0), (f0, 0.0), (f1, 0.0), (f1 + 1, 1.0)): c.influence = v; c.keyframe_insert("influence", frame=f)
def wobble(t, f0, f1, amp=0.05, every=4):
    for f in range(f0, f1, every):
        t.root.rotation_euler[1] = amp if (f // every) % 2 else -amp; t.root.keyframe_insert("rotation_euler", index=1, frame=f)
    t.root.rotation_euler[1] = 0; t.root.keyframe_insert("rotation_euler", index=1, frame=f1)
def pain(name, t, f0, f1):
    g = EM(name, (0, -0.06, 1.1)); g.parent = t.bb
    for k, sx in enumerate((-1, 1)):
        z = S(f"{name}{k}", [(0, 0), (0.08 * sx, 0.06), (0.03 * sx, 0.12), (0.12 * sx, 0.18)], 0.025, (1, 0.25, 0.2), (0.28 * sx, 0, 0), g)
    pulse(g, 0.25, 10); span(g, f0, f1); return g
def crowd(name, X, y, x0, x1, rows, z0, seed, dz=0.42):
    r = random.Random(seed)
    for row in range(rows):
        g = EM(f"{name}{row}", (X, y + row * 0.25, z0 + row * dz))
        n = int((x1 - x0) / 0.36)
        for k in range(n):
            x = x0 + k * 0.36 + r.uniform(-0.06, 0.06) + (0.18 if row % 2 else 0)
            shirt = r.choice([(0.5, 0.74, 0.95), (0.9, 0.9, 0.92), (0.85, 0.2, 0.2), (0.2, 0.3, 0.6), (0.95, 0.8, 0.2), (0.4, 0.4, 0.45)])
            C(f"{name}{row}_b{k}", 0.17, shirt, (x, 0, 0), 1, 0.8, 0.02, g)
            C(f"{name}{row}_h{k}", 0.11, r.choice(SKINS), (x, -0.01, 0.2), 1, 1, 0.02, g)
        _wave_mod(g, "location", 2, 0.09, 10 + row, row * 1.3); _wave_mod(g, "location", 0, 0.05, 23 + row, row)
def goal(name, X, y, w=1.7, h=1.55):
    for k in (-1, 1): S(f"{name}p{k}", [(0, 0), (0, h)], 0.07, (0.97, 0.97, 0.97), (X + k * w, y, 0))
    S(f"{name}bar", [(-w, h), (w, h)], 0.07, (0.97, 0.97, 0.97), (X, y, 0))
    for i in range(9): S(f"{name}nv{i}", [(-w + i * w / 4, 0), (-w + i * w / 4, h)], 0.012, (0.8, 0.8, 0.82), (X, y + 0.2, 0))
    for i in range(5): S(f"{name}nh{i}", [(-w, i * h / 4), (w, i * h / 4)], 0.012, (0.8, 0.8, 0.82), (X, y + 0.2, 0))

# ======================= STADYUM (X=0) =======================
X = 0
R("S_sky", 70, 30, (0.55, 0.76, 0.96), (X, 16, 8))
rs = random.Random(5)
for i in range(5):
    cg = EM(f"S_cl{i}", (X - 14 + i * 7, 15.5, 10 + rs.uniform(-1, 2)))
    for k in range(3): C(f"S_cl{i}_{k}", rs.uniform(0.7, 1.1), (0.97, 0.98, 1), ((k - 1) * 0.8, 0, 0), 1.3, 0.7, 0, cg)
    linear(cg, "location", 0, 0.006)
R("S_stand", 40, 6, (0.32, 0.33, 0.38), (X, 7.5, 2.2), 0.02)
R("S_roof", 40, 0.6, (0.2, 0.22, 0.28), (X, 7.4, 5.4), 0.02)
for k in range(-5, 6): S(f"S_pil{k}", [(0, 0), (0, 5.2)], 0.08, (0.2, 0.22, 0.28), (X + k * 3.6, 6.9, 0))
crowd("S_cr", X, 6.8, -16, 16, 7, 0.6, 3)
for k in range(9):
    fl = PL(f"S_flag{k}", [(0, 0), (0.7, 0.2), (0, 0.4)], [(0.5, 0.74, 0.95), (0.95, 0.95, 0.95), (0.9, 0.2, 0.2)][k % 3], (X - 14 + k * 3.5, 6.6, 5.7), 0.02)
    _wave_mod(fl, "rotation_euler", 1, 0.25, 18, k)
floor("S_pitch", X - 20, X + 20, -8, 7, 1, 14, (0.3, 0.62, 0.3), (0.26, 0.55, 0.26))
goal("S_goal", X, 1.3)
bS = T2("S_bert", (X, 1.0, 0), "keeper", **BERT)
m1 = T2("S_m1", (X - 2.8, 0.4, 0), "sky", skin=1, hair=0); m2 = T2("S_m2", (X + 2.8, 0.5, 0), "sky", skin=0, hair=2)
att = T2("S_att", (X + 4.2, 0.6, 0), "white", skin=0, hair=1)
# --- b0: kanca ---
ex(bS, "shock", 1, False); bS.arm("R", "hold", 1); bS.arm("L", "down", 1)
wobble(bS, 1, 224, 0.05, 5); pain("S_pain0", bS, 1, 224)
sparkles("S_st0", (X, 0.8, 2.0), 0.45, 6, 1, 224, seed=4, size=0.09)
stext("S_t_neck", "BROKEN\nNECK", 22, 80, 0.37, (1, 0.3, 0.25))
for t in (m1, m2): ex(t, "shock", 60); t.arms("up", 60)
stext("S_t_fans", "100,000\nFANS", 92, 170, 0.42, (1, 0.85, 0.2))
qmark("S_q0", (X + 0.7, 0.8, 2.3), 175, 0.45, f_off=222)
ex(bS, "sad", 175)
# --- b6: Wembley 1956 ---
ex(bS, "happy", 904); bS.arms("down", 904)
for t in (m1, m2): ex(t, "happy", 904); t.arms("down", 904)
stext("S_t_wem", "WEMBLEY\n1956", 929, 974, 0.42, (1, 0.85, 0.2))
stext("S_t_fa", "CUP FINAL", 980, 1024, 0.37, (1, 1, 1))
confetti("S_conf0", X, 6, 18, 904, 1026, 70, seed=8, y=2.0); confetti("S_conf0b", X, 4, 10, 904, 1026, 60, seed=18, y=-3.0)
for k, f in enumerate(range(910, 1026, 9)): flash(f"S_fw{k}", (X + random.Random(k).uniform(-8, 8), 6, random.Random(k + 1).uniform(5, 7.5)), [f, f + 2], 0.9)
# --- b7: dalış ve çarpışma ---
stext("S_t_min", "75'", 1042, 1076, 0.37, (1, 1, 1))
ballA = make_ball("S_ballA", (X + 3.9, 0.45, 0.17), 1.0)
att.walk(1027, 1110, -3.05, step=5); ex(att, "angry", 1027)
keys(ballA, "location", [(1027, (X + 3.9, 0.45, 0.17)), (1110, (X + 0.85, 0.45, 0.17)), (1140, (X + 0.45, 0.45, 0.17)), (1180, (X - 2.5, 0.2, 0.17))])
keys(ballA, "rotation_euler", [(1027, 0.0), (1180, 18.0)], index=1)
ex(bS, "angry", 1060)
keys(bS.root, "location", [(1083, (X, 1.0, 0)), (1100, (X + 0.55, 0.95, 0.25)), (1186, (X + 0.55, 0.95, 0.25)), (1215, (X, 1.0, 0))])
keys(bS.root, "rotation_euler", [(1083, 0.0), (1100, -1.35), (1186, -1.35), (1215, 0.0)], index=1)
bS.arms("up", 1083); tilt_on(bS, 1084, 1214)
flash("S_crash", (X + 0.7, 0.3, 0.75), [1144, 1150, 1156], 0.7)
stext("S_t_crack", "CRACK!", 1148, 1184, 0.37, (1, 0.3, 0.25))
ex(bS, "shock", 1144); ex(att, "shock", 1146); att.arms("up", 1146)
sparkles("S_st1", (X + 0.2, 0.7, 0.5), 0.4, 6, 1150, 1210, seed=6, size=0.09)
# --- b8: yedek yok, acıyla kurtarışlar ---
stext("S_t_nosub", "NO SUBS", 1196, 1232, 0.37, (1, 1, 1))
xs = S("S_x", [(-0.9, -0.25), (0.9, 0.25)], 0.08, (1, 0.25, 0.2), (X, 0.85, 2.5)); show(xs, 1203, 1232)
att.walk(1186, 1230, 3.85, step=5)
ex(bS, "sad", 1215); bS.arm("R", "hold", 1215); bS.arm("L", "down", 1215)
wobble(bS, 1216, 1290, 0.06, 5); pain("S_pain1", bS, 1216, 1330)
stext("S_t_agony", "AGONY", 1278, 1325, 0.37, (1, 0.3, 0.25))
for k, f in enumerate((1294, 1306, 1318)):
    bl = make_ball(f"S_sv{k}", (X + 2.5 - k * 2.5, -4, 1.0), 1.0)
    keys(bl, "location", [(f - 12, (X + 1.8 - k * 1.8, -3.5, 1.2)), (f, (X + 0.2, 0.7, 1.3)), (f + 10, (X - 1.5 + k * 1.5, -2.0, 2.6))])
    keys(bl, "rotation_euler", [(f - 12, 0.0), (f + 10, 8.0)], index=1)
    span(bl, f - 12, f + 10)
    bS.hop(f - 2, 0.2); bS.arms("up", f - 2); bS.arm("R", "hold", f + 6)
    flash(f"S_sf{k}", (X + 0.2, 0.6, 1.4), [f], 0.35)
# --- b9: 3-1 ---
stext("S_t_31", "3 - 1", 1352, 1388, 0.37, (1, 0.85, 0.2))
confetti("S_conf1", X, 4, 10, 1333, 1388, 70, seed=11, y=-0.5)
ex(bS, "happy", 1333); bS.arms("up", 1333)
m1.walk(1333, 1355, 1.9, 0.2, step=5)
m2.walk(1333, 1355, -1.9, 0.1, step=5)
for t, f in ((m1, 1336), (m2, 1338)):
    ex(t, "greedy", f); t.arms("up", f)
    for ff in range(f + 20, 1388, 12): t.hop(ff, 0.2)
for ff in range(1345, 1388, 14): bS.hop(ff, 0.15)
# --- b10: efsane ---
ex(bS, "smug", 1471); bS.arms("down", 1471); ex(bS, "greedy", 1534); bS.arms("up", 1534)
rays("S_rays", (X, 1.6, 1.3), 4.0, 14, (1, 0.9, 0.55), 1471, 1609, speed=0.012)
sparkles("S_spk", (X, 0.7, 1.6), 1.1, 14, 1500, 1609, seed=12, size=0.1)
stext("S_t_leg", "LEGEND", 1534, 1590, 0.37, (1, 0.85, 0.2))
for t in (m1, m2): ex(t, "happy", 1471); t.arms("wave1", 1520)
qmark("S_q1", (X + 0.75, 0.7, 2.3), 1562, 0.5)

# ======================= SAVAŞ GECESİ (X=50) =======================
X = 50
R("W_sky", 70, 34, (0.05, 0.07, 0.17), (X, 16, 8))
rs = random.Random(9)
for i in range(60):
    s = _star(f"W_st{i}", rs.uniform(0.05, 0.12), (1, 1, 0.85)); s.location = (X + rs.uniform(-16, 16), 15.7, rs.uniform(2, 16)); pulse(s, 0.4, rs.randint(20, 40), rs.random() * 6)
C("W_moon", 0.8, (1, 0.96, 0.8), (X + 4, 15.6, 11), ol=0)
for k in range(3):
    b = PL(f"W_beam{k}", [(-0.15, 0), (0.15, 0), (1.3, 14), (-1.3, 14)], (0.95, 0.95, 0.75), (X - 6 + k * 6, 14, 0), 0)
    _wave_mod(b, "rotation_euler", 1, 0.35, 70 + k * 10, k * 2)
for k in range(2):
    pl = PL(f"W_plane{k}", [(-0.9, 0), (0.9, 0), (1.1, 0.12), (0.2, 0.15), (-0.1, 0.6), (-0.3, 0.15), (-1.0, 0.12)], (0.12, 0.13, 0.16), (X - 12 - k * 4, 12, 9 + k * 1.5), 0.02)
    linear(pl, "location", 0, 0.06)
floor("W_gnd", X - 20, X + 20, -8, 12, 1, 10, (0.13, 0.2, 0.14), (0.11, 0.17, 0.12))
def chute(name, loc, f0, f1, z0, z1, toon=None, s=1.0):
    g = EM(name, loc)
    PL(name + "_c", [(-1.0 * s, 0), (-0.85 * s, 0.4 * s), (-0.45 * s, 0.68 * s), (0, 0.78 * s), (0.45 * s, 0.68 * s), (0.85 * s, 0.4 * s), (1.0 * s, 0)], (0.85, 0.85, 0.78), (0, 0, 2.6 * s), 0.03, g)
    for x in (-0.95, -0.3, 0.3, 0.95): S(name + f"_s{x}", [(x * s, 2.6 * s), (x * 0.15 * s, 1.5 * s)], 0.012, (0.8, 0.8, 0.75), (0, 0.01, 0), g)
    keys(g, "location", [(f0, (loc[0], loc[1], z0)), (f1, (loc[0], loc[1], z1))])
    _wave_mod(g, "rotation_euler", 1, 0.08, 40)
    if toon: keys(toon.root, "location", [(f0, (loc[0], loc[1], z0)), (f1, (loc[0], loc[1], z1))])
    return g
bW = T2("W_bert", (X, 0.2, 4), "grey", para_helmet, **BERT)
chute("W_ch", (X, 0.2, 4), 225, 330, 4.2, 0.0, bW)
ex(bW, "shock", 225); bW.arms("up", 225); ex(bW, "neutral", 330); bW.arms("down", 330)
rs = random.Random(3)
for k in range(5):
    gx = X + rs.uniform(-7, 7)
    g = chute(f"W_o{k}", (gx, 6 + k, 8), 225 + k * 6, 372, rs.uniform(7, 10), rs.uniform(1, 3), None, 0.6)
    S(f"W_o{k}_m", [(0, 0.3), (0, 1.3)], 0.12, (0.1, 0.1, 0.12), (0, 0, 0), g)
stext("W_t_name", "BERT\nTRAUTMANN", 238, 300, 0.37, (1, 0.85, 0.2))
stext("W_t_ww2", "WW2", 345, 372, 0.37, (1, 1, 1))
for f in (280, 300, 318): flash(f"W_fl{f}", (X + rs.uniform(-6, 6), 10, rs.uniform(1, 3)), [f], 0.9)

# ======================= ESİR KAMPI (X=100) =======================
X = 100
R("C_sky", 70, 30, (0.6, 0.66, 0.74), (X, 16, 8))
floor("C_gnd", X - 20, X + 20, -8, 12, 1, 10, (0.45, 0.5, 0.42), (0.41, 0.46, 0.38))
for k in range(4):
    R(f"C_hut{k}", 2.6, 1.3, (0.42, 0.36, 0.3), (X - 6 + k * 4, 6, 0.65), 0.02)
    PL(f"C_hr{k}", [(-1.5, 0), (1.5, 0), (0, 0.7)], (0.3, 0.25, 0.2), (X - 6 + k * 4, 5.99, 1.3), 0.02)
R("C_tw", 0.15, 3.4, (0.3, 0.24, 0.18), (X + 4.5, 3, 1.7)); R("C_tw2", 0.15, 3.4, (0.3, 0.24, 0.18), (X + 5.5, 3, 1.7))
R("C_cab", 1.5, 0.9, (0.35, 0.28, 0.2), (X + 5, 2.99, 3.6), 0.02)
lb = PL("C_lb", [(-0.1, 0), (0.1, 0), (1.8, -6), (-1.8, -6)], (1, 1, 0.8), (X + 5, 2.95, 3.6), 0)
_wave_mod(lb, "rotation_euler", 1, 0.5, 60)
for k in range(-6, 7): S(f"C_post{k}", [(0, 0), (0, 2.0)], 0.06, (0.35, 0.28, 0.2), (X + k * 0.9, -0.7, 0))
for z in (0.5, 1.0, 1.5, 1.95):
    S(f"C_wire{z}", [(-5.4 + i * 0.3, z + (0.05 if i % 2 else -0.03)) for i in range(37)], 0.012, (0.25, 0.25, 0.28), (X, -0.72, 0))
bC = T2("C_bert", (X + 0.3, 0.3, 0), "grey", **BERT)
gd = T2("C_guard", (X - 1.4, 0.2, 0), "khaki", peaked_cap, skin=1, hair=0)
ex(bC, "shock", 381); bC.arms("up", 381); ex(gd, "angry", 376); gd.arm("R", "point", 381)
ex(bC, "sad", 426); bC.arms("down", 426)
gd.root.location = (X - 2.4, 0.2, 0); gd.walk(373, 395, 1.0, step=5); gd.walk(430, 470, -2.1, step=5)
stext("C_t_pow", "PRISONER\nOF WAR", 427, 478, 0.37, (1, 0.85, 0.2))
stext("C_t_eng", "ENGLAND", 462, 478, 0.37, (1, 1, 1))
rain = snow("C_rain", X, 0.5, 12, 373, 480, 70, seed=2, y=-1.5)

# ======================= KASABA SAHASI (X=150) =======================
X = 150
R("L_sky", 70, 30, (0.62, 0.8, 0.96), (X, 16, 8))
for k in range(6):
    R(f"L_h{k}", 2.2, 1.8, [(0.75, 0.45, 0.35), (0.85, 0.8, 0.65), (0.6, 0.5, 0.45)][k % 3], (X - 9 + k * 3.4, 8, 0.9), 0.02)
    PL(f"L_r{k}", [(-1.3, 0), (1.3, 0), (0, 0.9)], (0.45, 0.2, 0.15), (X - 9 + k * 3.4, 7.99, 1.8), 0.02)
floor("L_pitch", X - 20, X + 20, -8, 9, 1, 10, (0.38, 0.65, 0.32), (0.34, 0.6, 0.29))
goal("L_goal", X, 1.3, 1.5, 1.4); birds("L_bd", X, 6, 8, 3)
for i in range(4):
    cg = EM(f"L_cl{i}", (X - 12 + i * 7, 15.5, 9 + i % 2)); [C(f"L_cl{i}_{k}", 0.9, (0.98, 0.98, 1), ((k - 1) * 0.9, 0, 0), 1.3, 0.7, 0, cg) for k in range(3)]; linear(cg, "location", 0, 0.03)
bL = T2("L_bert", (X - 1.0, 0.6, 0), "keeper", **BERT)
sign = EM("L_sign", (X - 2.6, 0.0, 0)); S("L_sp", [(0, 0), (0, 1.3)], 0.06, (0.4, 0.3, 0.2), (0, 0, 0), sign)
PL("L_sb", [(-0.6, 1.1), (0.5, 1.1), (0.7, 1.3), (0.5, 1.5), (-0.6, 1.5)], (0.9, 0.85, 0.7), (0, -0.01, 0), 0.02, sign)
T("L_st", "HOME", (X - 2.65, -0.05, 1.3), 0.16, (0.2, 0.15, 0.1), ol=False)
stext("L_t_end", "WAR\nOVER", 497, 548, 0.37, (1, 0.85, 0.2))
ex(bL, "neutral", 481)
wobble(bL, 520, 548, 0.1, 4); ex(bL, "smug", 528)
xh = S("L_x", [(-0.4, 0.9), (0.4, 1.7)], 0.07, (1, 0.25, 0.2), (X - 2.6, -0.05, 0)); show(xh, 528, None)
bL.walk(551, 570, 1.0, 0.4, step=5)
ex(bL, "happy", 556)
bLb = make_ball("L_ball", (X + 2, -3, 0.5), 1.0)
keys(bLb, "location", [(570, (X + 2.5, -3, 0.4)), (586, (X + 0.9, 0.7, 1.0)), (600, (X + 2.2, -1.5, 0.3))])
keys(bL.root, "location", [(578, (X, 1.0, 0)), (586, (X + 0.7, 0.95, 0.4)), (600, (X + 0.7, 0.95, 0.0)), (612, (X, 1.0, 0))])
keys(bL.root, "rotation_euler", [(578, 0.0), (586, -1.1), (600, -1.1), (612, 0.0)], index=1)
bL.arms("up", 578); ex(bL, "greedy", 600); tilt_on(bL, 579, 611)
for k, gx in enumerate((-3, 3)):
    tm = T2(f"L_tm{k}", (X + gx, 0.2, 0), "red", skin=k, hair=k)
    ex(tm, "happy", 600); tm.arms("up", 600); tm.hop(605); tm.hop(617)
    tm.walk(482 + k * 5, 530, 1.2 if k else -1.2, step=6); tm.wave("R", 540, 600)
stext("L_t_goal", "SAVED!", 590, 622, 0.37, (1, 1, 1))

# ======================= MAN. CITY KAPISI (X=200) =======================
X = 200
R("M_sky", 70, 30, (0.6, 0.72, 0.86), (X, 16, 8))
R("M_wall", 30, 4, (0.6, 0.38, 0.3), (X, 6, 2), 0.02)
for k in range(-6, 7): R(f"M_br{k}", 0.08, 4, (0.5, 0.3, 0.24), (X + k * 2.2, 5.99, 2), 0)
R("M_gate", 3, 2.6, (0.2, 0.2, 0.24), (X, 5.98, 1.3), 0.02)
floor("M_gnd", X - 20, X + 20, -8, 8, 1, 10, (0.55, 0.55, 0.55), (0.5, 0.5, 0.5))
stext("M_t_1949", "1949", 628, 700, 0.42, (1, 0.85, 0.2)); birds("M_bd", X, 5, 6, 7, 5.5)
bM = T2("M_bert", (X + 0.6, 0.2, 0), "keeper", **BERT)
mgr = T2("M_mgr", (X + 1.7, 0.3, 0), "coat", flat_cap, skin=0, hair=1)
ex(bM, "happy", 677); ex(mgr, "happy", 677); mgr.arm("L", "point", 700); bM.arm("R", "point", 700)
stamp = T("M_t_sign", "SIGNED!", (X + 1.1, -0.2, 2.5), 0.45, (0.3, 0.9, 0.4)); show(stamp, 712, 745)
pros = []
for k in range(5):
    p = T2(f"M_p{k}", (X - 4.2 + k * 0.75, 0.6 + (k % 2) * 0.35, 0), ["coat", "citizen", "navy", "visitor", "coat"][k], flat_cap if k % 2 == 0 else None, skin=k % 3, hair=k % 4, scale=0.95)
    sg = EM(f"M_sg{k}", (0, -0.02, 1.6)); sg.parent = p.bb
    S(f"M_sgp{k}", [(0, 0), (0, 0.5)], 0.04, (0.4, 0.3, 0.2), (0.3, 0, 0), sg)
    R(f"M_sgb{k}", 0.6, 0.4, (0.97, 0.97, 0.95), (0.3, -0.01, 0.65), 0.02, sg)
    no = T(f"M_no{k}", "NO!", (0.3, -0.03, 0.62), 0.17, (0.85, 0.15, 0.15), sg, ol=False)
    ht = _star(f"M_ht{k}", 0.16, (0.95, 0.25, 0.35)); ht.parent = sg; ht.location = (0.3, -0.04, 0.65); _vis(ht, False, 1); _vis(ht, True, 878 + k * 2)
    _vis(no, False, 878 + k * 2)
    ex(p, "angry", 741 + k * 3); p.arm("R", "up", 741)
    for f in range(745 + k * 2, 870, 10):
        keys(sg, "location", [(f, (0, -0.02, 1.6)), (f + 5, (0, -0.02, 1.85))])
    ex(p, "happy", 878 + k * 2); p.hop(880 + k * 2, 0.2)
    pros.append(p)
stext("M_t_k", "THOUSANDS\nPROTESTED", 760, 836, 0.37, (1, 0.3, 0.25))
ex(bM, "sad", 790); bM.arms("down", 790); ex(mgr, "sad", 790)
for k in range(3):
    dr = C(f"M_sw{k}", 0.05, (0.6, 0.85, 1), (X + 0.35 + k * 0.1, -0.1, 1.6 - k * 0.1), 0.7, 1.2, 0.01); span(dr, 805 + k * 6, 838)
    keys(dr, "location", [(805 + k * 6, (X + 0.35 + k * 0.12, -0.1, 1.65)), (838, (X + 0.35 + k * 0.12, -0.1, 1.2))])
bMb = make_ball("M_ball", (X - 3, -3, 1), 1.0)
keys(bMb, "location", [(850, (X - 3, -3, 1.2)), (868, (X + 0.3, 0.1, 1.3)), (885, (X - 1.5, -2.5, 2.6))]); span(bMb, 850, 904)
keys(bM.root, "location", [(860, (X + 0.6, 0.2, 0)), (868, (X + 0.2, 0.15, 0.35)), (880, (X + 0.6, 0.2, 0))])
bM.arms("up", 862); ex(bM, "greedy", 868)
sparkles("M_love", (X - 2.6, 0.2, 2.2), 1.2, 10, 878, 904, seed=7, size=0.1, rgb=(1, 0.35, 0.45))

# ======================= HASTANE / RÖNTGEN (X=250) =======================
X = 250
R("H_wall", 40, 20, (0.82, 0.88, 0.86), (X, 6, 5))
floor("H_floor", X - 20, X + 20, -8, 6, 6, 6, (0.75, 0.78, 0.8), (0.7, 0.73, 0.76))
R("H_box", 2.2, 2.6, (0.3, 0.32, 0.36), (X + 1.0, 3, 2.1), 0.03)
xr = R("H_film", 1.9, 2.3, (0.08, 0.14, 0.3), (X + 1.0, 2.98, 2.1), 0)
C("H_skull", 0.42, (0.85, 0.9, 1), (X + 1.0, 2.96, 2.9), 1, 1.05, 0)
for k in range(7): C(f"H_vt{k}", 0.12, (0.85, 0.9, 1), (X + 1.0, 2.96, 2.38 - k * 0.2), 1.4, 0.65, 0)
crk = S("H_crack", [(-0.22, 0.05), (-0.08, -0.05), (0.04, 0.06), (0.2, -0.04)], 0.045, (1, 0.15, 0.15), (X + 1.0, 2.94, 2.18))
show(crk, 1455, None); pulse(crk, 0.2, 8)
stext("H_t_x", "X-RAY", 1418, 1452, 0.37, (1, 1, 1))
bH = T2("H_bert", (X - 0.9, 0.4, 0), "keeper", **BERT)
brace = C("H_brace", 0.2, (0.97, 0.97, 0.95), (0, -0.07, 1.06), 1.3, 0.5, 0.02); brace.parent = bH.bb
doc = T2("H_doc", (X - 2.1, 0.6, 0), "labcoat", skin=1, hair=2)
doc.walk(1389, 1420, 0.9, step=5); ex(doc, "neutral", 1389); pulse(xr, 0.04, 20); doc.arm("R", "point", 1418); ex(doc, "shock", 1452); doc.arms("up", 1456)
ex(bH, "smug", 1389); ex(bH, "shock", 1455)
stext("H_t_br", "BROKEN!", 1458, 1467, 0.37, (1, 0.25, 0.2))

# ======================= KAMERA =======================
SHOTS = [
    sh(1, 44, 0, (0.25, -2.6, 1.5), (0.05, -2.2, 1.45), (0, 1, 1.35)),
    sh(45, 84, 0, (-1.2, -3.4, 0.6), (-0.6, -3.0, 0.75), (0, 1, 1.4)),
    sh(85, 134, 0, (0, -9.5, 2.2), (0, -7.8, 3.0), (0, 6, 2.2), (0, 6, 2.8)),
    sh(135, 174, 0, (-4, -1.5, 2.4), (3, -1.5, 2.4), (-4, 7, 2.6), (3, 7, 2.6)),
    sh(175, 224, 0, (0.1, -2.5, 1.5), (0.05, -2.0, 1.5), (0.2, 1, 1.5)),
    sh(225, 272, 50, (0, -5.5, 4.4), (0, -4.6, 3.2), (0, 0.2, 4.0), (0, 0.2, 2.6)),
    sh(273, 320, 50, (0, -12, 4), (1.2, -10.5, 5.2), (0, 4, 4.5), (1, 4, 5.5)),
    sh(321, 372, 50, (-1.0, -3.4, 1.2), (-0.5, -3.0, 1.3), (-0.3, 0.2, 1.4)),
    sh(373, 425, 100, (-0.4, -4.4, 1.4), (0.2, -4.0, 1.5), (-0.4, 0.2, 1.3), (0, 0.2, 1.3)),
    sh(426, 479, 100, (1.5, -3.4, 1.6), (0.6, -3.0, 1.5), (0.3, 0.3, 1.4)),
    sh(480, 515, 150, (-0.8, -4.8, 1.6), (-0.8, -4.2, 1.8), (-1.2, 0.3, 1.5), (-1.4, 0.3, 1.6)),
    sh(516, 550, 150, (-3.6, -3.4, 1.2), (-2.4, -3.0, 1.4), (-2.2, 0.3, 1.2), (-1.2, 0.3, 1.4)),
    sh(551, 623, 150, (-2.0, -4.6, 1.1), (-0.8, -4.0, 1.2), (-0.4, 0.6, 1.0), (0.4, 0.6, 1.1)),
    sh(624, 676, 200, (0, -7.5, 2.6), (0, -6.4, 2.4), (0, 2, 2.4), (0, 2, 2.1)),
    sh(677, 740, 200, (1.4, -3.6, 1.4), (0.9, -3.2, 1.45), (1.1, 0.2, 1.4)),
    sh(741, 800, 200, (-3.6, -4.0, 1.6), (-2.0, -3.8, 1.6), (-3.4, 0.6, 1.6), (-2.0, 0.6, 1.6)),
    sh(801, 838, 200, (0.7, -2.4, 1.45), (0.6, -2.0, 1.45), (0.6, 0.2, 1.4)),
    sh(839, 903, 200, (-0.5, -5.6, 1.7), (-0.8, -4.8, 1.8), (-0.8, 0.5, 1.5)),
    sh(904, 977, 0, (-4, -11, 3.6), (4, -10, 3.0), (0, 4, 2.8), (0, 3, 2.3)),
    sh(978, 1026, 0, (0, -4.6, 2.0), (0, -3.9, 2.3), (0, 1, 2.0), (0, 1, 2.3)),
    sh(1027, 1077, 0, (3.4, -4.2, 1.2), (1.8, -4.2, 1.2), (3.2, 0.6, 0.9), (1.4, 0.6, 0.9)),
    sh(1078, 1136, 0, (-1.0, -3.8, 0.7), (-0.4, -3.3, 0.75), (0.4, 0.8, 0.6)),
    sh(1137, 1185, 0, (0.7, -2.5, 0.85), (0.6, -2.1, 0.85), (0.5, 0.8, 0.6)),
    sh(1186, 1232, 0, (0, -4.2, 2.2), (0, -3.7, 2.4), (0, 1, 2.2), (0, 1, 2.4)),
    sh(1233, 1287, 0, (-0.9, -3.0, 1.4), (0.3, -2.7, 1.4), (0, 1, 1.35)),
    sh(1288, 1330, 0, (0, -5.4, 1.3), (0, -4.6, 1.35), (0, 1, 1.2)),
    sh(1331, 1388, 0, (0, -6.4, 2.0), (0, -5.2, 2.3), (0, 1, 1.8), (0, 1, 2.1)),
    sh(1389, 1470, 250, (-0.6, -5.6, 1.9), (-0.2, -4.6, 2.0), (-0.4, 1, 1.7), (0.2, 1.5, 1.9)),
    sh(1471, 1533, 0, (0, -4.2, 1.5), (0, -3.5, 1.6), (0, 1, 1.4)),
    sh(1534, 1559, 0, (0, -3.1, 2.3), (0, -2.8, 2.4), (0, 1, 2.2)),
    sh(1560, 1609, 0, (0.2, -2.6, 1.5), (0, -6.0, 2.4), (0.2, 1, 1.45), (0, 1, 1.8)),
]

SHOTS = amp_shots(SHOTS)
finalize(SHOTS, D + r"\trautmann\ts2_trautmann.blend", shake=0.02)
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
