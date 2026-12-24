# Kanal bannerları 2560x1440 (telefonda görünen orta alan 1546x423). Orijinal karakterler; gerçek kişi/kulüp benzerliği yok.
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"; END = 60; os.makedirs(D + r"\avatar", exist_ok=True)
for f_ in ("ts2_story.py", "ts2_plus.py", "ts2_football.py", "ts2_long.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())
for k_, c_ in dict(exp=(.86, .7, .42), kr=(.92, .2, .24), kk=(.98, .78, .18)).items(): OUTFITS[k_] = dict(shirt=c_, hat=None, hatc=None, belt=(.35, .22, .14) if k_ == "exp" else None)
BL = dict(rgb=(.98, .98, .98), patch=(.12, .12, .16))
def ghost(n, loc, s=1.0):
    g = EM(n, loc); g.scale = (s,) * 3; pts = [(.3 * math.cos(a * math.pi / 12), .3 * math.sin(a * math.pi / 12)) for a in range(13)] + [(-.3, -.38), (-.18, -.28), (-.06, -.4), (.06, -.28), (.18, -.4), (.3, -.28)]
    PL(n + "b", pts, (.97, .97, 1), (0, 0, 0), .035, g); [C(f"{n}e{k}", .055, (.08, .07, .12), (k * .11, -.03, .06), .9, 1.25, 0, g) for k in (-1, 1)]; C(n + "m", .045, (.08, .07, .12), (0, -.03, -.1), 1, 1.3, 0, g); return g

sc.render.resolution_x = 2560; sc.render.resolution_y = 1440; B = -.93      # zemin
def bigt(n, body, x, z, size, rgb=(1, 1, 1)): return T(n, body, (x, -.5, z), size, rgb)
def person(n, x, out, kit, hat, face, L="hips", R_="hips", y=0, s=.86, **kw):
    t = V2(n, (x, y, B), out, kit, hat, scale=s, **kw); ex(t, face, 1, False); t.arm("L", L, 1); t.arm("R", R_, 1); return t
# ---- Lorebyte (X=0)
X = 0
R("a_bg", 60, 40, (.3, .14, .55), (X, 9, 0)); rays("a_ry", (X, 8.9, .1), 22, 20, (.36, .19, .64), 1, None, 0); R("a_gr", 60, 12, (.17, .08, .32), (X, 4, B - 6.02), .04)
[C(f"a_s{k}", .03 + .02 * (k % 3), (1, .9, .5), (X - 7 + (k * 2.39) % 14, 8, 1.3 + (k * .77) % 3.0), 1, 1, 0) for k in range(26)]
bigt("a_t", "LOREBYTE", X + .06, .3, .8, (1, .85, .2)); bigt("a_u", "STRANGE TRUE STORIES. EVERY DAY.", X, -.38, .2)
h1 = person("a_1", X - 3.02, "exp", "coat", slouch, "shock", "hips", "up", skin=0, hair=1); ghost("a_g", (X - 2.4, .5, .3), .84)
h2 = person("a_2", X + 2.38, "hero", "coat", cap_o, "smug", "down", "hips", skin=0, hair=(.42, .26, .15)); mous(h2); patch(h2)
OUTFITS["lu"] = dict(shirt=(.2, .2, .28), hat=None, hatc=None, belt=None); h3 = person("a_3", X + 3.08, "lu", "coat", tophat, "greedy", "hips", "up", skin=1, hair=0)
bx = person("a_4", X - 4.55, "fan1" if "fan1" in OUTFITS else "exp", "coat", None, "happy", "up", "up", skin=0, hair=2); cb = EM("a_cb", (X - 4.55, -.25, B + .4)); R("a_cb1", 1.15, .85, (.72, .52, .3), (0, 0, 0), .045, cb); [S(f"a_cb{k}2", [(-.56, z), (.56, z)], .025, (.45, .3, .16), (0, -.02, 0), cb) for k, z in enumerate((-.14, .14))]; T("a_cbt", "THIS WAY UP", (0, -.05, 0), .13, (.3, .16, .08), cb, False)
h5 = person("a_5", X + 4.7, "sol" if "sol" in OUTFITS else "hero", "coat", None, "smug", "hips", "down", skin=0, hair=(.95, .95, .96))
# ---- Goal Lore (X=60)
X = 60
R("b_bg", 60, 40, (.1, .5, .3), (X, 9, 0)); rays("b_ry", (X, 8.9, .1), 22, 20, (.14, .58, .36), 1, None, 0); R("b_gr", 60, 12, (.3, .68, .32), (X, 4, B - 6.02), .04); [R(f"b_gs{k}", 1.3, 12, (.26, .62, .29), (X - 7.8 + k * 2.6, 3.9, B - 6.05), 0) for k in range(7)]
bigt("b_t", "GOAL LORE", X, .3, .77, (1, .85, .2)); bigt("b_u", "FOOTBALL'S STRANGEST TRUE STORIES", X, -.38, .19)
def band(t, rgb): _bb(t, R(t.name + "_hb", .62, .075, rgb, (0, 0, 0), .014), (0, -.05, H + .19))
def ply(n, x, face, L, R_, out="kr", **kw): return person(n, x, out, "foot", None, face, L, R_, **kw)
OUTFITS["kb2"] = dict(shirt=(.2, .45, .92), hat=None, hatc=None, belt=None); OUTFITS["ref"] = dict(shirt=(.14, .14, .18), hat=None, hatc=None, belt=None)
g1 = ply("b_1", X - 2.42, "greedy", "up", "hips", skin=3, hair=0); band(g1, (1, 1, 1)); make_ball("b_b", (X - 2.42, -.15, B + (H + .33) * .86), .82, **BL)
g2 = person("b_2", X - 3.1, "kk", "knit", cap_o, "neutral", skin=0, hair=1); mous(g2)
g3 = ply("b_3", X + 2.38, "shock", "up", "up", "kb2", skin=2, hair=2); g4 = person("b_4", X + 3.08, "ref", "foot", None, "angry", "hips", "up", skin=0, hair=1); cd = R("b_cd", .2, .28, (.95, .15, .15), (0, -.03, .1), .025, onhand("b_cdh", g4, "R"))
g5 = ply("b_5", X - 4.7, "happy", "up", "up", "kb2", skin=0, hair=2); g6 = ply("b_6", X + 4.7, "smug", "hips", "down", skin=3, hair=0); band(g6, (1, .82, .15)); make_ball("b_b2", (X + 5.3, -.2, B + .19), 1.0, **BL)
SH = [sh(1, 10, 0, (0, -10, 0), (0, -10, 0), (0, 0, 0)), sh(11, 20, 60, (0, -10, 0), (0, -10, 0), (0, 0, 0))]
finalize(SH, D + r"\avatar\banner.blend", shake=0.0)
sc.render.resolution_x = 2560; sc.render.resolution_y = 1440; cam.data.lens = 30; sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 95; sc.render.use_file_extension = True; sc.render.resolution_percentage = 100; sc.eevee.taa_render_samples = 32; sc.render.use_motion_blur = False
for f, n in ((9, "banner_lorebyte"), (19, "banner_goallore")): sc.frame_set(f); sc.render.filepath = D + "\\avatar\\" + n; bpy.ops.render.render(write_still=True)
result = {"ok": 1, "outfits": list(OUTFITS)}
