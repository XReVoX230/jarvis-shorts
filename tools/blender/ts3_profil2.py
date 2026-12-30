SET = 'A'
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
src = open(B+"ts3_blank3.py", encoding="utf-8").read(); exec(src[:src.index("# ---------- A: dev makine")])
lights(sun=(60, 0, 150), power=.15, sky="#141640", fill=.75); film(.42, .5); F1 = 6
c = hero2('p'); act(c, 0, pos=(0, 0, 0), turn=-9, hl=(-.36, -.12, .66), hr=(.36, -.12, .66), head=(-6, 4, 6), gaze=(.1, .25), smile=1.5, mouth=(1.0, .02), brow=(-.2, 10), eye=1.0)
box("bw", (16, .2, 16), mat("#2a1f86", .95), None, (0, 5, 2), 0)
[prism("ry", [(.4*math.cos(a), .4*math.sin(a)), (9*math.cos(a-.08), 9*math.sin(a-.08)), (9*math.cos(a+.08), 9*math.sin(a+.08))], .02, mat("#6a48f0", .9, emit=.5), None, (0, 4.8, 1.4), (R(90), 0, 0), .001) for a in [2*math.pi*i/14+.1 for i in range(14)]]
bolt("bg", 3.3, mat("#ffd32e", .4, emit=1.0), None, (.12, 3.2, 1.42), 10)
spot((-2.2, -2.8, 3.0), (0, 0, 1.3), 720, 46, "#ffdcb4", .7, .25); spot((1.9, 1.7, 2.6), (0, 0, 1.35), 900, 50, CY, .5, .1); spot((-2.1, 1.9, 2.3), (0, 0, 1.35), 700, 50, "#a06bff", .5, .1); area((1.6, -3.2, 1.0), (0, 0, 1.3), 85, 1.6, "#d0d6ff")
rn = random.Random(7)
for i, (a0, a1) in enumerate(((.3, .7), (2.45, 2.85), (-.25, .1), (3.05, 3.4))): zap((.58*math.cos(a0), .15, 1.4+.56*math.sin(a0)), (.66*math.cos(a1), .1, 1.45+.6*math.sin(a1)), (0,), "#7fe8ff", .013, 9, .09, i+3, 6, 7)
sparks((0, .3, .7), -24, 3, 30, "#7fe8ff", .8, .05, .014, 9, 40, 3)
cam(0, 1, [(0, (.05, -4.6, 1.25))], [(0, (.0, 0, 1.5))], 138, None); OPT = 0; SEG = (0, 6); finish(); sc.frame_set(0)
sc.camera = sorted(sc.timeline_markers, key=lambda m: m.frame)[0].camera
r = sc.render; r.resolution_x = r.resolution_y = 1080; r.resolution_percentage = 100; sc.eevee.taa_render_samples = 96; r.use_motion_blur = False; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'PNG'; r.filepath = B+"profil2.png"; bpy.ops.render.render(write_still=True); print("PROFILOK")
