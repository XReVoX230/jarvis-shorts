# Profil fotoğrafı denemeleri (kare). Orijinal karakterler; gerçek kişi/kulüp benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"; END = 60; os.makedirs(D + r"\avatar", exist_ok=True)
for f_ in ("ts2_story.py", "ts2_plus.py", "ts2_football.py", "ts2_long.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())
for k_, c_ in dict(exp=(.86, .7, .42), kr=(.92, .2, .24), kk=(.98, .78, .18)).items(): OUTFITS[k_] = dict(shirt=c_, hat=None, hatc=None, belt=(.35, .22, .14) if k_ == "exp" else None)
BL = dict(rgb=(.98, .98, .98), patch=(.12, .12, .16))
def bg(n, X, a, b, k=16): R(n + "b", 40, 30, a, (X, 5, 5)); rays(n + "r", (X, 4.9, H), k, 16, b, 1, None, 0)
def qm(n, loc, s, rot=0, rgb=(1, .85, .2)): o = T(n, "?", loc, s, rgb); o.rotation_euler[1] = rot; return o
def ghost(n, loc, s=1.0):
    g = EM(n, loc); g.scale = (s,) * 3; pts = [(.3 * math.cos(a * math.pi / 12), .3 * math.sin(a * math.pi / 12)) for a in range(13)] + [(-.3, -.38), (-.18, -.28), (-.06, -.4), (.06, -.28), (.18, -.4), (.3, -.28)]
    PL(n + "b", pts, (.97, .97, 1), (0, 0, 0), .035, g); [C(f"{n}e{k}", .055, (.08, .07, .12), (k * .11, -.03, .06), .9, 1.25, 0, g) for k in (-1, 1)]; C(n + "m", .045, (.08, .07, .12), (0, -.03, -.1), 1, 1.3, 0, g); return g
SH = []
def shot(i, d=2.35, dz=.07): X = i * 60; SH.append(sh(1 + i * 10, 10 + i * 10, X, (0, -d, H + dz), (0, -d, H + dz), (0, 0, H + dz)))
# 1 Lorebyte: kaşif, şaşkın + soru işareti
bg("a", 0, (.36, .18, .62), (.44, .24, .74)); t = V2("a_h", (0, 0, 0), "exp", "coat", slouch, skin=0, hair=1); ex(t, "shock", 1, False); t.arms("hips", 1)
# 2 Lorebyte: kaşif + omzunun arkasından bakan hayalet
X = 60; bg("b", X, (.36, .18, .62), (.44, .24, .74)); t = V2("b_h", (X - .12, 0, -.02), "exp", "coat", slouch, skin=0, hair=1); ex(t, "shock", 1, False); t.arms("hips", 1); ghost("b_g", (X + .36, .5, H + .02), 1.0)
# 3 Lorebyte: göz bantlı kahraman
X = 120; bg("c", X, (.95, .36, .2), (1, .48, .28)); t = me("c_h", (X, 0, 0), 1, "smug", cap_o); t.arms("hips", 1)
# 4 Goal Lore: saç bantlı futbolcu, şaşkın
X = 180; bg("d", X, (.16, .62, .36), (.22, .72, .44)); t = V2("d_h", (X, 0, 0), "kr", None, None, skin=3, hair=0); hb = R("d_hb", .62, .075, (1, .82, .15), (0, 0, 0), .014); _bb(t, hb, (0, -.05, H + .19)); ex(t, "shock", 1, False); t.arms("hips", 1)
# 5 Goal Lore: yaşlı kaleci (kasket + bıyık)
X = 240; bg("e", X, (.12, .42, .8), (.18, .52, .92)); t = V2("e_h", (X, 0, 0), "kk", "knit", cap_o, skin=0, hair=1); mous(t); ex(t, "neutral", 1, False); t.arms("hips", 1)
# 6 Goal Lore: top kafasında, muzip
X = 300; bg("f", X, (.98, .72, .16), (1, .8, .32)); t = V2("f_h", (X, 0, -.12), "kr", None, None, skin=3, hair=0); hb = R("f_hb", .62, .075, (1, 1, 1), (0, 0, 0), .014); _bb(t, hb, (0, -.05, H + .19)); ex(t, "greedy", 1, False); t.arms("hips", 1); make_ball("f_b", (X, -.15, H + .33), .95, **BL)
for i in range(6): shot(i, (2.35, 2.5, 2.3, 2.2, 2.3, 2.6)[i], .07 if i != 5 else .1)
cam.data.lens = 76
finalize(SH, D + r"\avatar\avatar.blend", shake=0.0)
cam.data.lens = 76; sc.render.resolution_x = sc.render.resolution_y = 800; sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'PNG'; sc.render.use_file_extension = True; sc.render.resolution_percentage = 100; sc.eevee.taa_render_samples = 32; sc.render.use_motion_blur = False
for i in range(6): sc.frame_set(9 + i * 10); sc.render.filepath = D + rf"\avatar\a{i + 1}"; bpy.ops.render.render(write_still=True)
result = {"H": H}
