# TRUE STORIES 2D — "The Man Who Sold the Eiffel Tower" (Lorebyte). Orijinal 2D çizim.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1451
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


OUTFITS["suit"] = dict(shirt=(0.16, 0.16, 0.2), hat=None, hatc=None, belt=None)
OUTFITS["stripes"] = dict(shirt=(0.9, 0.9, 0.88), hat=None, hatc=None, belt=None)
def show(o, f0, f1=None, s=1.0, d=7):
    o.scale = (0.001,) * 3; popin(o, f0, s, d)
    if f1: popout(o, f1, s)
    return o
def top_hat(t):
    hat_poly(t, "th", [(-0.2, 0.0), (0.2, 0.0), (0.2, 0.42), (-0.2, 0.42)], (0.08, 0.08, 0.1), 0.2)
    hat_poly(t, "thb", [(-0.34, 0.0), (0.34, 0.0), (0.34, 0.06), (-0.34, 0.06)], (0.08, 0.08, 0.1), 0.18, -0.05)
    hat_poly(t, "thr", [(-0.2, 0.0), (0.2, 0.0), (0.2, 0.07), (-0.2, 0.07)], (0.6, 0.1, 0.12), 0.26, -0.05)
def mustache(t):
    m = S(t.name + "_mu", [(-0.13, -0.02), (-0.04, 0.02), (0, 0), (0.04, 0.02), (0.13, -0.02)], 0.035, (0.1, 0.07, 0.05), (0, -0.09, H - 0.07)); m.parent = t.bb
def sash(t):
    s = S(t.name + "_sash", [(-0.2, 1.05), (0.22, 0.55)], 0.08, (0.85, 0.15, 0.2), (0, -0.07, 0)); s.parent = t.bb
    b = _star(t.name + "_medal", 0.08, GOLD); b.parent = t.bb; b.location = (-0.12, -0.08, 0.92)
def blush(t, f0, f1):
    for sd in (-1, 1):
        c = C(f"{t.name}_bl{sd}", 0.07, (1, 0.45, 0.5), (sd * 0.17, -0.1, H - 0.08), 1.3, 0.7, 0); c.parent = t.bb; span(c, f0, f1)
def money(name, loc, s=1.0, parent=None):
    g = G2(name, loc, parent); g.scale = (s, s, s)
    gp(_ellipse(name + "_bag", 0.3, 1, 1.1, (0.55, 0.42, 0.25), 0.03), g, 0, 0)
    gs(_stroke(name + "_tie", [(-0.12, 0.3), (0.12, 0.3)], 0.05, (0.35, 0.25, 0.12)), g, 0, 0, 0.004)
    t = T(name + "_d", "$", (0, 0, 0), 0.3, (0.2, 0.6, 0.25), g, ol=False); t.location = (0, -0.03, -0.05)
    return g
def bill(name, loc):
    g = EM(name, loc); R(name + "_r", 0.36, 0.18, (0.45, 0.72, 0.45), (0, 0, 0), 0.015, g); return g
def eiffel(name, X, y, s=1.0, rgb=(0.42, 0.33, 0.27)):
    g = EM(name, (X, y, 0)); g.scale = (s, s, s)
    PL(name + "_l1", [(-2.4, 0), (-1.6, 0), (-0.55, 4.2), (-0.9, 4.2)], rgb, (0, 0, 0), 0.03, g)
    PL(name + "_l2", [(2.4, 0), (1.6, 0), (0.55, 4.2), (0.9, 4.2)], rgb, (0, 0, 0), 0.03, g)
    PL(name + "_arch", [(-1.75, 0.2), (1.75, 0.2), (1.45, 1.4), (0.8, 1.9), (0, 2.05), (-0.8, 1.9), (-1.45, 1.4)], rgb, (0, 0.01, 0), 0.03, g)
    PL(name + "_archc", [(-1.3, 0.2), (1.3, 0.2), (1.05, 1.2), (0.6, 1.6), (0, 1.72), (-0.6, 1.6), (-1.05, 1.2)], (0.7, 0.82, 0.95), (0, 0.005, 0), 0, g)
    R(name + "_p1", 3.4, 0.25, rgb, (0, -0.01, 2.0), 0.03, g)
    PL(name + "_mid", [(-0.9, 4.2), (0.9, 4.2), (0.35, 8.2), (-0.35, 8.2)], rgb, (0, 0, 0), 0.03, g)
    R(name + "_p2", 2.1, 0.22, rgb, (0, -0.01, 4.25), 0.03, g)
    PL(name + "_top", [(-0.35, 8.2), (0.35, 8.2), (0.1, 10.6), (-0.1, 10.6)], rgb, (0, 0, 0), 0.03, g)
    R(name + "_p3", 0.9, 0.18, rgb, (0, -0.01, 8.25), 0.03, g)
    S(name + "_ant", [(0, 10.6), (0, 11.4)], 0.05, rgb, (0, 0, 0), g)
    lat = (0.3, 0.23, 0.18)
    for k in range(4):
        z0, z1 = 2.3 + k * 0.48, 2.78 + k * 0.48; w0, w1 = 1.35 - k * 0.12, 1.23 - k * 0.12
        S(f"{name}_xa{k}", [(-w0, z0), (w1, z1)], 0.03, lat, (0, -0.02, 0), g); S(f"{name}_xb{k}", [(w0, z0), (-w1, z1)], 0.03, lat, (0, -0.02, 0), g)
    for k in range(6):
        z0, z1 = 4.5 + k * 0.6, 5.1 + k * 0.6; w0, w1 = 0.82 - k * 0.08, 0.74 - k * 0.08
        S(f"{name}_ya{k}", [(-w0, z0), (w1, z1)], 0.025, lat, (0, -0.02, 0), g); S(f"{name}_yb{k}", [(w0, z0), (-w1, z1)], 0.025, lat, (0, -0.02, 0), g)
    return g
def roofs(name, X, y, n=10, seed=1, z=0):
    r = random.Random(seed)
    for k in range(n):
        w = r.uniform(1.6, 2.6); h = r.uniform(1.4, 2.6); x = X - 13 + k * 2.7
        R(f"{name}{k}", w, h, r.choice([(0.86, 0.8, 0.68), (0.8, 0.74, 0.62), (0.9, 0.86, 0.76)]), (x, y, z + h / 2), 0.02)
        PL(f"{name}r{k}", [(-w / 2 - 0.1, 0), (w / 2 + 0.1, 0), (w / 2 - 0.2, 0.55), (-w / 2 + 0.2, 0.55)], (0.35, 0.4, 0.5), (x, y - 0.01, z + h), 0.02)
        for j in range(2): R(f"{name}w{k}{j}", 0.25, 0.35, (0.3, 0.35, 0.5), (x - 0.4 + j * 0.8, y - 0.02, z + h * 0.6), 0.01)

# ======================= PARİS (X=0) =======================
X = 0
R("P_sky", 70, 34, (0.98, 0.78, 0.6), (X, 18, 9))
R("P_sky2", 70, 14, (0.6, 0.72, 0.92), (X, 17.9, 18))
C("P_sun", 1.4, (1, 0.92, 0.6), (X - 6, 17.8, 9), ol=0)
rs = random.Random(5)
for i in range(5):
    cg = EM(f"P_cl{i}", (X - 14 + i * 7, 17.5, 12 + rs.uniform(-2, 2)))
    for k in range(3): C(f"P_cl{i}_{k}", rs.uniform(0.7, 1.1), (1, 0.93, 0.88), ((k - 1) * 0.8, 0, 0), 1.3, 0.7, 0, cg)
    linear(cg, "location", 0, 0.007)
tw = eiffel("P_tower", X + 1.5, 10, 1.0)
roofs("P_rf", X, 8, 11, 2); birds("P_bd", X, 6, 10, 4, 7)
floor("P_st", X - 20, X + 20, -8, 8, 10, 1, (0.72, 0.68, 0.62), (0.68, 0.64, 0.58))
for k in range(5): S(f"P_lamp{k}", [(0, 0), (0, 2.2), (0.3, 2.3)], 0.06, (0.15, 0.15, 0.18), (X - 6 + k * 3, 3, 0))
poi = T2("P_poi", (X - 0.9, 0.4, 0), "navy", flat_cap, skin=1, hair=1)
lus = T2("P_lus", (X + 1.4, 1.0, 0), "suit", top_hat, skin=0, hair=2); mustache(lus)
bag = money("P_bag", (0, -0.05, 0.85), 0.8, poi.bb)
ex(poi, "greedy", 1); poi.arm("R", "hold", 1); poi.arm("L", "point", 30)
ex(lus, "smug", 1); lus.arm("L", "wave1", 40)
stext("P_t_1925", "1925", 68, 120, 0.42, (1, 0.85, 0.2))
stext("P_t_con", "CON MAN", 155, 230, 0.37, (1, 0.3, 0.25))
ex(lus, "greedy", 154); lus.arms("hips", 154)
ex(poi, "shock", 186); qmark("P_q0", (X - 0.4, 0.2, 2.3), 196, 0.45, f_off=233)
# b1 kule pahalı
stext("P_t_paris", "PARIS", 236, 300, 0.42, (1, 1, 1))
for k in range(16):
    co = C(f"P_coin{k}", 0.2, GOLD, (X + 1.5 + (k - 4) * 0.5, 9, 6), 1, 1, 0.03)
    f0 = 380 + k * 4; keys(co, "location", [(f0, (X + 1.5 + (k - 4) * 0.5, 9, 7.5)), (f0 + 30, (X + 1.5 + (k - 4) * 0.7, 9, 0.2))]); span(co, f0, 454)
stext("P_t_cost", "$$$", 402, 452, 0.42, (0.3, 0.85, 0.35))
for f in range(366, 452, 6):
    tw.rotation_euler[1] = 0.012 if (f // 6) % 2 else -0.012; tw.keyframe_insert("rotation_euler", index=1, frame=f)
tw.rotation_euler[1] = 0; tw.keyframe_insert("rotation_euler", index=1, frame=455)
for k, f in enumerate((370, 384, 398)): puff(f"P_pf{k}", (X + 1.5 + (k - 1) * 1.2, 9.5, 3 + k * 1.5), f, 6, k)
# b4 hurdaya
stext("P_t_scrap", "FOR SCRAP?!", 790, 836, 0.42, (1, 0.3, 0.25))
for f in range(780, 836, 4):
    tw.rotation_euler[1] = 0.03 if (f // 4) % 2 else -0.03; tw.keyframe_insert("rotation_euler", index=1, frame=f)
tw.rotation_euler[1] = 0; tw.keyframe_insert("rotation_euler", index=1, frame=838)
for k, f in enumerate((782, 796, 810, 824)): puff(f"P_pg{k}", (X + 1.5 + (k - 1.5) * 1.3, 9.5, 1 + k * 1.8), f, 7, k + 5)

# ======================= GAZETE (X=50) =======================
X = 50
R("N_wall", 40, 20, (0.55, 0.38, 0.3), (X, 6, 5))
for k in range(-8, 9): R(f"N_wb{k}", 0.06, 20, (0.48, 0.32, 0.25), (X + k * 1.2, 5.99, 5), 0)
R("N_win", 3, 2.4, (0.6, 0.75, 0.9), (X + 2.6, 5.95, 2.6), 0.04)
floor("N_fl", X - 20, X + 20, -8, 6, 8, 8, (0.5, 0.35, 0.25), (0.45, 0.31, 0.22))
R("N_table", 1.6, 0.08, (0.4, 0.26, 0.15), (X + 1.2, 0.3, 0.85), 0.02); S("N_tl", [(0, 0), (0, 0.85)], 0.06, (0.3, 0.2, 0.12), (X + 1.2, 0.3, 0))
cup = C("N_cup", 0.12, (0.95, 0.95, 0.95), (X + 1.5, 0.25, 0.98), 1, 0.9, 0.02)
lusN = T2("N_lus", (X + 0.1, 0.6, 0), "suit", top_hat, skin=0, hair=2); mustache(lusN)
pap = EM("N_paper", (0, -0.25, 1.15)); pap.parent = lusN.bb
R("N_pp", 1.2, 0.9, (0.95, 0.93, 0.86), (0, 0, 0), 0.02, pap)
T("N_ph", "TOWER\nFALLING\nAPART!", (0, -0.01, 0.12), 0.13, (0.1, 0.1, 0.1), pap, ol=False)
for k in range(4): S(f"N_pl{k}", [(-0.5, -0.25 - k * 0.05), (0.5, -0.25 - k * 0.05)], 0.012, (0.4, 0.4, 0.4), (0, -0.01, 0), pap)
pap.scale = (0.001,) * 3; popin(pap, 305, 1.0, 8)
keys(pap, "location", [(f, (0, -0.25, 1.15 + (0.06 if (f // 9) % 2 else 0))) for f in range(305, 518, 9)])
for k in range(5):
    stm = C(f"N_stm{k}", 0.06, (1, 1, 1), (X + 1.5, 0.2, 1.1), 1, 1, 0); f0 = 305 + k * 40
    keys(stm, "location", [(f0, (X + 1.5, 0.2, 1.1)), (f0 + 40, (X + 1.6, 0.2, 1.7))]); span(stm, f0, f0 + 40)
ex(lusN, "neutral", 305); lusN.arms("hold", 305)
stext("N_t_head", "1925 NEWS", 309, 376, 0.37, (1, 1, 1))
popout(pap, 518, 1.0); ex(lusN, "smug", 508); ex(lusN, "greedy", 536); lusN.arms("up", 536)
bulb = EM("N_bulb", (X + 0.1, 0.3, 2.45)); C("N_b1", 0.28, (1, 0.95, 0.4), (0, 0, 0), 1, 1.1, 0.03, bulb)
R("N_b2", 0.18, 0.16, (0.6, 0.6, 0.62), (0, 0, -0.33), 0.02, bulb); show(bulb, 536, None)
rays("N_rays", (X + 0.1, 0.35, 2.45), 0.9, 10, (1, 0.95, 0.5), 536, 553, speed=0.03)
stext("N_t_name", "VICTOR\nLUSTIG", 476, 530, 0.37, (1, 0.85, 0.2))

# ======================= OTEL (X=100) =======================
X = 100
R("H_wall", 40, 20, (0.55, 0.12, 0.15), (X, 6, 5))
for k in range(-6, 7): R(f"H_col{k}", 0.3, 20, (0.85, 0.7, 0.35), (X + k * 2.2, 5.98, 5), 0.02)
for k in range(-2, 3): R(f"H_fr{k}", 1.2, 0.9, (0.95, 0.85, 0.5), (X + k * 2.2 + 1.1, 5.96, 3.2), 0.04)
floor("H_fl", X - 20, X + 20, -8, 6, 10, 10, (0.95, 0.92, 0.85), (0.25, 0.22, 0.2))
R("H_carpet", 3, 0.02, (0.75, 0.1, 0.12), (X, 1, 0.01), 0)
ch = EM("H_ch", (X, 1.5, 4.2))
S("H_chc", [(0, 0), (0, 1.0)], 0.03, (0.8, 0.65, 0.3), (0, 0, 0), ch)
for k in range(5): C(f"H_chl{k}", 0.1, (1, 0.95, 0.6), ((k - 2) * 0.28, 0, -0.05 - abs(k - 2) * 0.05), 1, 1.3, 0.02, ch)
_wave_mod(ch, "rotation_euler", 1, 0.06, 60)
R("H_table", 3.2, 0.1, (0.45, 0.28, 0.15), (X + 0.4, 0.2, 0.85), 0.02)
for k in (-1, 1): S(f"H_tl{k}", [(0, 0), (0, 0.85)], 0.06, (0.3, 0.2, 0.12), (X + 0.4 + k * 1.4, 0.2, 0))
lusH = T2("H_lus", (X - 1.8, 0.6, 0), "suit", top_hat, skin=0, hair=2); mustache(lusH); sash(lusH)
for p in ("H_lus_sash", "H_lus_medal"): bpy.data.objects[p].scale = (0.001,) * 3; popin(bpy.data.objects[p], 575, 1.0, 8)
stext("H_t_off", "\"OFFICIAL\"", 580, 616, 0.37, (1, 0.85, 0.2))
ex(lusH, "smug", 553); lusH.arms("hips", 575)
dealers = []
for k in range(4):
    d = T2(f"H_d{k}", (X + 3.6 + k * 0.6, 0.8, 0), ["navy", "worker", "coat", "citizen"][k], flat_cap if k != 1 else None, skin=[1, 0, 2, 0][k], hair=k, scale=0.95)
    d.walk(620 + k * 6, 660 + k * 6, -2.4 - (k == 0) * 0.0, step=5)
    ex(d, "neutral", 618); dealers.append(d)
poiH = dealers[0]
stext("H_t_hotel", "FANCY HOTEL", 680, 705, 0.37, (1, 0.85, 0.2))
stamp = T("H_t_secret", "TOP\nSECRET", (X - 1.8, -0.3, 2.65), 0.42, (1, 0.2, 0.2))
stamp.rotation_euler = (math.radians(90), math.radians(-10), 0); show(stamp, 716, 757)
lusH.arm("R", "point", 716); ex(lusH, "greedy", 760)
for k, d in enumerate(dealers): ex(d, "shock", 762 + k * 2); ex(d, "greedy", 808 + k * 2)
stext("H_t_name", "ANDRÉ\nPOISSON", 860, 916, 0.37, (1, 1, 1))
poiH.arms("up", 884); poiH.hop(884, 0.2)
for k in range(8):
    b = bill(f"H_bill{k}", (X + 1.2, 0.0, 1.2))
    f0 = 922 + k * 4; keys(b, "location", [(f0, (X + 1.2, 0.0, 1.2)), (f0 + 8, (X - 0.3, -0.1, 1.9 + (k % 3) * 0.2)), (f0 + 16, (X - 1.6, 0.1, 1.1))])
    keys(b, "rotation_euler", [(f0, 0.0), (f0 + 16, 6.0)], index=1); span(b, f0, f0 + 17)
stext("H_t_bribe", "+ BRIBE", 959, 972, 0.37, (0.3, 0.9, 0.4))
ex(lusH, "greedy", 922); lusH.arms("up", 930)
# b7: geri dönüş
lusH.walk(1133, 1160, 1.2, step=5)
stext("H_t_again", "AGAIN?!", 1174, 1198, 0.37, (1, 0.85, 0.2))
ex(lusH, "smug", 1170); lusH.arm("L", "wave1", 1170)

# ======================= İSTASYON (X=150) =======================
X = 150
R("T_sky", 70, 30, (0.75, 0.8, 0.88), (X, 16, 8))
R("T_roof", 40, 0.5, (0.3, 0.3, 0.33), (X, 6, 5.5), 0.02)
for k in range(-8, 9): S(f"T_pil{k}", [(0, 0), (0, 5.4)], 0.08, (0.3, 0.3, 0.33), (X + k * 2.2, 5.8, 0))
floor("T_pl", X - 25, X + 25, -8, 6, 1, 8, (0.65, 0.62, 0.58), (0.6, 0.57, 0.53))
tr = EM("T_train", (X + 4, 3, 0))
R("T_loco", 4, 1.8, (0.15, 0.35, 0.25), (0, 0, 1.3), 0.04, tr); R("T_cab", 1.4, 1.2, (0.12, 0.28, 0.2), (1.6, -0.01, 2.5), 0.03, tr)
S("T_chim", [(0, 0), (0, 0.7)], 0.3, (0.1, 0.1, 0.12), (-1.3, -0.02, 2.2), tr)
for k in range(4):
    w = C(f"T_w{k}", 0.38, (0.2, 0.2, 0.22), (-1.5 + k * 1.0, -0.03, 0.4), 1, 1, 0.03, tr); spin(w, -0.15)
for k in range(2):
    R(f"T_car{k}", 4.2, 1.7, (0.55, 0.2, 0.18), (4.6 + k * 4.5, 0, 1.25), 0.04, tr)
    for j in range(3): R(f"T_cw{k}{j}", 0.7, 0.6, (0.85, 0.9, 0.95), (3.4 + k * 4.5 + j * 1.2, -0.01, 1.5), 0.02, tr)
keys(tr, "location", [(973, (X + 4, 3, 0)), (1052, (X - 6, 3, 0))])
for k, f in enumerate(range(975, 1050, 9)): puff(f"T_sm{k}", (X + 4 - (f - 973) * 0.127 - 1.3, 2.9, 3.2), f, 5, k)
sign = R("T_sign", 2.4, 0.7, (0.12, 0.2, 0.45), (X - 1.8, 2.5, 3.6), 0.03); T("T_sgt", "VIENNA", (X - 1.8, 2.45, 3.6), 0.38, (1, 1, 1), ol=False)
lusT = T2("T_lus", (X - 2.5, 0.4, 0), "suit", top_hat, skin=0, hair=2); mustache(lusT)
case = R("T_case", 0.5, 0.35, (0.45, 0.28, 0.15), (0.35, -0.05, 0.55), 0.02); case.parent = lusT.bb
lusT.walk(973, 1040, 4.2, step=4); ex(lusT, "greedy", 973); lusT.arm("R", "hold", 973)
stext("T_t_flee", "GONE!", 1021, 1050, 0.37, (1, 0.85, 0.2))

# ======================= POLİS (X=200) =======================
X = 200
R("Q_sky", 70, 30, (0.62, 0.72, 0.85), (X, 16, 8))
R("Q_bld", 12, 6, (0.75, 0.72, 0.66), (X, 5, 3), 0.03)
R("Q_door", 1.6, 2.4, (0.25, 0.18, 0.12), (X, 4.97, 1.2), 0.03)
R("Q_sb", 3.4, 0.7, (0.1, 0.15, 0.35), (X, 4.96, 3.1), 0.03); T("Q_sbt", "POLICE", (X, 4.92, 3.1), 0.42, (1, 1, 1), ol=False)
floor("Q_st", X - 20, X + 20, -8, 5, 10, 1, (0.7, 0.68, 0.62), (0.66, 0.64, 0.58))
poiQ = T2("Q_poi", (X - 0.6, 0.6, 0), "navy", flat_cap, skin=1, hair=1)
ex(poiQ, "sad", 1053); blush(poiQ, 1078, 1132)
stext("Q_t_emb", "TOO\nEMBARRASSED", 1080, 1130, 0.37, (1, 0.5, 0.6))
poiQ.walk(1100, 1132, -2.5, step=5)
bu = T2("Q_buy", (X + 1.6, 0.6, 0), "worker", skin=2, hair=0, scale=0.97)
cop = T2("Q_cop", (X + 0.5, 0.8, 0), "police", police_hat, skin=0, hair=0)
for t in (bu, cop):
    t.root.location.x += 30; t.root.keyframe_insert("location", frame=1); t.root.keyframe_insert("location", frame=1197); t.root.location.x -= 30; t.root.keyframe_insert("location", frame=1198)
cop.walk(1200, 1224, -1.0, step=4); bu.walk(1204, 1222, -0.5, step=4); bu.wave("R", 1226, 1262, 5)
for k, f in enumerate(range(1202, 1266, 8)): flash(f"Q_sr{k}", (X + 2.2 - (k % 2) * 4.4, 1.5, 3.0), [f], 0.3)
ex(bu, "angry", 1214); ex(cop, "angry", 1240); cop.arm("R", "point", 1240)
lusQ = T2("Q_lus", (X - 2.6, 0.5, 0), "suit", top_hat, skin=0, hair=2); mustache(lusQ)
lusQ.root.location.x -= 30; lusQ.root.keyframe_insert("location", frame=1); lusQ.root.keyframe_insert("location", frame=1266); lusQ.root.location.x += 30; lusQ.root.keyframe_insert("location", frame=1267)
ex(lusQ, "shock", 1268); lusQ.arms("up", 1268)
lusQ.walk(1275, 1320, -4.5, step=3); cop.walk(1282, 1325, -3.5, step=3)
for k, f in enumerate(range(1270, 1325, 8)): flash(f"Q_sir{k}", (X - 1 + (k % 2) * 2, 1.5, 3.2), [f], 0.35)
stext("Q_t_esc", "ESCAPED!", 1290, 1325, 0.37, (1, 0.85, 0.2))

# ======================= ALCATRAZ (X=250) =======================
X = 250
R("A_sky", 70, 30, (0.5, 0.6, 0.72), (X, 16, 8))
for k in range(4):
    wv = R(f"A_sea{k}", 60, 1.2, [(0.18, 0.35, 0.55), (0.15, 0.32, 0.5)][k % 2], (X, 9 - k * 2, 0.4 + k * 0.05), 0)
    _wave_mod(wv, "location", 0, 0.6, 40 + k * 6, k); _wave_mod(wv, "location", 2, 0.08, 30 + k * 4, k)
PL("A_rock", [(-6, 0), (6, 0), (4.5, 1.4), (2, 1.9), (-2.5, 1.8), (-5, 1.2)], (0.45, 0.4, 0.35), (X, 10, 0.6), 0.03)
R("A_jail", 6, 1.8, (0.85, 0.82, 0.75), (X, 9.95, 3.1), 0.03)
for k in range(10): R(f"A_jw{k}", 0.25, 0.4, (0.2, 0.2, 0.25), (X - 2.6 + k * 0.58, 9.9, 3.1), 0.01)
R("A_tower", 0.8, 2.6, (0.88, 0.85, 0.78), (X + 3.6, 9.94, 4.0), 0.03)
lb = PL("A_lb", [(-0.1, 0), (0.1, 0), (2.4, -8), (-2.4, -8)], (1, 1, 0.8), (X + 3.6, 9.9, 5.2), 0)
_wave_mod(lb, "rotation_euler", 1, 0.6, 70); birds("A_bd", X, 6, 8, 9, 8)
stext("A_t_alc", "ALCATRAZ", 1371, 1399, 0.42, (1, 0.85, 0.2))
lusA = T2("A_lus", (X, -2, 0), "stripes", skin=0, hair=2); mustache(lusA)
for k in range(9): span(S(f"A_bar{k}", [(0, 0), (0, 3)], 0.06, (0.25, 0.25, 0.28), (X - 1.2 + k * 0.3, -2.6, 0)), 1400, None)
for k in range(6): R(f"A_st{k}", 0.6, 0.06, (0.15, 0.15, 0.18), (0, -0.075, 0.55 + k * 0.12), 0, lusA.bb)
ex(lusA, "sad", 1326); lusA.arms("hold", 1326); ex(lusA, "smug", 1420)
qmark("A_q", (X + 0.7, -2.7, 2.4), 1402, 0.5)

# ======================= KAMERA =======================
SHOTS = [
    sh(1, 62, 0, (-1.6, -3.0, 1.1), (-1.3, -2.6, 1.3), (-0.4, 1, 1.6), (0, 1, 2.2)),
    sh(63, 121, 0, (0, -12, 2.5), (0.8, -11, 3.6), (1, 6, 4.5), (1.5, 6, 6.0)),
    sh(122, 185, 0, (1.6, -2.8, 1.5), (1.4, -2.4, 1.5), (1.4, 1, 1.45)),
    sh(186, 233, 0, (-0.9, -2.6, 1.45), (-0.9, -2.2, 1.45), (-0.8, 0.4, 1.4)),
    sh(234, 304, 0, (1.5, -10, 1.5), (1.5, -9, 4.0), (1.5, 8, 3.5), (1.5, 8, 7.5)),
    sh(305, 377, 50, (0.4, -2.8, 1.7), (0.2, -2.3, 1.7), (0.1, 0.4, 1.6)),
    sh(378, 415, 0, (1.5, -9, 6.5), (1.5, -7.5, 7.5), (1.5, 9, 6.5), (1.5, 9, 8.0)),
    sh(416, 454, 0, (4.5, -6, 2.0), (2.5, -5, 3.5), (1.5, 9, 5.0), (1.5, 9, 7.0)),
    sh(455, 486, 50, (-1.5, -4.2, 1.5), (-0.6, -3.8, 1.6), (0.4, 0.4, 1.3)),
    sh(487, 518, 50, (1.4, -2.8, 1.3), (0.6, -2.4, 1.4), (0.3, 0.4, 1.3)),
    sh(519, 552, 50, (0.1, -2.6, 2.0), (0.1, -2.2, 2.1), (0.1, 0.4, 2.0)),
    sh(553, 617, 100, (-2.2, -3.2, 1.6), (-1.6, -2.8, 1.6), (-1.8, 0.6, 1.6)),
    sh(618, 705, 100, (0, -8, 2.6), (1.2, -7.2, 2.4), (0, 2, 2.0), (1.0, 2, 2.0)),
    sh(706, 758, 100, (-1.6, -2.9, 1.8), (-1.8, -2.5, 1.8), (-1.8, 0.6, 1.8)),
    sh(759, 789, 100, (1.6, -4.0, 1.5), (2.0, -3.6, 1.5), (1.8, 0.8, 1.3)),
    sh(790, 836, 0, (1.5, -9, 3.5), (1.5, -7.5, 4.5), (1.5, 9, 5), (1.5, 9, 6)),
    sh(837, 917, 100, (1.4, -3.0, 1.5), (1.2, -2.6, 1.5), (1.2, 0.8, 1.45)),
    sh(918, 972, 100, (-0.4, -4.4, 1.7), (-0.4, -3.9, 1.8), (-0.4, 0.5, 1.6)),
    sh(973, 1020, 150, (-2.5, -5.5, 1.8), (0, -5.0, 1.8), (-2, 1, 1.8), (0.5, 1, 1.8)),
    sh(1021, 1052, 150, (1.5, -6.5, 2.2), (0.5, -6.0, 2.2), (1.5, 2, 1.9), (0, 2, 1.9)),
    sh(1053, 1099, 200, (-0.6, -2.8, 1.5), (-0.6, -2.4, 1.5), (-0.6, 0.6, 1.45)),
    sh(1100, 1132, 200, (-1, -6, 2), (-2, -5.5, 2), (-1, 1, 1.6), (-2.5, 1, 1.6)),
    sh(1133, 1198, 100, (-0.8, -4.0, 1.6), (-0.4, -3.4, 1.7), (-0.4, 0.6, 1.6)),
    sh(1199, 1232, 200, (1.0, -4.6, 1.7), (0.8, -4.0, 1.8), (1.0, 0.7, 1.5)),
    sh(1233, 1267, 200, (-0.6, -2.8, 1.3), (0.2, -2.4, 1.5), (0.4, 0.7, 1.4)),
    sh(1268, 1325, 200, (-0.5, -6.5, 1.8), (-2.5, -6.0, 1.8), (-0.5, 0.6, 1.4), (-3.0, 0.6, 1.4)),
    sh(1326, 1362, 250, (0, -9, 3.5), (0, -8, 4.2), (0, 9, 3.5), (0, 9, 4.5)),
    sh(1363, 1399, 250, (-4, -6, 1.5), (-2, -5.5, 2.5), (0, 9, 3.2), (0, 9, 3.8)),
    sh(1400, 1451, 250, (0.2, -5.2, 1.5), (0.1, -4.6, 1.55), (0.1, -2, 1.45)),
]

SHOTS = amp_shots(SHOTS)
finalize(SHOTS, D + r"\eiffel\ts2_eiffel.blend", shake=0.02)
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
