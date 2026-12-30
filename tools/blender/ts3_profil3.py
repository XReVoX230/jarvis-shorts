SET = 'A'
# Odd Powers profil fotoğrafı: gümüş saçlı kahraman
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
_s = open(B+"ts3_blank5.py", encoding="utf-8").read(); _S = globals().get('SET', 'A'); SET = 'A'; exec(_s[:_s.index("# ---------- A: dev makine")]); [exec(open(B+q_, encoding="utf-8").read()) for q_ in ()]
for q_ in ("ts3_anime.py", "ts3_anime2.py", "ts3_anime3.py", "ts3_kadro.py"): exec(open(B+q_, encoding="utf-8").read())
F0, F1 = 0, 6; SPAN = SEG = (0, 6)
lights(sun=(60, 0, 150), power=.15, sky="#141640", fill=.7); film(.42, .5)
box("bw", (16, .2, 16), mat("#2a1f86", .95), None, (0, 5, 2), 0)
[prism("ry", [(.4*math.cos(a), .4*math.sin(a)), (9*math.cos(a-.08), 9*math.sin(a-.08)), (9*math.cos(a+.08), 9*math.sin(a+.08))], .02, mat("#6a48f0", .9, emit=.5), None, (0, 4.8, 1.5), (R(90), 0, 0), .001) for a in [2*math.pi*i/14+.1 for i in range(14)]]
bolt("bg", 3.3, mat("#ffc531", .4, emit=1.0), None, (.1, 3.2, 1.55), 10)
a = kisi("ka", 'G', sac3(), olcek=1.0); mont2(a); cargo(a, "#241f3a", "#ffc04a"); sneak(a, "#ece6f7", "#2a2244", "#ffc04a"); gloves(a, "#ece6f7")
act(a, 0, pos=(0, 0, 0), turn=-10, hl=(-.4, -.12, .75), hr=(.4, -.12, .75), head=(-3, 6, 5), gaze=(.08, .05), brow=(-.12, 12)); agiz(a, [(0, "yan")])
area((-1.7, -2.4, 2.3), (0, 0, 1.5), 70, 1.6, "#f4f0ff"); area((1.6, -2.4, 1.3), (0, 0, 1.4), 22, 1.5, "#c8ccff"); area((1.6, 1.3, 2.5), (0, 0, 1.5), 190, .8, "#28c8ff"); area((-1.8, 1.1, 2.2), (0, 0, 1.4), 150, .8, "#b070ff")
for i, (x, z0, z1) in enumerate(((-.66, 1.2, 1.95), (.68, 1.15, 1.9))): zap((x, .25, z0), (x*1.08, .2, z1), (0,), "#7fe8ff", .014, 9, .09, i+3, 6, 7)
sparks((0, .3, .7), -24, 3, 26, "#7fe8ff", .8, .05, .012, 9, 40, 3)
cam(0, 6, [(0, (.05, -4.6, 1.5))], [(0, (0, 0, 1.56))], 118, None); OPT = 0; finish(); sc.frame_set(3)
sc.camera = sorted(sc.timeline_markers, key=lambda m: m.frame)[0].camera
r = sc.render; r.resolution_x = r.resolution_y = 1080; r.resolution_percentage = 100; sc.eevee.taa_render_samples = 96; r.use_motion_blur = False; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'PNG'; r.filepath = B+"profil3.png"; bpy.ops.render.render(write_still=True); print("PROFILOK")
