SET = globals().get('SET', 'A')
# Eğri Anahtar karakter tanıtımı: SET A = büyükler, B = çocuklar
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
_s = open(B+"ts3_blank5.py", encoding="utf-8").read(); _S = SET; SET = 'A'; exec(_s[:_s.index("# ---------- A: dev makine")])
for q_ in ("ts3_anime.py", "ts3_anime2.py", "ts3_anime3.py", "ts3_kadro.py", "ts3_ekip.py", "ts3_kilit.py"): exec(open(B+q_, encoding="utf-8").read())
SET = _S; F0, F1 = 0, 6; SPAN = SEG = (0, 6); lights(sun=(60, 0, 150), power=.12, sky="#1c1730", fill=.55); film(.4, .5)
tas = mat("#5b5468", .95, bump=.6); ko = mat("#443e54", .95, bump=.5); box("fl", (14, 10, .1), mat("#4a4352", .85, bump=.4, coat=.15), None, (0, 1, -.05), 0); box("wl", (14, .3, 9), tas, None, (0, 3.4, 4), 0)
for j in range(11):
    for i in range(12): rbox("bk", (1.08, .1, .56), (tas, ko)[(i*7+j*3) % 5 == 0], None, (-6+1.14*i+(j % 2)*.57, 3.23, .3+.6*j), .05)
[rbox("sr", (.62, .5, 7), ko, None, (s*2.2, 3, 3.5), .08) for s in (-1, 1)]
for s in (-1, 1): capsule("ms", .045, .03, .5, mat("#3a2417", .7), None, (s*1.72, 2.9, 2.0)); alev(None, (s*1.72, 2.8, 2.55), 1.0, 3+s); area((s*2.0, 2.2, 2.9), (0, 0, 1.2), 120, .6, "#ff9a48")
bx = mat("#12573f", .8, bump=.1); box("by", (1.5, .06, 3.6), bx, None, (0, 3.1, 3.3), .01); [box("by", (.05, .07, 3.6), altin(), None, (s*.7, 3.09, 3.3), 0) for s in (-1, 1)]; anahtar(None, 1.9, (0, 3.0, 3.6), (0, 0, 0), False); box("hl", (2.4, 9, .02), bx, None, (0, .5, .012), .005)
k = SET == 'B'; a = sovalye() if SET == 'C' else demirci("dm", k); b = kralice("kr", k) if k else kralice2(); x = .72 if not k else .47
if not k:
    elpar(a, 1, 'yumruk'); elpar(a, 0, 'yumruk'); elpar(b, 0, 'acik'); elpar(b, 1, 'tut')
    act(a, 0, pos=(-x, 0, 0), turn=8, hr=(.42, -.38, 1.12), hl=(-.4, -.14, .78), head=(-2, 4, 4), gaze=(.05, .03), brow=(-.1, 10)); agiz(a, [(0, "yan")]); act(b, 0, pos=(x+.06, .05, 0), turn=-7, hr=(.2, -.42, 1.02), hl=(-.36, -.3, .82), head=(-5, -4, -2), gaze=(-.02, -.03), brow=(.07, -10)); agiz(b, [(0, "yan")])
else:
    elpar(a, 1, 'tut'); elpar(a, 0, 'yumruk'); elpar(b, 0, 'acik'); elpar(b, 1, 'acik')
    act(a, 0, pos=(-x, 0, 0), turn=16, hr=(.32, -.36, .82), hl=(-.32, -.12, .55), head=(-2, 6, 6), gaze=(.05, .03), brow=(.05, 14)); agiz(a, [(0, "yan")]); act(b, 0, pos=(x, 0, 0), turn=-14, hr=(.2, -.34, .78), hl=(-.2, -.36, .78), head=(-2, -6, -6), gaze=(-.05, .0), brow=(.05, 14)); agiz(b, [(0, "yan")])
z = 1.18 if not k else .84; area((-2.2, -3.4, 2.8), (0, 0, z), 170, 1.9, "#fff0dc"); area((2.2, -3.4, 1.8), (0, 0, z), 80, 1.8, "#d8dcff"); area((0, 1.8, 3.4), (0, 0, z), 160, 1.2, "#ffc27a")
cam(0, 6, [(0, (0, -6.2, z+.24))], [(0, (0, 0, z+.13))], 56 if not k else 80, None); OPT = 0; finish(); sc.frame_set(3); sc.camera = sorted(sc.timeline_markers, key=lambda m: m.frame)[0].camera
sc.frame_set(3); bpy.context.view_layer.update(); hp = lambda g, i: g.ar[i][2].matrix_world.translation
if not k: p = hp(a, 1); cekic(None, .95, p+V((0, -.03, .0)), (R(8), R(16), 0)); p = hp(b, 1); anahtar(None, .5, p+V((0, -.1, .1)), (R(-6), R(10), 0))
else: p = hp(a, 1); anahtar(None, .5, p+V((.03, -.08, .1)), (R(-6), R(14), 0))
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1350; r.resolution_percentage = 100; sc.eevee.taa_render_samples = 64; r.use_motion_blur = False; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; r.filepath = B+"kilit_%s.jpg" % SET; bpy.ops.render.render(write_still=True); print("KARTOK")
