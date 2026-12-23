# UZUN: "What If You Were Born as the Soldier Who Couldn't Die?" BÖLÜM 1 (kare 1-1864)
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"; END = 1864
os.makedirs(D + r"\unkillable", exist_ok=True)
for f_ in ("ts2_story.py", "ts2_plus.py", "ts2_long.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())

def xs(n, loc, f, f1):
    g = EM(n, loc); [S(f"{n}{k}", [(-.1, -.1 * k), (.1, .1 * k)], .035, (.9, .15, .15), (0, 0, 0), g) for k in (-1, 1)]; return show(g, f, f1, 1, 4)
# ===== A: "gözünü, elini kaybedeceksin" (X=0) =====
X = 0
R("A_sk", 60, 30, (0.98, 0.62, 0.36), (X, 14, 8)); rays("A_ry", (X, 13.8, 1.5), 18, 16, (1, 0.72, 0.42), 1, None, 0.02)
for k in range(5): C(f"A_hl{k}", 3.2, ((0.5, 0.42, 0.3), (0.44, 0.37, 0.27))[k % 2], (X - 9 + k * 4.4, 9 - k % 2, -1.2), 1.3, .8, 0.05)
floor("A_fl", X - 16, X + 16, -9, 9, 1, 9, (0.6, 0.5, 0.34), (0.56, 0.46, 0.31))
a1 = hero("A_h", (X, 0, 0), "hero", "coat", hat=cap_o); ex(a1, "happy", 1, False); a1.arms("hips", 1); a1.arm("L", "wave2", 10)
patch(a1, 24); bang("A_b1", (X - .12, -.3, 1.42), 21, .7); ex(a1, "shock", 23); a1.arms("up", 25)
a1.hop(24, .25); nohand(a1, 41); bang("A_b2", (X - .38, -.3, 1.4), 38, .7); a1.hop(41, .3); ex(a1, "angry", 47); a1.arms("hips", 48)
stext("A_t1", "YOU", 3, 20, .5, y=.12, x=.3); stext("A_t2", "- 1 EYE", 25, 38, .42, (1, .35, .28), y=.12, x=.3); stext("A_t3", "- 1 HAND", 41, 53, .42, (1, .35, .28), y=.12, x=.3)
for k in range(4): smoke(f"A_sm{k}", (X - 5 + k * 3.4, 6, .3), 1 + k * 3, 60, (0.4, 0, 2.4), 6, (.4, .36, .36), .4)

# ===== B: iki uçak (X=60) =====
X = 60
R("B_sk", 60, 34, (0.45, 0.74, 0.96), (X, 14, 4))
for k in range(9): c = cloud(f"B_c{k}", (X - 8 + k * 2.3, 6 + k % 3, .2 + (k * 1.7) % 5), 1.0 + .2 * (k % 3)); linear(c, "location", 0, -0.09)
R("B_sea", 60, 6, (0.16, 0.42, 0.68), (X, 7, -3.6), 0); 
for j, (f0, f1, x0, z0, s_) in enumerate(((53, 75, -2.6, 3.0, 1.0), (70, 93, 1.0, 3.6, 1.2))):
    p_ = aeroplane(f"B_p{j}", (X + x0, 0, z0), s_, ((0.72, 0.6, 0.36), (0.45, 0.5, 0.4))[j]); keys(p_, "location", [(f0, X + x0), (f1, X + x0 + 3.0)], 0); keys(p_, "location", [(f0, z0), (f1, z0 - 3.4)], 2); p_.rotation_euler[1] = .55; _wave_mod(p_, "rotation_euler", 0, .12, 7)
    h_ = hero(f"B_h{j}", (0, 0, 0), "hero", "coat", p=True, hand=False, scale=.62); h_.root.parent = p_; h_.root.location = (.1, .03, -.28); ex(h_, "shock", 1, False); h_.arms("up", 1)
    for i in range(9): f = f0 + i * 2; q = C(f"B_sm{j}{i}", .17 + i * .012, (.3, .3, .34), (X + x0 + 3.0 * (f - f0) / (f1 - f0) - .9, .2, z0 - 3.4 * (f - f0) / (f1 - f0) + .75), 1, 1, 0); show(q, f, f + 20, 1.2, 6)
stext("B_t", "2 CRASHES", 62, 91, .42, (1, .4, .3), y=.21)

# ===== C: 60 yaşında, yine savaşa (X=120) =====
X = 120
R("C_sk", 60, 30, (0.62, 0.7, 0.8), (X, 14, 8)); [C(f"C_hl{k}", 3, ((0.45, 0.6, 0.42), (0.4, 0.54, 0.38))[k % 2], (X - 8 + k * 4, 9, -1.3), 1.4, .8, .05) for k in range(5)]
floor("C_fl", X - 16, X + 16, -9, 9, 1, 9, (0.5, 0.66, 0.42), (0.46, 0.61, 0.38)); R("C_rd", 32, 1.7, (0.8, 0.7, 0.52), (X, 0, .012)).rotation_euler = (math.radians(-90), 0, 0)
sign("C_s1", (X - 2.2, 1.2, 0), "HOME", (0.35, 0.62, 0.4), 1.3, .45, .26, right=-1); sign("C_s2", (X + 2.0, 1.2, 0), "WAR", (0.82, 0.28, 0.24), 1.3, .45, .28, right=1)
c1 = hero("C_h", (X - 1.7, 0, 0), "hero", "coat", hair=(0.72, 0.72, 0.75), m=False, p=True, hand=False, hat=cap_o); mous(c1, None, (.8, .8, .82)); ex(c1, "smug", 92, False); c1.walk(92, 140, 2.0, 0, 6); ex(c1, "happy", 118); c1.arm("R", "point", 142); ex(c1, "neutral", 157); c1.arms("shrug", 158)
stext("C_t", "AGE 60", 100, 134, .42, y=.25); qmark("C_q", (X + .85, -.1, 2.0), 157, .5)
_wave_mod(EM("C_dummy", (X, 0, 0)), "location", 2, .01, 30)

# ===== D: üç savaş (X=180) =====
X = 180
R("D_bg", 40, 24, (0.3, 0.26, 0.42), (X, 5, 5)); rays("D_ry", (X, 4.9, 1.2), 13, 16, (0.36, 0.31, 0.5), 1, None, .02); floor("D_fl", X - 14, X + 14, -9, 5, 14, 7, (0.4, 0.35, 0.52), (0.36, 0.31, 0.47))
d1 = hero("D_h", (X, 0, 0), "hero", "coat", hat=cap_o); ex(d1, "smug", 175, False); d1.arms("hips", 175)
for k, (x, z, yr, f) in enumerate(((-2.3, 1.0, "1899", 182), (0, 2.45, "1914", 192), (2.3, 1.0, "1939", 202))):
    g = EM(f"D_g{k}", (X + x, .6, z)); C(f"D_gb{k}", .52, (0.18, 0.18, 0.22), (0, 0, 0), 1, 1, .04, g); S(f"D_gf{k}", [(.3, .42), (.42, .62), (.56, .66)], .03, (.7, .55, .35), (0, .01, 0), g); fl = _star(f"D_gs{k}", .15, (1, .7, .15)); fl.parent = g; fl.location = (.58, -.01, .68); pulse(fl, .4, 5, k)
    T(f"D_gt{k}", yr, (0, -.04, 0), .3, (1, 1, 1), g, False); show(g, f); _wave_mod(g, "rotation_euler", 1, .1, 14, k)
    bang(f"D_bb{k}", (X + x * .6, .2, 1 + (z - 1) * .6), 206 + k * 6, 1.1); popout(g, 229 + k * 6, 1.0, 5); cross(f"D_x{k}", (X + x, .3, z), 230 + k * 6, .45, 264)
for f in (206, 212, 218): d1.hop(f, .12)
ex(d1, "shock", 206); ex(d1, "happy", 236); d1.arms("up", 246); stext("D_t1", "3 WARS. 0 WINS.", 240, 264, .4, (.5, 1, .55), y=.26, x=.32)
pd = EM("D_pd", (X + 1.6, .3, 0)); R("D_pd1", 1.1, .9, (.8, .75, .65), (0, 0, .45), .04, pd); R("D_pd2", 1.3, .14, (.9, .86, .76), (0, -.01, .95), .04, pd)
cl = PL("D_pd3", [(-.55, 0), (.55, 0), (.48, .3), (.3, .55), (0, .62), (-.32, .52), (-.5, .28)], (.72, .2, .26), (0, -.02, 1.03), .04, pd); reshade(cl, (.72, .2, .26), .6); _wave_mod(cl, "rotation_euler", 1, .05, 13); show(pd, 268); T("D_pdq", "?", (0, -.05, 1.3), .4, (1, .9, .3), pd)
sp_ = soft("D_sp", 3.2, 4.2, (1, .95, .65), .5, (X + 1.6, .6, 1.4)); show(sp_, 270)
ex(d1, "neutral", 268); d1.walk(270, 284, -.9, 0, 5); d1.arm("R", "point", 288); ex(d1, "shock", 298); d1.arms("up", 300); ex(d1, "neutral", 324); d1.arms("shrug", 326)
stext("D_t2", "???", 326, 362, .5, y=.22)

# ===== E: oyun başlıyor, can barı (X=240) =====
X = 240
R("E_bg", 40, 24, (0.2, 0.45, 0.68), (X, 5, 5)); rays("E_ry", (X, 4.9, 1.2), 13, 14, (0.25, 0.52, 0.76), 1, None, -.025); floor("E_fl", X - 14, X + 14, -9, 5, 14, 7, (0.28, 0.55, 0.78), (0.24, 0.5, 0.72))
ba = EM("E_ba", (X, .3, .55)); b_ = V2("E_b", (0, 0, 0), "kid", None, skin=0, hair=0, scale=.62); b_.root.parent = ba; b_.root.location = (0, .02, -.42); ex(b_, "happy", 367, False)
cr_ = PL("E_cr", [(-.75, .3), (.75, .3), (.6, -.3), (-.6, -.3)], (.8, .58, .36), (0, -.12, -.12), .04, ba); reshade(cr_, (.8, .58, .36), .7); S("E_rk", [(-.7, -.42), (-.35, -.52), (.35, -.52), (.7, -.42)], .05, (.55, .37, .22), (0, -.1, 0), ba); _wave_mod(ba, "rotation_euler", 1, .12, 28)
b_.wave("R", 372, 480, 7); 
hb = EM("E_hb", (X, .2, 2.25)); R("E_hb1", 2.9, .42, (.12, .12, .16), (.2, 0, 0), .05, hb); fl_ = R("E_hb2", 2.7, .26, (.3, .9, .4), (.2, -.03, 0), 0, hb); hh = heart("E_hh", (-1.45, -.06, 0), 1.6, parent=hb); show(hb, 405); pulse(hh, .12, 15)
confetti("E_cf", X, 3.4, 5, 380, 470, 40, 3); ex(b_, "shock", 425); ex(b_, "happy", 450)
stext("E_t2", "100%", 432, 480, .3, (.5, 1, .55), y=.05)

# ===== F: Brüksel 1880 (X=300) =====
X = 300
R("F_sk", 60, 30, (0.62, 0.84, 0.98), (X, 14, 8)); r = random.Random(3)
for k in range(9):
    x = X - 8.2 + k * 2.05; c_ = ((0.9, 0.62, 0.42), (0.86, 0.78, 0.6), (0.72, 0.42, 0.36), (0.8, 0.7, 0.72))[k % 4]; h_ = 3.2 + (k % 3) * .4
    o = PL(f"F_h{k}", [(-1, 0), (1, 0), (1, h_), (.7, h_), (.7, h_ + .35), (.4, h_ + .35), (.4, h_ + .7), (.15, h_ + .7), (.15, h_ + 1), (-.15, h_ + 1), (-.15, h_ + .7), (-.4, h_ + .7), (-.4, h_ + .35), (-.7, h_ + .35), (-.7, h_), (-1, h_)], c_, (x, 6, 0), .04); reshade(o, c_, .8)
    for i in (-.45, .45):
        for j in range(2): R(f"F_w{k}{i}{j}", .42, .62, (.4, .55, .68), (x + i, 5.9, 1.6 + j * 1.05), .04)
    R(f"F_d{k}", .5, .95, (.35, .24, .2), (x, 5.9, .48), .03)
for k in range(3): c = cloud(f"F_c{k}", (X - 5 + k * 5, 12, 6.4 + k % 2 * .6), 1.1); linear(c, "location", 0, .012)
floor("F_fl", X - 16, X + 16, -9, 6, 22, 11, (0.66, 0.63, 0.6), (0.61, 0.58, 0.55))
pr_ = EM("F_pr", (X - .1, .1, .62)); fb = V2("F_b", (0, 0, 0), "kid", None, skin=0, hair=0, scale=.6); fb.root.parent = pr_; fb.root.location = (0, .03, -.3); ex(fb, "happy", 491, False)
o = PL("F_pr1", [(-.6, .2), (.6, .2), (.45, -.25), (-.4, -.25)], (.25, .3, .5), (0, -.1, 0), .04, pr_); reshade(o, (.25, .3, .5), .7); S("F_pr2", [(.55, .15), (.95, .5)], .035, (.3, .3, .32), (0, -.09, 0), pr_)
for x in (-.32, .34): w_ = C(f"F_wh{x}", .2, (.2, .2, .23), (x, -.12, -.42), 1, 1, .02, pr_); C(f"F_wi{x}", .1, (.8, .8, .8), (0, 0, .006), 1, 1, 0, w_).rotation_euler = (0, 0, 0)
_wave_mod(pr_, "location", 2, .03, 8); fb.wave("L", 495, 735, 8)
fd = V2("F_dad", (X + 1.15, .15, 0), "dad", "coat", tophat, skin=0, hair=0); mous(fd); ex(fd, "smug", 491, False); fd.arms("hips", 491)
np_ = EM("F_np", (X - .1, -.5, 1.75)); R("F_np1", 2.9, .5, (1, .97, .86), (0, 0, 0), .035, np_); T("F_np2", "ADRIAN CARTON DE WIART", (0, -.03, 0), .185, (.2, .2, .3), np_, False); show(np_, 610, 662)
for k in range(18): c = C(f"F_co{k}", .1, (1, .8, .2), (0, 0, 0), 1, 1, .02); f = 672 + k * 2; x = X + r.uniform(-1.8, 2.0); keys(c, "location", [(f, (x, r.uniform(-.4, .8), 3.2)), (f + 17, (x, r.uniform(-.4, .8), .1))]); show(c, f, f + 30, 1, 2)
ex(fd, "greedy", 678); fd.arms("up", 682); ex(fd, "smug", 706); fd.arm("L", "hips", 708); fd.arm("R", "up", 710)
gv = EM("F_gv", (.42, -.06, 1.5), fd.bb); R("F_gv1", .07, .5, (.5, .3, .18), (0, 0, 0), .02, gv); R("F_gv2", .4, .2, (.6, .36, .2), (0, -.01, .3), .03, gv); show(gv, 708); [(setattr(gv, "rotation_euler", (0, a, 0)), gv.keyframe_insert("rotation_euler", index=1, frame=f)) for f, a in ((716, -.3), (725, .7), (729, .1), (737, .1))]
stext("F_t1", "BRUSSELS, 1880", 510, 584, .4, y=.2, x=-.28); stext("F_t2", "LAWYER", 722, 746, .4, y=.12, x=-.3)

# ===== G: babanın planı (X=360) =====
X = 360
R("G_wl", 40, 16, (0.42, 0.52, 0.46), (X, 5, 5)); floor("G_fl", X - 12, X + 12, -9, 5, 12, 7, (0.6, 0.42, 0.3), (0.55, 0.38, 0.27)); R("G_bs", 12, .3, (.5, .34, .24), (X, 4.9, .15), .03)
bd = R("G_bd", 4.6, 2.2, (0.16, 0.3, 0.26), (X + .5, 3, 1.75), .1)
S("G_ln", [(X - 1.2, 1.35), (X + .4, 1.9), (X + 2.0, 1.6)], .03, (.95, .95, .9), (0, 2.9, 0))
for k, (x, z, tx, f, c_) in enumerate(((-1.1, 1.35, "SCHOOL", 787, (.95, .8, .35)), (.45, 1.9, "OXFORD", 825, (.5, .75, .95)), (2.0, 1.6, "LAW", 849, (.95, .55, .45)))):
    g = EM(f"G_g{k}", (X + x, 2.8, z)); C(f"G_c{k}", .18, c_, (0, 0, 0), 1, 1, .03, g); T(f"G_t{k}", tx, (0, -.03, .42), .26, (1, 1, 1), g, False); show(g, f)
gd = V2("G_dad", (X - 1.75, .4, 0), "dad", "coat", tophat, skin=0, hair=0); mous(gd); ex(gd, "happy", 747, False); gd.arm("L", "hips", 747); gd.arm("R", "point", 750)
for f in (784, 822, 846): gd.arm("R", "up", f - 4); gd.arm("R", "point", f + 4); gd.hop(f, .1)
gk = V2("G_k", (X + 1.5, .1, 0), "kid", None, skin=0, hair=0, scale=.8); ex(gk, "neutral", 747, False); gk.arms("hold", 747); ex(gk, "sad", 822); ex(gk, "angry", 858); gk.arms("hips", 860); ex(gk, "sad", 884); gk.arms("shrug", 888)
for k in range(3): z_ = T(f"G_z{k}", "z", (X + 1.9, -.1, 1.4), .22 + k * .07, (1, 1, 1)); f = 862 + k * 13; keys(z_, "location", [(f, (X + 1.8, -.1, 1.35)), (f + 28, (X + 2.2 + k * .1, -.1, 2.1))]); show(z_, f, f + 26)
for k in range(5):
    pp = PL(f"G_pp{k}", [(-.28, 0), (.32, .06), (-.2, .2), (-.12, .06)], (.98, .97, .92), (X, 2.2, 1), .02); f = 740 + k * 34; d_ = 1 if k % 2 else -1
    keys(pp, "location", [(f, (X - d_ * 4.5, 1.6, 1.2 + k % 3 * .5)), (f + 26, (X, 1.6, 2.5 - k % 2 * .4)), (f + 54, (X + d_ * 4.8, 1.6, 1.0))]); pp.scale = (d_, 1, 1)
stext("G_x", "BORING", 891, 915, .46, (1, .4, .3), y=-.05, x=-.28)

# ===== H: Oxford → gazete (X=420) =====
X = 420
R("H_wl", 40, 16, (0.5, 0.36, 0.28), (X, 5, 5)); floor("H_fl", X - 12, X + 12, -9, 5, 12, 7, (0.46, 0.32, 0.24), (0.42, 0.29, 0.21)); r = random.Random(9)
for k in range(3):
    for j in range(3):
        R(f"H_sh{k}{j}", 2.3, .08, (.34, .22, .15), (X - 3.2 + k * 3.2, 4.6, .9 + j * .85), .02)
        for i in range(8): h_ = r.uniform(.42, .66); R(f"H_bk{k}{j}{i}", .2, h_, ((.75, .3, .25), (.3, .5, .4), (.3, .4, .65), (.85, .7, .4))[r.randrange(4)], (X - 4.1 + k * 3.2 + i * .25, 4.55, .95 + j * .85 + h_ / 2), .02)
hh_ = hero("H_h", (X, .5, 0), "stu", "coat", m=False); ex(hh_, "sad", 923, False); hh_.arms("hold", 923); _wave_mod(hh_.bb, "location", 2, .02, 24)
R("H_dk", 2.3, .14, (.62, .42, .26), (X, .1, .78), .035); R("H_dk2", 2.1, .7, (.52, .34, .21), (X, .14, .36), .03)
for k in range(5): o = R(f"H_st{k}", .62 - k * .03, .13, ((.75, .3, .25), (.3, .5, .4), (.85, .7, .4))[k % 3], (X - .85 + (k % 2) * .05, .0, .92 + k * .14), .02); _wave_mod(o, "location", 0, .025, 13, k)
fly_ = C("H_cl", .4, (.98, .95, .86), (X + 2.0, 3.5, 2.5), 1, 1, .05); h1_ = S("H_ch", [(0, 0), (0, .3)], .03, (.15, .15, .2), (X + 2.0, 3.45, 2.5)); spin(h1_, .5)
nw = EM("H_nw", (X + .3, -.35, 3.4)); R("H_nw1", 1.5, 1.0, (.96, .94, .88), (0, 0, 0), .03, nw); T("H_nw2", "WAR!", (0, -.03, .22), .42, (.8, .15, .12), nw, False); T("H_nw3", "SOUTH AFRICA, 1899", (0, -.03, -.08), .12, (.2, .2, .25), nw, False); [R(f"H_nl{k}", 1.2, .035, (.6, .6, .62), (0, -.03, -.24 - k * .08), 0, nw) for k in range(3)]
keys(nw, "location", [(962, (X + .3, -.35, 3.6)), (982, (X + 1.45, -.35, 1.5))]); [(setattr(nw, "rotation_euler", (0, a, 0)), nw.keyframe_insert("rotation_euler", index=1, frame=f)) for f, a in ((962, -3), (982, .1))]; _wave_mod(nw, "location", 0, .03, 12); show(nw, 962)
hh_.hop(984, .3); ex(hh_, "shock", 984); hh_.arms("up", 986); ex(hh_, "happy", 1036); hh_.arm("L", "hips", 1040)
for f in range(1040, 1094, 12): hh_.hop(f, .15)
ex(hh_, "greedy", 1096); hh_.walk(1100, 1124, 3.6, 0, 4); stext("H_t1", "ONE YEAR", 938, 962, .4, y=.24); stext("H_t2", "I'M IN!", 1100, 1126, .46, (.5, 1, .55), y=-.02, x=-.3)

# ===== I: asker yazılma (X=480) =====
X = 480
R("I_wl", 40, 16, (0.68, 0.6, 0.46), (X, 5, 5)); floor("I_fl", X - 12, X + 12, -9, 5, 12, 7, (0.52, 0.46, 0.38), (0.48, 0.42, 0.35)); R("I_bn", 3.6, .62, (.72, .2, .2), (X + .7, 4.5, 3.1), .04); T("I_bt", "JOIN THE ARMY", (X + .7, 4.4, 3.1), .34, (1, .95, .8))
io = V2("I_o", (X + 1.35, .7, 0), "offc", "coat", cap_o, skin=0, hair=1); mous(io, None, (.5, .31, .17)); ex(io, "neutral", 1128, False); io.arms("hold", 1128); R("I_dk", 1.9, .14, (.55, .38, .24), (X + 1.35, .2, .78), .035); R("I_dk2", 1.7, .7, (.46, .31, .19), (X + 1.35, .24, .36), .03)
i1 = hero("I_h", (X - 2.6, .2, 0), "stu", "coat", m=False); ex(i1, "happy", 1126, False); i1.walk(1126, 1148, 2.1, 0, 5); i1.arms("hips", 1150)
ls = paper("I_ls", (X - 2.05, .6, 1.55), 1.7, 1.5); show(ls, 1160, 1266)
for k, (tx, f) in enumerate((("TOO YOUNG", 1174), ("NOT BRITISH", 1194), ("DAD SAYS NO", 1240))):
    t_ = T(f"I_l{k}", tx, (.12, -.03, .42 - k * .42), .18, (.2, .2, .28), ls, False); show(t_, f); q = xs(f"I_x{k}", (X - 2.72, .55, 1.97 - k * .42), f + 6, 1266); io.arm("R", "point", f); io.arm("R", "hold", f + 10)
ex(io, "angry", 1176); ex(i1, "sad", 1180); ex(i1, "shock", 1240); ex(i1, "smug", 1270); i1.arms("hips", 1270); i1.arm("R", "up", 1288); mous(i1, 1294); i1.arm("R", "hips", 1300); sparkles("I_sp", (X - .4, -.1, 1.3), .5, 10, 1294, 1330)
fm = paper("I_fm", (X - 2.05, .6, 1.6), 1.9, 1.3); show(fm, 1284, 1408); T("I_f0", "ARMY FORM", (0, -.03, .45), .17, (.7, .2, .2), fm, False)
for tx, z, f in (("NAME: CARTON", .12, 1296), ("AGE: 25", -.22, 1350)): t_ = T(f"I_f{f}", tx, (0, -.03, z), .2, (.2, .2, .28), fm, False); show(t_, f)
ex(io, "neutral", 1300); ex(io, "shock", 1356); ex(io, "happy", 1384); io.arm("R", "up", 1386); io.arm("R", "point", 1391)
sm_ = T("I_ok", "OK!", (.55, -.06, -.35), .36, (.2, .75, .35), fm); sm_.rotation_euler[1] = -.25; show(sm_, 1390, None, 1, 3); i1.arms("up", 1394); i1.hop(1394, .3)
for k in range(5):      # arkada sıra bekleyenler + bayraklar
    q = V2(f"I_q{k}", (X - 3.9 + k * .85, 2.4, 0), ("pj", "kid", "dad", "sol", "stu")[k], None, (slouch, None, tophat, None, cap_o)[k], skin=k % 3, hair=k % 4); ex(q, ("happy", "neutral", "smug", "happy", "neutral")[k], 1120, False)
    for f in range(1128 + k * 5, 1405, 22): q.hop(f, .13)
    for f in range(1140 + k * 11, 1400, 44): q.arm("LR"[k % 2], "wave2", f); q.arm("LR"[k % 2], "hips", f + 14)
for sx in (-1, 1):
    fg = EM(f"I_fg{sx}", (X + .7 + sx * 2.5, 4.2, 3.4)); PL(f"I_fp{sx}", [(0, 0), (sx * 1.1, .05), (sx * .85, -.3), (sx * 1.1, -.65), (0, -.6)], (.2, .35, .62), (0, 0, 0), .035, fg); _wave_mod(fg, "rotation_euler", 1, .16, 17)

# ===== J: Güney Afrika (X=540) =====
X = 540
R("J_sk", 60, 30, (0.99, 0.76, 0.4), (X, 14, 8)); C("J_sn", 1.3, (1, .95, .65), (X - 3, 13.4, 4.6), 1, 1, 0)
for k in range(5): PL(f"J_mt{k}", [(-3, 0), (3, 0), (1.6, 1.9 + k % 2 * .5), (-1.4, 1.9 + k % 2 * .5)], ((.72, .46, .32), (.66, .42, .3))[k % 2], (X - 10 + k * 5, 10 + k % 2, 0), .05)
floor("J_fl", X - 16, X + 16, -9, 10, 1, 9, (0.86, 0.68, 0.4), (0.82, 0.64, 0.37)); r = random.Random(4)
for k in range(12): x = X + r.uniform(-7, 7); y = r.uniform(1.8, 7); [S(f"J_g{k}{i}", [(0, 0), (i * .1, .4)], .02, (.6, .55, .25), (x, y, 0)) for i in (-1, 0, 1)]
for k in range(3):
    s_ = V2(f"J_s{k}", (X - 4.6 + k * 1.5, 1.6 + k * .5, 0), "sol", "coat", slouch, skin=0, hair=k); ex(s_, "neutral", 1405, False); s_.walk(1405, 1540, 4.2, 0, 7)
j1 = hero("J_h", (X - 2.4, 0, 0), "khaki", "coat", m=True, hat=slouch); ex(j1, "happy", 1405, False); j1.walk(1408, 1470, 2.4, 0, 6); bang("J_b", (X + .15, -.3, .85), 1480, 1.1); ex(j1, "shock", 1481); j1.arms("up", 1482)
[(setattr(j1.root, "rotation_euler", (0, a, 0)), j1.root.keyframe_insert("rotation_euler", index=1, frame=f)) for f, a in ((1482, 0), (1498, -math.pi / 2))]; [(j1.root.location.__setitem__(2, z), j1.root.keyframe_insert("location", index=2, frame=f)) for f, z in ((1482, 0), (1489, .8), (1498, .42))]
lie(j1); ex(j1, "sad", 1505); [show(o_, 1500, 1552) or None for o_ in []]
for k in range(4): st = _star(f"J_st{k}", .12, (1, .85, .2)); a = k * math.pi / 2; keys(st, "location", [(1502 + i * 6, (X - 1.3 + .45 * math.cos(a + i * .8), -.1, .85 + .14 * math.sin(a + i * .8))) for i in range(9)]); show(st, 1502, 1550)
stext("J_t1", "FIRST FIGHT", 1441, 1474, .4, y=.25); stext("J_t2", "GAME OVER?", 1528, 1553, .5, (1, .3, .25), y=.25); smoke("J_sm", (X + 3.4, 3, .3), 1412, 1540, (0, 0, 2.0), 12, (.5, .42, .36), .3)

# ===== K: ev, öfkeli baba (X=600) =====
X = 600
R("K_wl", 40, 16, (0.55, 0.66, 0.74), (X, 5, 5)); floor("K_fl", X - 12, X + 12, -9, 5, 12, 7, (0.62, 0.45, 0.32), (0.57, 0.41, 0.29)); R("K_wn", 1.7, 1.7, (.7, .88, .98), (X + .3, 4.7, 2.7), .08); S("K_wm", [(0, -.85), (0, .85)], .06, (.9, .88, .82), (X + .3, 4.6, 2.7)); R("K_pc", .9, .7, (.85, .7, .4), (X - 2.6, 4.7, 2.7), .05)
R("K_b1", 2.5, .36, (.95, .95, .98), (X - 1.4, .5, .52), .04); R("K_b2", .16, 1.4, (.5, .34, .22), (X - 2.7, .55, .7), .03); R("K_b3", .14, .8, (.5, .34, .22), (X - .1, .45, .4), .03)
k1 = hero("K_h", (X - 1.9, .4, .28), "pj", None, m=True); ex(k1, "sad", 1562, False); bl = R("K_bl", 1.9, .72, (.45, .62, .85), (X - 1.15, .2, .66), .04); reshade(bl, (.45, .62, .85), .75)
R("K_bd", .5, .12, (1, 1, 1), (0, 0, 0), .015).parent = k1.bb; o = bpy.data.objects["K_bd"]; o.location = (0, -.05, H + .24); o.rotation_euler[1] = .15
kd = V2("K_dad", (X + 3.6, 0, 0), "dad", "coat", tophat, skin=0, hair=0); mous(kd); ex(kd, "shock", 1575, False); kd.walk(1578, 1600, -2.3, 0, 5); kd.arms("up", 1612); ex(kd, "shock", 1602); ex(kd, "angry", 1622)
rd = C("K_rd", .33, (.95, .2, .15), (0, -.0245, H), 1, 1, 0); rd.parent = kd.bb; rd.data.materials.clear(); rd.data.materials.append(softmat("SF_rage", (1, .12, .08), .6)); show(rd, 1640, 1690, 1.3)
for f in range(1622, 1676, 7): kd.hop(f, .12); kd.arm("R", "point" if f % 2 else "up", f)
for sx in (-1, 1): smoke(f"K_st{sx}", (X + 1.3 + sx * .4, -.05, 1.55), 1640, 1676, (sx * .8, 0, .5), 8, (.95, .95, .97), .11, -.05)
ex(k1, "shock", 1625); ex(k1, "sad", 1660); ex(kd, "neutral", 1682); kd.arms("hips", 1684); ex(kd, "sad", 1700); kd.arms("shrug", 1714); ex(k1, "happy", 1742); k1.arms("up", 1744); kd.arm("L", "point", 1758); ex(kd, "neutral", 1760)
for sx in (-1, 1): cu_ = PL(f"K_cu{sx}", [(-.25, 1.0), (.25, 1.0), (.32, -1.0), (-.32, -1.0)], (.85, .4, .36), (X + .3 + sx * .95, 4.4, 2.7), .03); _wave_mod(cu_, "rotation_euler", 1, .1, 26, sx)
for k in range(8): b_ = S(f"K_bi{k}", [(-.12, .06), (0, 0), (.12, .06)], .02, (.2, .25, .35), (X - .4, 4.65, 2.6)); f = 1562 + k * 36; keys(b_, "location", [(f, (X - .5, 4.65, 2.4 + k % 3 * .2)), (f + 40, (X + 1.1, 4.65, 2.8 + k % 2 * .3))]); show(b_, f, f + 38)
stext("K_t1", "FURIOUS", 1640, 1672, .46, (1, .3, .25), y=.1, x=-.3); stext("K_t2", "FINE.", 1737, 1772, .5, (1, 1, 1), y=.24)
rc = EM("K_rc", (X - .15, -.5, 1.95)); R("K_rc1", 1.25, 1.9, (.99, .98, .94), (0, 0, -.55), .03, rc); T("K_rc0", "BILL FOR ONE \"YES\"", (0, -.03, .24), .1, (.3, .3, .35), rc, False); show(rc, 1792)
for k, (tx, f) in enumerate((("1 EYE", 1800), ("1 HAND", 1808), ("2 PLANES", 1816), ("1 BACK", 1824), ("...", 1832))): t_ = T(f"K_r{k}", tx, (0, -.03, -.02 - k * .28), .19, (.8, .2, .18), rc, False); show(t_, f)
_wave_mod(rc, "rotation_euler", 1, .04, 22); ex(kd, "shock", 1812)
for f in range(1746, 1860, 13): k1.hop(f, .08)

# ===== T: oyun açılış ekranı (X=660) =====
X = 660
t1 = hero("T_h", (X, 0, 0), "hero", "coat", p=True, hand=False, hat=cap_o); ex(t1, "smug", 360, False); t1.arms("hips", 360); ex(t1, "happy", 393); t1.arm("R", "up", 394); t1.hop(393, .25)
title_screen(X, 367, 404, 393, "THE SOLDIER WHO", "COULDN'T DIE", t1)
for k, x in enumerate((-2.3, -1.75, 1.75, 2.3)): q = heart(f"T_he{k}", (X + x, .3, .9), 1.1); pulse(q, .15, 12, k)

SHOTS = [
    sh(1, 25, 0, (0, -2.9, 1.25), (0, -3.4, 1.3), (0, 0, 1.2)), sh(26, 52, 0, (.7, -4.2, 1.2), (-.2, -3.4, 1.4), (0, 0, 1.15)),
    sh(53, 91, 60, (-.8, -5.4, 1.0), (.6, -5.0, 1.0), (-.3, 0, 1.5), (1.6, 0, 1.0)),
    sh(92, 156, 120, (-1.4, -4.8, 1.2), (.9, -4.6, 1.4), (-1.0, 0, 1.15), (.4, 0, 1.2)), sh(157, 174, 120, (.6, -3.6, 1.3), (.5, -2.9, 1.4), (.4, 0, 1.4)),
    sh(175, 227, 180, (-.8, -7.0, 1.2), (.7, -6.4, 1.6), (0, .3, 1.5)), sh(228, 264, 180, (1.0, -7.2, 1.4), (.2, -6.6, 1.6), (0, .3, 1.5)), sh(265, 366, 180, (-.9, -5.4, 1.3), (1.1, -4.4, 1.5), (.3, .2, 1.1), (.5, .2, 1.15)),
    sh(367, 404, 660, (.3, -5.6, 1.1), (0, -4.7, 1.2), (0, .2, 1.45)), sh(405, 490, 240, (-1.0, -5.0, 1.2), (.4, -4.4, 1.6), (0, .2, 1.35)),
    sh(491, 588, 300, (-2.2, -6.6, 1.6), (.4, -5.2, 1.3), (.2, .4, 1.6), (.3, .2, 1.2)), sh(589, 664, 300, (.8, -4.2, 1.1), (-.5, -3.8, 1.3), (0, .1, 1.1)), sh(665, 746, 300, (-1.0, -5.2, 1.2), (.9, -4.4, 1.4), (.4, .1, 1.15), (.7, .1, 1.2)),
    sh(747, 815, 360, (-1.6, -5.4, 1.3), (.2, -5.0, 1.6), (-.6, .8, 1.35), (0, .8, 1.4)), sh(816, 862, 360, (1.0, -5.4, 1.5), (-.3, -5.0, 1.6), (.2, .8, 1.4)), sh(863, 922, 360, (.6, -4.4, 1.0), (1.5, -3.6, 1.2), (1.0, .2, 1.05), (1.4, .2, 1.05)),
    sh(923, 965, 420, (-1.0, -4.6, 1.4), (.2, -4.0, 1.4), (0, .4, 1.25)), sh(966, 1036, 420, (1.2, -4.8, 1.2), (.3, -4.0, 1.5), (.3, .3, 1.35)), sh(1037, 1127, 420, (-.8, -4.4, 1.2), (1.0, -5.0, 1.4), (.3, .3, 1.25), (1.0, .3, 1.25)),
    sh(1128, 1170, 480, (-1.6, -5.6, 1.2), (0, -5.4, 1.5), (-.4, .4, 1.3)), sh(1171, 1269, 480, (.4, -5.0, 1.3), (-.8, -4.8, 1.5), (-.6, .4, 1.3)), sh(1270, 1350, 480, (.3, -4.0, 1.2), (-.7, -3.9, 1.4), (-.8, .3, 1.35)), sh(1351, 1411, 480, (-1.2, -5.2, 1.3), (.5, -5.0, 1.5), (-.4, .4, 1.3)),
    sh(1412, 1474, 540, (-1.8, -5.4, .9), (.8, -5.0, 1.4), (-1.4, .4, 1.2), (.1, .4, 1.25)), sh(1475, 1561, 540, (.9, -4.6, 1.1), (-.3, -4.0, 1.2), (0, .1, 1.0), (-.6, .1, .95)),
    sh(1562, 1621, 600, (-1.4, -5.2, 1.3), (.3, -5.0, 1.5), (-.6, .3, 1.25), (0, .3, 1.3)), sh(1622, 1677, 600, (1.8, -4.2, 1.0), (.9, -3.4, 1.3), (.9, .1, 1.3)), sh(1678, 1775, 600, (-1.0, -5.0, 1.2), (.5, -4.4, 1.5), (-.2, .2, 1.25)), sh(1776, END, 600, (.8, -4.6, 1.3), (0, -3.9, 1.5), (.1, 0, 1.4)),
]
SHOTS = amp_shots(split_wide(SHOTS, 62), 1.25, 1.35)
finalize(SHOTS, D + r"\unkillable\uk1.blend", shake=0.01)
ncull = cull(SHOTS); bpy.ops.wm.save_as_mainfile(filepath=D + r"\unkillable\uk1.blend")
result = {"cull": ncull, "objects": len(bpy.data.objects), "shots": len(SHOTS)}
