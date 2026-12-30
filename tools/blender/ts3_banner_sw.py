# Strangewick banner'ı: profildeki eğri ev + kasaba (2560x1440, telefon şeridi orta 1546x423)
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py", "ts3_kasaba.py", "ts3_blok2.py", "ts3_sahne.py"): exec(open(B+q, encoding="utf-8").read())
sc = reset(1); random.seed(3); s = lights(sun=(58, 0, -38), power=3.0, sky="#0b1240", warm="#ffd0a0", fill=.95)
RP = next(n for n in sc.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp
RP.elements[0].color = hexc("#ff8f5a"); RP.elements[1].color = hexc("#3b1f86"); RP.elements[1].position = .15
kid = cast('kid'); KS = 1.06; act(kid, 0, pos=(-.03, -1.12, 1.2), turn=4, head=(4, -5, 6), hl=(-.56, -.2, 1.3), hr=(.3, -.36, .6), eye=1.1, brow=(.7, 0), mouth=(1.15, .9)); kid.bake(0, 1); kid.root.scale = (KS,)*3
bpy.data.batch_remove([o for o in bpy.data.objects if any(k in o.name for k in ("_ul.", "_ll.", "_sho", "_sole", "_pel", "_ft."))])
X90 = (R(90), 0, 0)
def P(n, pts, th, m, y=0, bev=.03, par=None): return prism(n, pts, th, m, par, (0, y, 0), X90, bev)
def warp(x, z): return (x+.16*math.sin(z*.85)+.035*z, z)         # ev yukarı doğru eğrilir
def Q(n, x0, x1, z0, z1, th, m, y, bev=.02): return P(n, [warp(x0, z0), warp(x1, z0), warp(x1, z1), warp(x0, z1)], th, m, y, bev)

# ay
loft("moon", [(0, 6.6, 6.6), (.05, 6.6, 6.6)], mat("#ffe9a8", 1, emit=.9), None, (0, 30, 5.6), axis='y', n=128)
for x, z, r in ((-4.2, 8.6, .8), (4.4, 8.2, .9), (3.0, 10.4, .55), (-2.4, 10.7, .5), (0.3, 1.6, .7)): loft("cr", [(0, r, r), (.02, r, r)], mat("#f3cf7c", 1, emit=.8), None, (x, 29.8, z), axis='y', n=40)
g1 = mat("#4c8f4a", .95, bump=.5); pr = mat("#5b3f8f", 1); p2 = mat("#43307a", 1); box("gz", (90, .3, 14), g1, None, (0, -4.2, -7.6), .05)
for x, y, rx, rz, z, m in ((0, 3, 34, 3.0, -2.75, g1), (-13, 14, 12, 4.2, -2.2, pr), (13, 15, 12, 4.6, -2.4, pr), (0, 19, 16, 3.6, -2.6, p2), (-24, 20, 12, 6, -2.4, p2), (25, 20, 12, 6, -2.4, p2)): ball("hl", (rx, 7, rz), m, None, (x, y, z), 72)
_b0 = set(o.name for o in bpy.data.objects if o not in list(kid.root.children_recursive)+[kid.root])
_k = [kid.root]
wall = mat("#45b3aa", .85, bump=.25); wal2 = mat("#3aa199", .85, bump=.25); roof = mat("#8a3566", .75, bump=.6); trim = mat("#fff0d8", .6); dark = mat("#120c22", .9)
Q("core", -1.12, 1.12, .3, 2.1, 1.6, mat("#120c22", .9), 0); Q("core", -1.18, 1.18, 2.0, 3.8, 1.6, mat("#120c22", .9), 0)
z = .25; i = 0
while z < 3.6:
    w = 1.22+.05*z; Q("pl", -w, w, z, z+.29, 1.9+(.04 if i % 2 else 0), wall if i % 2 else wal2, 0, .03); z += .3; i += 1
for sx in (-1, 1):
    for k in range(6): zz = .25+k*.61; Q("tr", sx*(1.24+.05*zz)-.08, sx*(1.24+.05*zz)+.08, zz, zz+.62, 2.05, trim, 0, .02)
# çatı: eğri cadı şapkası
a, b = warp(-1.85, 3.75)[0], warp(1.95, 3.75)[0]
P("roof", [(a, 3.72), (b, 3.85), (1.05, 4.75), (.92, 5.6), (1.25, 6.35), (.62, 5.85), (.05, 4.9)], 2.5, roof, 0, .06)
P("rt", [(a-.05, 3.62), (b+.05, 3.75), (b, 3.95), (a, 3.82)], 2.65, trim, 0, .04)
P("chm", [(-.98, 4.2), (-.55, 4.2), (-.68, 5.25), (-1.12, 5.2)], .45, mat("#8a4a5a", .9, bump=.5), .5); P("cht", [(-1.22, 5.17), (-.6, 5.24), (-.62, 5.4), (-1.24, 5.33)], .6, trim, .5)
# yanan pencere + gölge
Q("wf", -1.0, 1.0, 1.72, 3.66, .2, trim, -1.0, .04); Q("wg", -.87, .87, 1.86, 3.53, .1, mat("#ffb01c", .6, emit=1.2), -1.09, .01)
def sh(n, x, z, rx, rz, m, y): xx, zz = warp(x, z); return loft(n, [(0, rx, rz), (.03, rx, rz)], m, None, (xx, y, zz), axis='y', n=40, p=2.8)
P("sb", [(warp(x, 1.87)[0], z) for x, z in ((.1, 1.87), (.86, 1.87), (.86, 2.75), (.76, 2.92), (.2, 2.92))], .03, dark, -1.15, .01); sh("shd", .52, 3.17, .28, .3, dark, -1.17)
for sx in (-1, 1): loft("eye", [(0, .07, .085), (.02, .07, .085)], mat("#ffffff", .5, emit=3), None, (warp(.5+sx*.115, 3.22)[0], -1.2, 3.22), axis='y', n=32)
Q("ws", -1.14, 1.14, 1.6, 1.76, .5, trim, -1.05, .04)
# kapı
Q("df", -.42, .42, .22, 1.42, .16, trim, -.98, .04); Q("dr", -.32, .32, .22, 1.32, .12, mat("#f2762e", .5, coat=.3), -1.05, .03); ball("kn", .05, mat("#ffcf4d", .3, metal=1), None, (.32, -1.15, .75), 14); box("st", (1.2, .7, .2), mat("#8f8cb8", .9), None, (.05, -1.3, .3), .04)

_h = [o for o in bpy.data.objects if o.name not in _b0 and o not in list(kid.root.children_recursive)+[kid.root]]
SRC = [o for o in _h if o.parent is None]; bpy.context.view_layer.update()
def swap(o, mp):
    for sl in o.material_slots:
        k = sl.material
        if k and k in mp: sl.link = 'OBJECT'; sl.material = mp[k]
def copy(loc, sc_, rot, wc, rc, shadow=True, dc=None):
    E = empty("hh", None, loc, (0, R(rot), 0)); E.scale = sc_
    mp = {wall: mat(wc[0], .85, bump=.25), wal2: mat(wc[1], .85, bump=.25), roof: mat(rc, .75, bump=.6)}
    for o in _h:
        if not shadow and o.name.split('.')[0] in ("sb", "shd", "eye"): continue
        q = o.copy(); sc.collection.objects.link(q); q["o"] = o.name; MAPO.setdefault(E.name, {})[o.name] = q
    for o in _h:
        q = MAPO[E.name].get(o.name)
        if q is None: continue
        if o.parent is None: q.parent = E; q.matrix_parent_inverse.identity()
        elif o.parent.name in MAPO[E.name]: q.parent = MAPO[E.name][o.parent.name]
        swap(q, mp)
    return E
MAPO = {}
copy((9.4, .3, -.42), (-1.0, 1, 1.02), 0, ("#f0a03c", "#dd8f2f"), "#3d4fae")
copy((-15.2, 2.5, -.35), (.95, 1, 1.12), -3, ("#d8598a", "#c54c7c"), "#4a2f7f", False)
copy((15.6, 2.5, -.45), (.9, 1, .95), 4, ("#7a6fe0", "#6b60d0"), "#b8433a", False)
copy((-20.3, 3.5, -.75), (-1, 1, .9), 3, ("#5fae5a", "#529c4e"), "#8a3566", False)
copy((20.8, 3.5, -.8), (1, 1, 1.15), -2, ("#3fa0c8", "#3590b6"), "#d2622f", False)
E0 = empty("h0", None, (-9.4, 0, -.4))
for o in SRC+[kid.root]: o.parent = E0
def H(x): return -2.75+3.0*math.sqrt(max(0, 1-(x/34)**2-((-1.6-3)/7)**2))
tr = trim
for x in [i*.62 for i in range(-40, 41)]:
    if abs(abs(x)-9.4) < 2.0: continue
    h = H(x); t = .08*math.sin(x*9); P("fn", [(x-.1, h-.25), (x+.1, h-.25), (x+.1+t, h+.62), (x+t, h+.78), (x-.1+t, h+.6)], .08, tr, -1.6, .015)
for x0, x1 in ((-24, -11.6), (-7.2, 7.2), (11.6, 24)): P("fr", [(x0, H(x0)+.26), (0 if x0*x1 < 0 else (x0+x1)/2, H(0 if x0*x1 < 0 else (x0+x1)/2)+.26), (x1, H(x1)+.26), (x1, H(x1)+.36), (0 if x0*x1 < 0 else (x0+x1)/2, H(0 if x0*x1 < 0 else (x0+x1)/2)+.36), (x0, H(x0)+.36)], .06, tr, -1.5, .01)
bk = mat("#171230", .95)
for tx, s_ in ((-12.3, 1), (12.4, -1), (-17.7, -1), (18.2, 1)):
    for pts, r in (([(0, -.6), (-.08, 1.4), (.12, 2.6), (-.05, 3.6), (-.25, 4.5)], .1), ([(0, 1.7), (-.5, 2.4), (-.55, 3.1)], .06), ([(.08, 2.4), (.55, 3.0), (.6, 3.6)], .06), ([(-.45, 2.3), (-.95, 2.6)], .04), ([(.45, 2.9), (.95, 3.1)], .035)): tube("br", [(tx+s_*x, 1.5, z+.2) for x, z in pts], r, bk)
for k in range(150):
    x = random.uniform(-26, 26); z = random.uniform(3.5, 17)
    if x*x+(z-5.6)**2 > 50: ball("star", random.uniform(.03, .075), mat("#ffffff", 1, emit=4), None, (x, 32, z), 8)
bt = mat("#1d1238", .9)
for x, z, q in ((-5.2, 8.6, 1), (5.6, 9.4, .8), (3.9, 11.2, .55), (-7.3, 11, .6)): prism("bat", [(0, .1), (.12, .22), (.18, .1), (.6, .32), (1.05, .05), (.75, .03), (.62, -.14), (.36, -.02), (0, -.26), (-.36, -.02), (-.62, -.14), (-.75, .03), (-1.05, .05), (-.6, .32), (-.18, .1), (-.12, .22)], .03, bt, None, (x, 20, z), X90, .003).scale = (q,)*3
[area((x, -2.6, 2.4), (x, -1, .2), 14, 1.2, "#ffb04a") for x in (-9.4, 9.4)]; [area((x+4, -7, 5), (x, 0, 2.5), 360, 4, "#fff0e0") for x in (-12, 6)]; area((0, 10, 12), (0, 0, 2), 900, 6, "#8fb4ff")
o = cam(0, 1, [(0, (0, -60, 3.6))], [(0, (0, 0, 3.15))], 52.7); sc.camera = o; sc.frame_set(0)
sc.render.resolution_x, sc.render.resolution_y = 2560, 1440; sc.render.resolution_percentage = globals().get('YUZDE', 100); sc.eevee.taa_render_samples = 64; sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = B+"banner_strangewick.png"; bpy.ops.render.render(write_still=True); print("BANNEROK")
