# Odd Powers banner'ı: profil kahramanı + abi + uçan kız (2560x1440, telefon şeridi orta 1546x423)
SET = 'A'
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
src = open(B+"ts3_blank5.py", encoding="utf-8").read(); exec(src[:src.index("# ---------- A: dev makine")])
lights(sun=(60, 0, 150), power=.3, sky="#141640", fill=.8); film(.42, .5); F1 = 6
box("bw", (70, .2, 50), mat("#2a1f86", .95), None, (0, 14, 2), 0)
[prism("ry", [(.4*math.cos(a), .4*math.sin(a)), (30*math.cos(a-.06), 30*math.sin(a-.06)), (30*math.cos(a+.06), 30*math.sin(a+.06))], .02, mat("#6a48f0", .9, emit=.5), None, (0, 13.6, 1.45), (R(90), 0, 0), .001) for a in [2*math.pi*i/20+.1 for i in range(20)]]
ground("#241a5c"); 
for i, (x, n) in enumerate([(-15.6, 4), (-12, 2), (-8.9, 3), (8.9, 3), (12.2, 2), (15.8, 4)]): tower((x, 9, 0), n, ("#5b3fae", "#8a4a8e", "#3f56b0")[i % 3], seed=40+i, lit=.9, roof="#2a1266")
bolt("bg", 4.6, mat("#ffd32e", .4, emit=1.0), None, (0, 6, 1.55), 12)
h = hero2('p'); act(h, 0, pos=(-2.32, 0, 0), turn=12, hl=(-.4, -.2, .8), hr=(.5, -.25, 1.42), head=(-4, 4, 4), gaze=(.3, .1), smile=1.8, mouth=(1.35, .6), brow=(.1, 8), eye=1.05)
flame_ = None
f = fly('f'); act(f, 0, pos=(2.35, 0, .28), turn=-14, hl=(-.55, -.25, 1.5), hr=(.55, -.1, 1.2), fl=(-.14, .35, .2), fr=(.14, .1, .05), head=(-4, -4, -4), smile=1.9, mouth=(1.4, .7), eye=1.15, brow=(.9, -4))
b = bro('b'); act(b, 0, pos=(-3.85, .5, 0), turn=16, hl=(-.5, -.35, 1.35), hr=(.45, -.3, .9), head=(-3, 4, 0), smile=1.8, mouth=(1.4, .6), eye=1.05, brow=(.1, 10)); flame(None, (-4.42, .2, 1.4), 1.25, 1); point((-4.4, -.2, 1.9), 60, OR, .2)
m = kids(); [act(k, 0, pos=p, turn=t, hl=(-.4, -.25, 1.6), hr=(.4, -.3, 1.6), smile=1.8, mouth=(1.4, .8), eye=1.15, brow=(1, -5)) for k, p, t in zip(m, ((3.95, .5, 0), (-5.3, .9, 0), (5.2, .9, 0), (6.6, .6, 0)), (-16, 14, -18, -18))]
c = card('blank', .62, None, (-1.72, -.34, 1.72), (0, R(10), R(6))); rbox("hg", (.68, .02, .96), mat(CY, .3, emit=2.0), c, (0, .02, 0), .06)
c2 = card('fly', .6, None, (4.38, .0, 1.95), (0, R(8), 0)); c3 = card('bolt', .6, None, (5.62, .4, 1.95), (0, R(-6), 0))
for x in (-4.6, -2.3, 2.35, 4.6): spot((x*.8, -4.2, 3.4), (x, 0, 1.3), 900, 44, "#ffdcb4", .8, .3); spot((x+1.4, 2.2, 2.8), (x, 0, 1.35), 620, 50, CY, .5, .15); spot((x-1.4, 2.2, 2.6), (x, 0, 1.35), 520, 50, "#a06bff", .5, .15)
for i, (x0, x1) in enumerate(((-3.0, -2.75), (-1.95, -1.6), (1.65, 1.85), (2.95, 3.15))): zap((x0, .3, .95), (x1, .25, 2.05), (0,), "#7fe8ff", .014, 9, .09, i+3, 6, 7)
sparks((0, 1.5, .5), -24, 3, 90, "#7fe8ff", 5.0, .05, .016, 9, 40, 3)
cam(0, 1, [(0, (0, -20, 1.95))], [(0, (0, 0, 1.42))], 70, None); OPT = 0; SEG = (0, 6); finish(); sc.frame_set(0)
sc.camera = sorted(sc.timeline_markers, key=lambda m: m.frame)[0].camera
r = sc.render; r.resolution_x, r.resolution_y = 2560, 1440; r.resolution_percentage = globals().get('YUZDE', 100); sc.eevee.taa_render_samples = 64; r.use_motion_blur = False; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'PNG'; r.filepath = B+"banner_oddpowers.png"; bpy.ops.render.render(write_still=True); print("BANNEROK")
