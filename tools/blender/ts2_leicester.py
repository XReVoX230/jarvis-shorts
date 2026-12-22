# TRUE STORIES 2D — "He Played the Final With a Broken Neck" (Goal Lore). Orijinal 2D, arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1359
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
OUTFITS["lei"] = dict(shirt=(0.1, 0.27, 0.72), hat=None, hatc=None, belt=None)
OUTFITS["suitb"] = dict(shirt=(0.18, 0.2, 0.28), hat=None, hatc=None, belt=None)
BLUE = (0.1, 0.27, 0.72)
def scarf(t, rgb=BLUE):
    s = S(t.name + "_sc", [(-0.18, 0), (0.18, 0)], 0.09, rgb, (0, -0.08, H - 0.32)); s.parent = t.bb
def hops(t, f0, f1, every=12, h=0.18):
    for f in range(f0, f1, every): t.hop(f, h)
# --- dev ekran ve puan tablosu ---
R("S_scr", 6.4, 3.4, (0.08, 0.08, 0.1), (X, 6.2, 3.7), 0.05)
def table(name, rows, f0, f1, hl):
    g = EM(name, (X, 6.15, 3.7))
    for i, (pos, team) in enumerate(rows):
        z = 1.3 - i * 0.36; col = BLUE if team == "LEICESTER" else (0.25, 0.27, 0.32)
        r = R(f"{name}_r{i}", 5.8, 0.3, col, (0, 0, z), 0.0, g)
        T(f"{name}_t{i}", f"{pos}. {team}", (-2.6, -0.02, z), 0.26, (1, 1, 1), g, ol=False).data.align_x = 'LEFT'
        if team == "LEICESTER" and hl:
            fl = R(f"{name}_fl{i}", 5.9, 0.34, (0.95, 0.15, 0.15), (0, 0.01, z), 0.0, g)
            for f in range(f0, f1, 10): _vis(fl, (f // 10) % 2 == 0, f)
    span(g, f0, f1)
    if f0 <= 1: _vis(g, True, 1)
    if f1: _vis(g, False, f1)
    return g
bottom = [(13, "TEAM M"), (14, "TEAM N"), (15, "TEAM O"), (16, "TEAM P"), (17, "TEAM Q"), (18, "TEAM R"), (19, "TEAM S"), (20, "LEICESTER")]
top = [(1, "LEICESTER"), (2, "TEAM B"), (3, "TEAM C"), (4, "TEAM D"), (5, "TEAM E"), (6, "TEAM F"), (7, "TEAM G"), (8, "TEAM H")]
table("S_tb1", bottom, 1, 373, True)
for k in range(7):
    w_ = T(f"S_w{k}", "W", (X - 2.4 + k * 0.8, 6.1, 3.7), 0.5, (0.3, 0.95, 0.4)); show(w_, 392 + k * 9, 483)
for k in range(11):
    n_ = T(f"S_cnt{k}", str(k + 1), (X, 6.1, 3.7), 1.6, (1, 0.85, 0.2)); span(n_, 840 + k * 9, 840 + k * 9 + 9 if k < 10 else 938)
table("S_tb2", top, 1044, 1359, False)
# --- oyuncular ve taraftar ---
pl = [T2(f"S_p{k}", (X - 3 + k * 1.5, 0.3 + (k % 2) * 0.4, 0), "lei", skin=k % 3, hair=k % 4) for k in range(5)]
for t in pl: ex(t, "sad", 185); t.arms("down", 185)
for t in pl: ex(t, "happy", 400); t.arms("up", 430); hops(t, 432, 483, 11)
for t in pl: ex(t, "neutral", 484); t.arms("down", 484)
fan = T2("S_fan", (X + 1.2, -1.4, 0), "lei", skin=0, hair=1); scarf(fan, (1, 1, 1))
slip = R("S_slip", 0.3, 0.2, (0.97, 0.95, 0.88), (0.42, -0.08, 0.62), 0.02); slip.parent = fan.bb
ex(fan, "shock", 1); fan.arm("R", "hold", 1); qmark("S_q0", (X + 1.8, -1.5, 2.3), 166, 0.45, f_off=184)
ex(fan, "sad", 242)
# Vardy
vd = T2("S_vardy", (X + 4, 0.8, 0), "lei", skin=0, hair=1)
ballV = make_ball("S_ballV", (X + 3.6, 0.6, 0.17), 1.0)
vd.walk(788, 830, -2.6, step=4); ex(vd, "angry", 788)
keys(ballV, "location", [(788, (X + 3.6, 0.6, 0.17)), (830, (X + 1.0, 0.6, 0.17)), (842, (X + 0.2, 1.6, 0.9))])
for k in range(5):
    b = make_ball(f"S_gb{k}", (X + 2, -2, 0.5), 1.0); f0 = 855 + k * 9
    keys(b, "location", [(f0, (X + 1.6 - k * 0.6, -1.0, 0.4)), (f0 + 7, (X - 0.8 + k * 0.4, 1.5, 0.6 + (k % 2) * 0.5))]); span(b, f0, f0 + 9)
    flash(f"S_gf{k}", (X - 0.8 + k * 0.4, 1.4, 0.8), [f0 + 7], 0.4)
ex(vd, "greedy", 845); vd.arms("up", 845); hops(vd, 848, 938, 10)
stext("S_t_rec", "RECORD!", 920, 938, 0.42, (1, 0.85, 0.2))
# Şampiyonluk
cup = EM("S_cup", (X, 0.6, 1.6))
PL("S_cupb", [(-0.1, 0), (0.1, 0), (0.3, 0.3), (0.38, 0.62), (-0.38, 0.62), (-0.3, 0.3)], GOLD, (0, 0, 0.2), 0.03, cup)
for sd in (-1, 1): S(f"S_cuph{sd}", [(sd * 0.36, 0.75), (sd * 0.55, 0.62), (sd * 0.33, 0.45)], 0.05, GOLD, (0, 0, 0), cup)
R("S_cups", 0.12, 0.25, GOLD, (0, 0, 0.08), 0.02, cup); R("S_cupf", 0.4, 0.1, (0.3, 0.2, 0.1), (0, 0, -0.06), 0.02, cup)
cup.scale = (0.001,) * 3; popin(cup, 1002, 1.2, 8); popout(cup, 1078, 1.2)
keys(cup, "location", [(1002, (X, 0.6, 1.4)), (1018, (X, 0.6, 2.1))])
for t in pl: ex(t, "greedy", 940); t.arms("up", 940); hops(t, 944, 1078, 10)
confetti("S_conf", X, 6, 18, 940, 1078, 80, seed=4, y=-0.5)
for k, f in enumerate(range(945, 1075, 10)): flash(f"S_fw{k}", (X + random.Random(k).uniform(-7, 7), 6, random.Random(k + 3).uniform(5, 7.5)), [f, f + 2], 0.9)
stext("S_t_may", "MAY 2016", 946, 1000, 0.42)
stext("S_t_champ", "CHAMPIONS!", 1018, 1043, 0.42)
stext("S_t_10", "+10 POINTS", 1050, 1078, 0.37, (0.3, 0.95, 0.4))
# son
ex(fan, "happy", 1214); fan.arms("up", 1216); hops(fan, 1220, 1300, 12)
for t in pl: ex(t, "happy", 1214); t.arms("wave1", 1214)
stext("S_t_5000b", "5,000 TO 1", 1251, 1300, 0.42)
ex(fan, "smug", 1300); fan.arm("R", "hold", 1300)
qmark("S_q1", (X + 1.8, -1.5, 2.3), 1306, 0.5)
stext("S_t_bottom", "LAST PLACE", 30, 78, 0.37, (1, 0.3, 0.25))
stext("S_t_apr", "APRIL 2015", 196, 260, 0.42)
stext("S_t_7", "7 POINTS FROM SAFETY", 327, 372, 0.37, (1, 0.3, 0.25))
stext("S_t_surv", "SURVIVED!", 463, 483, 0.42, (0.3, 0.95, 0.4))

# ======================= BAHİS DÜKKÂNI (X=50) =======================
X = 50
R("B_wall", 40, 20, (0.32, 0.2, 0.18), (X, 6, 5))
floor("B_fl", X - 20, X + 20, -8, 6, 8, 8, (0.4, 0.3, 0.25), (0.36, 0.27, 0.22))
R("B_board", 5.2, 3.2, (0.05, 0.12, 0.08), (X, 5.9, 2.8), 0.05)
T("B_bt", "TITLE ODDS", (X, 5.85, 4.1), 0.32, (1, 0.85, 0.2), ol=False)
odds = [("FAVOURITES", "2/1"), ("TEAM B", "4/1"), ("TEAM C", "9/1"), ("TEAM D", "33/1"), ("LEICESTER", "5000/1")]
for i, (tn, od) in enumerate(odds):
    z = 3.55 - i * 0.55; col = (1, 0.3, 0.25) if tn == "LEICESTER" else (0.9, 0.95, 0.9)
    T(f"B_o{i}", tn, (X - 2.3, 5.85, z), 0.26, col, ol=False).data.align_x = 'LEFT'
    o = T(f"B_od{i}", od, (X + 2.3, 5.85, z), 0.26, col, ol=False); o.data.align_x = 'RIGHT'
    if tn == "LEICESTER": pulse(o, 0.12, 12)
bfan = T2("B_fan", (X - 0.9, 0.4, 0), "lei", skin=0, hair=1); scarf(bfan, (1, 1, 1))
clerk = T2("B_clerk", (X + 1.4, 0.6, 0), "suitb", skin=1, hair=0)
ex(bfan, "neutral", 56); ex(bfan, "shock", 84); bfan.arms("up", 84); ex(clerk, "smug", 56); clerk.arm("R", "point", 84)
ex(clerk, "greedy", 712); clerk.arm("L", "point", 700); ex(bfan, "shock", 712)
for k in range(10):
    c = C(f"B_coin{k}", 0.1, GOLD, (X - 0.9, 0.2, 1.4), 1, 1, 0.02); f0 = 740 + k * 4
    keys(c, "location", [(f0, (X - 0.9, 0.2, 1.4)), (f0 + 12, (X + 0.4 + k * 0.05, 0.3, 1.1))]); span(c, f0, f0 + 13)
stext("B_t_5000", "5,000 TO 1", 86, 126, 0.42, (1, 0.3, 0.25))
stext("B_t_odds", "5,000/1", 712, 786, 0.42, (1, 0.3, 0.25))

# ======================= TV STÜDYOSU (X=100) =======================
X = 100
R("V_wall", 40, 20, (0.12, 0.18, 0.38), (X, 6, 5))
for k in range(-4, 5): R(f"V_l{k}", 0.08, 20, (0.2, 0.3, 0.6), (X + k * 2, 5.99, 5), 0)
R("V_logo", 3.4, 1.0, (0.85, 0.85, 0.9), (X, 5.95, 3.6), 0.03); T("V_lt", "FOOTBALL TONIGHT", (X, 5.9, 3.6), 0.26, (0.1, 0.15, 0.35), ol=False)
floor("V_fl", X - 20, X + 20, -8, 6, 8, 8, (0.2, 0.22, 0.3), (0.18, 0.2, 0.27))
desk = R("V_desk", 3.0, 0.9, (0.85, 0.85, 0.9), (X, 0.0, 0.45), 0.03)
pres = T2("V_pres", (X, 0.6, 0), "suitb", skin=0, hair=1)
phone = R("V_phone", 0.16, 0.28, (0.1, 0.1, 0.12), (0.32, -0.08, 1.05), 0.015); phone.parent = pres.bb; span(phone, 557, 677)
bub = EM("V_bub", (X + 1.2, -0.2, 2.25)); R("V_bb", 2.2, 0.8, (1, 1, 1), (0, 0, 0), 0.03, bub)
PL("V_bt", [(-0.6, -0.4), (-0.3, -0.4), (-0.8, -0.75)], (1, 1, 1), (0, 0, 0), 0.0, bub)
T("V_btx", "Claudio Ranieri?\nReally?", (0, -0.02, 0), 0.17, (0.1, 0.1, 0.15), bub, ol=False)
bub.scale = (0.001,) * 3; popin(bub, 603, 1.0, 8); popout(bub, 677, 1.0)
ex(pres, "neutral", 557); pres.arm("R", "hold", 557); ex(pres, "smug", 621); ex(pres, "greedy", 662)
# söz ve iç çamaşırı
ex(pres, "neutral", 1079); pres.arms("down", 1079); pres.arm("R", "point", 1095); pres.arm("L", "wave1", 1120); pres.arms("down", 1140); ex(pres, "smug", 1125)
stext("V_t_prom", "THE PROMISE", 1106, 1150, 0.37)
box = EM("V_box", (0, -0.075, 0.48)); box.parent = pres.bb
R("V_bx", 0.5, 0.26, (0.97, 0.97, 0.97), (0, 0, 0), 0.02, box)
for k in range(3): R(f"V_bxs{k}", 0.06, 0.26, (0.85, 0.2, 0.3), (-0.15 + k * 0.15, -0.005, 0), 0, box)
span(box, 1151, 1213)
pres.walk(1151, 1172, 2.4, step=4); ex(pres, "shock", 1160)
for sd in (-1, 1):
    c = C(f"V_bl{sd}", 0.07, (1, 0.45, 0.5), (sd * 0.17, -0.1, H - 0.08), 1.3, 0.7, 0); c.parent = pres.bb; span(c, 1160, 1213)
ex(pres, "smug", 1195); pres.arms("hips", 1195)
stext("V_t_did", "HE DID.", 1195, 1213, 0.42)
for k, f in enumerate(range(1175, 1212, 6)): flash(f"V_cam{k}", (X - 2 + (k % 3) * 2, -1.5, 2.2), [f], 0.35)

# ======================= BASIN TOPLANTISI (X=150) =======================
X = 150
R("P_wall", 40, 20, (0.15, 0.3, 0.62), (X, 6, 5))
for k in range(-5, 6):
    for j in range(4): C(f"P_dot{k}{j}", 0.18, (0.95, 0.95, 1), (X + k * 1.3, 5.95, 1.2 + j * 1.2), 1, 1, 0)
floor("P_fl", X - 20, X + 20, -8, 6, 8, 8, (0.35, 0.35, 0.4), (0.32, 0.32, 0.37))
R("P_desk", 3.4, 0.8, (0.9, 0.9, 0.92), (X, 0.0, 0.4), 0.03)
mgr = T2("P_mgr", (X - 3, 0.6, 0), "coat", skin=0, hair=0)
mgr.walk(486, 520, 3.0, step=5); ex(mgr, "happy", 486); mgr.arm("R", "wave1", 524)
for k, f in enumerate(range(490, 556, 5)): flash(f"P_cam{k}", (X - 3 + (k % 4) * 2, -2.0, 1.5 + (k % 2)), [f], 0.35)
stext("P_t_name", "CLAUDIO\nRANIERI", 516, 556, 0.42)

# ======================= KAMERA =======================
SHOTS = [
    sh(1, 55, 0, (0, -6.5, 3.4), (0, -5.2, 3.7), (0, 6, 3.6), (0, 6, 3.4)),
    sh(56, 127, 50, (-1.2, -4.0, 1.6), (-0.4, -3.4, 2.0), (-0.3, 3, 2.0), (0, 4, 2.6)),
    sh(128, 184, 0, (1.4, -4.0, 1.4), (1.3, -3.4, 1.45), (1.2, -1.4, 1.35)),
    sh(185, 241, 0, (-1.5, -7, 3.6), (0.5, -6, 3.7), (0, 6, 3.4)),
    sh(242, 300, 0, (-3.5, -4.5, 1.6), (-1.5, -4.0, 1.5), (-1.5, 0.4, 1.2), (0, 0.4, 1.2)),
    sh(301, 373, 0, (0, -5.5, 3.2), (0, -4.6, 3.4), (0, 6, 3.0), (0, 6, 2.8)),
    sh(374, 430, 0, (0, -8, 2.8), (0, -7, 3.2), (0, 4, 2.8)),
    sh(431, 483, 0, (2.5, -4.5, 1.4), (0.5, -4.0, 1.5), (0.5, 0.5, 1.2), (-0.5, 0.5, 1.2)),
    sh(484, 556, 150, (-1.5, -5.0, 1.6), (0.5, -4.4, 1.6), (-1.0, 0.6, 1.4), (0.2, 0.6, 1.4)),
    sh(557, 620, 100, (0.6, -3.6, 1.5), (0.2, -3.2, 1.55), (0.3, 0.6, 1.5)),
    sh(621, 677, 100, (1.6, -3.2, 2.0), (1.2, -2.8, 2.1), (0.8, 0.2, 1.9)),
    sh(678, 735, 50, (0, -5.0, 2.6), (0, -4.2, 2.9), (0, 5, 2.8), (0, 5, 3.0)),
    sh(736, 787, 50, (1.6, -2.4, 2.0), (1.8, -2.0, 1.9), (1.8, 5, 1.4)),
    sh(788, 850, 0, (4.5, -4.2, 1.2), (2.0, -4.2, 1.2), (3.5, 0.8, 0.9), (1.0, 0.8, 0.9)),
    sh(851, 900, 0, (0, -5.5, 2.6), (0, -4.8, 2.4), (0, 3, 2.6)),
    sh(901, 938, 0, (1.4, -3.4, 1.4), (1.0, -3.0, 1.5), (0.8, 0.8, 1.3)),
    sh(939, 1001, 0, (-4, -10, 3.5), (4, -9, 3.0), (0, 4, 3.0), (0, 3, 2.4)),
    sh(1002, 1043, 0, (0, -4.5, 1.6), (0, -3.8, 2.0), (0, 0.6, 1.7), (0, 0.6, 2.0)),
    sh(1044, 1078, 0, (0, -6.5, 3.4), (0, -5.5, 3.7), (0, 6, 3.6), (0, 6, 3.8)),
    sh(1079, 1112, 100, (0, -4.6, 1.6), (0, -3.8, 1.7), (0, 0.6, 1.4)),
    sh(1113, 1150, 100, (-1.6, -3.0, 1.3), (-0.8, -2.7, 1.5), (0, 0.6, 1.45)),
    sh(1151, 1213, 100, (3.2, -4.2, 1.2), (2.4, -3.6, 1.3), (2.0, 0.6, 1.0), (2.4, 0.6, 1.0)),
    sh(1214, 1290, 0, (0, -7, 2.6), (0, -6, 2.8), (0, 2, 2.0)),
    sh(1291, 1359, 0, (1.4, -4.2, 1.4), (1.3, -3.4, 1.45), (1.2, -1.4, 1.35)),
]
SHOTS = amp_shots(SHOTS)
finalize(SHOTS, D + r"\leicester\ts2_leicester.blend", shake=0.02)
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
