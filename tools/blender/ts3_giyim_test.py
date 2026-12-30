SET = 'A'
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
src = open(B+"ts3_blank2.py", encoding="utf-8").read(); exec(src[:src.index("# ---------- A: dev makine")])
for q in ("ts3_yuz.py", "ts3_giyim.py"): exec(open(B+q, encoding="utf-8").read())
lights(sun=(60, 0, 150), power=.15, sky="#141640", fill=.6); film(.5, .55); F1 = 6; BK = "#1b2036"
def base(nm, top, sleeve, pants, hair=BK, streak="#12c9b8", hs=1.1):
    g = person(nm, .95, lambda q: h_shag(q, streak), skin="#e9a878", top=top, sleeve=sleeve, pants=pants, shoe="#ffffff", hair=hair, eye="#5a3520"); restyle(g, 'C', "#141828" if hair == BK else "#0a3a38"); g.head.scale = (hs,)*3; geye(g); [o.__setattr__("hide_render", True) for o in g.head.children if o.name.split(".")[0] == g.n+"_ck"]; return g
a = base('k1', YE, "#33407a", "#5b6078"); bolt("bo", .25, mat(PU, .5), a.tor, (0, -.165, .24)); hood(a); strings(a); bomber(a, "#33407a", "#1b2350"); cargo(a, "#5b6078"); sneak(a)
b = base('k2', YE, YE, "#5d6b48", "#0fa598", None); bolt("bo", .27, mat(PU, .5), b.tor, (0, -.165, .27)); hood(b); strings(b); cargo(b, "#5d6b48", YE); sneak(b, "#f4f4f8", "#e2452f"); gloves(b); phones(b)
c = base('k3', "#2a2c3c", "#5b3fae", "#3a3d52"); coat(c, "#5b3fae"); scarf(c, YE); cargo(c, "#3a3d52"); sneak(c, "#14151c", "#12c9b8", "#e8e8f0"); gloves(c)
X = (0, 14, 28)
act(a, 0, pos=(X[0], 0, 0), turn=-16, hl=(-.36, -.12, .66), hr=(.36, -.12, .66), fl=(-.17, .03, .075), fr=(.19, -.13, .075), head=(-7, 5, 10), gaze=(.1, .35), smile=1.3, mouth=(.8, .02), brow=(-.2, 9), eye=.96, lean=(-3, 0, 0))
act(b, 0, pos=(X[1], 0, 0), turn=14, hl=(-.33, -.17, .74), hr=(.33, -.17, .74), fl=(-.21, -.06, .075), fr=(.21, .04, .075), head=(-5, -5, -6), gaze=(-.1, .3), smile=1.2, mouth=(.8, .02), brow=(-.2, 10), eye=.95, lean=(-5, 0, 0))
act(c, 0, pos=(X[2], 0, 0), turn=-10, hl=(-.38, -.1, .62), hr=(.42, -.55, 1.12), fl=(-.2, .06, .075), fr=(.2, -.16, .075), head=(-8, 3, 6), gaze=(.2, .3), smile=1.1, mouth=(.8, .02), brow=(-.3, 11), eye=.94, lean=(-2, 0, 0))
cd = card('blank', .42, None, (X[2]+.44, -.64, 1.42), (R(-6), R(8), R(-8))); pc = (X[2]+.44, -.66, 1.42); rn = random.Random(2)
for i in range(7): q = rn.uniform(0, 6.28); zap((pc[0]+.13*math.cos(q), pc[1], pc[2]+.19*math.sin(q)), (pc[0]+.4*math.cos(q+.3), pc[1], pc[2]+.42*math.sin(q+.3)), (0,), "#7fe8ff", .006, 11, .06, i+3, 6, 7)
point((pc[0], pc[1]-.05, pc[2]), 22, "#5fdcff", .1)
box("bf", (60, 14, .1), mat("#2a2f4a", .3, coat=.5), None, (14, 0, -.05), 0)
for i, (x, k, rm) in enumerate(zip(X, ("#ffb070", "#ffe0b8", "#a08bff"), (CY, "#ff5fa8", CY))):
    box("bw", (13.6, .2, 9), mat(("#2b2a5c", "#4a1f5c", "#14244f")[i], .95), None, (x, 5, 4), 0); spot((x-2.4, -2.6, 3.4), (x, 0, 1.15), 760, 46, k, .6, .2); spot((x+2.0, 1.9, 2.7), (x, 0, 1.25), 900, 50, rm, .5, .1); spot((x-2.2, 2.2, 2.2), (x, 0, 1.2), 420, 50, "#8f5bff", .5, .1); area((x+1.6, -3.2, .8), (x, 0, 1.1), 75, 1.6, "#c4ccff"); spot((x, 4.2, .3), (x, 5, 3), 200, 110, ("#5b3bff", "#ff3b7a", "#1b7bff")[i], 1, .3)
    bolt("bg", 5.6, mat(("#ffd32e", "#ff7a1f", "#12c9b8")[i], .4, emit=.9), None, (x, 4.7, 2.2), 8); dust((x-1.5, -1, .2), (x+1.5, 1.5, 3), 26, "#ffffff", .004, 1.2, 9+i); sparks((x, .5, .1), -20, 3, 26, "#ffb040" if i < 2 else "#7fe8ff", 1.2, .06, .01, 9, 40, i+1)
    m = sc.timeline_markers
    cam(i*2, i*2+1, [(0, (x+.3, -2.75, .55))], [(0, (x+.03, 0, 1.02))], 31, [(0, (x, -.2, 1.4))], 2.2)
fog(.02, "#c0c8ff", (-6, -5, 0), (34, 4.9, 6), end=14); OPT = 0; SEG = (0, 6); finish()
r = sc.render; r.resolution_x, r.resolution_y = 640, 1100; sc.eevee.taa_render_samples = 40; sc.eevee.shadow_pool_size = '1024'; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 93
for i in range(3): sc.frame_set(i*2); sc.camera = max((m for m in sc.timeline_markers if m.frame <= i*2), key=lambda m: m.frame).camera; r.filepath = B+"giy_%d.jpg" % i; bpy.ops.render.render(write_still=True)
print("YUZOK")
