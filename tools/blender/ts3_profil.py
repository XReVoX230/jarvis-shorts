# Odd Hollow profil fotoğrafı: ay önünde eğri ev, yanan tek pencerede gölge
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
exec(open(B+"ts3_kit.py", encoding="utf-8").read())
sc = reset(1); random.seed(3); s = lights(sun=(58, 0, -38), power=1.5, sky="#0b1240", warm="#8fa4ff", fill=.75)
RP = next(n for n in sc.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp
RP.elements[0].color = hexc("#3f3f9c"); RP.elements[1].color = hexc("#0a0f38")
X90 = (R(90), 0, 0)
def P(n, pts, th, m, y=0, bev=.03, par=None): return prism(n, pts, th, m, par, (0, y, 0), X90, bev)
def warp(x, z): return (x+.16*math.sin(z*.85)+.035*z, z)         # ev yukarı doğru eğrilir
def Q(n, x0, x1, z0, z1, th, m, y, bev=.02): return P(n, [warp(x0, z0), warp(x1, z0), warp(x1, z1), warp(x0, z1)], th, m, y, bev)
# ay
loft("moon", [(0, 4.3, 4.3), (.05, 4.3, 4.3)], mat("#ffd76a", 1, emit=.75), None, (.35, 9, 4.35), axis='y', n=96)
for x, z, r in ((-2.9, 5.9, .5), (2.9, 6.3, .6), (3.4, 4.2, .4), (-3.4, 4.2, .35)): loft("cr", [(0, r, r), (.02, r, r)], mat("#eebb4e", 1, emit=.7), None, (.35+x*.95, 8.9, z), axis='y', n=40)
# tepe
hill = mat("#27406b", .95, bump=.5); ball("hill", (7, 5, 2.2), hill, None, (0, 2, -1.75), 64); ball("h2", (6, 3, 2.2), mat("#1c2b58", 1), None, (-6, 6, -.9), 48); ball("h3", (6, 3, 2.2), mat("#1c2b58", 1), None, (6.5, 6, -1.1), 48)
wall = mat("#7a5bb5", .85, bump=.25); wal2 = mat("#6a4da3", .85, bump=.25); roof = mat("#3a3a86", .75, bump=.6); trim = mat("#c9b6ee", .6); dark = mat("#120c22", .9)
Q("core", -1.12, 1.12, .3, 2.1, 1.6, mat("#120c22", .9), 0); Q("core", -1.18, 1.18, 2.0, 3.8, 1.6, mat("#120c22", .9), 0)
z = .25; i = 0
while z < 3.9:
    w = 1.22+.05*z; Q("pl", -w, w, z, z+.29, 1.9+(.04 if i % 2 else 0), wall if i % 2 else wal2, 0, .03); z += .3; i += 1
for sx in (-1, 1):
    for k in range(6): zz = .25+k*.61; Q("tr", sx*(1.24+.05*zz)-.08, sx*(1.24+.05*zz)+.08, zz, zz+.62, 2.05, trim, 0, .02)
# çatı: eğri cadı şapkası
a, b = warp(-1.85, 3.75)[0], warp(1.95, 3.75)[0]
P("roof", [(a, 3.72), (b, 3.85), (1.05, 4.75), (.92, 5.6), (1.25, 6.35), (.62, 5.85), (.05, 4.9)], 2.5, roof, 0, .06)
P("rt", [(a-.05, 3.62), (b+.05, 3.75), (b, 3.95), (a, 3.82)], 2.65, trim, 0, .04)
P("chm", [(-.98, 4.2), (-.55, 4.2), (-.68, 5.25), (-1.12, 5.2)], .45, mat("#8a4a5a", .9, bump=.5), .5); P("cht", [(-1.22, 5.17), (-.6, 5.24), (-.62, 5.4), (-1.24, 5.33)], .6, trim, .5)
# yanan pencere + gölge
Q("wf", -.82, .82, 1.72, 3.5, .2, trim, -1.0, .04); Q("wg", -.68, .68, 1.86, 3.36, .1, mat("#ff8a12", .6, emit=1.5), -1.09, .01)
def sh(n, x, z, rx, rz, m, y): xx, zz = warp(x, z); return loft(n, [(0, rx, rz), (.03, rx, rz)], m, None, (xx, y, zz), axis='y', n=40, p=2.8)
P("sb", [(warp(x, 1.87)[0], z) for x, z in ((-.5, 1.87), (.5, 1.87), (.48, 2.12), (.36, 2.27), (-.36, 2.27), (-.48, 2.12))], .03, dark, -1.17, .01); sh("shd", 0, 2.62, .36, .4, dark, -1.19)
for sx in (-1, 1): loft("eye", [(0, .1, .115), (.02, .1, .115)], mat("#ffffff", .5, emit=3), None, (warp(sx*.155, 2.66)[0], -1.23, 2.66), axis='y', n=32)
Q("ws", -.98, .98, 1.6, 1.76, .5, trim, -1.05, .04)
hx, hz = warp(.53, 2.72); loft("pm", [(0, .1, .1), (.03, .1, .1)], dark, None, (hx, -1.2, hz), axis='y', n=24)
for k in range(4): capsule("fg", .03, .026, .2, dark, None, (hx-.085+k*.055, -1.2, hz+.05)).rotation_euler = (0, R(-16+k*10), 0)
# kapı
Q("df", -.42, .42, .22, 1.42, .16, trim, -.98, .04); Q("dr", -.32, .32, .22, 1.32, .12, mat("#a8323e", .5, coat=.3), -1.05, .03); ball("kn", .05, mat("#ffcf4d", .3, metal=1), None, (.32, -1.15, .75), 14); box("st", (1.2, .7, .2), mat("#8f8cb8", .9), None, (.05, -1.3, .3), .04)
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
area((0, -2.6, 2.4), (0, -1, .2), 60, 1.2, "#ffb04a"); area((5, 5, 6), (0, 0, 3), 700, 2, "#8fb4ff"); area((-5, -6, 4), (0, 0, 2.5), 330, 4, "#b49cff")
o = cam(0, 1, [(0, (.25, -13, 2.2))], [(0, (.2, 0, 3.15))], 59); sc.camera = o; sc.frame_set(0)
sc.render.resolution_x = sc.render.resolution_y = 1080; sc.eevee.taa_render_samples = 64; sc.render.image_settings.media_type = 'IMAGE'; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = B+"profil_oddhollow.png"
