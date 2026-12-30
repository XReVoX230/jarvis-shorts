# Odd Powers profil fotoğrafı: bir gözü parlayan çocuk, avucunda şimşek
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py", "ts3_kasaba.py", "ts3_blok2.py", "ts3_sahne.py"): exec(open(B+q, encoding="utf-8").read())
sc = reset(1); sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0; random.seed(6); lights(sun=(50, 0, -30), power=1.7, sky="#2a1266", warm="#ffe2c8", fill=.4)
YE, CY = "#ffd32e", "#28e0ff"
box("bg", (30, .1, 30), mat("#3a1290", 1, emit=.12), None, (0, 6, 2), 0)
for i in range(14):      # ışınlar
    a = 2*math.pi*i/14; b = a+.21; prism("ry", [(0, 0), (14*math.cos(a), 14*math.sin(a)), (14*math.cos(b), 14*math.sin(b))], .02, mat("#5a22c8", 1, emit=.2), None, (0, 5.9, 1.55), (R(90), 0, 0), .001)
loft("halo", [(0, 1.0, 1.0), (.03, 1.0, 1.0)], mat("#7a3cff", 1, emit=.3), None, (.1, 5.0, 1.5), axis='y', n=80)
g = Bx("hero", skin="#e9a878", top=YE, pants="#2b2350", shoe="#ffffff", hair="#08a294", eye="#5a3520"); h_messy(g)
rbox("hd", (.5, .2, .2), cloth(YE), g.tor, (0, .14, .62), .07); [capsule("st", .012, .012, .2, mat("#ffffff", .6), g.tor, (x, -.16, .4)) for x in (-.07, .07)]
E, P, _, BR, x = g.eyes[1]
for o in P.children:
    k = o.name.split('.')[0]
    if k.endswith("_ei"): o.data.materials.clear(); o.data.materials.append(mat("#00c8ff", .3, emit=1.1)); o.scale = (1.2, 1, 1.2)
    if k.endswith("_ep"): o.data.materials.clear(); o.data.materials.append(mat("#e8fcff", .3, emit=1)); o.scale = (.6, 1, .6)
def bolt(n, s, loc, rot, m, par=None): return prism(n, [(-.06*s, .5*s), (.2*s, .5*s), (.07*s, .12*s), (.25*s, .12*s), (-.12*s, -.52*s), (-.02*s, -.06*s), (-.2*s, -.06*s)][::-1], .09*s, m, par, loc, (R(90), R(rot), 0), .012)
bolt("b0", .27, (0, -.165, .27), 0, mat("#4a1fa8", .5), g.tor)
act(g, 0, pos=(0, 0, 0), turn=-6, head=(3, 6, 4), hl=(-.4, -.1, .62), hr=(.46, -.46, 1.08), brow=(.9, -8), mouth=(1.25, .35), smile=1.6, eye=1.12); g.bake(0, 1)
bolt("b1", .56, (.47, -.62, 1.5), 12, mat("#00c8ff", .3, emit=.9)); bolt("b2", .68, (.475, -.56, 1.5), 12, mat("#ffffff", .3, emit=1))
for i in range(12):
    a = random.uniform(0, 6.28); r = random.uniform(.25, .5); ball("sp", random.uniform(.01, .02), mat("#9df0ff", .3, emit=1.2), None, (.5+r*math.cos(a), -.5+random.uniform(-.1, .1), 1.5+r*math.sin(a)), 10)
area((.7, -1.2, 1.7), (.1, 0, 1.5), 16, .5, CY); area((-2.6, -3.4, 2.8), (0, 0, 1.3), 120, 2.2, "#fff0dc"); area((2.4, 1.6, 2.6), (0, 0, 1.4), 120, 1.4, "#ff6ad5")
o = cam(0, 1, [(0, (.13, -5.2, 1.52))], [(0, (.13, 0, 1.46))], 128); sc.camera = o; sc.frame_set(0)
sc.render.resolution_x = sc.render.resolution_y = 1080; sc.eevee.taa_render_samples = 64; r = sc.render.image_settings; r.media_type = 'IMAGE'; r.file_format = 'PNG'; sc.render.filepath = B+"profil_oddpowers.png"; bpy.ops.render.render(write_still=True); print("PROFIL TAMAM")
