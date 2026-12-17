# TRUE STORIES 2D — "The Dog Who Found The World Cup" (Goal Lore).
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"
END = 1386
exec(open(D + r"\ts2_story.py", encoding="utf-8").read(), globals())

# ======================================================================
# SET M — Müze / sergi salonu (X=0): hook + b1
# ======================================================================
X = 0
floor("M_floor", X - 7, X + 13, -4, 2.2, 24, 8, (0.86, 0.8, 0.66), (0.5, 0.33, 0.2))
R("M_wall", 22, 7, (0.74, 0.63, 0.47), (X + 3, 2.2, 3.4))
for i in range(44):
    R(f"M_wp{i}", 0.12, 7, (0.68, 0.56, 0.4), (X - 8 + i * 0.5, 2.19, 3.4))
R("M_skirt", 22, 0.3, (0.32, 0.2, 0.12), (X + 3, 2.17, 0.15))
R("M_rail", 22, 0.08, (0.45, 0.3, 0.16), (X + 3, 2.17, 2.35))
# kürsü + vitrin + kupa
R("M_ped", 0.8, 0.9, (0.45, 0.1, 0.12), (X + 0.6, 0.35, 0.45), 0.03)
R("M_pedtop", 0.95, 0.1, (0.28, 0.06, 0.07), (X + 0.6, 0.34, 0.92), 0.02)
R("M_glassbg", 0.86, 0.9, (0.78, 0.9, 0.96), (X + 0.6, 0.45, 1.42), 0)
S("M_case", [(-0.43, 0.97), (-0.43, 1.87), (0.43, 1.87), (0.43, 0.97)], 0.022, (0.35, 0.55, 0.7), (X + 0.6, 0.2, 0))
for i, dx in enumerate((-0.25, 0.05)):
    S(f"M_glare{i}", [(dx, 1.2), (dx + 0.18, 1.62)], 0.014, (1, 1, 1), (X + 0.6, 0.12, 0))
cupM = make_cup("M_cup", (X + 0.6, 0.3, 0.97), 1.2)
popout(cupM, 84, 1.2); popin(cupM, 346, 1.2); popout(cupM, 400, 1.2)
puff("M_puff1", (X + 0.6, 0.1, 1.3), 84); puff("M_puff2", (X + 0.6, 0.1, 1.3), 400, seed=5)
sparkles("M_spk", (X + 0.6, 0.15, 1.35), 0.55, 8, 1, 84, seed=11)
for i, px in enumerate((-0.6, 1.8)):
    R(f"M_post{i}", 0.06, 0.9, (0.75, 0.6, 0.2), (X + px, -0.4, 0.45), 0.02)
S("M_rope", [(-0.6, 0.85), (0.6, 0.6), (1.8, 0.85)], 0.03, (0.7, 0.08, 0.1), (X, -0.41, 0))
# alarm lambaları
for i, (ax, az) in enumerate(((0.6, 2.75), (-0.5, 2.6), (8.0, 2.7))):
    lamp = C(f"M_alarm{i}", 0.13, (0.95, 0.1, 0.1), (X + ax, 2.1, az), ol=0.03)
    glow = rays(f"M_aray{i}", (X + ax, 2.12, az), 0.9, 10, (1, 0.35, 0.3), 84, 200, 0.05)
    _vis(glow, False, 1)
    for f0, f1 in ((84, 214), (400, 450)):
        for f in range(f0, f1, 8): _vis(glow, (f - f0) // 8 % 2 == 0, f)
        _vis(glow, False, f1)
# takvim
cal = G2("M_cal", (X - 3.2, 2.1, 1.95))
gp(_poly("M_calp", [(-0.7, -0.8), (0.7, -0.8), (0.7, 0.8), (-0.7, 0.8)], (0.98, 0.97, 0.94), 0.035), cal, 0, 0)
gp(_poly("M_calh", [(-0.7, 0.45), (0.7, 0.45), (0.7, 0.8), (-0.7, 0.8)], (0.85, 0.15, 0.15), 0.0), cal, 0, 0, 0.004)
for i in range(4):
    for j in range(5):
        gp(_poly(f"M_cd{i}{j}", [(-0.08, -0.06), (0.08, -0.06), (0.08, 0.06), (-0.08, 0.06)], (0.8, 0.8, 0.78), 0), cal, -0.48 + j * 0.24, -0.62 + i * 0.17, 0.004)
tc1 = T("M_calt1", "MARCH", (X - 3.2, 2.05, 2.57), 0.26, (1, 1, 1))
tc2 = T("M_calt2", "1966", (X - 3.2, 2.05, 2.05), 0.42, (0.1, 0.1, 0.1), ol=False)
# takvim: üstteki "FEB" yaprağı koparılıp uçar, kırmızı daire pıt diye çıkar (durgunluk olmasın)
feb = G2("M_feb", (X - 3.2, 1.98, 1.95))
gp(_poly("M_febp", [(-0.7, -0.8), (0.7, -0.8), (0.7, 0.8), (-0.7, 0.8)], (0.98, 0.97, 0.94), 0.035), feb, 0, 0)
gp(_poly("M_febh", [(-0.7, 0.45), (0.7, 0.45), (0.7, 0.8), (-0.7, 0.8)], (0.2, 0.4, 0.75), 0.0), feb, 0, 0, 0.004)
tf = T("M_febt", "FEB", (0, 0, 0), 0.3, (1, 1, 1), parent=feb); tf.rotation_euler = (0, 0, 0); tf.location = (0, 0.6, 0.01)
keys(feb, "location", [(224, (X - 3.2, 1.98, 1.95)), (240, (X - 1.6, 1.2, 3.6))])
keys(feb, "rotation_euler", [(224, (math.radians(90), 0, 0)), (240, (math.radians(140), math.radians(-70), 0))])
popout(feb, 236, 1.0, 6)
cir = S("M_calc", [(-0.12, 0.0), (0.0, 0.1), (0.13, -0.01), (0.0, -0.1), (-0.12, 0.0)], 0.02, (0.9, 0.1, 0.1), (X - 3.2 + 0.24, 2.02, 1.37))
cir.scale = (0.001,) * 3; popin(cir, 244, 1.0, 7)
# "4 MONTHS TO GO" pano + bayrak dizisi
R("M_board", 1.9, 1.0, (0.12, 0.2, 0.45), (X + 4.2, 2.1, 2.0), 0.04)
tb1 = T("M_bt1", "4 MONTHS", (X + 4.2, 2.05, 2.15), 0.3, (1, 0.85, 0.15))
tb2 = T("M_bt2", "TO GO", (X + 4.2, 2.05, 1.8), 0.22, (1, 1, 1))
S("M_bunt", [(-2.0, 3.1), (0, 2.75), (2.0, 3.1)], 0.015, (0.2, 0.2, 0.2), (X + 4.2, 2.05, 0))
for i in range(13):
    u = i / 12; bx = -2.0 + u * 4.0; bz = 3.1 - 0.35 * (1 - (2 * u - 1) ** 2)
    fl = PL(f"M_flag{i}", [(-0.1, 0), (0.1, 0), (0, -0.22)], [(0.85, 0.12, 0.15), (1, 1, 1), (0.15, 0.25, 0.7)][i % 3], (X + 4.2 + bx, 2.03, bz), 0.012)
    _wave_mod(fl, "rotation_euler", 1, 0.18, 22, i * 0.7)
# pul çerçeveleri (sergi)
rr = random.Random(4)
for i in range(6):
    fx = X + 5.8 + i * 0.9; fz = 1.75 + (0.35 if i % 2 else 0)
    R(f"M_fr{i}", 0.7, 0.55, (0.35, 0.22, 0.1), (fx, 2.1, fz), 0.02)
    R(f"M_fri{i}", 0.58, 0.43, (0.95, 0.93, 0.86), (fx, 2.08, fz), 0)
    for k in range(6):
        R(f"M_st{i}{k}", 0.13, 0.15, rr.choice(PAL), (fx - 0.19 + (k % 3) * 0.19, 2.06, fz - 0.09 + (k // 3) * 0.19), 0.008)
# karakterler
mOff = T_("M_off", (X - 0.5, -0.2, 0), "police", skin=0, hair=0, police=True)
ex(mOff, "happy", 1, False); mOff.arms("hips", 1)
ex(mOff, "shock", 86); mOff.arms("up", 86); mOff.arms("up", 140)
ex(mOff, "happy", 346); mOff.arms("hips", 346)
ex(mOff, "shock", 402); mOff.arms("up", 402)
qmark("M_q1", (X - 0.5, -0.4, 2.35), 92, f_off=210); qmark("M_q2", (X + 0.6, 0.0, 1.45), 98, 0.35, f_off=210)
qmark("M_q3", (X - 0.5, -0.4, 2.35), 404, f_off=450)
v1 = T_("M_v1", (X + 6.0, -0.3, 0), "visitor", skin=1, hair=1); v1.walk(306, 345, 2.2, step=7)
v2 = T_("M_v2", (X + 9.2, -0.2, 0), "visitor2", skin=2, hair=3); ex(v2, "happy", 1, False); v2.arms("point", 306)
v3 = T_("M_v3", (X + 1.8, -0.9, 0), "visitor", skin=3, hair=2, scale=0.95); ex(v3, "happy", 346, False)
ex(v3, "shock", 403); v3.arms("up", 403)

# ======================================================================
# SET O — Karakol (X=40): b2 + b6 (b6 bölgesi X+8)
# ======================================================================
X = 40
floor("O_floor", X - 6, X + 14, -4, 2.2, 1, 14, (0.55, 0.38, 0.22), (0.48, 0.32, 0.18))
R("O_wall", 22, 7, (0.42, 0.52, 0.56), (X + 4, 2.2, 3.4))
R("O_wall2", 22, 1.1, (0.3, 0.38, 0.42), (X + 4, 2.18, 0.55))
# pencere (gece) + ay
R("O_win", 1.4, 1.2, (0.08, 0.1, 0.25), (X - 2.6, 2.15, 2.2), 0.05)
C("O_moon", 0.18, (1, 0.97, 0.8), (X - 2.3, 2.1, 2.45), ol=0)
S("O_winx", [(-0.7, 2.2), (0.7, 2.2)], 0.025, (0.3, 0.2, 0.12), (X - 2.6, 2.08, 0))
S("O_winy", [(0, 1.6), (0, 2.8)], 0.025, (0.3, 0.2, 0.12), (X - 2.6, 2.08, 0))
# mantar pano + kırmızı ipler
R("O_cork", 1.8, 1.1, (0.7, 0.5, 0.3), (X + 2.6, 2.15, 2.1), 0.04)
pins = [(-0.6, 0.3), (0.5, 0.35), (-0.2, -0.25), (0.6, -0.3), (0.05, 0.1)]
for i, (px, pz) in enumerate(pins):
    R(f"O_pp{i}", 0.32, 0.26, (0.97, 0.96, 0.9), (X + 2.6 + px, 2.12, 2.1 + pz), 0.012)
    C(f"O_pin{i}", 0.03, (0.9, 0.1, 0.1), (X + 2.6 + px, 2.09, 2.1 + pz + 0.1), ol=0)
for i, (a, b) in enumerate(((0, 4), (4, 1), (4, 2), (2, 3))):
    S(f"O_str{i}", [(pins[a][0], 2.2 + pins[a][1]), (pins[b][0], 2.2 + pins[b][1])], 0.008, (0.85, 0.1, 0.1), (X + 2.6, 2.08, 0))
# saat (akrep/yelkovan döner)
C("O_clock", 0.28, (0.97, 0.96, 0.9), (X + 0.4, 2.12, 2.9), ol=0.04)
hnd = EM("O_hand_p", (X + 0.4, 2.08, 2.9)); S("O_hand", [(0, 0), (0, 0.22)], 0.018, BLACK, (0, 0, 0), hnd); spin(hnd, 0.25)
hnd2 = EM("O_hand2_p", (X + 0.4, 2.07, 2.9)); S("O_hand2", [(0, 0), (0.14, 0)], 0.022, BLACK, (0, 0, 0), hnd2); spin(hnd2, 0.03)
# dolaplar
for i, fx in enumerate((-4.2, 6.2, 11.5)):
    R(f"O_cab{i}", 0.8, 1.5, (0.45, 0.5, 0.45), (X + fx, 2.0, 0.75), 0.03)
    for k in range(3):
        R(f"O_dr{i}{k}", 0.62, 0.38, (0.52, 0.58, 0.52), (X + fx, 1.98, 0.32 + k * 0.45), 0.015)
        R(f"O_hd{i}{k}", 0.18, 0.04, (0.2, 0.2, 0.2), (X + fx, 1.96, 0.42 + k * 0.45), 0)
# masa
R("O_desk", 2.0, 0.85, (0.45, 0.28, 0.14), (X + 0.2, 0.5, 0.43), 0.03)
R("O_desktop", 2.2, 0.1, (0.35, 0.2, 0.1), (X + 0.2, 0.48, 0.88), 0.02)
R("O_lampb", 0.06, 0.45, (0.2, 0.3, 0.2), (X - 0.5, 0.55, 1.15), 0.015)
PL("O_lamps", [(-0.2, 0), (0.2, 0), (0.1, 0.2), (-0.1, 0.2)], (0.15, 0.45, 0.25), (X - 0.5, 0.53, 1.32), 0.02)
R("O_phone", 0.3, 0.16, (0.1, 0.1, 0.1), (X + 0.9, 0.46, 1.0), 0.015)
# fidye notu (masaya kayar)
note = G2("O_note", (X + 0.2, 0.2, 1.15))
gp(_poly("O_np", [(-0.32, -0.22), (0.32, -0.22), (0.32, 0.22), (-0.32, 0.22)], (0.97, 0.95, 0.85), 0.025), note, 0, 0)
nt = T("O_nt", "£15,000", (0, 0, 0), 0.19, (0.85, 0.1, 0.1), parent=note, ol=False); nt.rotation_euler = (0, 0, 0); nt.location = (0, 0.02, 0.01)
for i, y in enumerate((-0.12, -0.16)):
    gp(_poly(f"O_nl{i}", [(-0.25, -0.008), (0.25, -0.008), (0.25, 0.008), (-0.25, 0.008)], (0.35, 0.35, 0.35), 0), note, 0, y, 0.006)
keys(note, "location", [(451, (X + 3.2, 0.2, 1.6)), (466, (X + 0.2, 0.2, 1.15))])
keys(note, "rotation_euler", [(451, (math.radians(90), math.radians(30), 0)), (466, (math.radians(90), math.radians(-4), 0))])
popin(note, 451, 1.0, 6)
_wave_mod(note, "scale", 0, 0.04, 14); _wave_mod(note, "scale", 2, 0.04, 14)
# polisler
oOff = T_("O_off", (X - 0.9, -0.15, 0), "police", skin=1, hair=0, police=True)
oOff2 = T_("O_off2", (X - 2.4, -0.25, 0), "police", skin=3, hair=2, police=True, scale=0.97)
ex(oOff, "neutral", 1, False); ex(oOff, "angry", 468); oOff.arms("hips", 468)
ex(oOff, "neutral", 531); oOff.arm("R", "hold", 531); oOff.arm("L", "down", 531)
ex(oOff2, "neutral", 1, False); oOff2.arm("R", "hold", 531)
oOff.walk(531, 576, 2.5, step=7); oOff2.walk(531, 576, 2.8, step=7)
ex(oOff, "sad", 579); ex(oOff2, "sad", 581); oOff.arms("shrug", 579); oOff2.arms("shrug", 581)
def magnifier(t, f_on):
    g = G2(t.name + "_mag", (0, 0.02, 0.01), t.p["handR"], onhand=True)
    gs(_stroke(t.name + "_mgh", [(0, 0), (0.0, 0.16)], 0.025, (0.35, 0.2, 0.1)), g)
    gp(_ellipse(t.name + "_mgr", 0.11, 1, 1, (0.75, 0.9, 1.0), 0.035), g, 0, 0.27, 0.002)
    g.scale = (0.001,) * 3; popin(g, f_on, 1.0, 6)
magnifier(oOff, 531); magnifier(oOff2, 531)
for i, (qx, qf) in enumerate(((0.2, 540), (1.3, 552), (-0.6, 562), (0.8, 583))):
    qmark(f"O_q{i}", (X + qx, -0.5, 2.3 + (i % 2) * 0.25), qf, 0.38, f_off=600)
# b6 bölgesi (X+8): polis David'den şüpheleniyor, sonra gerçek ortaya çıkıyor
oOff3 = T_("O_off3", (X + 7.3, -0.2, 0), "police", skin=0, hair=3, police=True)
oDav = T_("O_dav", (X + 8.6, -0.25, 0), "coat", skin=0, hair=1, cap=True)
oDog = D_("O_dog", (X + 9.45, -0.45, 0), face=-1, scale=0.95)
ex(oOff3, "angry", 962); oOff3.arm("R", "point", 962); oOff3.arm("L", "hips", 962)
ex(oDav, "shock", 964); oDav.arm("R", "hold", 962); oDav.arm("L", "up", 964)
make_cup("O_cup", (0.36, -0.06, 0.8), 0.75, oDav.bb)
ex(oDav, "sad", 998); oDav.arm("L", "shrug", 998)
sweat = C("O_sweat", 0.05, (0.55, 0.85, 1), (X + 8.85, -0.6, 1.62), 1, 1.4, 0.02)
keys(sweat, "location", [(998, (X + 8.85, -0.6, 1.62)), (1028, (X + 8.95, -0.6, 1.25))]); popin(sweat, 998, 1.0, 5); popout(sweat, 1026)
qmark("O_qd", (X + 8.6, -0.5, 2.25), 1000, 0.36, f_off=1032)
ex(oOff3, "happy", 1033); oOff3.arm("R", "wave1", 1033); oOff3.wave("R", 1036, 1076, 6)
ex(oDav, "happy", 1035); oDav.arm("L", "wave1", 1035)
bulb = G2("O_bulb", (X + 7.3, -0.5, 2.3))
gp(_ellipse("O_bulbg", 0.16, 1, 1.15, (1, 0.92, 0.3), 0.025), bulb, 0, 0)
gp(_poly("O_bulbb", [(-0.07, -0.2), (0.07, -0.2), (0.07, -0.1), (-0.07, -0.1)], (0.6, 0.6, 0.62), 0.015), bulb, 0, 0)
bulb.scale = (0.001,) * 3; popin(bulb, 1034, 1.0, 7)
rays("O_bulbr", (X + 7.3, -0.45, 2.33), 0.55, 12, (1, 0.95, 0.5), 1034, None, 0.04)
oDog.eyes("dot", 1); oDog.hop(1040); oDog.hop(1056); oDog.tongue(True, 1036)

# ======================================================================
# SET S — Güney Londra sokağı (X=80): hook ikinci yarı (X+18), b3, b4, b5
# ======================================================================
X = 80
R("S_sky", 90, 30, (0.55, 0.78, 0.95), (X + 10, 14, 6))
C("S_sun", 0.9, (1, 0.93, 0.55), (X + 4, 13.5, 9.5), ol=0)
rays("S_sunr", (X + 4, 13.6, 9.5), 3.2, 14, (1, 0.97, 0.75), 1, None, 0.004)
rc = random.Random(9)
for i in range(9):
    cg = EM(f"S_cl{i}", (X - 12 + i * 5.2 + rc.uniform(-1, 1), 12.5, 7 + rc.uniform(-1, 2.5)))
    for k in range(4):
        C(f"S_cl{i}_{k}", rc.uniform(0.45, 0.8), (1, 1, 1), ((k - 1.5) * 0.55, 0, rc.uniform(-0.15, 0.25)), 1.3, 0.75, 0, cg)
    linear(cg, "location", 0, rc.uniform(0.006, 0.014))
# uzak evler
for i in range(14):
    hx = X - 10 + i * 3.1; hh = rc.uniform(3.5, 5.5); col = rc.choice([(0.62, 0.36, 0.28), (0.55, 0.32, 0.26), (0.7, 0.5, 0.38), (0.5, 0.45, 0.42)])
    R(f"S_fh{i}", 3.0, hh, col, (hx, 7, hh / 2), 0.03)
    PL(f"S_fr{i}", [(-1.6, 0), (1.6, 0), (0, 1.2)], (0.3, 0.22, 0.22), (hx, 6.99, hh), 0.03)
    R(f"S_ch{i}", 0.3, 0.6, (0.4, 0.25, 0.2), (hx + 0.8, 6.98, hh + 0.6), 0.02)
    for k in range(4):
        R(f"S_fw{i}{k}", 0.45, 0.6, (0.95, 0.9, 0.6) if rc.random() < 0.4 else (0.35, 0.5, 0.65), (hx - 0.7 + (k % 2) * 1.4, 6.97, hh * 0.35 + (k // 2) * 1.4), 0.02)
# yakın ev cepheleri (tuğla çizgileri)
for i in range(9):
    hx = X - 6 + i * 4.2; col = [(0.72, 0.42, 0.32), (0.66, 0.4, 0.3), (0.78, 0.66, 0.5)][i % 3]
    R(f"S_nh{i}", 4.1, 5.0, col, (hx, 3.2, 2.5), 0.03)
    for k in range(9):
        R(f"S_br{i}{k}", 4.1, 0.03, (0.55, 0.3, 0.22), (hx, 3.18, 0.4 + k * 0.5), 0)
    R(f"S_door{i}", 0.8, 1.5, [(0.15, 0.3, 0.6), (0.1, 0.45, 0.25), (0.55, 0.1, 0.12)][i % 3], (hx - 0.9, 3.15, 0.75), 0.03)
    C(f"S_knob{i}", 0.04, (0.9, 0.75, 0.2), (hx - 0.65, 3.12, 0.75), ol=0)
    for k in range(2):
        R(f"S_nw{i}{k}", 0.9, 0.9, (0.55, 0.72, 0.85), (hx + 0.8, 3.15, 1.3 + k * 1.8), 0.04)
        S(f"S_nwx{i}{k}", [(-0.45, 0), (0.45, 0)], 0.02, (0.95, 0.95, 0.95), (hx + 0.8, 3.12, 1.3 + k * 1.8))
# kaldırım + yol
floor("S_pave", X - 12, X + 32, -1.4, 3.1, 44, 4, (0.72, 0.72, 0.7), (0.66, 0.66, 0.64))
floor("S_road", X - 12, X + 32, -8, -1.4, 1, 1, (0.25, 0.25, 0.27), (0.25, 0.25, 0.27))
for i in range(22):
    R(f"S_dash{i}", 0.9, 0.12, (0.95, 0.95, 0.9), (X - 11 + i * 2.1, -4.5, 0.002), 0).rotation_euler = (0, 0, 0)
R("S_kerb", 44, 0.12, (0.5, 0.5, 0.5), (X + 10, -1.4, 0.06), 0)
# lamba direkleri, telefon kulübesi
for i in range(7):
    lx = X - 5 + i * 6
    S(f"S_lp{i}", [(0, 0), (0, 2.6)], 0.05, (0.12, 0.15, 0.12), (lx, 1.4, 0))
    R(f"S_lh{i}", 0.3, 0.35, (1, 0.92, 0.6), (lx, 1.38, 2.75), 0.03)
R("S_box", 0.8, 2.3, (0.85, 0.1, 0.1), (X + 2.0, 1.6, 1.15), 0.035)
for k in range(6):
    R(f"S_boxw{k}", 0.2, 0.28, (0.75, 0.88, 0.95), (X + 1.8 + (k % 2) * 0.4 - 0.0, 1.57, 1.0 + (k // 2) * 0.36), 0.01)
R("S_boxt", 0.5, 0.16, (0.97, 0.97, 0.97), (X + 2.0, 1.57, 2.05), 0.01)
# çit (hedge) — koklanan yer
hedge = EM("S_hedge", (X + 9.15, 0.9, 0))
for i in range(16):
    hx = -1.25 + (i % 8) * 0.36 + rc.uniform(-0.05, 0.05); hz = 0.35 + (i // 8) * 0.45 + rc.uniform(-0.05, 0.08)
    lf = C(f"S_hg{i}", rc.uniform(0.32, 0.42), rc.choice([(0.2, 0.5, 0.2), (0.25, 0.58, 0.24), (0.18, 0.45, 0.18)]), (hx, -0.01 * (i % 3), hz), 1.1, 0.95, 0.03, hedge)
    _wave_mod(lf, "location", 0, 0.012, rc.randint(30, 50), rc.random() * 6)
    for ff in range(754, 830, 6):
        lf.rotation_euler[1] = rc.uniform(-0.12, 0.12) if i < 6 else 0; lf.keyframe_insert("rotation_euler", index=1, frame=ff)
# ağaçlar arka planda
for i in range(6):
    tx = X - 8 + i * 7.5
    S(f"S_trk{i}", [(0, 0), (0, 2.2)], 0.12, (0.4, 0.26, 0.15), (tx, 4.5, 0))
    tr = C(f"S_tre{i}", 1.1, (0.22, 0.52, 0.25), (tx, 4.48, 2.9), 1.05, 1.15, 0.04)
    _wave_mod(tr, "rotation_euler", 1, 0.04, 70, i)
# paket (gazete + ip)
parcel = G2("S_parcel", (X + 8.3, 1.05, 0.2))
gp(_poly("S_pk", [(-0.32, -0.18), (0.32, -0.18), (0.32, 0.18), (-0.32, 0.18)], (0.88, 0.86, 0.78), 0.025), parcel, 0, 0)
gp(_poly("S_pkh", [(-0.28, 0.08), (0.06, 0.08), (0.06, 0.14), (-0.28, 0.14)], (0.15, 0.15, 0.15), 0), parcel, 0, 0, 0.004)
for i in range(6):
    gp(_poly(f"S_pkl{i}", [(-0.28, -0.006), (0.25, -0.006), (0.25, 0.006), (-0.28, 0.006)], (0.45, 0.45, 0.45), 0), parcel, 0, 0.03 - i * 0.035, 0.004)
gp(_poly("S_pkph", [(0.1, -0.02), (0.28, -0.02), (0.28, 0.14), (0.1, 0.14)], (0.55, 0.55, 0.55), 0), parcel, 0, 0, 0.004)
gs(_stroke("S_strv", [(0, -0.19), (0, 0.19)], 0.014, (0.55, 0.35, 0.15)), parcel, 0, 0, 0.008)
gs(_stroke("S_strh", [(-0.33, 0), (0.33, 0)], 0.014, (0.55, 0.35, 0.15)), parcel, 0, 0, 0.008)
flap = G2("S_flapp", (0, 0.18, 0.01), parcel, onhand=True)
gp(_poly("S_flap", [(-0.32, -0.12), (0.32, -0.12), (0.32, 0.0), (-0.32, 0.0)], (0.82, 0.8, 0.72), 0.02), flap, 0, 0)
keys(parcel, "location", [(823, (X + 8.3, 1.05, 0.2)), (836, (X + 8.15, 0.25, 0.2))])
keys(flap, "rotation_euler", [(916, (0, 0, 0)), (924, (math.radians(-160), 0, 0))])
# kupa paketten yükselir
cupS = make_cup("S_cup", (X + 8.15, 0.2, 0.25), 0.9)
cupS.scale = (0.001,) * 3; popin(cupS, 922, 0.9, 7)
keys(cupS, "location", [(922, (X + 8.15, 0.2, 0.25)), (940, (X + 8.15, 0.1, 0.75))])
rays("S_cupr", (X + 8.15, 0.3, 0.95), 2.4, 16, (1, 0.9, 0.45), 919, None, 0.02)
sparkles("S_cups", (X + 8.15, 0.0, 1.0), 0.9, 14, 922, None, seed=21, size=0.09)
# "7 DAYS LATER"
t7 = T("S_7d", "7 DAYS\nLATER", (X - 1.0, -0.6, 2.85), 0.42, (1, 0.85, 0.15)); popin(t7, 604, 1.0, 9); popout(t7, 640)
_wave_mod(t7, "rotation_euler", 1, 0.05, 30)
# David + Pickles yürüyüş
sDav = T_("S_dav", (X - 3.0, -0.2, 0), "coat", skin=0, hair=1, cap=True)
sDog = D_("S_dog", (X - 2.2, -0.5, 0), face=1)
ex(sDav, "happy", 1, False); sDav.walk(641, 750, 9.2, step=7)
sDog.tongue(True, 1); sDog.walk(641, 750, 9.4, step=5)
ex(sDav, "neutral", 760); sDav.arm("R", "point", 790)
sDog.tongue(False, 754); sDog.sniff(756, 822, 4)
keys(sDog.head, "rotation_euler", [(823, (0, 0.5, 0)), (836, (0, 0.2, 0)), (846, (0, 0, 0))])
ex(sDav, "shock", 832); sDav.arms("up", 832)
sDog.eyes("wide" if False else "dot", 830); sDog.pop_head(834)
ex(sDav, "greedy", 936); sDog.eyes("star", 936); sDog.tongue(True, 936); sDog.hop(938); sDog.hop(950)
# hook — sokakta kupayı ağzında taşıyan köpek + koşan polis (X+18 civarı)
s2Dog = D_("S2_dog", (X + 15.0, -0.5, 0), face=1)
make_cup("S2_cup", (0.3, -0.03, -0.32), 0.75, s2Dog.head)
s2Dog.eyes("star", 1); s2Dog.walk(141, 211, 6.0, step=4)
s2Off = T_("S2_off", (X + 13.4, -0.15, 0), "police", skin=2, hair=0, police=True)
ex(s2Off, "shock", 1, False); s2Off.arms("up", 1); s2Off.walk(150, 211, 4.8, step=5)
sparkles("S2_spk", (0, -0.05, 0.4), 0.35, 6, 1, None, seed=31, size=0.06, parent=s2Dog.head)

# ======================================================================
# SET T — Stadyum 1966 yazı (X=130): b7 ilk yarı
# ======================================================================
X = 130
R("T_sky", 80, 30, (0.45, 0.65, 0.92), (X, 22, 10))
floor("T_pitch", X - 20, X + 20, -6, 4, 1, 14, (0.25, 0.62, 0.25), (0.3, 0.7, 0.3))
R("T_line", 40, 0.08, (1, 1, 1), (X, 1.0, 0.003)).rotation_euler = (0, 0, 0)
# tribün + kalabalık
for tier in range(5):
    ty = 5.5 + tier * 1.2; tz = 0.6 + tier * 1.0
    R(f"T_st{tier}", 40, 1.2, (0.35, 0.35, 0.4) if tier % 2 else (0.42, 0.42, 0.48), (X, ty, tz), 0)
rcr = random.Random(5)
for tier in range(5):
    ty = 5.4 + tier * 1.2; tz = 1.0 + tier * 1.0
    for k in range(34):
        hx = X - 16 + k * 0.95 + rcr.uniform(-0.15, 0.15)
        fan = EM(f"T_fan{tier}_{k}", (hx, ty - 0.3, tz))
        C(f"T_fb{tier}_{k}", 0.26, rcr.choice([(0.85, 0.15, 0.15), (1, 1, 1), (0.15, 0.25, 0.7), (0.85, 0.15, 0.15)]), (0, 0, 0), 1, 1.1, 0.02, fan)
        C(f"T_fh{tier}_{k}", 0.17, rcr.choice(SKINS), (0, -0.01, 0.38), ol=0.02, parent=fan)
        _wave_mod(fan, "location", 2, rcr.uniform(0.05, 0.12), rcr.randint(9, 16), rcr.random() * 6)
        if rcr.random() < 0.18:
            fg = PL(f"T_flg{tier}_{k}", [(0, 0), (0.45, 0.08), (0.45, 0.38), (0, 0.32)], rcr.choice([(0.9, 0.1, 0.15), (1, 1, 1)]), (0.05, -0.03, 0.55), 0.015, fan)
            _wave_mod(fg, "rotation_euler", 1, 0.25, rcr.randint(8, 14), rcr.random() * 6)
R("T_board", 3.6, 1.3, (0.1, 0.1, 0.12), (X, 4.6, 2.8), 0.05)
T("T_bt", "1966", (X, 4.55, 2.85), 0.8, (1, 0.85, 0.15))
tp1 = T_("T_p1", (X, -0.1, 0), "red", skin=0, hair=0)
tp2 = T_("T_p2", (X - 1.3, 0.2, 0), "red", skin=1, hair=1, scale=0.96)
tp3 = T_("T_p3", (X + 1.3, 0.25, 0), "red", skin=2, hair=3, scale=0.96)
for t, ph in ((tp1, 0), (tp2, 4), (tp3, 8)):
    ex(t, "greedy", 1081, False); t.arms("up", 1081)
    for f in range(1084 + ph, 1150, 14): t.hop(f, 0.22)
make_cup("T_cup", (0, -0.06, 1.5), 1.5, tp1.bb)
tp2.wave("L", 1081, 1150, 5); tp3.wave("R", 1081, 1150, 5)
confetti("T_conf", X, 1.5, 7, 1081, 1152, 110, seed=3, y=-1.0)
for i, (fx, fz, ff) in enumerate(((-3, 6.5, 1088), (2.8, 7.2, 1102), (-1, 8, 1118), (3.5, 6, 1132))):
    sparkles(f"T_fw{i}", (X + fx, 3, fz), 1.4, 12, ff, ff + 22, seed=40 + i, size=0.18, rgb=PAL[i % 4])

# ======================================================================
# SET B — Zafer ziyafeti (X=170): b7 ikinci yarı
# ======================================================================
X = 170
floor("B_floor", X - 8, X + 8, -4, 2.2, 1, 1, (0.45, 0.08, 0.1), (0.45, 0.08, 0.1))
R("B_wall", 18, 7, (0.6, 0.2, 0.15), (X, 2.2, 3.4))
for i in range(18):
    R(f"B_wp{i}", 0.14, 7, (0.66, 0.26, 0.18), (X - 8.5 + i * 1.0, 2.19, 3.4))
for i, fx in enumerate((-3, 0, 3)):
    R(f"B_fr{i}", 1.1, 0.8, (0.85, 0.65, 0.2), (X + fx, 2.15, 2.6), 0.03)
    R(f"B_fri{i}", 0.9, 0.6, [(0.3, 0.5, 0.35), (0.45, 0.55, 0.75), (0.6, 0.45, 0.3)][i], (X + fx, 2.13, 2.6), 0)
# avize
S("B_chc", [(0, 4.2), (0, 3.6)], 0.02, (0.85, 0.65, 0.2), (X, 1.6, 0))
R("B_chb", 1.2, 0.12, (0.85, 0.65, 0.2), (X, 1.6, 3.55), 0.02)
for k in range(5):
    fl = PL(f"B_chf{k}", [(-0.05, 0), (0.05, 0), (0, 0.16)], (1, 0.75, 0.2), (X - 0.5 + k * 0.25, 1.58, 3.62), 0.01)
    _wave_mod(fl, "scale", 1, 0.25, 7, k)
# masa
R("B_tab", 5.5, 0.85, (0.97, 0.97, 0.95), (X, 0.6, 0.43), 0.03)
R("B_tabt", 5.7, 0.08, (0.9, 0.9, 0.88), (X, 0.58, 0.88), 0.015)
for k in range(7):
    C(f"B_pl{k}", 0.16, (0.97, 0.97, 0.97), (X - 2.4 + k * 0.8, 0.5, 0.93), 1, 0.3, 0.02)
    R(f"B_gl{k}", 0.07, 0.2, (0.8, 0.92, 1), (X - 2.1 + k * 0.8, 0.52, 1.0), 0.012)
for k in range(4):
    R(f"B_cd{k}", 0.06, 0.35, (1, 0.98, 0.9), (X - 1.8 + k * 1.2, 0.55, 1.1), 0.012)
    fl = PL(f"B_cf{k}", [(-0.04, 0), (0.04, 0), (0, 0.13)], (1, 0.7, 0.15), (X - 1.8 + k * 1.2, 0.53, 1.28), 0.01)
    _wave_mod(fl, "scale", 1, 0.3, 6, k); _wave_mod(fl, "rotation_euler", 1, 0.12, 9, k)
# oyuncular masada alkışlıyor
bps = []
for i, (px, sk, hr) in enumerate(((-1.6, 0, 0), (-0.4, 2, 1), (0.8, 1, 3))):
    t = T_(f"B_p{i}", (X + px, 1.0, 0), "red", skin=sk, hair=hr, scale=0.95); bps.append(t)
    ex(t, "happy", 1, False); t.arms("hold", 1)
    f = 1183 + i * 2; k = 0
    while f < 1240:
        t.arms("hold" if k % 2 == 0 else "shrug", f); f += 4; k += 1
    ex(t, "greedy", 1186 + i * 3)
# Pickles sandalyede
R("B_chair", 0.7, 0.9, (0.45, 0.25, 0.12), (X + 1.9, 0.0, 0.95), 0.03)
R("B_seat", 0.9, 0.12, (0.4, 0.22, 0.1), (X + 1.9, -0.35, 0.44), 0.02)
for k, lx in enumerate((-0.38, 0.38)):
    R(f"B_cl{k}", 0.07, 0.44, (0.4, 0.22, 0.1), (X + 1.9 + lx, -0.36, 0.22), 0.015)
bDog = D_("B_dog", (X + 1.85, -0.45, 0.5), face=-1)
popin(bDog.bow, 1151, 1.0, 1); bDog.tongue(False, 1)
bDog.tilt(1153, -0.4); qmark("B_q", (X + 1.6, -0.7, 1.75), 1156, 0.38, f_off=1182)
bDog.untilt(1184); bDog.eyes("star", 1184); bDog.tongue(True, 1184); bDog.hop(1188, 0.2); bDog.hop(1210, 0.2)
confetti("B_conf", X, 1.8, 6, 1183, 1242, 70, seed=8, y=-0.9)

# ======================================================================
# SET H — Kahraman (X=210): b8
# ======================================================================
X = 210
R("H_bg", 30, 20, (0.1, 0.12, 0.3), (X, 6, 5))
rays("H_rays", (X, 5.9, 1.6), 9, 18, (0.2, 0.25, 0.55), 1, None, 0.008)
PL("H_spot", [(-0.4, 6), (0.4, 6), (1.6, 0), (-1.6, 0)], (0.95, 0.9, 0.6), (X, 2.5, 0), 0)
floor("H_floor", X - 10, X + 10, -5, 4, 10, 6, (0.15, 0.17, 0.35), (0.12, 0.14, 0.3))
R("H_pod", 1.6, 0.6, (0.97, 0.97, 0.95), (X, 0.1, 0.3), 0.035)
T("H_pod1", "1", (X, 0.05, 0.3), 0.4, (1, 0.8, 0.15))
hDog = D_("H_dog", (X, -0.1, 0.6), face=1)
hDog.tongue(True, 1); hDog.eyes("star", 1)
popin(hDog.bow, 1241, 1.0, 1); popin(hDog.medal, 1256, 1.0, 8)
hDog.pop_head(1257)
hDog.eyes("shut", 1300); hDog.tongue(False, 1300)
keys(hDog.head, "rotation_euler", [(1299, (0, 0, 0)), (1305, (0, -0.18, 0)), (1338, (0, -0.18, 0)), (1342, (0, 0, 0))])
hDog.eyes("dot", 1342); hDog.tongue(True, 1342); hDog.hop(1344, 0.3); hDog.hop(1362, 0.3)
ball = G2("H_ball", (X - 4.5, -0.9, 0.17))
gp(_ellipse("H_bl", 0.17, 1, 1, (0.98, 0.98, 0.98), 0.025), ball, 0, 0)
for k in range(5):
    a = k * 2 * math.pi / 5
    gp(_ellipse(f"H_bp{k}", 0.045, 1, 1, (0.08, 0.08, 0.08), 0), ball, math.cos(a) * 0.1, math.sin(a) * 0.1, 0.004)
gp(_ellipse("H_bpc", 0.05, 1, 1, (0.08, 0.08, 0.08), 0), ball, 0, 0, 0.004)
keys(ball, "location", [(1292, (X - 4.5, -0.9, 0.17)), (1338, (X + 4.5, -0.9, 0.17))])
for fc in _fcurves(ball):
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
keys(ball, "rotation_euler", [(1292, 0.0), (1338, -14.0)], index=1)
for fc in _fcurves(ball):
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'
sparkles("H_spk", (X, -0.2, 1.3), 1.6, 16, 1, None, seed=51, size=0.1)
t66 = T("H_1966", "1966", (X, -0.6, 2.25), 0.55, (1, 0.85, 0.15)); t66.scale = (0.001,) * 3; popin(t66, 1343, 1.0, 9)

# ======================================================================
# KAMERA ÇEKİMLERİ (34 çekim, ~1.4 sn'de bir kesme)
# ======================================================================
XM, XO, XS, XT, XB, XH = 0, 40, 80, 130, 170, 210
def sh(f0, f1, X, p0, p1, t0, t1=None):
    t1 = t1 or t0
    ad = lambda v: (v[0] + X, v[1], v[2])
    return (f0, f1, ad(p0), ad(p1), ad(t0), ad(t1))
SHOTS = [
    sh(1, 40, XM, (-0.3, -2.2, 1.5), (-0.45, -1.8, 1.45), (-0.45, 0, 1.35)),
    sh(41, 78, XM, (0.5, -4.3, 1.3), (0.1, -3.8, 1.35), (0.15, 0, 1.1), (0.1, 0, 1.15)),
    sh(79, 112, XM, (1.0, -2.6, 1.45), (0.8, -2.2, 1.35), (0.4, 0, 1.25)),
    sh(113, 140, XM, (-0.7, -1.8, 1.6), (-0.5, -1.45, 1.55), (-0.5, 0, 1.5)),
    sh(141, 180, XS, (15.4, -2.6, 0.8), (18.7, -2.6, 0.85), (15.4, 0, 0.6), (18.7, 0, 0.62)),
    sh(181, 216, XS, (16.4, -4.0, 1.3), (19.0, -3.6, 1.2), (16.6, 0, 1.0), (19.2, 0, 0.9)),
    sh(217, 262, XM, (-2.4, -1.7, 2.3), (-3.6, -0.95, 1.85), (-3.0, 2, 2.05), (-3.2, 2, 1.9)),
    sh(263, 305, XM, (3.5, -1.7, 2.25), (4.7, -1.5, 2.1), (4.15, 2, 2.1), (4.3, 2, 2.05)),
    sh(306, 345, XM, (6.4, -3.1, 1.6), (8.6, -3.0, 1.55), (6.8, 1, 1.35), (8.8, 1, 1.3)),
    sh(346, 390, XM, (1.3, -1.9, 1.5), (0.85, -1.55, 1.4), (0.6, 0.25, 1.25)),
    sh(391, 445, XM, (-0.2, -3.9, 1.4), (0.5, -3.4, 1.3), (0.3, 0, 1.1)),
    sh(446, 488, XO, (-0.3, -3.7, 1.5), (0.2, -3.2, 1.4), (0.0, 0.4, 1.05)),
    sh(489, 530, XO, (0.35, -1.25, 1.3), (0.25, -0.95, 1.22), (0.2, 0.2, 1.15)),
    sh(531, 576, XO, (-1.4, -4.1, 1.35), (1.4, -4.0, 1.3), (-1.0, 0, 1.0), (1.4, 0, 1.0)),
    sh(577, 600, XO, (1.0, -2.7, 1.5), (1.0, -2.25, 1.5), (1.0, 0, 1.3)),
    sh(601, 640, XS, (-1.0, -4.5, 2.4), (-1.0, -4.0, 2.7), (-1.0, 0, 2.6), (-1.0, 0, 2.85)),
    sh(641, 690, XS, (-2.4, -3.5, 1.15), (0.9, -3.5, 1.1), (-2.0, 0, 0.9), (1.3, 0, 0.9)),
    sh(691, 750, XS, (2.0, -2.1, 0.5), (6.3, -2.1, 0.55), (2.7, 0, 0.5), (6.9, 0, 0.55)),
    sh(751, 790, XS, (6.6, -3.5, 1.15), (7.3, -3.0, 1.0), (7.6, 0.4, 0.75)),
    sh(791, 822, XS, (7.85, -1.75, 0.78), (7.8, -1.5, 0.72), (7.75, 0.3, 0.65)),
    sh(823, 862, XS, (7.1, -2.9, 1.05), (7.5, -2.6, 0.95), (7.8, 0.2, 0.65)),
    sh(863, 915, XS, (7.85, -1.0, 0.55), (8.45, -0.8, 0.48), (8.15, 0.25, 0.22)),
    sh(916, 935, XS, (8.15, -0.95, 0.5), (8.15, -0.75, 0.45), (8.15, 0.25, 0.3)),
    sh(936, 961, XS, (7.3, -2.7, 1.0), (7.6, -2.35, 1.1), (7.8, 0.2, 0.9)),
    sh(962, 995, XO, (7.9, -3.7, 1.4), (8.3, -3.3, 1.35), (8.25, 0, 1.1)),
    sh(996, 1030, XO, (8.7, -1.7, 1.55), (8.6, -1.4, 1.5), (8.6, 0, 1.42)),
    sh(1031, 1080, XO, (8.8, -3.9, 1.3), (8.1, -3.4, 1.4), (8.3, 0, 1.2)),
    sh(1081, 1115, XT, (-2.0, -6.2, 2.2), (1.5, -6.0, 2.4), (0, 3, 2.1), (0.5, 3, 2.3)),
    sh(1116, 1150, XT, (0.4, -2.5, 0.6), (-0.2, -2.1, 0.7), (0, 0, 1.75)),
    sh(1151, 1182, XB, (1.5, -2.5, 1.3), (1.45, -2.2, 1.28), (1.45, 0, 1.2)),
    sh(1183, 1240, XB, (-0.8, -3.0, 1.35), (1.6, -3.0, 1.3), (-0.8, 0.6, 1.15), (1.7, 0.4, 1.0)),
    sh(1241, 1290, XH, (0, -3.7, 1.2), (0, -2.8, 1.1), (0, 0, 1.0)),
    sh(1291, 1340, XH, (-1.1, -2.7, 0.65), (1.1, -2.7, 0.65), (-0.6, 0, 0.6), (1.0, 0, 0.8)),
    sh(1341, 1386, XH, (0, -2.4, 1.2), (0, -4.7, 1.65), (0, 0, 1.0), (0, 0, 1.4)),
]
camera_shots(cam, SHOTS, shake=0.01)

# yumuşatma
objs = []
for t in ALL_TOONS: objs += [t.root, t.bb] + list(t.p.values())
for d in ALL_DOGS: objs += [d.root, d.bb, d.flip, d.head] + list(d.p.values())
smooth(objs)
for d in ALL_DOGS:
    for fc in _fcurves(d.root):
        if fc.data_path == "location":
            for k in fc.keyframe_points: k.interpolation = 'LINEAR'
sc.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=D + r"\pickles\ts2_pickles.blend")
result = {"objects": len(bpy.data.objects), "shots": len(SHOTS)}
