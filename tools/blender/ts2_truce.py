# TRUE STORIES 2D — "The Christmas Truce Football" (Goal Lore). Orijinal 2D tasarım, arma/rozet yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1234
exec(open(D + r"\ts2_story.py", encoding="utf-8").read(), globals())

def trench_set(X, night):
    sky = (0.05, 0.07, 0.18) if night else (0.72, 0.8, 0.9)
    R(f"{X}_sky", 60, 30, sky, (X, 14, 6))
    if night:
        C(f"{X}_moon", 0.6, (1, 0.97, 0.82), (X + 3.5, 13.8, 8.5), ol=0)
        rs = random.Random(X)
        for i in range(45):
            s = _star(f"{X}_st{i}", rs.uniform(0.05, 0.12), (1, 1, 0.85)); s.location = (X + rs.uniform(-12, 12), 13.7, rs.uniform(2.5, 12))
            pulse(s, 0.4, rs.randint(20, 40), rs.random() * 6)
    else:
        rs = random.Random(X + 1)
        for i in range(6):
            cg = EM(f"{X}_cl{i}", (X - 12 + i * 5 + rs.uniform(-1, 1), 13, 7 + rs.uniform(-1, 2)))
            for k in range(3): C(f"{X}_cl{i}_{k}", rs.uniform(0.5, 0.8), (0.95, 0.96, 0.98), ((k - 1) * 0.6, 0, 0), 1.3, 0.7, 0, cg)
            linear(cg, "location", 0, rs.uniform(0.005, 0.01))
    # uzak tepeler + çıplak ağaçlar
    hill = (0.2, 0.24, 0.35) if night else (0.85, 0.87, 0.9)
    for i in range(5):
        C(f"{X}_hill{i}", 3.5, hill, (X - 10 + i * 5, 10, 0.2), 1.6, 0.5, 0)
    for i in range(8):
        tx = X - 9 + i * 2.6
        S(f"{X}_tr{i}", [(0, 0), (0.05, 1.4), (0.3, 2.0)], 0.07, (0.15, 0.12, 0.12) if night else (0.35, 0.28, 0.24), (tx, 7, 0.5))
        S(f"{X}_tb{i}", [(0.05, 1.0), (-0.35, 1.5)], 0.04, (0.15, 0.12, 0.12) if night else (0.35, 0.28, 0.24), (tx, 6.99, 0.5))
    g1, g2 = ((0.42, 0.45, 0.58), (0.38, 0.41, 0.53)) if night else ((0.93, 0.94, 0.97), (0.86, 0.88, 0.92))
    floor(f"{X}_gnd", X - 12, X + 12, -6, 9, 24, 10, g1, g2)
    mud = (0.2, 0.17, 0.16) if night else (0.45, 0.38, 0.32)
    for k, (cx, cy) in enumerate(((-1.0, -0.8), (0.8, 0.3), (0.2, -1.6), (-0.4, 1.2), (1.6, -0.9))):
        c = C(f"{X}_cr{k}", 0.45, mud, (X + cx, cy, 0.005), 1.3, 0.7, 0); c.rotation_euler = (0, 0, 0)
    # sipere ait arka duvar + kum torbaları
    bag = (0.45, 0.4, 0.33) if night else (0.68, 0.6, 0.45)
    for side, x0, x1 in (("B", -5.5, -2.2), ("G", 2.2, 5.5)):
        R(f"{X}_tw{side}", x1 - x0, 1.0, (0.18, 0.15, 0.13) if night else (0.38, 0.3, 0.24), (X + (x0 + x1) / 2, 0.9, 0.45), 0.02)
        for row in range(3):
            n = int((x1 - x0) / 0.42)
            for k in range(n):
                bx = x0 + 0.21 + k * 0.42 + (0.21 if row % 2 else 0)
                if bx > x1: continue
                C(f"{X}_bag{side}{row}{k}", 0.2, bag, (X + bx, 0.05 - row * 0.002, 0.14 + row * 0.24), 1.1, 0.65, 0.02)
        snowcap = R(f"{X}_sc{side}", x1 - x0, 0.08, (0.95, 0.96, 1) if not night else (0.75, 0.78, 0.88), (X + (x0 + x1) / 2, 0.03, 0.74), 0)
    # dikenli tel
    for k, px in enumerate((-1.8, -0.6, 0.6, 1.8)):
        S(f"{X}_wp{k}", [(0, 0), (0, 0.65)], 0.04, (0.3, 0.22, 0.15), (X + px, -0.1, 0))
    pts = [(-1.8 + i * 0.12, 0.35 + (0.12 if i % 2 else -0.05)) for i in range(31)]
    S(f"{X}_wire", pts, 0.012, (0.25, 0.25, 0.28), (X, -0.12, 0))

# ======================= GECE SİPERİ (X=0) =======================
X = 0
trench_set(X, True)
nB1 = T2("N_b1", (X - 3.0, 0.4, 0), "khaki", peaked_cap, skin=0, hair=0)
nB2 = T2("N_b2", (X - 4.1, 0.45, 0), "khaki", peaked_cap, skin=2, hair=1, scale=0.97)
nG1 = T2("N_g1", (X + 3.0, 0.4, 0), "grey", spike_helmet, skin=1, hair=2)
nG2 = T2("N_g2", (X + 4.1, 0.45, 0), "grey", spike_helmet, skin=0, hair=3, scale=0.97)
FL0 = [10, 22, 31] + list(range(46, 101, 5))
for i, f in enumerate(FL0 + list(range(1030, 1094, 5))):
    flash(f"N_fl{i}", (X + random.Random(i).uniform(-4, 4), 5, random.Random(i + 9).uniform(0.8, 2.8)), [f, f + 2], 0.8)
    if 46 <= f <= 100 or f >= 1030: puff(f"N_pf{i}", (X + random.Random(i + 3).uniform(-3, 3), 4.5, random.Random(i + 5).uniform(0.6, 2.0)), f, 5, i)
snow("N_snow0", X, 0.5, 12, 1, 216, 90, seed=31, y=-1.5)
ex(nB1, "shock", 1, False); nB1.arms("up", 1)
for f in (12, 32, 60, 82):
    keys(nB1.bb, "location", [(f, (0, 0, 0)), (f + 4, (0, 0, -0.35)), (f + 14, (0, 0, 0))])
ex(nB2, "sad", 1, False)
snow("N_snow1", X, 0.5, 14, 216, 501, 110, seed=3, y=-1.0)
tD = T("N_dec", "DECEMBER\n1914", (X - 0.2, 0.0, 3.0), 0.42, (1, 1, 1)); popin(tD, 222, 1.0, 9); popout(tD, 270)
for t in (nB1, nB2, nG1, nG2):
    for f in range(272, 440, 3):
        t.root.rotation_euler[1] = 0.03 if (f // 3) % 2 else -0.03; t.root.keyframe_insert("rotation_euler", index=1, frame=f)
    t.root.rotation_euler[1] = 0; t.root.keyframe_insert("rotation_euler", index=1, frame=443)
ex(nB1, "sad", 216); nB1.arms("hold", 216); ex(nB2, "sad", 216); nB2.arms("hold", 216)
ex(nG1, "sad", 216); nG1.arms("hold", 216); ex(nG2, "sad", 216); nG2.arms("hold", 216)
# Noel ağaçları (Alman siperi)
for k, tx in enumerate((2.5, 3.6, 4.8)):
    tg = EM(f"N_xt{k}", (X + tx, 0.02, 0.78))
    for j, (w, z) in enumerate(((0.32, 0.0), (0.26, 0.17), (0.18, 0.32))):
        PL(f"N_xt{k}_{j}", [(-w, 0), (w, 0), (0, 0.24)], (0.12, 0.42, 0.2), (0, -0.002 * j, z), 0.02, tg)
    for j in range(5):
        cd = C(f"N_xc{k}_{j}", 0.03, (1, 0.85, 0.3), (random.Random(k * 9 + j).uniform(-0.18, 0.18), -0.01, 0.08 + j * 0.08), ol=0, parent=tg)
        pulse(cd, 0.35, 8 + j, j)
    tg.scale = (0.001,) * 3; popin(tg, 452 + k * 6, 1.0, 8)
tC = T("N_xmas", "CHRISTMAS EVE", (X, 0.0, 3.1), 0.34, (1, 0.85, 0.2)); popin(tC, 448, 1.0, 9); popout(tC, 500)
def sing(t, f0, f1, rate=7):
    f = f0; k = 0
    while f < f1:
        t.mouth("O" if k % 2 == 0 else "smile", f); f += rate; k += 1
    t.mouth("smile", f1)
for t in (nG1, nG2): ex(t, "happy", 500); t.arms("down", 500); sing(t, 505, 578)
notes("N_ntG", (X + 3.4, 0.0, 1.9), 505, 575, 7, seed=4)
ex(nB1, "shock", 512); ex(nB2, "shock", 516)
for t in (nB1, nB2): ex(t, "happy", 579); sing(t, 582, 630)
notes("N_ntB", (X - 3.4, 0.0, 1.9), 582, 630, 6, seed=6, rgb=(0.8, 0.95, 1))
keys(nB1.root, "location", [(632, (X - 3.0, 0.4, 0)), (642, (X - 3.0, 0.4, 0.55)), (652, (X - 2.4, 0.05, 0.85)), (664, (X - 1.9, -0.5, 0))])
nB1.arms("up", 640); nB1.arms("down", 664); ex(nB1, "neutral", 640)
# b7: silahlar yeniden; herkes siperde, top ortada tek başına
keys(nB1.root, "location", [(1029, (X - 1.9, -0.5, 0)), (1030, (X - 3.0, 0.4, 0))])
for t, f in ((nB1, 1032), (nB2, 1034), (nG1, 1033), (nG2, 1036)): ex(t, "sad", f); t.arms("down", f)
ballN = make_ball("N_ball", (X + 0.1, -0.7, 0.17), 1.0); ballN.scale = (0.001,) * 3; popin(ballN, 1030, 1.0, 2)
snow("N_snow2", X, 0.5, 14, 1030, END + 5, 120, seed=8, y=-1.2)
t14 = T("N_1914", "1914", (X, 0.2, 2.6), 0.55, (1, 0.85, 0.2)); t14.scale = (0.001,) * 3; popin(t14, 1160, 1.0, 9)
sparkles("N_spk", (X + 0.1, -0.75, 0.5), 0.5, 8, 1094, None, seed=13, size=0.06)

# ======================= GÜNDÜZ / NOEL SABAHI (X=50) =======================
X = 50
trench_set(X, False)
for k, tx in enumerate((2.5, 3.6, 4.8)):
    tg = EM(f"D_xt{k}", (X + tx, 0.02, 0.78))
    for j, (w, z) in enumerate(((0.32, 0.0), (0.26, 0.17), (0.18, 0.32))):
        PL(f"D_xt{k}_{j}", [(-w, 0), (w, 0), (0, 0.24)], (0.12, 0.42, 0.2), (0, -0.002 * j, z), 0.02, tg)
snow("D_snow", X, 0.5, 14, 1, None, 90, seed=11, y=-1.2)
dB1 = T2("D_b1", (X - 3.5, -0.3, 0), "khaki", peaked_cap, skin=0, hair=0)
dB2 = T2("D_b2", (X - 4.5, -0.15, 0), "khaki", peaked_cap, skin=2, hair=1, scale=0.97)
dG1 = T2("D_g1", (X + 3.5, -0.3, 0), "grey", spike_helmet, skin=1, hair=2)
dG2 = T2("D_g2", (X + 4.5, -0.15, 0), "grey", spike_helmet, skin=0, hair=3, scale=0.97)
# hook: Alman asker topu kaldırır, İngiliz şaşkın
ex(dG1, "happy", 1, False); dG1.arms("up", 101)
ballH = make_ball("D_ballH", (0, -0.06, 1.95), 1.4, dG1.bb); ballH.scale = (0.001,) * 3; popin(ballH, 104, 1.4, 7); popout(ballH, 216, 1.4)
sparkles("D_spkH", (X + 3.5, -0.4, 2.0), 0.5, 8, 104, 216, seed=21)
ex(dB1, "shock", 1, False); dB1.arms("up", 152)
qmark("D_q1", (X - 3.5, -0.5, 2.35), 158, 0.42, f_off=216)
dG1.arms("down", 230)
# b3: tarafsız bölgeye yürüyüş
ex(dB1, "neutral", 676); ex(dG1, "neutral", 676)
dB1.walk(676, 712, 2.3, step=6); dG1.walk(676, 712, -2.3, step=6)
dB2.walk(690, 716, 2.0, step=6); dG2.walk(690, 716, -2.0, step=6)
# b4: el sıkışma, hediyeler
dB1.walk(718, 732, 0.55, step=6); dG1.walk(718, 732, -0.55, step=6)
ex(dB1, "happy", 735); ex(dG1, "happy", 737); dB1.arm("R", "point", 735); dG1.arm("L", "point", 737)
for f in range(740, 764, 4):
    for t in (dB1, dG1):
        t.root.location.z = 0.04 if (f // 4) % 2 else 0; t.root.keyframe_insert("location", index=2, frame=f)
dB1.arm("R", "hold", 766); dG1.arm("L", "hold", 766)
gift = G2("D_gift", (X, -0.5, 1.05))
gp(_poly("D_gb", [(-0.13, -0.08), (0.13, -0.08), (0.13, 0.08), (-0.13, 0.08)], (0.97, 0.97, 0.94), 0.02), gift, 0, 0)
gp(_poly("D_gbr", [(-0.13, -0.02), (0.13, -0.02), (0.13, 0.02), (-0.13, 0.02)], (0.85, 0.15, 0.15), 0), gift, 0, 0, 0.003)
gift.scale = (0.001,) * 3; popin(gift, 770, 1.3, 7); popout(gift, 810, 1.3)
tin = G2("D_tin", (X - 0.25, -0.5, 1.3))
gp(_ellipse("D_tn", 0.12, 1, 0.8, (0.6, 0.65, 0.7), 0.02), tin, 0, 0)
gp(_ellipse("D_tnl", 0.12, 1, 0.3, (0.75, 0.8, 0.85), 0.012), tin, 0, 0.07, 0.003)
tin.scale = (0.001,) * 3; popin(tin, 784, 1.2, 7); popout(tin, 810)
btn = G2("D_btn", (X + 0.25, -0.5, 1.35))
gp(_ellipse("D_bt", 0.08, 1, 1, GOLD, 0.02), btn, 0, 0)
for k in range(4):
    gp(_ellipse(f"D_bth{k}", 0.012, 1, 1, GOLDD, 0), btn, (-1) ** k * 0.02, (1 if k < 2 else -1) * 0.02, 0.004)
btn.scale = (0.001,) * 3; popin(btn, 812, 1.5, 7); popout(btn, 857, 1.5)
sparkles("D_spkG", (X, -0.6, 1.3), 0.6, 10, 770, 857, seed=23)
dB2.walk(811, 835, 1.2, step=6); dG2.walk(811, 835, -1.2, step=6)
for t, f in ((dB2, 836), (dG2, 838)): ex(t, "happy", f); t.arms("wave1", f)
dB1.arm("R", "down", 811); dG1.arm("L", "down", 811)
# b5: top çıkar
ex(dB2, "greedy", 860); dB2.arms("up", 860)
ballA = make_ball("D_ballA", (0, -0.06, 1.95), 1.3, dB2.bb); ballA.scale = (0.001,) * 3; popin(ballA, 862, 1.3, 7); popout(ballA, 942, 1.3)
for t, f in ((dB1, 866), (dG1, 868), (dG2, 870)): ex(t, "shock", f); t.arms("up", f)
sparkles("D_spkA", (X - 1.3, -0.5, 2.0), 0.55, 10, 862, 943, seed=25, size=0.09)
# b6: maç — iki kask kale direği, top sekiyor
for k, gx in enumerate((-3.0, -2.2)):
    cp = PL(f"D_post{k}", [(-0.18, 0), (0.18, 0), (0.15, 0.12), (-0.15, 0.12)], (0.45, 0.4, 0.25), (X + gx, -0.9, 0.0), 0.02)
ballM = make_ball("D_ballM", (X + 1.2, -0.8, 0.17), 1.0); ballM.scale = (0.001,) * 3; popin(ballM, 943, 1.0, 2)
bp = [(943, 1.2, 0.17), (955, 0.2, 0.7), (965, -0.8, 0.17), (975, 0.4, 0.8), (985, 1.4, 0.17), (998, -0.6, 1.1), (1012, -2.6, 0.17)]
keys(ballM, "location", [(f, (X + x, -0.8, z)) for f, x, z in bp])
keys(ballM, "rotation_euler", [(943, 0.0), (1012, 14.0)], index=1)
for t, segs in ((dB1, [(943, 960, -0.9), (961, 978, 1.2), (979, 1000, -1.5)]), (dG1, [(943, 962, 0.6), (963, 984, -0.9), (985, 1005, 1.0)])):
    ex(t, "happy", 943); t.arms("down", 943)
    for f0, f1, dx in segs: t.walk(f0, f1, dx, step=5)
for t, f in ((dB2, 945), (dG2, 948)):
    ex(t, "greedy", f); t.arms("up", f)
    for ff in range(f + 4, 1025, 12): t.hop(ff, 0.2)
tG = T("D_goal", "GOAL!", (X - 2.4, -0.6, 2.2), 0.5, (1, 0.85, 0.2)); tG.scale = (0.001,) * 3; popin(tG, 1012, 1.0, 8)
confetti("D_conf", X - 1, 1.8, 6, 1010, 1030, 60, seed=4, y=-1.0)

# ======================= KAMERA =======================
XN, XD = 0, 50
SHOTS = [
    sh(1, 45, XN, (-3.3, -1.7, 1.45), (-3.1, -1.4, 1.4), (-3.0, 0.4, 1.3)),
    sh(46, 100, XN, (-1.2, -10.0, 2.3), (0.8, -6.6, 1.6), (-0.6, 0, 1.2), (0.5, 0, 1.0)),
    sh(101, 150, XD, (3.2, -2.6, 1.3), (3.5, -2.2, 1.6), (3.5, 0, 1.4), (3.5, 0, 1.75)),
    sh(151, 215, XD, (-3.7, -2.7, 1.5), (-3.3, -2.2, 1.5), (-3.5, 0, 1.45)),
    sh(216, 270, XN, (-0.2, -4.0, 2.4), (-0.2, -3.6, 2.7), (-0.2, 0, 2.7), (-0.2, 0, 2.9)),
    sh(271, 330, XN, (-4.0, -2.4, 1.4), (-3.0, -2.2, 1.35), (-3.6, 0.4, 1.25)),
    sh(331, 390, XN, (-2.0, -3.2, 0.9), (2.0, -3.2, 0.9), (-1.8, 0, 0.6), (2.0, 0, 0.6)),
    sh(391, 444, XN, (3.0, -2.4, 1.4), (3.8, -2.2, 1.35), (3.5, 0.4, 1.25)),
    sh(445, 500, XN, (0.8, -5.6, 1.8), (-0.6, -3.6, 2.8), (0.3, 0, 2.3), (-0.2, 0, 2.9)),
    sh(501, 545, XN, (3.0, -2.2, 1.2), (3.8, -2.0, 1.2), (3.4, 0.2, 1.1)),
    sh(546, 578, XN, (3.4, -2.6, 1.7), (3.5, -2.3, 1.75), (3.5, 0.3, 1.6)),
    sh(579, 630, XN, (-3.8, -2.6, 1.7), (-3.3, -2.3, 1.75), (-3.5, 0.3, 1.6)),
    sh(631, 675, XN, (-2.6, -3.0, 1.0), (-2.0, -2.6, 0.9), (-2.4, 0, 0.9)),
    sh(676, 717, XD, (-2.5, -4.6, 1.3), (0, -4.4, 1.3), (-2.0, 0, 1.0), (0, 0, 1.0)),
    sh(718, 765, XD, (0, -2.8, 1.4), (0, -2.4, 1.35), (0, 0, 1.25)),
    sh(766, 810, XD, (-0.6, -2.0, 1.35), (0.4, -1.8, 1.3), (0, 0, 1.2)),
    sh(811, 857, XD, (0, -4.5, 1.5), (0, -4.0, 1.4), (0, 0, 1.15)),
    sh(858, 900, XD, (-1.5, -3.2, 1.2), (-1.3, -2.8, 1.3), (-1.3, 0, 1.6)),
    sh(901, 942, XD, (-1.25, -1.7, 2.0), (-1.3, -1.4, 2.0), (-1.3, 0, 1.95)),
    sh(943, 985, XD, (0, -4.8, 1.3), (0.4, -4.6, 1.2), (0, 0, 0.9), (0.2, 0, 0.9)),
    sh(986, 1029, XD, (0.8, -2.8, 0.6), (-1.8, -2.6, 0.7), (0.4, 0, 0.6), (-2.4, 0, 0.8)),
    sh(1030, 1093, XN, (1.2, -10.0, 2.3), (-0.6, -6.6, 1.5), (0.5, 0, 1.2), (-0.3, 0, 0.8)),
    sh(1094, 1150, XN, (0.1, -1.6, 0.45), (0.1, -1.25, 0.4), (0.1, -0.7, 0.25)),
    sh(1151, 1234, XN, (0.1, -2.0, 0.8), (0.1, -6.5, 2.3), (0.1, 0, 0.6), (0.1, 0, 1.8)),
]
finalize(SHOTS, D + r"\truce\ts2_truce.blend")
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
