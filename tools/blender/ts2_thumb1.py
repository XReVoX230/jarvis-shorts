# Uzun video kapakları: 3 seçenek (X=0,60,120), 1920x1080
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"; END = 30
for f_ in ("ts2_story.py", "ts2_plus.py", "ts2_long.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())
def big(n, body, loc, size, rgb=(1, .85, .15)): return T(n, body, loc, size, rgb)
def bar(n, loc, pct, s=1.0, rgb=(.95, .2, .2)):
    g = EM(n, loc); g.scale = (s,) * 3; R(n + "_1", 2.9, .44, (.1, .1, .14), (0, 0, 0), .05, g); w = 2.7 * pct; R(n + "_2", w, .28, rgb, (-1.35 + w / 2, -.03, 0), 0, g); heart(n + "_h", (-1.62, -.06, 0), 2.1, parent=g); return g
# A: yarı genç yarı yaşlı kahraman, patlama, "STILL ALIVE"
X = 0
R("A_bg", 40, 24, (.95, .42, .16), (X, 5, 5)); rays("A_ry", (X + .9, 4.9, 1.2), 14, 16, (1, .6, .2), 1, None, 0)
b = bang("A_bn", (X + 1.05, 1.0, 1.15), 5, 2.9); a = me("A_h", (X + 1.05, 0, -.75), 1, "smug", cap_o, scale=1.55); a.arm("L", "down", 1); a.arm("R", "hold", 1); g_, p_ = grenade("A_g", (0, -.05, .12), 1.3, onhand("A_gh", a, "R")); tt = R("A_tt", .24, .09, (1, 1, 1), (0, 0, 0), .02); _bb(a, tt, (.04, -.056, H - .17))
big("A_t1", "HE COULDN'T", (X - 1.05, -.6, 2.15), .52, (1, 1, 1)); big("A_t2", "DIE", (X - 1.05, -.6, 1.45), 1.25); bar("A_b", (X - .95, -.6, .55), .26, .85)
# B: uçak düşüyor + kahraman sakin
X = 60
R("B_sk", 60, 30, (.36, .7, .95), (X, 14, 8)); [cloud(f"B_c{k}", (X - 5 + k * 3.4, 10, 2.6 + (k * 1.3) % 2.4), 1.3) for k in range(5)]; wave_strip("B_w1", X, 7, .3, (.16, .45, .66), .14); wave_strip("B_w2", X, .9, -.1, (.12, .36, .56), .14, 1.5)
hb, hp = bomber("B_b", (X - 1.3, 2.4, 2.3), 1.15); hb.rotation_euler[1] = .5; [smoke(f"B_s{k}", (X - 2.4 - k * .35, 2.5, 2.9 + k * .35), 6, 14, (0, 0, .05), 3, (.2, .2, .24), .3, 2.5) for k in range(4)]; bang("B_bn", (X - .5, 2.0, 1.9), 14, 1.2)
q = old("B_h", (X + 1.15, 0, -.6), 1, "smug", None, scale=1.5); q.arm("L", "down", 1); q.arm("R", "hips", 1)
big("B_t1", "AGE 60", (X - 1.25, -.6, .95), .72, (1, 1, 1)); big("B_t2", "CRASH #2", (X - 1.2, -.6, .3), .62, (1, .3, .22))
# C: yara listesi + can barı
X = 120
R("C_bg", 40, 24, (.3, .12, .42), (X, 5, 5)); rays("C_ry", (X - .9, 4.9, 1.2), 14, 16, (.42, .18, .56), 1, None, 0); soft("C_gl", 6, 6, (1, .6, .25), .7, (X - 1.1, 4, 1.2))
c = me("C_h", (X - 1.15, 0, -.7), 1, "smug", cap_o, scale=1.55); c.arm("L", "down", 1); c.arm("R", "up", 1)
for k, (tx, z) in enumerate((("EYE", 2.05), ("HAND", 1.42), ("BACK", .79))): big(f"C_t{k}", tx, (X + .95, -.6, z), .66, (1, 1, 1)); g = EM(f"C_x{k}", (X + 2.15, -.6, z)); [S(f"C_y{k}{j}", [(-.2, -.2 * j), (.2, .2 * j)], .075, (1, .18, .15), (0, 0, 0), g) for j in (-1, 1)]
bar("C_b", (X + 1.35, -.6, .12), .26, .78)
SHOTS = [sh(1, 10, 0, (0, -5.6, 1.35), (0, -5.6, 1.35), (0, 0, 1.3)), sh(11, 20, 60, (0, -5.6, 1.35), (0, -5.6, 1.35), (0, 0, 1.3)), sh(21, 30, 120, (0, -5.6, 1.35), (0, -5.6, 1.35), (0, 0, 1.2))]
finalize(SHOTS, D + r"\unkillable\thumb1.blend", shake=0.0)
for o in bpy.data.objects:      # B/C patlaması kendi karesinde görünsün
    pass
sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95; sc.render.use_file_extension = True; sc.render.resolution_percentage = 100; sc.eevee.taa_render_samples = 32; sc.render.use_motion_blur = False
for f, n in ((9, "kapak_A"), (19, "kapak_B"), (29, "kapak_C")): sc.frame_set(f); sc.render.filepath = D + "\\unkillable\\" + n; bpy.ops.render.render(write_still=True)
result = {"ok": 1}
