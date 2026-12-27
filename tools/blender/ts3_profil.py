# Odd Hollow profil fotoğrafı: ay önünde eğri ev, yanan tek pencerede gölge
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py", "ts3_kasaba.py", "ts3_blok2.py", "ts3_sahne.py"): exec(open(B+q, encoding="utf-8").read())
sc = reset(1); random.seed(3); s = lights(sun=(58, 0, -38), power=3.0, sky="#0b1240", warm="#ffd0a0", fill=.95)
RP = next(n for n in sc.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp
RP.elements[0].color = hexc("#ff8f5a"); RP.elements[1].color = hexc("#3b1f86"); RP.elements[1].position = .36
kid = cast('kid'); KS = 1.06; act(kid, 0, pos=(-.03, -1.12, 1.2), turn=4, head=(4, -5, 6), hl=(-.56, -.2, 1.3), hr=(.3, -.36, .6), eye=1.1, brow=(.7, 0), mouth=(1.15, .9)); kid.bake(0, 1); kid.root.scale = (KS,)*3
bpy.data.batch_remove([o for o in bpy.data.objects if any(k in o.name for k in ("_ul.", "_ll.", "_sho", "_sole", "_pel", "_ft."))])
X90 = (R(90), 0, 0)
def P(n, pts, th, m, y=0, bev=.03, par=None): return prism(n, pts, th, m, par, (0, y, 0), X90, bev)
def warp(x, z): return (x+.16*math.sin(z*.85)+.035*z, z)         # ev yukarı doğru eğrilir
def Q(n, x0, x1, z0, z1, th, m, y, bev=.02): return P(n, [warp(x0, z0), warp(x1, z0), warp(x1, z1), warp(x0, z1)], th, m, y, bev)
# ay
loft("moon", [(0, 4.3, 4.3), (.05, 4.3, 4.3)], mat("#ffe9a8", 1, emit=.9), None, (.35, 9, 4.35), axis='y', n=96)
for x, z, r in ((-2.9, 5.9, .5), (2.9, 6.3, .6), (3.4, 4.2, .4), (-3.4, 4.2, .35)): loft("cr", [(0, r, r), (.02, r, r)], mat("#f3cf7c", 1, emit=.8), None, (.35+x*.95, 8.9, z), axis='y', n=40)
# tepe
hill = mat("#4c8f4a", .95, bump=.5); ball("hill", (7, 5, 2.2), hill, None, (0, 2, -1.75), 64); ball("h2", (6, 3, 2.2), mat("#5b3f8f", 1), None, (-6, 6, -.9), 48); ball("h3", (6, 3, 2.2), mat("#5b3f8f", 1), None, (6.5, 6, -1.1), 48)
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
# yol, çit, kuru ağaç
for k, (x, y, z) in enumerate([(.1, -1.95, .22), (-.1, -2.5, .1), (.12, -3.0, -.02)]): ball("pt", (.42, .22, .12), mat("#8f8cb8", .9), None, (x, y, z), 20)
def H(x, y): q = 1-(x/7)**2-((y-2)/5)**2; return -1.75+2.2*math.sqrt(max(0, q))
for x in (-3.0, -2.5, -2.0, 2.1, 2.6, 3.1):
    y = -1.5; h = H(x, y); t = .08*math.sin(x*9); P("fn", [(x-.1, h-.2), (x+.1, h-.2), (x+.1+t, h+.72), (x+t, h+.88), (x-.1+t, h+.7)], .08, trim, y, .015)
for x in (-2.5, 2.6): P("fr", [(x-.72, H(x-.7, -1.5)+.28), (x+.72, H(x+.7, -1.5)+.28), (x+.72, H(x+.7, -1.5)+.38), (x-.72, H(x-.7, -1.5)+.38)], .06, trim, -1.42, .01)
bk = mat("#171230", .95); tx = -2.75
for pts, r in (([(tx, .5, -.2), (tx-.08, .5, 1.4), (tx+.12, .5, 2.6), (tx-.05, .5, 3.6), (tx-.25, .5, 4.3)], .09), ([(tx, .5, 1.7), (tx-.5, .5, 2.4), (tx-.55, .5, 3.1)], .06), ([(tx+.08, .5, 2.4), (tx+.55, .5, 3.0), (tx+.6, .5, 3.6)], .06), ([(tx-.45, .5, 2.3), (tx-.95, .5, 2.6)], .04), ([(tx+.45, .5, 2.9), (tx+.95, .5, 3.1)], .035)): tube("br", pts, r, bk)
for k in range(40):
    x = random.uniform(-6.5, 6.5); z = random.uniform(4.5, 9.5)
    if (x-.35)**2+(z-4.35)**2 > 21: ball("star", random.uniform(.02, .05), mat("#ffffff", 1, emit=4), None, (x, 10, z), 8)
area((0, -2.6, 2.4), (0, -1, .2), 14, 1.2, "#ffb04a"); area((5, 5, 6), (0, 0, 3), 700, 2, "#8fb4ff"); area((-5, -6, 4), (0, 0, 2.5), 420, 4, "#fff0e0")
o = cam(0, 1, [(0, (.25, -13, 2.2))], [(0, (.2, 0, 3.05))], 66); sc.camera = o; sc.frame_set(0)
sc.render.resolution_x = sc.render.resolution_y = 1080; sc.eevee.taa_render_samples = 64; sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = B+"profil_oddhollow.png"
