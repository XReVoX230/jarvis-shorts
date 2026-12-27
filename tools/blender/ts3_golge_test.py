# deneme: karakter normal durur, gölgesi başka hareket yapar
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py", "ts3_kasaba.py", "ts3_blok2.py", "ts3_sahne.py"): exec(open(B+q, encoding="utf-8").read())
def tree_(o):
    r = [o]
    for c in o.children: r += tree_(c)
    return r
def real(g):       # görünür ama gölge düşürmez
    for o in tree_(g.root): o.visible_shadow = False
def shadow(g, y, x=0, z=0, s=1.35, col="#3a2348", eyes=False):   # duvara yapışık düz gölge; aynı iskeletle oynar
    m = mat(col, 1); P = empty("shp", None, (x, y, z)); P.scale = (s, .012, s)
    for o in tree_(g.root):
        o.visible_shadow = False
        if o.type in ('MESH', 'CURVE'):
            if not eyes and any(k in o.name for k in ("_ew", "_ei", "_ep", "_eg", "_te", "_tn", "_mi")): o.hide_render = True
            o.data.materials.clear(); o.data.materials.append(m)
    g.root.parent = P; return P
def link(x0, y0, x1, y1, w0=.3, w1=.42, z=.135, col="#3a2348"): return obj("lnk", [(x0-w0, y0, z), (x0+w0, y0, z), (x1+w1, y1, z), (x1-w1, y1, z)], [(0, 1, 2, 3)], mat(col, 1))
sc = reset(1); random.seed(2); lights(sun=(62, 0, -24), power=6.5, sky="#3f9cff", warm="#ffd9a0", fill=.55)
street(); box("wall", (14, .3, 6), mat("#f3c98b", .9, bump=.3), None, (0, 1.75, 3)); box("base", (14, .4, .35), mat("#b98a5a", .9), None, (0, 1.72, .25))
g = cast('kid'); act(g, 0, pos=(-.7, .55, .12), turn=0, hl=(-.4, -.1, .6), hr=(.4, -.1, .6), mouth=(1.1, .5)); g.bake(0, 1); real(g)
h = cast('kid'); act(h, 0, pos=(0, 0, 0), turn=70, hl=(-.42, -.5, 1.25), hr=(.42, .35, .75), fl=(-.14, -.42, .2), fr=(.14, .4, .3), lean=(-16, 0, 0), head=(0, 0, -20)); h.bake(0, 1); shadow(h, 1.5, .75, .15); link(-.7, .5, .75, 1.5)
o = cam(0, 1, [(0, (.1, -4.3, 1.25))], [(0, (.15, 0, 1.5))], 34); sc.camera = o; sc.frame_set(0)
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = B+"golge_test.png"
