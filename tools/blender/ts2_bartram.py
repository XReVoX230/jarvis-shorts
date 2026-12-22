# TRUE STORIES 2D — "Why He Guarded an Empty Pitch on Christmas Day" (Goal Lore). Orijinal çizim, arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1375
os.makedirs(D + r"\bartram", exist_ok=True)
exec(open(D + r"\ts2_story.py", encoding="utf-8").read(), globals())
exec(open(D + r"\ts2_plus.py", encoding="utf-8").read(), globals())
OUTFITS["keeper"] = dict(shirt=(0.93, 0.78, 0.25), hat=None, hatc=None, belt=None)
OUTFITS["cha"] = dict(shirt=(0.82, 0.14, 0.16), hat=None, hatc=None, belt=None)
OUTFITS["che"] = dict(shirt=(0.15, 0.32, 0.78), hat=None, hatc=None, belt=None)
OUTFITS["brown"] = dict(shirt=(0.5, 0.36, 0.24), hat=None, hatc=None, belt=(0.2, 0.13, 0.08))
OUTFITS["tweed"] = dict(shirt=(0.36, 0.42, 0.4), hat=None, hatc=None, belt=(0.2, 0.13, 0.08))
GING = (0.86, 0.36, 0.1)
def sam(name, loc):
    t = V2(name, loc, "keeper", "knit", skin=0, hair=GING)
    for k, (x, z) in enumerate(((-0.2, 0.31), (-0.07, 0.36), (0.07, 0.36), (0.2, 0.31))):
        c = C(f"{name}_curl{k}", 0.1, GING, (x, -0.02, H + z), 1, 1, 0.025); c.parent = t.bb; reshade(c, GING, 0.55)
    for k, (x, z) in enumerate(((-0.2, -0.02), (-0.15, -0.05), (0.2, -0.02), (0.15, -0.05), (-0.23, -0.06), (0.23, -0.06))):
        f_ = C(f"{name}_fr{k}", 0.011, (0.85, 0.5, 0.32), (x, -0.031, H + z), 1, 1, 0); f_.parent = t.bb
    return t
def goal(name, X, y, w=1.9, h=1.75):
    for i in range(13): S(f"{name}nv{i}", [(-w + i * w / 6, 0), (-w + i * w / 6, h)], 0.012, (0.86, 0.88, 0.9), (X, y + 0.35, 0))
    for i in range(7): S(f"{name}nh{i}", [(-w, i * h / 6), (w, i * h / 6)], 0.012, (0.86, 0.88, 0.9), (X, y + 0.35, 0))
    for k in (-1, 1): S(f"{name}p{k}", [(0, 0), (0, h)], 0.085, (0.99, 0.99, 0.99), (X + k * w, y, 0))
    S(f"{name}bar", [(-w - .04, h), (w + .04, h)], 0.085, (0.99, 0.99, 0.99), (X, y, 0))
def crowd(name, X, y, x0, x1, rows, z0, seed, dz=0.42, cols=None):
    r = random.Random(seed); cols = cols or [(0.36, 0.32, 0.3), (0.5, 0.42, 0.34), (0.25, 0.3, 0.4), (0.8, 0.2, 0.2), (0.2, 0.35, 0.75), (0.6, 0.58, 0.52)]
    for row in range(rows):
        g = EM(f"{name}{row}", (X, y + row * 0.25, z0 + row * dz))
        for k in range(int((x1 - x0) / 0.4)):
            x = x0 + k * 0.4 + r.uniform(-0.06, 0.06) + (0.2 if row % 2 else 0)
            C(f"{name}{row}_b{k}", 0.18, r.choice(cols), (x, 0, 0), 1, 0.8, 0.02, g); C(f"{name}{row}_h{k}", 0.115, r.choice(SKINS[:2]), (x, -0.01, 0.2), 1, 1, 0.02, g)
            if r.random() < 0.6: C(f"{name}{row}_c{k}", 0.12, (0.3, 0.27, 0.24), (x + 0.02, -0.02, 0.29), 1.15, 0.45, 0.015, g)
        _wave_mod(g, "location", 2, 0.08, 14 + row, row * 1.3); _wave_mod(g, "location", 0, 0.05, 29 + row, row)
def stand(pfx, X, empty=False, sky=(0.62, 0.74, 0.86)):
    R(pfx + "sky", 80, 34, sky, (X, 18, 9)); R(pfx + "st", 44, 6.4, (0.34, 0.3, 0.32), (X, 8.6, 2.6), 0.02)
    for k in range(8): R(f"{pfx}step{k}", 44, 0.07, (0.46, 0.41, 0.42), (X, 8.4 - k * 0.01, 0.75 + k * 0.42), 0)
    R(pfx + "rf", 44, 0.7, (0.24, 0.32, 0.34), (X, 7.6, 6.0), 0.03)
    for k in range(-6, 7): S(f"{pfx}pl{k}", [(0, 0), (0, 5.8)], 0.1, (0.24, 0.32, 0.34), (X + k * 3.4, 7.4, 0))
    R(pfx + "wall", 44, 0.8, (0.86, 0.82, 0.74), (X, 6.9, 0.4), 0.03)
    if not empty: crowd(pfx + "cr", X, 7.0, -14, 14, 7, 0.95, 3)
G1, G2_ = (0.36, 0.62, 0.34), (0.31, 0.55, 0.3)

# ======================= A: KALE ÖNÜ (X=0) =======================
X = 0
stand("A_", X); floor("A_pt", X - 22, X + 22, -14, 7, 1, 14, G1, G2_)
for y_ in (1.25, -3.6): R(f"A_ln{y_}", 11 if y_ < 0 else 30, 0.09, (0.95, 0.97, 0.95), (X, y_, 0.015)).rotation_euler = (math.radians(-90), 0, 0)
goal("A_g", X, 1.3)
s1 = sam("A_sam", (X, 0.6, 0)); ex(s1, "angry", 1, False); s1.arms("shrug", 1)
for f in range(12, 108, 14): s1.hop(f, 0.12)
A = []
for k, (x, y, o) in enumerate([(-1.7, 0.1, "che"), (-1.15, -0.9, "cha"), (1.2, -0.7, "che"), (1.75, 0.2, "cha"), (-1.9, -1.6, "cha"), (1.9, -1.7, "che")]):
    t = V2(f"A_p{k}", (X + x - 0.35 * (-1) ** k, y, 0), o, "foot", skin=k % 3, hair=k % 4); ex(t, ("happy", "angry")[k % 2], 1, False)
    t.walk(1, 104, 0.7 * (-1) ** k, 0, 6); A.append(t)
    f0 = 112 + k * 6; puff(f"A_pf{k}", (X + x + 0.35 * (-1) ** k, y - 0.1, 0.9), f0); popout(t.root, f0, 1.0, 6)
b1 = make_ball("A_ball", (X - 1, -1.2, 0.2), 1.1); keys(b1, "location", [(1, (X - 1.4, -1.2, 0.2)), (24, (X + 0.9, -1.5, 0.5)), (48, (X - 1.0, -1.9, 0.2)), (76, (X + 1.3, -1.6, 0.6)), (100, (X + 0.1, -2.4, 0.2))]); popout(b1, 118, 1.1)
fog("A_f1", X, 3.2, akeys=[(1, 0.1), (100, 0.3), (150, 0.85), (256, 0.97), (END, 0.97)], drift=0.06, rgb=(0.78, 0.84, 0.92), thin=0.72)
fog("A_f2", X, -0.35, akeys=[(1, 0.0), (106, 0.1), (150, 0.2), (END, 0.2)], drift=0.09, scale=0.5, thin=0.0)
wisps("A_w", X, -2.4, 0.4, 12, 4, z1=1.1)
ex(s1, "shock", 126); s1.arms("down", 150)
ex(s1, "sad", 184); s1.arm("L", "point", 191); s1.arm("R", "down", 191); s1.arm("L", "down", 214); s1.arm("R", "point", 216)
qmark("A_q", (X + 0.85, 0.4, 2.1), 186, 0.5, f_off=250)
stext("A_t21", "21 PLAYERS", 113, 140, 0.34); stext("A_t0", "GONE", 150, 178, 0.5, (0.95, 0.25, 0.2))
stext("A_sl", "STAY?", 191, 211, 0.4, (0.4, 0.9, 0.45)); stext("A_s2", "LEAVE?", 213, 250, 0.4, (1, 0.45, 0.3))
# beat 1: çizgide bekler
ex(s1, "neutral", 256); s1.arms("hips", 262); s1.arm("R", "hold", 266)
ex(s1, "angry", 316); s1.arms("shrug", 318)
for f in range(322, 384, 11): s1.hop(f, 0.1)
# beat 4: volta (düşünce balonu)
s1.arms("down", 628); ex(s1, "smug", 632); s1.walk(633, 662, -1.2, 0, 5); s1.walk(664, 704, 2.2, 0, 5); s1.walk(706, 736, -1.0, 0, 5)
th = EM("A_th", (X + 0.1, 0.2, 2.75)); C("A_th0", 0.62, (1, 1, 1), (0, 0, 0), 1.7, 1, 0.035, th)
for k, (x, z, r_) in enumerate(((-0.55, -0.72, 0.1), (-0.72, -0.93, 0.06))): C(f"A_thd{k}", r_, (1, 1, 1), (x, 0, z), 1, 1, 0.025, th)
R("A_thg", 1.7, 0.18, (0.36, 0.62, 0.34), (0, -0.02, -0.34), 0.01, th)
for k in (-1, 1): S(f"A_thp{k}", [(0, 0), (0, 0.6)], 0.04, (0.25, 0.25, 0.3), (0.45 + k * 0.28, -0.03, -0.26), th)
S("A_thb", [(-0.28, 0), (0.28, 0)], 0.04, (0.25, 0.25, 0.3), (0.45, -0.03, 0.34), th)
m1 = T2("A_mini", (0, 0, 0), "cha", hair=1, scale=0.36); m1.root.parent = th; m1.root.location = (-0.55, -0.05, -0.28); ex(m1, "happy", 1, False)
for f in range(672, 740, 9): m1.hop(f, 0.3)
mb = make_ball("A_mb", (-0.3, -0.06, -0.2), 0.45, th)
for j in range(4): keys(mb, "location", [(672 + j * 17, (-0.32, -0.06, -0.2)), (682 + j * 17, (0.45, -0.06, 0.05)), (688 + j * 17, (0.45, -0.06, 0.05))])
show(th, 668, 702)
# beat 5: ceza sahası kenarına parmak ucunda
s1.walk(745, 800, 0, -3.4, 7); ex(s1, "neutral", 744); ex(s1, "shock", 803); s1.arm("R", "wave2", 806); ex(s1, "sad", 852); s1.arm("R", "down", 852)
# beat 9: tek başına
span_k = [(1240, (X, 0.6, 0))]
s1.root.location = (X, -2.8, 0); s1.root.keyframe_insert("location", frame=1200); keys(s1.root, "location", [(1201, (X, 0.6, 0)), (END, (X, 0.6, 0))])
ex(s1, "neutral", 1202, False); s1.arms("hips", 1202); ex(s1, "sad", 1276); s1.arms("shrug", 1324); ex(s1, "shock", 1326)
for f in range(1246, 1320, 18): s1.hop(f, 0.07)
qmark("A_q9", (X + 0.8, 0.4, 2.2), 1326, 0.6)

# ======================= B: SİSİN İÇİ (X=60) =======================
X = 60
R("B_sky", 60, 34, (0.62, 0.7, 0.8), (X, 14, 8)); floor("B_pt", X - 20, X + 20, -14, 13, 1, 18, G1, G2_)
for i in range(4): fog(f"B_f{i}", X, 1.5 + i * 2.6, alpha=0.55, drift=0.05 + i * 0.03, scale=0.4 + i * .1, rgb=(0.82 - i * .05, 0.88 - i * .04, 0.95 - i * .03), thin=0.2)
wisps("B_w", X, -3.0, 1.2, 16, 8)
for k, x in enumerate((-2.2, 0.3, 2.4)):   # hayal meyal gölgeler
    g = T2(f"B_gh{k}", (X + x, 5.2 + k * .5, 0), "grey", skin=(0.5, 0.55, 0.62), hair=(0.4, 0.45, 0.52)); g.walk(250, 318, 1.6 * (-1) ** k, 0, 6)

# ======================= C: BEKLEYİŞ PANOSU (X=120) =======================
X = 120
R("C_bg", 60, 34, (0.2, 0.27, 0.42), (X, 6, 8)); rays("C_ry", (X, 5.8, 2.0), 14, 14, (0.24, 0.32, 0.5), 1, None, 0.03)
ck = EM("C_ck", (X, 2, 2.1)); C("C_c0", 1.15, (0.98, 0.95, 0.86), (0, 0, 0), 1, 1, 0.09, ck)
for k in range(12):
    a = k * math.pi / 6; C(f"C_tk{k}", 0.05 if k % 3 else 0.09, (0.2, 0.2, 0.25), (math.sin(a) * 0.95, -0.02, math.cos(a) * 0.95), 1, 1, 0, ck)
h1 = S("C_h1", [(0, -0.1), (0, 0.85)], 0.06, (0.15, 0.15, 0.2), (0, -0.04, 0), ck); h2 = S("C_h2", [(0, -0.08), (0, 0.55)], 0.09, (0.8, 0.2, 0.2), (0, -0.05, 0), ck)
spin(h1, 0.35); spin(h2, 0.05); _wave_mod(ck, "rotation_euler", 1, 0.09, 12); show(ck, 384, 412)
bc = make_ball("C_ball", (X, 1.4, 2.1), 4.2); show(bc, 415, 434, 4.2, 5); _wave_mod(bc, "location", 0, 0.12, 14); cross("C_x1", (X, 1.2, 2.1), 422, 0.85, 434)
bu = EM("C_bub", (X, 1.4, 2.1)); C("C_bb", 0.95, (1, 1, 1), (0, 0, 0), 1.3, 0.85, 0.06, bu); PL("C_bt", [(-0.5, -0.6), (-0.05, -0.75), (-0.75, -1.15)], (1, 1, 1), (0, 0.01, 0), 0.05, bu)
T("C_bx", "HEY!", (0, -0.03, 0), 0.62, (0.15, 0.17, 0.25), bu, False); show(bu, 436, 462, 1.0, 5); _wave_mod(bu, "location", 0, 0.12, 13); cross("C_x2", (X, 1.2, 2.1), 446, 0.85, 462)

# ======================= D: NOEL GÜNÜ STADYUM (X=180) =======================
X = 180
stand("D_", X, sky=(0.55, 0.7, 0.92)); floor("D_pt", X - 22, X + 22, -14, 7, 1, 14, G1, G2_); goal("D_g", X, 2.6)
s4 = sam("D_sam", (X, 0.3, 0)); ex(s4, "happy", 499); s4.wave("R", 512, 556, 6); s4.arms("hips", 575); ex(s4, "smug", 582)
for k, (x, o) in enumerate(((-1.05, "cha"), (1.05, "cha"), (-2.9, "che"), (2.9, "che"))):
    t = V2(f"D_p{k}", (X + x, 1.4, 0), o, "foot", skin=k % 2, hair=k % 4); ex(t, "happy", 480, False)
    for f in range(500 + k * 4, 628, 17): t.hop(f, 0.13)
for k, x in enumerate((-1.75, 1.75)):    # Noel ağaçları
    for j in range(4): PL(f"D_tr{k}{j}", [(-0.85 + j * .18, 0), (0.85 - j * .18, 0), (0, 0.85)], (0.13, 0.42 + j * .03, 0.24), (X + x, 2.2 - j * .02, 0.35 + j * 0.5), 0.035)
    R(f"D_tk{k}", 0.22, 0.4, (0.4, 0.26, 0.15), (X + x, 2.25, 0.2), 0.02); st = _star(f"D_sr{k}", 0.24, (1, 0.85, 0.2)); st.location = (X + x, 2.1, 2.75); pulse(st, 0.2, 14, k)
    r = random.Random(k)
    for j in range(12):
        z = r.uniform(0.5, 2.2); b = C(f"D_lt{k}{j}", 0.07, PAL[j % 4], (X + x + r.uniform(-0.5, 0.5) * (2.6 - z) / 1.6, 2.05, z), 1, 1, 0.012); pulse(b, 0.35, 12, j)
snow("D_sn", X, 3.2, 12, 1, None, 120, y=-0.6)
stext("D_t1", "SAM BARTRAM", 508, 572, 0.3); stext("D_t2", "25 DEC 1937", 601, 630, 0.32, (1, 1, 1))

# ======================= E: POLİS (X=240) =======================
X = 240
R("E_sky", 60, 34, (0.4, 0.47, 0.62), (X, 14, 8)); floor("E_pt", X - 20, X + 20, -14, 13, 1, 18, G1, G2_)
fog("E_f0", X, 6.5, alpha=0.8, drift=0.05, rgb=(0.55, 0.63, 0.78)); fog("E_f1", X, 4.2, alpha=0.35, drift=0.08, rgb=(0.66, 0.73, 0.86), thin=0.1)
cop = V2("E_cop", (X + 0.75, 5.6, 0), "police", None, hat=police_hat, hair=1); ex(cop, "neutral", 860, False)
mst = PL("E_ms", [(-0.13, 0), (0, 0.05), (0.13, 0), (0.08, -0.05), (0, -0.01), (-0.08, -0.05)], (0.25, 0.15, 0.08), (0, -0.036, H - 0.075), 0.012); mst.parent = cop.bb
cop.walk(872, 958, -0.2, -5.2, 6)
lan = EM("E_ln", (-0.42, -0.05, 0.42)); lan.parent = cop.bb; R("E_lnb", 0.16, 0.22, (1, 0.86, 0.35), (0, 0, 0), 0.03, lan); R("E_lnt", 0.2, 0.05, (0.2, 0.2, 0.24), (0, -0.01, 0.13), 0.015, lan)
gl = soft("E_gl", 3.4, 3.4, (1, 0.72, 0.3), 0.75, (X + 0.3, 5.7, 0.5)); keys(gl, "location", [(872, (X + 0.33, 5.75, 0.5)), (958, (X + 0.13, 0.55, 0.45))]); keys(gl, "scale", [(871, (0.05,) * 3), (900, (0.5,) * 3), (957, (1,) * 3), (970, (0.5,) * 3)])
fog("E_f2", X, 0.05, alpha=0.9, drift=0.07, thin=0.6, rgb=(0.6, 0.68, 0.82), akeys=[(1, 0.85), (888, 0.75), (934, 0.6), (954, 0.5), (964, 0.0), (END, 0.0)])
wisps("E_w", X, -2.6, 0.0, 10, 21, z1=1.0, rgb=(0.72, 0.79, 0.9))
stext("E_t1", "STRIKER?", 928, 954, 0.36, (1, 1, 1)); stext("E_t2", "POLICE!", 960, 983, 0.42, (0.35, 0.6, 1))
s6 = sam("E_sam", (X - 0.75, 0.2, 0)); ex(s6, "neutral", 860, False); keys(s6.root, "location", [(983, (X - 0.75, 0.2, -30)), (984, (X - 0.75, 0.2, 0))])
ex(cop, "shock", 962); cop.arms("shrug", 962); ex(s6, "shock", 1000)
talk(cop, 984, 1044, "frown"); cop.arm("R", "up", 986); cop.arm("L", "point", 1012); cop.arms("hips", 1046)
s6.arms("shrug", 1002); ex(s6, "sad", 1040)
stext("E_t3", "15 MINUTES\nAGO", 1011, 1050, 0.3, (1, 0.45, 0.3))

# ======================= F: BOŞ TRİBÜN (X=300) =======================
X = 300
stand("F_", X, True, (0.7, 0.76, 0.84)); floor("F_pt", X - 22, X + 22, -14, 7, 1, 14, G1, G2_); fog("F_f", X, 5.0, thin=0.1, alpha=0.4, drift=0.09); fog("F_f2", X, 1.0, alpha=0.2, drift=0.12, thin=0.0)
r = random.Random(9)
for k in range(12):
    p = R(f"F_pp{k}", 0.22, 0.16, (0.97, 0.95, 0.88), (X + r.uniform(-4, 4), r.uniform(-1, 4), r.uniform(0.3, 3)), 0.015); linear(p, "location", 0, r.uniform(0.02, 0.05)); p.location.x -= 40 * 0; _wave_mod(p, "location", 2, 0.4, r.randint(24, 40), k); spin(p, r.uniform(-0.2, 0.2))
    keys(p, "location", [(1060, (X - 6 + k * 0.7, p.location.y, p.location.z)), (1098, (X - 3.5 + k * 0.9, p.location.y, p.location.z))]) if False else None
wisps("F_w", X, -3, 0, 10, 31)

# ======================= G: SOYUNMA ODASI (X=360) =======================
X = 360
R("G_wl", 40, 16, (0.93, 0.78, 0.56), (X, 4, 5)); R("G_wn", 40, 1.5, (0.55, 0.32, 0.24), (X, 3.95, 0.75), 0.03); floor("G_fl", X - 12, X + 12, -8, 4, 24, 12, (0.8, 0.68, 0.52), (0.72, 0.6, 0.45))
for k in range(-3, 4):
    R(f"G_lk{k}", 1.05, 2.3, (0.42, 0.56, 0.55), (X + k * 1.2, 3.8, 1.5), 0.035); C(f"G_kn{k}", 0.05, (0.9, 0.8, 0.4), (X + k * 1.2 + 0.36, 3.74, 1.45), 1, 1, 0.01)
    for j in range(3): R(f"G_vt{k}{j}", 0.5, 0.035, (0.3, 0.42, 0.42), (X + k * 1.2, 3.75, 2.25 + j * .1), 0)
R("G_bn", 7.5, 0.16, (0.62, 0.4, 0.22), (X, 2.2, 0.55), 0.03)
lp = EM("G_lp", (X, 1.6, 4.4)); S("G_lpc", [(0, 0), (0, -0.7)], 0.03, (0.2, 0.2, 0.22), (0, 0, 0), lp); PL("G_lps", [(-0.45, -1.0), (0.45, -1.0), (0.18, -0.68), (-0.18, -0.68)], (0.25, 0.42, 0.36), (0, -0.01, 0), 0.03, lp); C("G_lpb", 0.16, (1, 0.95, 0.7), (0, 0, -1.05), 1, 1, 0.01, lp); _wave_mod(lp, "rotation_euler", 1, 0.14, 46)
M = []
for k, (x, y, o) in enumerate(((-0.45, 0.8, "tweed"), (0.42, 0.5, "brown"), (1.3, 0.8, "navy"), (-0.05, 2.0, "cha"), (0.95, 2.0, "tweed"))):
    t = V2(f"G_m{k}", (X + x, y, 0.63 if k > 2 else 0), o, "foot" if o == "cha" else "coat", skin=k % 2, hair=k % 4, hat=flat_cap if k == 1 else None); M.append(t); ex(t, "happy", 1090, False); pass
    tw = R(f"G_tw{k}", 0.16, 0.5, (0.97, 0.97, 0.98), (0.17, -0.03, 0.88), 0.02); tw.parent = t.bb; tw.rotation_euler = (math.radians(90), 0, 0) if False else tw.rotation_euler
    t.arm("LR"[k % 2], "wave1", 1130 + k * 5)
    ex(t, "smug", 1203, False); laugh(t, 1205 + k * 2, 1244); t.arms("up" if k % 2 else "hips", 1207)
    for sd in (-1, 1):   # gülme gözyaşı
        for j in range(3):
            d_ = C(f"G_tr{k}{sd}{j}", 0.045, (0.45, 0.75, 1), (sd * 0.2, -0.06, H), 0.8, 1.3, 0.012); d_.parent = t.bb; st_ = 1208 + j * 12 + k
            keys(d_, "location", [(st_, (sd * 0.2, -0.06, H)), (st_ + 11, (sd * (0.5 + .06 * j), -0.06, H - 0.35))]); span(d_, st_, st_ + 11)
for k in range(9):   # buhar
    c = soft(f"G_sm{k}", 2.2, 1.0, (1, 0.98, 0.94), 0.5, (X - 3.2 + k * 0.8, 1.2, 2.9)); _wave_mod(c, "location", 0, 0.6, 50 + k * 5, k); _wave_mod(c, "location", 2, 0.2, 34 + k * 3, k);
s8 = sam("G_sam", (X - 0.5, -0.9, 0)); ex(s8, "sad", 1090, False); s8.root.location = (X - 3.0, -0.1, 0); s8.root.keyframe_insert("location", frame=1); s8.walk(1100, 1140, 1.75, 0, 5); s8.arms("down", 1100); ex(s8, "angry", 1205); s8.arms("hips", 1160)

for row in range(7):   # maç durdu: tribün boş
    g_ = bpy.data.objects[f"A_cr{row}"]; x_ = g_.location.x
    keys(g_, "location", [(1200, x_), (1201, x_ + 900)], 0)
    for k_ in _fc(g_, "location", 0).keyframe_points: k_.interpolation = 'CONSTANT'

SHOTS = [
    sh(1, 60, 0, (-0.9, -5.6, 1.1), (0.4, -4.4, 1.2), (0, 0.6, 1.1)),
    sh(61, 108, 0, (1.7, -3.9, 0.7), (0.9, -3.4, 0.9), (0.1, 0.4, 1.0)),
    sh(109, 149, 0, (0, -5.4, 2.6), (0, -6.4, 3.0), (0, -0.4, 0.9)),
    sh(150, 181, 0, (0.7, -2.2, 1.5), (0.2, -1.7, 1.5), (0, 0.6, 1.25)),
    sh(182, 255, 0, (-1.0, -3.3, 1.3), (0.9, -3.1, 1.5), (0, 0.6, 1.3)),
    sh(256, 306, 60, (0, -4.6, 1.5), (0.4, -1.8, 1.6), (0.4, 5, 1.3)),
    sh(307, 384, 0, (1.6, -3.6, 0.6), (-0.8, -3.2, 0.9), (0, 0.6, 1.0)),
    sh(385, 414, 120, (0.4, -3.4, 2.3), (0, -2.2, 2.1), (0, 2, 2.1)),
    sh(415, 435, 120, (-0.7, -3.0, 2.0), (0, -2.3, 2.1), (0, 1.4, 2.1)),
    sh(436, 463, 120, (0.7, -3.0, 2.2), (0, -2.3, 2.1), (0, 1.4, 2.1)),
    sh(464, 498, 60, (-0.8, -2.6, 0.6), (0.4, -1.0, 1.5), (0, 5, 1.4)),
    sh(499, 572, 180, (-1.3, -4.4, 1.2), (0.5, -3.5, 1.5), (0, 0.6, 1.3)),
    sh(573, 631, 180, (1.5, -5.6, 2.4), (-0.6, -6.4, 2.0), (0, 2.0, 1.7)),
    sh(632, 670, 0, (-0.6, -4.2, 0.8), (-0.2, -3.8, 1.1), (-0.8, 0.6, 1.0), (-0.3, 0.6, 1.1)),
    sh(671, 739, 0, (0.9, -4.6, 1.6), (0, -4.0, 2.0), (0.2, 0.6, 1.8)),
    sh(740, 799, 0, (1.7, -7.0, 0.8), (0.9, -6.4, 1.1), (0, 0.4, 0.9), (0, -2.0, 1.0)),
    sh(800, 850, 0, (-0.5, -5.2, 1.5), (0.1, -4.7, 1.45), (0, -2.8, 1.35)),
    sh(851, 870, 0, (0, -7.0, 2.4), (0, -11.0, 3.6), (0, -2.8, 1.2)),
    sh(871, 925, 240, (-0.8, -4.0, 1.2), (0.3, -3.4, 1.4), (0.2, 3, 1.3)),
    sh(926, 957, 240, (0.9, -3.0, 0.8), (0.5, -2.7, 1.0), (0.2, 0.4, 1.3)),
    sh(958, 983, 240, (0.4, -3.6, 1.4), (0.5, -2.6, 1.45), (0.55, 0.4, 1.3)),
    sh(984, 1064, 240, (-1.0, -5.2, 1.2), (0.4, -4.6, 1.4), (-0.1, 0.3, 1.1)),
    sh(1065, 1097, 300, (-2.8, -4.5, 1.6), (2.4, -4.0, 2.0), (-1.5, 6, 2.2), (1.5, 6, 2.2)),
    sh(1098, 1165, 360, (-1.2, -5.8, 1.5), (0.2, -5.2, 1.6), (-0.3, 1, 1.4), (0.1, 1, 1.4)),
    sh(1166, 1202, 360, (1.7, -3.2, 1.4), (0.2, -3.0, 1.5), (1.0, 1, 1.4), (0.3, 1, 1.4)),
    sh(1203, 1243, 360, (-0.6, -5.4, 1.1), (0.4, -4.4, 1.3), (0, 0.9, 1.35)),
    sh(1244, 1322, 0, (0.3, -3.2, 1.4), (-0.3, -8.6, 2.8), (0, 0.6, 1.2)),
    sh(1323, END, 0, (1.0, -3.6, 1.0), (-0.9, -5.6, 1.1), (0.1, 0.6, 1.3), (0, 0.6, 1.0)),
]
SHOTS = amp_shots(split_shots(SHOTS, 40), 0.9, 1.25)
finalize(SHOTS, D + r"\bartram\ts2_bartram.blend", shake=0.012)
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
