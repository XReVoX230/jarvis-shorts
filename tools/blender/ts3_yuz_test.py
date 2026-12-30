SET = 'A'
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
src = open(B+"ts3_blank2.py", encoding="utf-8").read(); exec(src[:src.index("# ---------- A: dev makine")]); exec(open(B+"ts3_yuz.py", encoding="utf-8").read())
lights(sun=(48, 0, -30), power=1.6, sky="#2a2f7a", warm="#ffe9cc", fill=.55); film(.35, .5); box("bf", (30, 20, .1), mat("#4b3f9a", .8), None, (0, 0, -.05), 0); box("bw", (30, .2, 14), mat("#3a3190", .95), None, (0, 3.2, 5), 0)
area((-3, -4, 4), (0, 0, 1.2), 260, 2.4, "#ffe2c0"); area((5.5, 1.5, 4.6), (0, 0, 1.3), 260, 1.6, "#7fb4ff")
def mk(nm, st, hf, hair, skin="#e9a878"):
    g = person(nm, .95, hf, skin=skin, top=YE, pants="#2b2350", shoe="#ffffff", hair=hair, eye="#5a3520"); N = g.n; rbox(N+"_hd2", (.46, .18, .2), cloth(YE), g.tor, (0, .14, .61), .07); [capsule(N+"_st", .012, .012, .2, mat("#ffffff", .6), g.tor, (x, -.16, .4)) for x in (-.07, .07)]; bolt(N+"_bo", .27, mat(PU, .5), g.tor, (0, -.165, .27)); return g
L = [face(mk('e0', None, h_messy, "#0fb5a6")), restyle(mk('e1', 'A', h_shag, "#0fa598"), 'A'), restyle(mk('e2', 'B', h_shag, "#0fa598"), 'B'), restyle(mk('e3', 'C', lambda g: h_shag(g, "#12c9b8"), "#1b2036"), 'C', "#141828"), restyle(mk('e4', 'D', h_block, "#12b3a5"), 'D')]
for i, (g, t) in enumerate(zip(L, ("ESKI", "1", "2", "3", "4"))):
    x = (i-2)*1.3; act(g, 0, pos=(x, 0, 0), turn=[(0, -4*(i-2)), (9, -4*(i-2)), (10, -4*(i-2), 'c')], hl=[(0, (-.42, -.2, .72)), (10, (-.34, -.42, 1.2), 'c')], hr=[(0, (.5, -.3, 1.45)), (10, (.34, -.42, 1.2), 'c')], smile=[(0, 1.6), (10, -1, 'c')], mouth=[(0, (1.2, .6)), (10, (.8, .45), 'c')], brow=[(0, (.3, -4)), (10, (.1, -22), 'c')], eye=[(0, 1), (10, 1.25, 'c')])
    text3("t", t, .34, mat("#ffd32e" if i else "#ffffff", .5, emit=1), None, (x, -.2, 2.35), ext=.02, bev=0)
F1 = 12; cam(0, 12, [(0, (0, -8.6, 1.6))], [(0, (0, 0, 1.22))], 44, None); OPT = 0; SEG = (0, 12); finish()
r = sc.render; r.resolution_x, r.resolution_y = 1700, 760; sc.eevee.taa_render_samples = 32; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 92
for f, n in ((0, "yuz_a"), (11, "yuz_b")): sc.frame_set(f); r.filepath = B+n+".jpg"; bpy.ops.render.render(write_still=True)
print("YUZOK")
