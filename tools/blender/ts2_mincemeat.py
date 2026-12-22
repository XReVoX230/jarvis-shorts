# TRUE STORIES 2D — "He Played the Final With a Broken Neck" (Goal Lore). Orijinal 2D, arma/logo/yüz benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1406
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

OUTFITS["marine"] = dict(shirt=(0.16, 0.2, 0.32), hat=None, hatc=None, belt=None)
OUTFITS["fisher"] = dict(shirt=(0.9, 0.88, 0.8), hat=None, hatc=None, belt=None)
OUTFITS["germ"] = dict(shirt=(0.42, 0.45, 0.42), hat=None, hatc=None, belt=None)
def split_shots(SH, maxlen=44):
    out = []; side = 1
    for f0, f1, p0, p1, t0, t1 in SH:
        if f1 - f0 + 1 > maxlen * 1.5:
            m = (f0 + f1) // 2
            P0, P1, T0, T1 = Vector(p0), Vector(p1), Vector(t0), Vector(t1)
            PM, TM = (P0 + P1) / 2, (T0 + T1) / 2
            out.append((f0, m, tuple(P0), tuple(PM), tuple(T0), tuple(TM)))
            Q0 = T1 + (PM - T1) * 0.62 + Vector((0.9 * side, 0, 0.12)); Q1 = T1 + (PM - T1) * 0.5 + Vector((0.5 * side, 0, 0.18))
            out.append((m + 1, f1, tuple(Q0), tuple(Q1), tuple(TM), tuple(T1))); side = -side
        else:
            out.append((f0, f1, p0, p1, t0, t1))
    return out
def motes(name, cx, cz, w, h, n, seed, rgb=(1, 1, 0.92), y0=-1.2, y1=1.4):
    r = random.Random(seed)
    for i in range(n):
        m = C(f"{name}{i}", r.uniform(0.02, 0.045), rgb, (cx + r.uniform(-w / 2, w / 2), r.uniform(y0, y1), cz + r.uniform(-h / 2, h / 2)), ol=0)
        _wave_mod(m, "location", 0, r.uniform(0.2, 0.4), r.randint(30, 60), r.random() * 6)
        _wave_mod(m, "location", 2, r.uniform(0.2, 0.4), r.randint(40, 70), r.random() * 6)
def lying(t, z=0.22, f0=1, f1=END):
    tilt_on(t, f0, f1)
    t.root.rotation_euler[1] = -1.5; t.root.keyframe_insert("rotation_euler", index=1, frame=f0)
    t.root.location.z = z; t.root.keyframe_insert("location", index=2, frame=f0)
def sea(name, X, y0, n=5, rgb=((0.25, 0.45, 0.65), (0.2, 0.4, 0.6))):
    for k in range(n):
        wv = R(f"{name}{k}", 70, 1.1, rgb[k % 2], (X, y0 - k * 1.4, 0.3 + k * 0.03), 0)
        _wave_mod(wv, "location", 0, 0.6, 40 + k * 6, k); _wave_mod(wv, "location", 2, 0.07, 28 + k * 4, k)
def ghost(name, loc, s=1.0):
    g = EM(name, loc); g.scale = (s, s, s)
    pts = [(-0.5, 0), (-0.5, 0.7)] + [(0.5 * math.cos(math.radians(a)), 0.7 + 0.5 * math.sin(math.radians(a))) for a in range(180, -1, -15)] + [(0.5, 0)]
    for i in range(4): pts += [(0.5 - i * 0.25 - 0.06, 0.12), (0.5 - i * 0.25 - 0.125, 0)]
    PL(name + "_b", pts, (0.97, 0.96, 1), (0, 0, 0), 0.03, g)
    for sx in (-0.18, 0.18): C(f"{name}_e{sx}", 0.08, (0.1, 0.08, 0.2), (sx, -0.02, 0.78), 1, 1.3, 0, g)
    C(name + "_m", 0.06, (0.1, 0.08, 0.2), (0, -0.02, 0.55), 1, 1, 0, g)
    hat_c = R(name + "_cap", 0.7, 0.14, (0.16, 0.2, 0.32), (0, -0.01, 1.25), 0.02, g); R(name + "_capv", 0.4, 0.06, (0.1, 0.1, 0.12), (0.12, -0.02, 1.17), 0.01, g)
    _wave_mod(g, "location", 2, 0.1, 40)
    return g

# ======================= SAHİL, İSPANYA (X=0) =======================
X = 0
R("A_sky", 70, 30, (0.98, 0.72, 0.62), (X, 16, 8)); R("A_sky2", 70, 14, (0.62, 0.55, 0.8), (X, 15.9, 17))
C("A_sun", 1.2, (1, 0.9, 0.6), (X + 5, 15.8, 3.2), ol=0)
sea("A_sea", X, 9, 6)
floor("A_sand", X - 20, X + 20, -8, 3, 1, 8, (0.93, 0.84, 0.64), (0.9, 0.8, 0.6))
for k in range(3): PL(f"A_rock{k}", [(-0.8, 0), (0.8, 0), (0.5, 0.6), (-0.3, 0.8)], (0.45, 0.4, 0.38), (X - 6 + k * 5.5, 2.6, 0), 0.03)
birds("A_bd", X, 7, 12, 2, 8); motes("A_sp", X, 0.6, 14, 0.8, 70, 5, (1, 1, 1), 2.2, 6)
body = T2("A_body", (X, 1.2, 0), "marine", skin=0, hair=1); lying(body)
bc = EM("A_case", (X + 0.6, 0.9, 0.12)); R("A_cs", 0.5, 0.32, (0.4, 0.25, 0.12), (0, 0, 0), 0.02, bc); S("A_ch", [(-0.25, 0.1), (-0.7, 0.05)], 0.02, (0.6, 0.6, 0.62), (0, -0.01, 0), bc)
keys(body.root, "location", [(1, (X, 1.2, 0.22)), (905, (X, 1.2, 0.22)), (906, (X - 2.8, 1.9, 0.25)), (960, (X, 1.2, 0.22))])
keys(bc, "location", [(1, (X + 0.6, 0.9, 0.12)), (905, (X + 0.6, 0.9, 0.12)), (906, (X - 2.2, 1.6, 0.15)), (960, (X + 0.6, 0.9, 0.12))])
for k, f in enumerate(range(4, 215, 9)): puff(f"A_foam{k}", (X - 2.5 + (k % 6) * 1.0, 1.6, 0.15), f, 5, k + 20)
gull = EM("A_gull", (X + 1.6, 1.0, 0.3)); C("A_gb", 0.16, (0.97, 0.97, 0.97), (0, 0, 0), 1.3, 0.8, 0.02, gull); C("A_gh2", 0.09, (0.97, 0.97, 0.97), (0.18, -0.01, 0.1), 1, 1, 0.02, gull)
PL("A_gbk", [(0.25, 0.12), (0.36, 0.09), (0.25, 0.06)], (1, 0.7, 0.2), (0, -0.02, 0), 0, gull)
for f in range(1, 215, 8): keys(gull, "location", [(f, (X + 1.6 - (f % 40) * 0.02, 1.0, 0.3 + (0.12 if (f // 8) % 2 else 0)))])
fish = T2("A_fish", (X + 3.5, 0.6, 0), "fisher", flat_cap, skin=1, hair=0)
fish.walk(62, 110, -2.0, step=5); ex(fish, "neutral", 62); ex(fish, "shock", 112); fish.arms("up", 112)
stext("A_t_1943", "1943", 88, 135, 0.42)
gA = ghost("A_gh", (X, 1.0, 1.0), 0.9); gA.scale = (0.001,) * 3; popin(gA, 150, 0.9, 10); popout(gA, 214, 0.9)
stext("A_t_never", "NEVER EXISTED", 154, 214, 0.42, (0.85, 0.75, 1))
qmark("A_q0", (X + 1.0, 0.7, 1.3), 192, 0.4, f_off=215)
# gelgit sonrası: balıkçı yine yok; 906+ beden kıyıya sürükleniyor
for k, f in enumerate(range(915, 975, 12)): puff(f"A_spl{k}", (X - 1.2 + k * 0.3, 4.5 - k * 0.8, 0.3), f, 5, k)

# ======================= LONDRA HARİTA ODASI (X=50) =======================
X = 50
R("L_wall", 40, 20, (0.42, 0.36, 0.32), (X, 6, 5))
floor("L_fl", X - 20, X + 20, -8, 6, 8, 8, (0.35, 0.27, 0.22), (0.31, 0.24, 0.2))
R("L_map", 5.6, 3.6, (0.62, 0.75, 0.82), (X, 5.9, 2.9), 0.05)
for i, (x, z, w, h) in enumerate([(-1.6, 3.6, 2.0, 1.3), (0.4, 3.1, 0.9, 1.8), (1.7, 2.4, 1.2, 1.0), (-0.6, 1.6, 2.6, 0.7)]):
    R(f"L_land{i}", w, h, (0.78, 0.74, 0.55), (X + x, 5.88, z), 0.01)
sic = C("L_sic", 0.28, (0.92, 0.3, 0.25), (X + 0.3, 5.85, 2.05), 1, 1, 0.02); T("L_sict", "SICILY", (X + 0.3, 5.84, 1.62), 0.2, (0.15, 0.1, 0.1), ol=False)
gre = C("L_gre", 0.28, (0.3, 0.45, 0.85), (X + 1.8, 5.85, 2.55), 1, 1, 0.02); T("L_gret", "GREECE", (X + 1.8, 5.84, 2.12), 0.2, (0.15, 0.1, 0.1), ol=False)
pulse(sic, 0.15, 14); pulse(gre, 0.15, 14, 3); motes("L_mt", X, 2.2, 8, 3.5, 70, 6, (1, 0.95, 0.75))
arG = S("L_arG", [(-1.8, 3.2), (-0.3, 3.0), (1.6, 2.65)], 0.06, (0.2, 0.3, 0.8), (X, 5.83, 0)); show(arG, 313, None)
xs = S("L_x", [(-0.35, 1.7), (0.35, 2.4)], 0.07, (0.15, 0.1, 0.1), (X + 0.3, 5.82, 0)); show(xs, 332, 1240)
arS = S("L_arS", [(-1.8, 1.2), (-0.5, 1.6), (0.2, 1.95)], 0.08, (0.85, 0.2, 0.2), (X, 5.81, 0)); show(arS, 1262, None)
for k in range(3):
    sh_ = PL(f"L_ship{k}", [(-0.18, 0), (0.18, 0), (0.12, -0.06), (-0.12, -0.06)], (0.2, 0.2, 0.25), (X - 1.6, 5.8, 1.15 + k * 0.12), 0.01)
    keys(sh_, "location", [(1200, (X - 1.6 + k * 0.1, 5.8, 1.15 + k * 0.12)), (1290, (X + 0.1 + k * 0.08, 5.8, 1.85 + k * 0.05))]); span(sh_, 1200, None)
flash("L_land", (X + 0.3, 5.7, 2.05), [1279, 1283], 0.5)
o1 = T2("L_o1", (X - 1.8, 0.6, 0), "khaki", peaked_cap, skin=0, hair=2); o2 = T2("L_o2", (X + 2.2, 0.5, 0), "navy", skin=1, hair=0)
ex(o1, "neutral", 216); o1.arm("R", "point", 249); o1.walk(216, 260, 1.0, step=5); o2.walk(225, 270, -0.8, step=5); o1.arm("L", "wave1", 290); o2.hop(300)
for k in range(6):
    pp = R(f"L_pap{k}", 0.3, 0.2, (0.97, 0.95, 0.88), (X - 1, -0.5, 2.5), 0.01); f0 = 220 + k * 9
    keys(pp, "location", [(f0, (X - 1.5 + k * 0.4, -0.6, 2.8)), (f0 + 25, (X - 1.2 + k * 0.5, -0.4, 0.2))]); keys(pp, "rotation_euler", [(f0, 0.0), (f0 + 25, 4.0)], index=1); span(pp, f0, f0 + 26)
ex(o2, "smug", 313); o2.arm("L", "point", 313)
o1.walk(1200, 1240, 0.8, step=5); o2.arm("L", "point", 1210); ex(o1, "greedy", 1279); o1.arms("up", 1279); ex(o2, "happy", 1279); o2.arms("up", 1281); o1.hop(1290); o2.hop(1296)
stext("L_t_not", "GREECE,\nNOT SICILY", 316, 370, 0.42)
stext("L_t_jul", "JULY 1943", 1199, 1246, 0.42)

# ======================= KİMLİK ODASI (X=100) =======================
X = 100
R("M_wall", 40, 20, (0.35, 0.38, 0.4), (X, 6, 5))
floor("M_fl", X - 20, X + 20, -8, 6, 8, 8, (0.55, 0.57, 0.58), (0.5, 0.52, 0.53))
lmp = EM("M_lmpg", (X, 2, 5.0)); R("M_lamp", 0.1, 1.2, (0.2, 0.2, 0.22), (0, 0, -0.6), 0.0, lmp); C("M_bulb", 0.3, (1, 0.95, 0.7), (0, -0.02, -1.2), 1, 0.6, 0.02, lmp); _wave_mod(lmp, "rotation_euler", 1, 0.12, 50)
motes("M_mt", X, 2.0, 7, 3.0, 70, 7, (1, 0.97, 0.8))
R("M_tab", 3.2, 0.12, (0.6, 0.62, 0.64), (X, 0.6, 0.9), 0.02)
for k in (-1, 1): S(f"M_tl{k}", [(0, 0), (0, 0.9)], 0.06, (0.4, 0.4, 0.42), (X + k * 1.4, 0.6, 0))
sheet = PL("M_sheet", [(-1.5, 0), (1.5, 0), (1.4, 0.25), (0.2, 0.4), (-1.2, 0.35)], (0.95, 0.95, 0.97), (X, 0.55, 0.96), 0.03)
stext("M_t_name", "GLYNDWR\nMICHAEL", 440, 518, 0.42)
mo1 = T2("M_o1", (X - 1.3, 0.2, 0), "khaki", peaked_cap, skin=0, hair=2); mo2 = T2("M_o2", (X + 1.4, 0.3, 0), "navy", skin=1, hair=0)
ex(mo1, "sad", 371); ex(mo2, "neutral", 371); mo1.arm("R", "point", 409)
def item(name, w, h, rgb, f, label=None, lrgb=(0.1, 0.1, 0.15), dx=0.0):
    g = EM(name, (X + dx, 0.4, 1.0)); R(name + "_r", w, h, rgb, (0, 0, 0), 0.02, g)
    if label: T(name + "_t", label, (0, -0.02, 0), min(0.12, w / 7), lrgb, g, ol=False)
    keys(g, "location", [(f - 1, (X + dx, -0.6, 2.6)), (f + 12, (X + dx, 0.4, 1.06))]); span(g, f - 1, None)
    g.scale = (0.001,) * 3; popin(g, f, 1.0, 8)
    return g
item("M_id", 0.9, 0.55, (0.95, 0.92, 0.82), 521, "MAJOR\nW. MARTIN", dx=-1.0)
lv = item("M_lv", 0.7, 0.5, (1, 0.82, 0.88), 592, "LOVE, PAM", (0.8, 0.2, 0.35), dx=-0.2)
sparkles("M_hearts", (X - 0.2, 0.3, 1.6), 0.5, 6, 600, 655, seed=3, size=0.08, rgb=(1, 0.4, 0.5))
item("M_tk", 0.6, 0.3, (0.95, 0.75, 0.3), 656, "THEATRE", dx=0.5)
bl = item("M_bill", 0.6, 0.7, (0.97, 0.97, 0.97), 694, "BILL", dx=1.2)
stp = T("M_unp", "UNPAID", (X + 1.2, 0.3, 1.2), 0.14, (0.85, 0.15, 0.15), ol=False); show(stp, 708, None)
stext("M_t_maj", "MAJOR\nWILLIAM MARTIN", 524, 590, 0.42)
ex(mo2, "smug", 592); mo2.arm("L", "point", 600); ex(mo1, "happy", 656)
cs = EM("M_case", (X, 0.3, 1.1)); R("M_cs", 0.8, 0.5, (0.4, 0.25, 0.12), (0, 0, 0), 0.02, cs)
S("M_ch", [(-0.4, 0.1), (-0.9, 0.2), (-1.4, 0.1)], 0.03, (0.65, 0.65, 0.68), (0, -0.01, 0), cs)
cs.scale = (0.001,) * 3; popin(cs, 736, 1.0, 8)
sec = T("M_sec", "TOP SECRET", (X, 0.0, 1.75), 0.3, (0.9, 0.15, 0.15)); sec.rotation_euler = (math.radians(90), math.radians(-8), 0); show(sec, 796, None)
for k in range(5):
    lt = R(f"M_let{k}", 0.4, 0.28, (0.97, 0.95, 0.88), (X - 1.6, -0.4, 1.8), 0.015); f0 = 770 + k * 6
    keys(lt, "location", [(f0, (X - 1.6, -0.4, 1.8 + k * 0.05)), (f0 + 10, (X, 0.25, 1.15))]); span(lt, f0, f0 + 11)
ex(mo1, "greedy", 800); ex(mo2, "greedy", 802)

# ======================= GECE DENİZİ / DENİZALTI (X=200) =======================
X = 200
R("N_sky", 70, 34, (0.06, 0.07, 0.18), (X, 16, 8))
rs = random.Random(4)
for i in range(50):
    s = _star(f"N_st{i}", rs.uniform(0.05, 0.11), (1, 1, 0.85)); s.location = (X + rs.uniform(-15, 15), 15.7, rs.uniform(3, 16)); pulse(s, 0.4, rs.randint(20, 40), rs.random() * 6)
C("N_moon", 0.9, (1, 0.96, 0.8), (X - 4, 15.6, 11), ol=0)
sea("N_sea", X, 9, 7, ((0.1, 0.16, 0.3), (0.08, 0.13, 0.26))); motes("N_mt", X, 1.5, 12, 2.0, 60, 8, (0.85, 0.9, 1), 0.5, 4)
sub = EM("N_sub", (X + 1, 3, -1.2)); sub.scale = (1.5, 1.5, 1.5)
PL("N_hull", [(-3, 0), (3, 0), (3.4, 0.35), (3, 0.7), (-3, 0.7), (-3.4, 0.35)], (0.18, 0.2, 0.24), (0, 0, 0), 0.04, sub)
R("N_tower", 1.0, 0.9, (0.18, 0.2, 0.24), (0.4, -0.01, 1.1), 0.04, sub); S("N_per", [(0.6, 1.5), (0.6, 2.1), (0.9, 2.1)], 0.06, (0.18, 0.2, 0.24), (0, -0.02, 0), sub)
keys(sub, "location", [(847, (X + 1, 3, -1.2)), (870, (X + 1, 3, 0.0))])
for k, f in enumerate(range(850, 880, 6)): puff(f"N_foam{k}", (X - 1 + k * 0.8, 2.9, 0.5), f, 5, k)
can = R("N_can", 0.5, 1.4, (0.5, 0.5, 0.55), (X - 1.5, 2.6, 0.9), 0.03)
keys(can, "location", [(880, (X - 1.0, 2.6, 1.2)), (895, (X - 2.0, 2.4, 0.3)), (905, (X - 2.6, 2.4, 0.1))]); span(can, 878, None)
crew = T2("N_crew", (X + 0.4, 2.9, 1.0), "navy", skin=0, hair=0, scale=0.8); span(crew.root, 872, None); crew.arm("R", "point", 885)
stext("N_t_sub", "SUBMARINE", 852, 904, 0.37, (0.85, 0.75, 1))

# ======================= İSPANYOL BÜROSU (X=250) =======================
X = 250
R("O_wall", 40, 20, (0.75, 0.62, 0.45), (X, 6, 5))
floor("O_fl", X - 20, X + 20, -8, 6, 8, 8, (0.55, 0.4, 0.28), (0.5, 0.36, 0.25))
R("O_win", 2.4, 2.0, (0.55, 0.75, 0.95), (X - 2.4, 5.95, 2.8), 0.04)
R("O_desk", 3.0, 0.9, (0.45, 0.3, 0.18), (X, 0.0, 0.45), 0.03); motes("O_mt", X, 2.2, 8, 3.0, 60, 9, (1, 0.97, 0.8))
sp1 = T2("O_sp1", (X - 0.6, 0.6, 0), "fisher", skin=1, hair=0); sp2 = T2("O_sp2", (X + 0.6, 0.6, 0), "coat", skin=2, hair=1)
for k in range(4):
    lt = R(f"O_let{k}", 0.45, 0.32, (0.97, 0.95, 0.88), (X - 0.4 + k * 0.25, -0.1, 1.0), 0.015); span(lt, 1000 + k * 6, None)
for k, f in enumerate(range(1008, 1035, 7)): flash(f"O_cp{k}", (X, -0.3, 1.4), [f], 0.35)
ex(sp1, "neutral", 978); sp1.arm("R", "hold", 1008); ex(sp2, "smug", 1008)
ger = T2("O_ger", (X + 4, 0.4, 0), "germ", peaked_cap, skin=0, hair=3)
ger.walk(1036, 1060, -2.2, step=5); ex(ger, "greedy", 1062); ger.arm("R", "hold", 1062)
env = R("O_env", 0.5, 0.32, (0.85, 0.75, 0.55), (0.35, -0.08, 0.9), 0.02); env.parent = ger.bb; span(env, 1062, None)
stext("O_t_cop", "COPIED", 1010, 1035, 0.42)

# ======================= ALMAN KARARGÂHI (X=300) =======================
X = 300
R("G_wall", 40, 20, (0.3, 0.3, 0.32), (X, 6, 5))
floor("G_fl", X - 20, X + 20, -8, 6, 8, 8, (0.35, 0.33, 0.3), (0.31, 0.29, 0.27))
R("G_tab", 4.4, 0.14, (0.45, 0.6, 0.5), (X, 0.4, 1.0), 0.02); motes("G_mt", X, 2.2, 8, 3.0, 60, 10, (0.9, 0.9, 0.95))
gC = C("G_gre", 0.3, (0.3, 0.45, 0.85), (X + 1.5, 0.35, 1.12), 1, 0.5, 0.02); T("G_gt", "GREECE", (X + 1.5, 0.3, 1.45), 0.16, (1, 1, 1), ol=False)
for k in range(6):
    tok = R(f"G_tok{k}", 0.2, 0.2, (0.2, 0.2, 0.22), (X - 1.6 + (k % 3) * 0.25, 0.3, 1.15 + (k // 3) * 0.22), 0.01)
    keys(tok, "location", [(1100 + k * 5, (X - 1.6 + (k % 3) * 0.25, 0.3, 1.15 + (k // 3) * 0.22)), (1135 + k * 5, (X + 1.3 + (k % 3) * 0.18, 0.28, 1.15 + (k // 3) * 0.2))])
gen = T2("G_gen", (X - 0.4, 1.0, 0), "germ", peaked_cap, skin=0, hair=0)
ex(gen, "greedy", 1100); gen.arm("R", "point", 1100); gen.hop(1125); gen.hop(1152); gen.hop(1170); gen.walk(1140, 1175, 1.0, step=5)
for k, f in enumerate(range(1100, 1183, 9)): flash(f"G_fl{k}", (X + 1.5, 0.2, 1.4), [f], 0.25)
stext("G_t_bait", "TOOK THE BAIT", 1112, 1183, 0.42)

# ======================= HUELVA MEZARLIĞI, GÜN BATIMI (X=350) =======================
X = 350
R("Y_sky", 70, 30, (0.95, 0.55, 0.45), (X, 16, 8)); R("Y_sky2", 70, 14, (0.45, 0.32, 0.6), (X, 15.9, 18))
C("Y_sun", 1.3, (1, 0.82, 0.45), (X - 3.5, 15.8, 3.0), ol=0)
for k in range(9):
    R(f"Y_cyp{k}", 0.5, 3.2, (0.18, 0.3, 0.2), (X - 9 + k * 2.3, 9, 1.6), 0.02); C(f"Y_cyt{k}", 0.25, (0.18, 0.3, 0.2), (X - 9 + k * 2.3, 9, 3.2), 1, 1.6, 0.02)
R("Y_wall", 40, 1.0, (0.85, 0.78, 0.68), (X, 7, 0.5), 0.02)
floor("Y_gr", X - 20, X + 20, -8, 7, 1, 8, (0.45, 0.52, 0.3), (0.42, 0.48, 0.28))
for k in range(6):
    if k == 3: continue
    R(f"Y_st{k}", 0.6, 0.9, (0.75, 0.74, 0.72), (X - 4.5 + k * 1.8, 3.5, 0.45), 0.02)
R("Y_head", 1.3, 1.6, (0.92, 0.92, 0.9), (X, 1.2, 0.8), 0.04)
T("Y_ht1", "MAJOR", (X, 1.17, 1.25), 0.14, (0.25, 0.25, 0.28), ol=False)
T("Y_ht2", "WILLIAM\nMARTIN", (X, 1.17, 0.85), 0.17, (0.25, 0.25, 0.28), ol=False)
T("Y_ht3", "1943", (X, 1.17, 0.42), 0.12, (0.25, 0.25, 0.28), ol=False)
for k in range(5): C(f"Y_fl{k}", 0.09, [(1, 0.3, 0.35), (1, 0.85, 0.3), (0.95, 0.95, 1)][k % 3], (X - 0.5 + k * 0.25, 1.0, 0.1), 1, 1, 0.01)
birds("Y_bd", X, 8, 8, 11, 8); motes("Y_mt", X, 1.6, 8, 2.4, 70, 12, (1, 0.9, 0.7), -1.0, 2.0)
gY = ghost("Y_gh", (X + 0.05, 1.0, 1.75), 1.0); gY.scale = (0.001,) * 3; popin(gY, 1304, 1.0, 12)
keys(gY, "location", [(1304, (X + 0.05, 1.0, 1.3)), (1330, (X + 0.05, 1.0, 1.85))])
sparkles("Y_spk", (X, 0.9, 2.2), 0.9, 10, 1304, 1406, seed=5, size=0.08, rgb=(0.9, 0.85, 1))
stext("Y_t_man", "THE MAN\nWHO NEVER WAS", 1306, 1346, 0.42, (0.85, 0.75, 1))
qmark("Y_q1", (X + 0.75, 0.9, 2.9), 1349, 0.5)

SHOTS = [
    sh(1, 60, 0, (0.8, -2.8, 0.7), (0.4, -2.4, 0.75), (0.2, 1.2, 0.3)),
    sh(61, 135, 0, (-1.0, -5.5, 1.6), (0.5, -5.0, 1.8), (0.5, 1.0, 1.0), (1.2, 1.0, 1.1)),
    sh(136, 175, 0, (0, -4.0, 1.2), (0, -3.4, 1.4), (0, 1.0, 1.0)),
    sh(176, 215, 0, (1.4, -2.4, 0.6), (1.2, -2.0, 0.65), (0.6, 0.9, 0.3)),
    sh(216, 285, 50, (0, -6.0, 2.4), (0, -5.0, 2.6), (0, 4, 2.4), (0, 4, 2.6)),
    sh(286, 370, 50, (1.2, -3.0, 2.6), (0.8, -2.6, 2.5), (1.0, 5.8, 2.4), (0.6, 5.8, 2.3)),
    sh(371, 440, 100, (-1.2, -4.4, 1.6), (0, -4.0, 1.7), (-0.4, 0.6, 1.2), (0.2, 0.6, 1.2)),
    sh(441, 518, 100, (1.4, -3.6, 1.8), (0.6, -3.2, 1.9), (0.2, 0.6, 1.2)),
    sh(519, 590, 100, (-1.4, -2.6, 1.9), (-1.0, -2.2, 1.8), (-1.0, 0.4, 1.0)),
    sh(591, 655, 100, (-0.4, -2.4, 1.8), (-0.2, -2.0, 1.75), (-0.2, 0.4, 1.0)),
    sh(656, 732, 100, (0.6, -2.6, 1.9), (1.2, -2.2, 1.8), (0.8, 0.4, 1.0)),
    sh(733, 790, 100, (0, -4.0, 2.2), (0, -3.4, 2.1), (0, 0.4, 1.2)),
    sh(791, 846, 100, (0.3, -2.4, 1.9), (0.1, -2.0, 1.85), (0, 0.3, 1.3)),
    sh(847, 905, 200, (-2.5, -5.5, 1.6), (-1, -4.6, 1.9), (0, 3, 1.2), (-1, 3, 1.0)),
    sh(906, 977, 0, (-3.0, -4.4, 1.3), (-0.6, -3.8, 1.2), (-2.6, 1.8, 0.4), (0, 1.2, 0.3)),
    sh(978, 1035, 250, (-0.8, -3.8, 1.6), (0, -3.2, 1.7), (0, 0.4, 1.2)),
    sh(1036, 1096, 250, (2.6, -4.2, 1.5), (1.6, -3.8, 1.6), (2.2, 0.4, 1.3), (1.8, 0.4, 1.3)),
    sh(1097, 1140, 300, (0, -5.0, 2.6), (0, -4.2, 2.8), (0, 0.6, 1.2)),
    sh(1141, 1183, 300, (1.8, -3.0, 2.0), (1.4, -2.6, 2.1), (1.2, 0.4, 1.1)),
    sh(1184, 1246, 50, (0, -6.5, 2.6), (0, -5.5, 2.8), (0, 5, 2.6), (0, 5, 2.8)),
    sh(1247, 1301, 50, (-0.6, -3.2, 2.0), (0, -2.8, 2.1), (-0.6, 5.8, 1.6), (0.3, 5.8, 1.9)),
    sh(1302, 1346, 350, (-1.2, -5.5, 1.3), (0, -4.6, 1.6), (0, 1.0, 1.4), (0, 1.0, 1.7)),
    sh(1347, 1406, 350, (0.3, -3.0, 1.8), (0, -6.0, 2.4), (0.05, 1.0, 1.9), (0, 2, 2.0)),
]
SHOTS = amp_shots(split_shots(SHOTS), 1.8, 2.0)
finalize(SHOTS, D + r"\mincemeat\ts2_mincemeat.blend", shake=0.03)
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
