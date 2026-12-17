# TRUE STORIES 2D — "The Island That Never Existed" (Lorebyte). Orijinal 2D tasarım, marka/logo yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1495
exec(open(D + r"\ts2_story.py", encoding="utf-8").read(), globals())

SEA = (0.2, 0.5, 0.78); SAND = (0.9, 0.8, 0.55); PAPER = (0.93, 0.88, 0.74)
AUS = [(-0.55, 0.35), (-0.3, 0.5), (-0.1, 0.45), (0.05, 0.6), (0.15, 0.35), (0.35, 0.2), (0.45, -0.05), (0.35, -0.35), (0.15, -0.5), (-0.05, -0.42), (-0.25, -0.3), (-0.5, -0.32), (-0.62, -0.1), (-0.6, 0.15)]
def make_map(name, loc, w=3.0, h=2.2, style="paper", labels=True, parent=None, x_out=None):
    g = G2(name, loc, parent)
    ocean = {"paper": (0.55, 0.72, 0.82), "chart": (0.78, 0.86, 0.92), "sat": (0.05, 0.2, 0.42)}[style]
    land = {"paper": (0.8, 0.7, 0.45), "chart": (0.95, 0.9, 0.7), "sat": (0.35, 0.5, 0.25)}[style]
    gp(_poly(name + "_fr", [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], PAPER if style != "sat" else (0.1, 0.1, 0.12), 0.04), g, 0, 0)
    gp(_poly(name + "_oc", [(-w / 2 + 0.08, -h / 2 + 0.08), (w / 2 - 0.08, -h / 2 + 0.08), (w / 2 - 0.08, h / 2 - 0.08), (-w / 2 + 0.08, h / 2 - 0.08)], ocean, 0), g, 0, 0, 0.003)
    if style == "chart":
        for k in range(5):
            gp(_poly(f"{name}_gl{k}", [(-w / 2 + 0.08, -0.006), (w / 2 - 0.08, -0.006), (w / 2 - 0.08, 0.006), (-w / 2 + 0.08, 0.006)], (0.5, 0.65, 0.8), 0), g, 0, -h / 2 + (k + 1) * h / 6, 0.005)
            gp(_poly(f"{name}_gv{k}", [(-0.006, -h / 2 + 0.08), (0.006, -h / 2 + 0.08), (0.006, h / 2 - 0.08), (-0.006, h / 2 - 0.08)], (0.5, 0.65, 0.8), 0), g, -w / 2 + (k + 1) * w / 6, 0, 0.005)
    sx = w / 3.0
    gp(_poly(name + "_aus", [(x * sx * 1.4, y * sx * 1.4) for x, y in AUS], land, 0.02), g, -w * 0.25, -h * 0.05, 0.008)
    nc = gp(_ellipse(name + "_nc", 0.16 * sx, 2.3, 0.45, land, 0.015), g, w * 0.36, h * 0.0, 0.008); nc.rotation_euler = (0, 0, -0.6)
    isl = gp(_ellipse(name + "_isl", 0.08 * sx, 1.6, 0.8, SAND, 0.015), g, w * 0.13, h * 0.08, 0.01)
    if labels and style != "sat":
        for nm, txt, x, y, sz in (("a", "AUSTRALIA", -w * 0.25, -h * 0.05, 0.11), ("c", "CORAL SEA", 0.0, -h * 0.32, 0.1), ("n", "NEW\nCALEDONIA", w * 0.36, -h * 0.2, 0.07)):
            tt = T(f"{name}_t{nm}", txt, (0, 0, 0), sz * sx, (0.25, 0.22, 0.2), parent=g, ol=False); tt.rotation_euler = (0, 0, 0); tt.location = (x, y, 0.015)
    if x_out:
        xg = G2(name + "_X", (w * 0.13, h * 0.08, 0.02), g, onhand=True)
        gs(_stroke(name + "_x1", [(-0.2, -0.2), (0.2, 0.2)], 0.05, (0.9, 0.1, 0.1)), xg)
        gs(_stroke(name + "_x2", [(-0.2, 0.2), (0.2, -0.2)], 0.05, (0.9, 0.1, 0.1)), xg)
        xg.scale = (0.001,) * 3; popin(xg, x_out, sx, 6)
    return g, isl
def pin(name, loc, f0=1, parent=None, rgb=(0.9, 0.15, 0.15)):
    g = G2(name, loc, parent)
    gp(_poly(name + "_t", [(-0.07, 0.12), (0.07, 0.12), (0, 0)], rgb, 0.015), g, 0, 0)
    gp(_ellipse(name + "_h", 0.08, 1, 1, rgb, 0.018), g, 0, 0.15, 0.002)
    gp(_ellipse(name + "_hl", 0.025, 1, 1, (1, 1, 1), 0), g, -0.025, 0.17, 0.004)
    _wave_mod(g, "location", 2, 0.03, 18)
    if f0 > 1: g.scale = (0.001,) * 3; popin(g, f0, 1.0, 7)
    return g
def waves(name, cx, z, w, rgb, y, amp, per, seed=1):
    r = random.Random(seed); pts = [(-w / 2, -3)]
    for i in range(int(w * 2) + 1):
        x = -w / 2 + i * 0.5; pts.append((x, 0.08 * math.sin(i * 1.3) + 0.04))
    pts.append((w / 2, -3)); o = PL(name, pts, rgb, (cx, y, z), 0)
    _wave_mod(o, "location", 0, amp, per, r.random() * 6); _wave_mod(o, "location", 2, 0.1, per * 0.6, r.random() * 6)
    return o
def make_ship(name, loc):
    r = EM(name, loc)
    PL(name + "_hull", [(-2.2, 0.0), (2.4, 0.0), (2.9, 0.9), (-2.4, 0.9)], (0.12, 0.2, 0.42), (0, 0, 0), 0.04, r)
    PL(name + "_red", [(-2.15, 0.0), (2.4, 0.0), (2.48, 0.22), (-2.2, 0.22)], (0.75, 0.15, 0.15), (0, -0.004, 0), 0, r)
    PL(name + "_wst", [(-2.35, 0.72), (2.78, 0.72), (2.85, 0.84), (-2.38, 0.84)], (0.97, 0.97, 0.97), (0, -0.004, 0), 0, r)
    R(name + "_cab", 1.7, 0.9, (0.97, 0.97, 0.97), (0.9, 0.02, 1.35), 0.035, r)
    R(name + "_brg", 1.1, 0.5, (0.97, 0.97, 0.97), (1.0, 0.02, 2.05), 0.035, r)
    for k in range(4):
        R(f"{name}_w{k}", 0.25, 0.22, (0.3, 0.55, 0.8), (0.35 + k * 0.38, 0.0, 1.45), 0.015, r)
    for k in range(3):
        R(f"{name}_bw{k}", 0.22, 0.18, (0.3, 0.55, 0.8), (0.7 + k * 0.3, 0.0, 2.08), 0.012, r)
    S(name + "_mast", [(1.0, 2.3), (1.0, 3.2)], 0.05, (0.3, 0.3, 0.3), (0, 0.03, 0), r)
    S(name + "_af1", [(-1.9, 0.9), (-1.6, 2.2), (-1.2, 0.9)], 0.05, (0.85, 0.55, 0.1), (0, 0.02, 0), r)
    S(name + "_cbl", [(-1.6, 2.2), (-2.3, 1.2), (-2.4, 0.3)], 0.015, (0.2, 0.2, 0.2), (0, 0.025, 0), r)
    rad = EM(name + "_radp", (1.0, 0.0, 3.25), r); S(name + "_rad", [(-0.25, 0), (0.25, 0)], 0.05, (0.3, 0.3, 0.3), (0, 0, 0), rad)
    spin(rad, 0.15)
    _wave_mod(r, "rotation_euler", 1, 0.025, 60); _wave_mod(r, "location", 2, 0.06, 45)
    return r
def deck_toon(name, ship, x, outfit, hat=None, scale=0.55, **kw):
    t = T2(name, (0, 0, 0), outfit, hat, scale=scale, **kw); t.root.parent = ship; t.root.location = (x, -0.1, 0.9); return t
def gull(name, loc, speed, seed=0):
    g = EM(name, loc); r = random.Random(seed)
    for sd in (-1, 1):
        wp = EM(f"{name}_wp{sd}", (0, 0, 0), g)
        S(f"{name}_w{sd}", [(0, 0), (sd * 0.15, 0.08), (sd * 0.3, 0.0)], 0.025, (0.95, 0.95, 0.95), (0, 0, 0), wp)
        _wave_mod(wp, "rotation_euler", 1, 0.45 * sd, 10, r.random())
    linear(g, "location", 0, speed); _wave_mod(g, "location", 2, 0.15, 50, r.random() * 6)
    return g

# ======================= LAB (X=0) =======================
X = 0
floor("L_fl", X - 6, X + 16, -4, 2.2, 22, 8, (0.62, 0.5, 0.38), (0.58, 0.46, 0.34))
R("L_wall", 24, 7, (0.55, 0.62, 0.58), (X + 5, 2.2, 3.4))
for i in range(24): R(f"L_ws{i}", 0.08, 7, (0.5, 0.57, 0.53), (X - 7 + i * 1.0, 2.19, 3.4))
mapA, islA = make_map("L_map", (X, 2.1, 2.1), 3.0, 2.2)
pinA = pin("L_pin", (X + 0.39, 2.0, 2.25), 60)
tSI = T("L_si", "SANDY ISLAND", (X + 0.39, 1.95, 2.62), 0.13, (0.9, 0.15, 0.15)); tSI.scale = (0.001,) * 3; popin(tSI, 380, 1.0, 8)
sparkles("L_spk", (X + 0.39, 1.9, 2.25), 0.35, 8, 60, 160, seed=3, size=0.05)
t136 = T("L_136", "136 YEARS", (X, 1.6, 2.6), 0.4, (1, 0.85, 0.15)); t136.scale = (0.001,) * 3; popin(t136, 104, 1.0, 9); popout(t136, 150)
R("L_desk", 2.4, 0.85, (0.45, 0.3, 0.18), (X + 0.3, 0.6, 0.43), 0.03); R("L_dtop", 2.6, 0.1, (0.35, 0.22, 0.12), (X + 0.3, 0.58, 0.88), 0.02)
sc1 = T2("L_sc", (X - 1.1, -0.2, 0), "labcoat", None, skin=0, hair=1)
ex(sc1, "happy", 1, False); sc1.arm("R", "point", 1)
ex(sc1, "shock", 204); sc1.arms("up", 204); qmark("L_q0", (X - 1.1, -0.4, 2.3), 208, 0.4, f_off=257)
ex(sc1, "neutral", 257); sc1.arm("R", "point", 257); sc1.arm("L", "down", 257)
pinsA = []
for k, (nm, x, sz) in enumerate((("chart", 4.0, 1.6), ("atlas", 6.2, 1.5))):
    m, _ = make_map(f"L_{nm}", (X + x, 2.1, 2.0), sz, sz * 0.75, "chart" if nm == "chart" else "paper", labels=False)
    pin(f"L_{nm}_pin", (X + x + sz * 0.13, 2.0, 2.0 + sz * 0.06), 430 + k * 38)
lap = G2("L_lap", (X + 8.2, 0.4, 0.93))
gp(_poly("L_lbase", [(-0.55, 0), (0.55, 0), (0.6, 0.06), (-0.6, 0.06)], (0.35, 0.36, 0.4), 0.02), lap, 0, 0)
gp(_poly("L_lscr", [(-0.5, 0.06), (0.5, 0.06), (0.5, 0.72), (-0.5, 0.72)], (0.2, 0.2, 0.22), 0.025), lap, 0, 0)
msat, _ = make_map("L_sat", (0, 0.39, 0.01), 0.9, 0.58, "sat", False, lap)
msat.rotation_euler = (0, 0, 0)
pin("L_satpin", (X + 8.32, 0.37, 1.35), 505)
R("L_desk2", 4.6, 0.85, (0.45, 0.3, 0.18), (X + 7, 0.6, 0.43), 0.03); R("L_dtop2", 4.8, 0.1, (0.35, 0.22, 0.12), (X + 7, 0.58, 0.88), 0.02)
# b6: Fransız haritası 1974 + hâlâ adayı gösteren haritalar
mF, _ = make_map("L_fr", (X + 11.0, 2.1, 2.0), 1.8, 1.35, "chart", labels=False, x_out=935)
t74 = T("L_74", "1974", (X + 11.0, 1.9, 2.9), 0.3, (0.9, 0.15, 0.15)); t74.scale = (0.001,) * 3; popin(t74, 925, 1.0, 8)
for k, (mx, mz) in enumerate(((12.9, 2.5), (14.3, 1.7), (13.0, 1.2), (14.6, 2.9))):
    mm, _ = make_map(f"L_old{k}", (X + mx, 2.05 - k * 0.01, mz), 1.2, 0.9, ["paper", "chart"][k % 2], labels=False)
    mm.scale = (0.001,) * 3; popin(mm, 980 + k * 9, 1.0, 7)
    pin(f"L_oldpin{k}", (X + mx + 0.16, 1.98, mz + 0.05), 984 + k * 9)
sc2 = T2("L_sc2", (X + 12.6, -0.3, 0), "labcoat", None, skin=2, hair=3)
ex(sc2, "shock", 990); sc2.arms("up", 990); ex(sc2, "sad", 1040); sc2.arms("shrug", 1040)
tY = T("L_yr", "1974", (X + 13.4, 1.6, 3.55), 0.4, (1, 0.85, 0.15)); tY.scale = (0.001,) * 3; popin(tY, 1093, 1.0, 8)
for k, yr in enumerate(range(1980, 2013, 8)):
    pass
tY2 = T("L_yr2", "2012", (X + 13.4, 1.55, 3.55), 0.4, (1, 0.85, 0.15)); tY2.scale = (0.001,) * 3; popout(tY, 1120); popin(tY2, 1122, 1.0, 8)
# b7: gazete ölüm ilanı
paper = G2("L_news", (X + 16.5, 2.05, 2.0))
gp(_poly("L_np", [(-0.8, -1.0), (0.8, -1.0), (0.8, 1.0), (-0.8, 1.0)], (0.95, 0.94, 0.9), 0.03), paper, 0, 0)
tO = T("L_obt", "OBITUARY", (0, 0, 0), 0.22, (0.1, 0.1, 0.1), parent=paper, ol=False); tO.rotation_euler = (0, 0, 0); tO.location = (0, 0.78, 0.01)
gp(_poly("L_nbar", [(-0.7, 0.6), (0.7, 0.6), (0.7, 0.63), (-0.7, 0.63)], (0.1, 0.1, 0.1), 0), paper, 0, 0, 0.005)
gp(_ellipse("L_nisl", 0.3, 1.6, 0.7, SAND, 0.03), paper, 0, 0.2, 0.006)
gp(_ellipse("L_nsea", 0.55, 1.3, 0.55, (0.6, 0.75, 0.85), 0), paper, 0, 0.15, 0.004)
for k in range(6):
    gp(_poly(f"L_nl{k}", [(-0.65, -0.008), (0.65, -0.008), (0.65, 0.008), (-0.65, 0.008)], (0.5, 0.5, 0.5), 0), paper, 0, -0.3 - k * 0.11, 0.006)
tN = T("L_nt", "SANDY ISLAND 1876-2012", (0, 0, 0), 0.085, (0.1, 0.1, 0.1), parent=paper, ol=False); tN.rotation_euler = (0, 0, 0); tN.location = (0, -0.17, 0.01)
paper.scale = (0.001,) * 3; popin(paper, 1152, 1.0, 9)
sc3 = T2("L_sc3", (X + 15.3, -0.3, 0), "labcoat", None, skin=0, hair=1)
ex(sc3, "sad", 1150); sc3.arms("hold", 1150)
# b8: son — harita başında düşünen bilim insanı
sc4 = T2("L_sc4", (X - 1.1, -0.2, 0), "labcoat", None, skin=0, hair=1)
sc4.root.location.x = X - 30
keys(sc4.root, "location", [(1360, (X - 30, -0.2, 0)), (1361, (X - 1.1, -0.2, 0))])
sc1.root.keyframe_insert("location", frame=1360)
keys(sc1.root, "location", [(1361, (X - 30, -0.2, 0))])
ex(sc4, "neutral", 1361); sc4.arm("R", "point", 1361); qmark("L_q8", (X - 1.1, -0.4, 2.3), 1395, 0.45)
popout(pinA, 1440, 1.0)

# ======================= DENİZ (X=60) =======================
X = 60
R("S_sky", 80, 30, (0.6, 0.82, 0.97), (X, 14, 6))
C("S_sun", 0.9, (1, 0.95, 0.6), (X + 5, 13.8, 9), ol=0)
rc = random.Random(5)
for i in range(7):
    cg = EM(f"S_cl{i}", (X - 14 + i * 5 + rc.uniform(-1, 1), 13, 6.5 + rc.uniform(-1, 2.5)))
    for k in range(3): C(f"S_cl{i}_{k}", rc.uniform(0.5, 0.9), (1, 1, 1), ((k - 1) * 0.6, 0, 0), 1.3, 0.7, 0, cg)
    linear(cg, "location", 0, rc.uniform(0.006, 0.012))
waves("S_wv0", X, 0.3, 80, (0.3, 0.6, 0.85), 8, 0.9, 50, 1)
waves("S_wv1", X, 0.15, 80, (0.25, 0.55, 0.82), 3, 0.8, 40, 2)
ship = make_ship("S_ship", (X - 2.0, 1.0, 0.0))
keys(ship, "location", [(150, (X - 3.6, 1.0, 0)), (203, (X - 2.2, 1.0, 0)), (540, (X - 6.0, 1.0, 0)), (541, (X - 6.0, 1.0, 0)), (700, (X - 1.0, 1.0, 0))])
keys(ship, "location", [(791, (X - 3.0, 1.0, 0)), (880, (X + 2.0, 1.0, 0))])
for fc in _fcurves(ship):
    if fc.data_path == "location":
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
waves("S_wv2", X, 0.25, 80, (0.2, 0.5, 0.78), 0.4, 0.8, 34, 3)
waves("S_wv3", X, -0.05, 80, (0.15, 0.42, 0.72), -1.5, 0.7, 28, 4)
cap = deck_toon("S_cap", ship, -0.6, "navy", captain_hat, skin=1, hair=0)
scs = deck_toon("S_scs", ship, -1.3, "labcoat", None, skin=0, hair=1)
crw = deck_toon("S_crw", ship, 2.0, "labcoat", None, skin=2, hair=2)
ex(cap, "neutral", 1, False); ex(scs, "happy", 1, False); ex(crw, "neutral", 1, False)
holo = G2("S_holo", (X + 2.2, 0.6, 0.45))
gp(_ellipse("S_ho", 1.3, 1.8, 0.35, (1, 0.95, 0.6), 0.04), holo, 0, 0)
gp(_ellipse("S_hi", 0.95, 1.8, 0.3, (0.95, 0.85, 0.55), 0), holo, 0, 0.02, 0.003)
for k in range(3):
    gs(_stroke(f"S_hp{k}", [(-0.35 + k * 0.3, 0.15), (-0.3 + k * 0.3, 0.75)], 0.04, (0.3, 0.6, 0.3)), holo, 0, 0, 0.004)
holo.scale = (0.001,) * 3; popin(holo, 152, 1.0, 9)
for f in range(205, 232, 3): _vis(holo, (f // 3) % 2 == 0, f)
popout(holo, 233, 1.0); _vis(holo, True, 790)
popin(holo, 792, 1.0, 6)
for f in range(818, 840, 3): _vis(holo, (f // 3) % 2 == 0, f)
popout(holo, 841, 1.0)
qmark("S_q1", (X + 2.0, -0.4, 2.6), 236, 0.45, f_off=257)
tNov = T("S_nov", "NOVEMBER 2012", (X - 3.5, -0.3, 3.6), 0.35, (1, 1, 1)); tNov.scale = (0.001,) * 3; popin(tNov, 545, 1.0, 9); popout(tNov, 600)
ex(scs, "happy", 601); scs.arm("R", "point", 601)
ex(cap, "shock", 795); ex(scs, "shock", 800); ex(crw, "shock", 798)
for t in (cap, scs, crw): t.arms("up", 800)
for t in (cap, scs, crw): ex(t, "sad", 885); t.arms("shrug", 885)
qmark("S_q2", (X + 0.6, -0.4, 3.4), 890, 0.45, f_off=917)
for i in range(12): gull(f"S_gull{i}", (X - 14 + i * 2.6, random.Random(i).uniform(-1.0, 2.5), 2.2 + random.Random(i).uniform(0, 2.2)), 0.025 + (i % 4) * 0.008, i)
# b7: denizde mezar taşı
tomb = EM("S_tomb", (X + 3.0, -0.3, 0.25))
R("S_raft", 1.6, 0.2, (0.55, 0.38, 0.2), (0, 0, 0), 0.03, tomb)
PL("S_ts", [(-0.45, 0.1), (0.45, 0.1), (0.45, 0.9), (0.3, 1.1), (0, 1.18), (-0.3, 1.1), (-0.45, 0.9)], (0.62, 0.63, 0.66), (0, -0.01, 0), 0.03, tomb)
tt = T("S_tt", "SANDY\nISLAND\n1876-2012", (0, -0.03, 0.68), 0.1, (0.2, 0.2, 0.22), parent=tomb, ol=False)
for k in range(3):
    fl = C(f"S_fl{k}", 0.06, [(1, 0.4, 0.5), (1, 0.85, 0.2), (0.95, 0.95, 0.95)][k], (-0.6 + k * 0.08, -0.04, 0.18), ol=0.015, parent=tomb)
_wave_mod(tomb, "rotation_euler", 1, 0.06, 40); _wave_mod(tomb, "location", 2, 0.06, 34)
tomb.scale = (0.001,) * 3; popin(tomb, 1212, 1.0, 9)
for t, f in ((cap, 1214), (scs, 1216), (crw, 1218)): ex(t, "sad", f); t.arms("hold", f)
gl = gull("S_glt", (X + 3.0, -0.3, 1.6), 0.0, 9)

# ======================= SONAR KESİTİ (X=110) =======================
X = 110
R("U_sky", 30, 6, (0.6, 0.82, 0.97), (X, 3, 8.5))
for k, c in enumerate(((0.2, 0.5, 0.78), (0.14, 0.4, 0.68), (0.1, 0.3, 0.56), (0.07, 0.22, 0.44), (0.05, 0.15, 0.32))):
    R(f"U_w{k}", 30, 1.3, c, (X, 3, 5.0 - k * 1.25), 0)
PL("U_floor", [(-15, -1.5), (15, -1.5), (15, 0.4), (8, 0.7), (3, 0.3), (-2, 0.6), (-7, 0.2), (-15, 0.5)], (0.45, 0.33, 0.22), (X, 2.9, 0), 0.03)
shipU = make_ship("U_ship", (X, 2.8, 5.6)); shipU.scale = (0.45,) * 3
for k in range(6):
    ring = C(f"U_ring{k}", 0.4, (0.6, 1, 0.7), (X, 2.7, 5.3), 1.6, 0.5, 0.02)
    for f0 in range(651 + k * 8, 800, 48):
        keys(ring, "location", [(f0, (X, 2.7, 5.3)), (f0 + 40, (X, 2.7, 0.8))])
        for ff, s in ((f0, 0.2), (f0 + 40, 2.5)):
            ring.scale = (s, s, s); ring.keyframe_insert("scale", frame=ff)
S("U_arrow", [(0, 5.2), (0, 0.9)], 0.05, (1, 1, 1), (X + 1.6, 2.6, 0))
PL("U_ah", [(-0.15, 0.25), (0.15, 0.25), (0, 0)], (1, 1, 1), (X + 1.6, 2.6, 0.85), 0.02)
tD = T("U_dep", "1,400 m", (X + 3.0, 2.55, 3.0), 0.45, (1, 0.85, 0.15)); tD.scale = (0.001,) * 3; popin(tD, 705, 1.0, 9)
# sonar ekranı
scr = G2("U_scr", (X - 6, 2.6, 3.0))
gp(_poly("U_sb", [(-1.0, -0.8), (1.0, -0.8), (1.0, 0.8), (-1.0, 0.8)], (0.15, 0.15, 0.17), 0.04), scr, 0, 0)
gp(_ellipse("U_sg", 0.7, 1, 1, (0.05, 0.25, 0.1), 0.02), scr, 0, 0, 0.004)
for k in (0.25, 0.5):
    gp(_ellipse(f"U_sr{k}", 0.7 * k * 2, 1, 1, (0.1, 0.45, 0.2), 0), scr, 0, 0, 0.002 + k * 0.001)
sw = EM("U_swp", (X - 6, 2.55, 3.0)); S("U_sw", [(0, 0), (0, 0.68)], 0.03, (0.5, 1, 0.5), (0, 0, 0), sw); spin(sw, -0.12)
tS = T("U_st", "DEPTH: 1,400 m", (X - 6, 2.5, 3.55), 0.17, (0.5, 1, 0.5), ol=False)

# ======================= KAMERA =======================
XL, XS, XU = 0, 60, 110
SHOTS = [
    sh(1, 50, XL, (-1.9, -3.1, 1.5), (-1.1, -2.3, 1.7), (-0.7, 1, 1.6)),
    sh(51, 100, XL, (0.5, -0.8, 2.3), (0.4, -0.5, 2.3), (0.39, 2, 2.25)),
    sh(101, 150, XL, (0.5, -2.8, 2.2), (-0.3, -1.8, 2.6), (0, 2, 2.4)),
    sh(151, 203, XS, (-1.5, -7.0, 2.2), (0.5, -6.5, 2.0), (-0.5, 1, 1.2), (1.0, 1, 1.1)),
    sh(204, 256, XL, (-1.2, -2.0, 1.6), (-1.0, -1.7, 1.65), (-1.1, 0, 1.6)),
    sh(257, 310, XL, (-0.9, -1.9, 1.9), (0.1, -1.2, 2.2), (-0.5, 2, 2.05)),
    sh(311, 370, XL, (-0.7, -1.3, 2.0), (0.6, -1.0, 2.3), (-0.6, 2, 2.05), (0.4, 2, 2.2)),
    sh(371, 426, XL, (0.6, -0.9, 2.5), (0.3, -0.45, 2.3), (0.39, 2, 2.3)),
    sh(427, 465, XL, (3.6, -1.5, 1.8), (4.3, -1.0, 2.1), (4.1, 2, 2.0)),
    sh(466, 500, XL, (5.8, -1.5, 1.8), (6.5, -1.0, 2.1), (6.2, 2, 2.0)),
    sh(501, 540, XL, (7.9, -1.0, 1.2), (8.4, -0.55, 1.4), (8.25, 0.4, 1.3)),
    sh(541, 600, XS, (-6, -8.0, 2.6), (-3, -7.5, 2.4), (-4.5, 1, 2.0), (-2, 1, 1.8)),
    sh(601, 650, XS, (-3.8, -2.4, 1.9), (-3.3, -2.1, 1.85), (-3.6, 1, 1.7), (-3.2, 1, 1.7)),
    sh(651, 700, XU, (0, -9.0, 3.2), (0, -8.4, 3.0), (0, 2.8, 3.1)),
    sh(701, 745, XU, (1.0, -6.5, 2.6), (2.4, -5.0, 3.2), (2.2, 2.6, 3.0)),
    sh(746, 790, XU, (-6.5, -2.8, 2.8), (-5.8, -1.8, 3.2), (-6, 2.6, 3.05)),
    sh(791, 840, XS, (-1.5, -7.5, 2.0), (1.0, -7.0, 1.9), (-1.0, 1, 1.0), (1.5, 1, 1.0)),
    sh(841, 880, XS, (0.0, -3.2, 2.0), (0.8, -2.9, 2.0), (0.5, 1, 1.8), (1.2, 1, 1.8)),
    sh(881, 916, XS, (2.0, -4.0, 1.9), (2.4, -3.6, 1.95), (2.3, 1, 1.8)),
    sh(917, 975, XL, (11.0, -1.9, 2.0), (11.0, -1.6, 2.1), (11.0, 2, 2.1)),
    sh(976, 1035, XL, (13.6, -2.8, 2.0), (13.8, -2.5, 2.05), (13.8, 2, 2.0)),
    sh(1036, 1090, XL, (12.6, -2.2, 1.5), (12.8, -1.9, 1.55), (12.7, 0.5, 1.45)),
    sh(1091, 1148, XL, (13.0, -2.0, 3.0), (13.6, -1.2, 3.6), (13.4, 1.5, 3.5)),
    sh(1149, 1210, XL, (15.8, -3.0, 1.8), (16.6, -2.0, 2.1), (16.3, 1, 1.85)),
    sh(1211, 1280, XS, (2.0, -4.8, 1.6), (3.2, -4.4, 1.5), (2.4, 0, 1.0), (3.0, 0, 0.9)),
    sh(1281, 1360, XS, (2.6, -2.2, 0.7), (3.2, -1.4, 0.95), (3.0, -0.3, 0.8)),
    sh(1361, 1420, XL, (-2.0, -3.0, 1.6), (-1.2, -2.2, 1.8), (-0.8, 1, 1.7)),
    sh(1421, 1495, XL, (-0.2, -1.8, 2.0), (-0.2, -4.5, 2.0), (-0.2, 1, 2.0), (-0.2, 1, 1.8)),
]

# ---- akıcılık: toz zerreleri (lab), kabarcıklar (sonar) ----
def motes(name, cx, cz, w, h, n, seed, rgb=(1, 1, 0.92)):
    r = random.Random(seed)
    for i in range(n):
        m = C(f"{name}{i}", r.uniform(0.015, 0.035), rgb, (cx + r.uniform(-w / 2, w / 2), r.uniform(-1.2, 1.4), cz + r.uniform(-h / 2, h / 2)), ol=0)
        _wave_mod(m, "location", 0, r.uniform(0.15, 0.35), r.randint(40, 80), r.random() * 6)
        _wave_mod(m, "location", 2, r.uniform(0.15, 0.35), r.randint(50, 90), r.random() * 6)
motes("L_mote", 8, 2.0, 30, 3.5, 160, 3)
rb = random.Random(77)
for i in range(40):
    b = C(f"U_bub{i}", rb.uniform(0.04, 0.09), (0.85, 0.95, 1), (110 + rb.uniform(-4, 4), 2.6, 0), ol=0.01)
    b.keyframe_insert("location", index=2, frame=1)
    sp = rb.uniform(0.02, 0.045); z0 = rb.uniform(0.6, 3.0)
    m = _fc(b, "location", 2).modifiers.new('GENERATOR'); m.coefficients = (z0 - sp * 640, sp)
    _wave_mod(b, "location", 0, 0.12, rb.randint(20, 40), rb.random() * 6)
def boost(shots, minmove=0.9):
    out = []
    for f0, f1, p0, p1, t0, t1 in shots:
        P0, P1, T0, T1 = Vector(p0), Vector(p1), Vector(t0), Vector(t1)
        d = P1 - P0
        if d.length < minmove:
            view = (T0 - P0); dist = view.length; view.normalize()
            push = min(minmove - d.length, dist * 0.35)
            P1 = P1 + view * push + Vector((0.25, 0, 0.12))
            T1 = T1 + Vector((0.25, 0, 0.05))
        out.append((f0, f1, tuple(P0), tuple(P1), tuple(T0), tuple(T1)))
    return out
SHOTS = boost(SHOTS)
finalize(SHOTS, D + r"\island\ts2_island.blend", shake=0.022)
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
