# TRUE STORIES 2D ortak hikaye kütüphanesi (JARVIS). Önce END tanımla, sonra exec et.
# Gerçek kişi yüzü / logo / arma YOK. Kupa genel bir altın kupa çizimi.
import bpy, math, random, os
from mathutils import Vector
D = r"C:\Users\burak\Desktop\Claude\ts2"
exec(open(D + r"\ts2_toon.py", encoding="utf-8").read(), globals())
sc = bpy.context.scene

# ---------- temizlik ----------
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.actions, bpy.data.cameras, bpy.data.lights):
    for x in list(coll):
        if x.users == 0: coll.remove(x)

END = globals().get('END', 1386)
sc.render.fps = 30; sc.render.fps_base = 1.0; sc.frame_start = 1; sc.frame_end = END
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = 100
sc.render.engine = 'BLENDER_EEVEE'
sc.view_settings.view_transform = 'Standard'
try: sc.view_settings.look = 'None'
except Exception: pass
try: sc.eevee.taa_render_samples = 16
except Exception: pass
motion_settings(sc)
w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.3, 0.45, 0.7, 1)
cd = bpy.data.cameras.new("Cam"); cd.lens = 30; cd.clip_end = 500
cam = bpy.data.objects.new("Cam", cd); sc.collection.objects.link(cam); sc.camera = cam

FONT = None
for fp in (r"C:\Windows\Fonts\ariblk.ttf", r"C:\Windows\Fonts\impact.ttf"):
    if os.path.exists(fp): FONT = bpy.data.fonts.load(fp, check_existing=True); break

# ---------- yardımcılar ----------
def EM(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def R(name, w, h, rgb, loc, ol=0.0, parent=None):
    o = _poly(name, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], rgb, ol); o.location = loc
    if parent: o.parent = parent
    return o
def C(name, r, rgb, loc, rx=1, ry=1, ol=0.03, parent=None):
    o = _ellipse(name, r, rx, ry, rgb, ol); o.location = loc
    if parent: o.parent = parent
    return o
def PL(name, pts, rgb, loc, ol=0.03, parent=None):
    o = _poly(name, pts, rgb, ol); o.location = loc
    if parent: o.parent = parent
    return o
def S(name, pts, w, rgb, loc=(0, 0, 0), parent=None):
    o = _stroke(name, pts, w, rgb); o.location = loc
    if parent: o.parent = parent
    return o
def T(name, body, loc, size, rgb=(1, 0.85, 0.15), parent=None, ol=True):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    if FONT: cu.font = FONT
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (math.radians(90), 0, 0)
    cu.materials.append(flat(_col(rgb), rgb))
    if parent: o.parent = parent
    if ol:
        c2 = cu.copy(); c2.offset = size * 0.07; c2.materials.clear(); c2.materials.append(flat("black", BLACK))
        o2 = bpy.data.objects.new(name + "_ol", c2); sc.collection.objects.link(o2); o2.parent = o; o2.location = (0, 0, -0.01)
    return o

# G2: düzlem grubu. İçindeki parçalar (x, y=yukarı, d=kameraya doğru) koordinatıyla yerleşir.
def G2(name, loc, parent=None, onhand=False):
    g = EM(name, loc, parent); g.rotation_euler = (0, 0, 0) if onhand else (math.radians(90), 0, 0); return g
def gp(o, g, x, y, d=0.0):
    o.parent = g; o.rotation_euler = (0, 0, 0); o.location = (x, y, d); return o
def gs(o, g, x=0, y=0, d=0.0):
    o.parent = g; o.rotation_euler = (math.radians(-90), 0, 0); o.location = (x, y, d); return o

def span(o, f0, f1=None):
    if f0 > 1: _vis(o, False, 1); _vis(o, True, f0)
    if f1: _vis(o, False, f1)
def keys(o, path, pts, index=-1):
    for f, v in pts:
        if index >= 0:
            getattr(o, path)[index] = v; o.keyframe_insert(path, index=index, frame=f)
        else:
            setattr(o, path, v); o.keyframe_insert(path, frame=f)
def popin(o, f, s=1.0, d=8):
    for ff, k in ((f - 1, 0.001), (f + d * 0.6, s * 1.18), (f + d, s * 0.95), (f + d * 1.3, s)):
        o.scale = (k, k, k); o.keyframe_insert("scale", frame=int(ff))
def popout(o, f, s=1.0, d=6):
    for ff, k in ((f - 1, s), (f + d * 0.4, s * 1.15), (f + d, 0.001)):
        o.scale = (k, k, k); o.keyframe_insert("scale", frame=int(ff))
def _fc(o, path, idx):
    return next(f for f in _fcurves(o) if f.data_path == path and f.array_index == idx)
def linear(o, path, idx, per_frame):
    """Sürekli doğrusal hareket (dönme / kayma)."""
    o.keyframe_insert(path, index=idx, frame=1)
    fc = _fc(o, path, idx); base = getattr(o, path)[idx]
    m = fc.modifiers.new('GENERATOR'); m.coefficients = (base - per_frame, per_frame)
def spin(o, speed): linear(o, "rotation_euler", 1, speed)
def pulse(o, amp, period, phase=0.0):
    for i in (0, 1, 2): _wave_mod(o, "scale", i, amp, period, phase)

PAL = [(1, 0.25, 0.25), (1, 0.85, 0.15), (0.25, 0.55, 1), (0.3, 0.85, 0.35), (1, 1, 1), (1, 0.5, 0.8)]
def confetti(name, cx, z0, width, f0, f1, n=60, seed=1, y=-0.5):
    r = random.Random(seed); g = EM(name, (cx, y, 0))
    for i in range(n):
        q = R(f"{name}{i}", 0.07, 0.04, r.choice(PAL), (r.uniform(-width / 2, width / 2), r.uniform(-0.7, 0.7), 0), 0, g)
        fall = r.uniform(0.02, 0.04); zs = z0 + r.uniform(0, 2.8)
        q.keyframe_insert("location", index=2, frame=f0)
        m = _fc(q, "location", 2).modifiers.new('GENERATOR'); m.coefficients = (zs + fall * f0, -fall)
        _wave_mod(q, "rotation_euler", 1, 1.3, r.randint(14, 30), r.random() * 6)
        _wave_mod(q, "location", 0, 0.1, r.randint(30, 50), r.random() * 6)
    span(g, f0, f1); return g
def sparkles(name, loc, rad, n, f0, f1=None, seed=2, size=0.07, rgb=(1, 0.95, 0.45), parent=None):
    r = random.Random(seed); g = EM(name, loc, parent)
    for i in range(n):
        a = r.random() * 6.283; d = r.uniform(rad * 0.35, rad)
        s = _star(f"{name}{i}", size * r.uniform(0.6, 1.3), rgb); s.parent = g; s.location = (math.cos(a) * d, -0.05 - r.random() * 0.05, math.sin(a) * d)
        ph = r.random() * 6; per = r.randint(10, 18)
        _wave_mod(s, "scale", 0, 0.6, per, ph); _wave_mod(s, "scale", 1, 0.6, per, ph); spin(s, 0.06 * r.choice((-1, 1)))
    if f0 > 1 or f1: span(g, f0, f1)
    return g
def rays(name, loc, r1, n, rgb, f0=1, f1=None, speed=0.01, parent=None):
    pts = []
    for i in range(n * 2):
        a = i * math.pi / n; rr = r1 if i % 2 == 0 else r1 * 0.06
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    o = PL(name, pts, rgb, loc, 0, parent); spin(o, speed)
    if f0 > 1 or f1: span(o, f0, f1)
    return o
def qmark(name, loc, f, size=0.45, rgb=(1, 0.9, 0.2), f_off=None):
    t = T(name, "?", loc, size, rgb); popin(t, f, 1.0, 8); _wave_mod(t, "rotation_euler", 1, 0.25, 16)
    if f_off: popout(t, f_off)
    return t
def puff(name, loc, f, n=7, seed=3):
    r = random.Random(seed); g = EM(name, loc)
    for i in range(n):
        a = i * 6.283 / n; c = C(f"{name}{i}", 0.12, (0.85, 0.85, 0.88), (0, -0.1, 0), ol=0.02, parent=g)
        keys(c, "location", [(f, (0, -0.1, 0)), (f + 14, (math.cos(a) * 0.45, -0.1, math.sin(a) * 0.45))])
        for ff, k in ((f - 1, 0.001), (f + 4, 1.4), (f + 16, 0.001)):
            c.scale = (k, k, k); c.keyframe_insert("scale", frame=ff)
    return g

def floor(name, x0, x1, y0, y1, nx, ny, c1, c2, z=0.0):
    import bmesh
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    dx = (x1 - x0) / nx; dy = (y1 - y0) / ny
    for i in range(nx):
        for j in range(ny):
            vs = [bm.verts.new((x0 + i * dx + a, y0 + j * dy + b, z)) for a, b in ((0, 0), (dx, 0), (dx, dy), (0, dy))]
            f = bm.faces.new(vs); f.material_index = (i + j) % 2
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    me.materials.append(flat(_col(c1), c1)); me.materials.append(flat(_col(c2), c2)); return o
def stripes_floor(name, x0, x1, y0, y1, n, c1, c2, z=0.0):
    return floor(name, x0, x1, y0, y1, 1, n, c1, c2, z)

# ---------- yeni kıyafetler ----------
OUTFITS["police"] = dict(shirt=(0.1, 0.13, 0.33), hat=None, hatc=None, belt=(0.04, 0.04, 0.05))
OUTFITS["coat"] = dict(shirt=(0.55, 0.42, 0.26), hat=None, hatc=None, belt=(0.3, 0.2, 0.1))
OUTFITS["red"] = dict(shirt=(0.85, 0.12, 0.15), hat=None, hatc=None, belt=None)
OUTFITS["visitor"] = dict(shirt=(0.3, 0.52, 0.38), hat=None, hatc=None, belt=None)
OUTFITS["visitor2"] = dict(shirt=(0.62, 0.45, 0.7), hat=None, hatc=None, belt=None)

def police_hat(t):
    h = _poly(t.name + "_bobby", [(-0.26, 0), (0.26, 0), (0.21, 0.2), (0.13, 0.4), (0, 0.47), (-0.13, 0.4), (-0.21, 0.2)], (0.07, 0.09, 0.22), 0.03)
    h.parent = t.bb; h.location = (0, -0.04, H + 0.15)
    b = _star(t.name + "_badge", 0.06, (0.85, 0.86, 0.92)); b.parent = t.bb; b.location = (0, -0.045, H + 0.33)
    for sd, x in (("L", -0.11), ("R", 0.11)):
        bt = _ellipse(t.name + "_btn" + sd, 0.025, 1, 1, (0.85, 0.85, 0.9), 0.01); bt.parent = t.bb; bt.location = (x * 0.4, -0.01, 0.95 - abs(x) * 2)
def flat_cap(t):
    h = _poly(t.name + "_cap", [(-0.32, 0), (0.38, 0.0), (0.3, 0.12), (-0.26, 0.18)], (0.35, 0.28, 0.2), 0.03)
    h.parent = t.bb; h.location = (0, -0.04, H + 0.2)
def toon(name, loc, outfit, skin=0, hair=0, scale=1.0, police=False, cap=False):
    t = Toon(name, loc, outfit, skin, hair, scale, cam)
    if police: police_hat(t)
    if cap: flat_cap(t)
    alive(t); t.blink(1, END, 70 + random.Random(name).randint(0, 30))
    return t
def ex(t, e, f, p=True):
    t.expr(e, f)
    if p: pop(t, f)

# ---------- kupa (genel altın kupa) ----------
GOLD = (1, 0.78, 0.15); GOLDD = (0.82, 0.55, 0.08)
def make_cup(name, loc, s=1.0, parent=None, onhand=False):
    g = G2(name, loc, parent, onhand); g.scale = (s, s, s)
    gp(_poly(name + "_base", [(-0.12, 0), (0.12, 0), (0.1, 0.09), (-0.1, 0.09)], (0.28, 0.16, 0.07), 0.02), g, 0, 0)
    gp(_poly(name + "_stem", [(-0.035, 0.09), (0.035, 0.09), (0.025, 0.24), (-0.025, 0.24)], GOLDD, 0.02), g, 0, 0, 0.001)
    gp(_ellipse(name + "_knob", 0.05, 1.3, 0.55, GOLD, 0.018), g, 0, 0.2, 0.003)
    pts = [(math.cos(math.pi + math.pi * i / 12) * 0.17, 0.5 + math.sin(math.pi + math.pi * i / 12) * 0.27) for i in range(13)]
    gp(_poly(name + "_bowl", pts, GOLD, 0.025), g, 0, 0, 0.002)
    gp(_ellipse(name + "_rim", 0.17, 1, 0.16, GOLDD, 0.02), g, 0, 0.5, 0.004)
    for sx in (-1, 1):
        gs(_stroke(name + "_h%d" % sx, [(sx * 0.16, 0.46), (sx * 0.28, 0.42), (sx * 0.17, 0.3)], 0.026, GOLDD), g, 0, 0, -0.002)
    gs(_stroke(name + "_shine", [(-0.09, 0.44), (-0.11, 0.33)], 0.016, (1, 1, 0.9)), g, 0, 0, 0.006)
    return g

# ---------- Jules Rimet Kupası (1930, Abel Lafleur ö.1953 — kamu malı) — 2D stilize ----------
LAPIS = (0.13, 0.24, 0.66); LAPISD = (0.08, 0.15, 0.45)
make_cup_generic = make_cup
def make_cup(name, loc, s=1.0, parent=None, onhand=False):
    g = G2(name, loc, parent, onhand); g.scale = (s, s, s)
    # lapis taban + altın plaka
    gp(_poly(name + "_base", [(-0.14, 0), (0.14, 0), (0.12, 0.14), (-0.12, 0.14)], LAPIS, 0.022), g, 0, 0)
    gp(_poly(name + "_basef", [(-0.12, 0.0), (-0.06, 0.0), (-0.055, 0.14), (-0.12, 0.14)], LAPISD, 0), g, 0, 0, 0.002)
    gp(_poly(name + "_plq", [(-0.05, 0.045), (0.05, 0.045), (0.05, 0.095), (-0.05, 0.095)], GOLD, 0.01), g, 0, 0, 0.004)
    gp(_poly(name + "_band", [(-0.125, 0.14), (0.125, 0.14), (0.11, 0.175), (-0.11, 0.175)], GOLDD, 0.018), g, 0, 0, 0.001)
    # kanatlar (arkada)
    for sx in (-1, 1):
        w = [(sx * 0.02, 0.33), (sx * 0.15, 0.38), (sx * 0.215, 0.5), (sx * 0.2, 0.6), (sx * 0.13, 0.5), (sx * 0.05, 0.43)]
        gp(_poly(name + "_wing%d" % sx, w, GOLDD, 0.022), g, 0, 0, -0.004)
        for k, (a0, a1) in enumerate((((0.06, 0.4), (0.17, 0.5)), ((0.08, 0.37), (0.19, 0.44)))):
            gs(_stroke(name + "_wl%d%d" % (sx, k), [(sx * a0[0], a0[1]), (sx * a1[0], a1[1])], 0.008, (0.7, 0.45, 0.05)), g, 0, 0, -0.002)
    # tanrıça gövdesi (dökümlü elbise)
    body = [(-0.06, 0.175), (0.06, 0.175), (0.04, 0.3), (0.05, 0.38), (0.028, 0.45), (-0.028, 0.45), (-0.05, 0.38), (-0.04, 0.3)]
    gp(_poly(name + "_body", body, GOLD, 0.022), g, 0, 0, 0.002)
    for k, x in enumerate((-0.02, 0.015)):
        gs(_stroke(name + "_fold%d" % k, [(x, 0.19), (x * 0.6, 0.3), (x * 0.8, 0.4)], 0.007, (0.85, 0.6, 0.08)), g, 0, 0, 0.004)
    gp(_ellipse(name + "_headg", 0.026, 1, 1.1, GOLD, 0.014), g, 0, 0.475, 0.003)
    for sx in (-1, 1):
        gs(_stroke(name + "_arm%d" % sx, [(sx * 0.03, 0.43), (sx * 0.055, 0.49), (sx * 0.06, 0.535)], 0.016, GOLD), g, 0, 0, 0.002)
    # başının üstünde sekizgen kupa
    gp(_poly(name + "_bowl", [(-0.12, 0.64), (0.12, 0.64), (0.085, 0.545), (-0.085, 0.545)], GOLD, 0.022), g, 0, 0, 0.003)
    gp(_poly(name + "_bfoot", [(-0.035, 0.545), (0.035, 0.545), (0.022, 0.52), (-0.022, 0.52)], GOLDD, 0.014), g, 0, 0, 0.003)
    gp(_ellipse(name + "_rim", 0.12, 1, 0.14, GOLDD, 0.016), g, 0, 0.64, 0.005)
    for k, x in enumerate((-0.045, 0.045)):
        gs(_stroke(name + "_fac%d" % k, [(x * 1.25, 0.635), (x, 0.55)], 0.007, (0.82, 0.55, 0.06)), g, 0, 0, 0.005)
    gs(_stroke(name + "_shine", [(-0.075, 0.625), (-0.06, 0.56)], 0.012, (1, 1, 0.88)), g, 0, 0, 0.007)
    gs(_stroke(name + "_shine2", [(-0.03, 0.22), (-0.025, 0.34)], 0.01, (1, 1, 0.88)), g, 0, 0, 0.006)
    return g

# ---------- Pickles (2D siyah-beyaz çoban köpeği) ----------
DOGB = (0.07, 0.07, 0.09); DOGW = (0.97, 0.96, 0.92)
class Dog:
    def __init__(self, name, loc, face=1, scale=1.0):
        self.name = name
        self.root = EM(name, loc); self.root.scale = (scale,) * 3
        self.bb = EM(name + "_bb", parent=self.root)
        c = self.bb.constraints.new('DAMPED_TRACK'); c.target = cam; c.track_axis = 'TRACK_NEGATIVE_Y'
        c2 = self.bb.constraints.new('LIMIT_ROTATION'); c2.use_limit_x = True; c2.use_limit_y = True
        F = self.flip = EM(name + "_flip", parent=self.bb); F.scale = (face, 1, 1)
        p = self.p = {}
        for key, x, y in (("bl", -0.3, 0.012), ("fl", 0.22, 0.012), ("br", -0.2, -0.004), ("fr", 0.32, -0.004)):
            pv = EM(name + "_pv" + key, (x, y, 0.4), F)
            S(name + "_leg" + key, [(0, 0), (0.015, -0.18), (0, -0.35)], 0.05, DOGB, (0, 0, 0), pv)
            C(name + "_ft" + key, 0.055, DOGW, (0.03, -0.003, -0.36), 1.3, 0.7, 0.02, pv)
            p[key] = pv
        tp = self.tail = EM(name + "_tailp", (-0.42, 0.006, 0.58), F)
        S(name + "_tail", [(0, 0), (-0.16, 0.14), (-0.3, 0.1)], 0.06, DOGB, (0, 0, 0), tp)
        C(name + "_tailtip", 0.055, DOGW, (-0.3, -0.003, 0.1), 1.2, 1, 0.02, tp)
        C(name + "_body", 0.33, DOGB, (0, 0, 0.56), 1.4, 0.7, 0.03, F)
        C(name + "_belly", 0.2, DOGW, (0.06, -0.006, 0.47), 1.35, 0.5, 0, F)
        C(name + "_ruff", 0.17, DOGW, (0.34, -0.008, 0.6), 1, 1.05, 0, F)
        S(name + "_collar", [(0.27, 0.76), (0.36, 0.64)], 0.035, (0.85, 0.15, 0.15), (0, -0.014, 0), F)
        hp = self.head = EM(name + "_headp", (0.44, -0.016, 0.8), F)
        PL(name + "_ear1", [(-0.06, 0), (0.06, 0), (-0.03, 0.17)], DOGB, (-0.1, 0.006, 0.14), 0.02, hp)
        C(name + "_head", 0.19, DOGB, (0, 0, 0), 1.05, 0.95, 0.03, hp)
        PL(name + "_ear2", [(-0.06, 0), (0.06, 0), (-0.02, 0.17)], DOGB, (0.02, -0.002, 0.14), 0.02, hp)
        PL(name + "_blaze", [(-0.025, 0.18), (0.025, 0.18), (0.07, -0.02), (0.0, -0.02)], DOGW, (0.02, -0.003, 0), 0, hp)
        C(name + "_muzzle", 0.11, DOGW, (0.17, -0.004, -0.05), 1.45, 0.75, 0.02, hp)
        C(name + "_nose", 0.048, DOGB, (0.33, -0.008, -0.02), 1.1, 0.85, 0, hp)
        S(name + "_mouth", [(0.12, -0.1), (0.22, -0.095), (0.3, -0.07)], 0.012, DOGB, (0, -0.007, 0), hp)
        self.tng = C(name + "_tongue", 0.05, (0.95, 0.45, 0.55), (0.21, -0.002, -0.15), 0.8, 1.25, 0.015, hp)
        ew = self.eye_dot = C(name + "_eyew", 0.055, DOGW, (0.1, -0.006, 0.05), 1, 1.1, 0.012, hp)
        pu = C(name + "_pupil", 0.032, DOGB, (0.012, -0.004, 0), 1, 1.15, 0, ew)
        pu.rotation_euler = (0, 0, 0); pu.location = (0.012, 0, 0.004)
        hl = C(name + "_hl", 0.012, DOGW, (0, 0, 0), ol=0, parent=pu); hl.rotation_euler = (0, 0, 0); hl.location = (0.01, 0.012, 0.003)
        self.eye_star = _star(name + "_estar", 0.075, (1, 0.85, 0.1)); self.eye_star.parent = hp; self.eye_star.location = (0.1, -0.012, 0.05)
        self.eye_shut = S(name + "_eshut", [(0.05, 0.06), (0.1, 0.03), (0.15, 0.06)], 0.016, DOGW, (0, -0.012, 0), hp)
        self.bow = G2(name + "_bow", (0.37, -0.03, 0.66), F)
        gp(_poly(name + "_bw1", [(0, 0), (-0.11, 0.07), (-0.11, -0.07)], (0.85, 0.1, 0.15), 0.015), self.bow, 0, 0)
        gp(_poly(name + "_bw2", [(0, 0), (0.11, 0.07), (0.11, -0.07)], (0.85, 0.1, 0.15), 0.015), self.bow, 0, 0)
        gp(_ellipse(name + "_bwk", 0.03, 1, 1, (0.6, 0.05, 0.1), 0.012), self.bow, 0, 0, 0.003)
        self.bow.scale = (0.001,) * 3
        self.medal = G2(name + "_medal", (0.33, -0.035, 0.46), F)
        gs(_stroke(name + "_rib1", [(-0.06, 0.25), (0, 0.06)], 0.02, (0.2, 0.35, 0.85)), self.medal)
        gs(_stroke(name + "_rib2", [(0.06, 0.25), (0, 0.06)], 0.02, (0.85, 0.2, 0.2)), self.medal)
        gp(_ellipse(name + "_med", 0.07, 1, 1, GOLD, 0.018), self.medal, 0, 0, 0.004)
        gp(_star(name + "_medst", 0.04, GOLDD), self.medal, 0, 0, 0.008)
        self.medal.scale = (0.001,) * 3
        self.eyes("dot", 1); self.tongue(False, 1)
        _wave_mod(self.tail, "rotation_euler", 1, 0.35, 9)
        _wave_mod(self.bb, "scale", 2, 0.025, 26)
        _wave_mod(self.head, "rotation_euler", 1, 0.05, 40)
    def eyes(self, which, f):
        _vis(self.eye_dot, which == "dot", f); _vis(self.eye_star, which == "star", f); _vis(self.eye_shut, which == "shut", f)
    def tongue(self, show, f): _vis(self.tng, show, f)
    def walk(self, f0, f1, dx, step=5, legs_to=None):
        r = self.root; st = r.location.copy(); r.keyframe_insert("location", frame=f0)
        r.location = st + Vector((dx, 0, 0)); r.keyframe_insert("location", frame=f1)
        for fc in _fcurves(r):
            if fc.data_path == "location":
                for k in fc.keyframe_points: k.interpolation = 'LINEAR'
        f = f0; i = 0
        while f <= f1:
            a = 0.5 if i % 2 == 0 else -0.5
            for k, sgn in (("fl", 1), ("br", 1), ("fr", -1), ("bl", -1)):
                pv = self.p[k]; pv.rotation_euler[1] = a * sgn; pv.keyframe_insert("rotation_euler", index=1, frame=f)
            self.flip.location.z = 0.05 if i % 2 else 0; self.flip.keyframe_insert("location", index=2, frame=f)
            f += step; i += 1
        for k in self.p:
            self.p[k].rotation_euler[1] = 0; self.p[k].keyframe_insert("rotation_euler", index=1, frame=f1 + 3)
        self.flip.location.z = 0; self.flip.keyframe_insert("location", index=2, frame=f1 + 3)
    def sniff(self, f0, f1, rate=4):
        f = f0; i = 0; h = self.head
        while f < f1:
            h.rotation_euler[1] = 0.35 + (0.12 if i % 2 else 0); h.keyframe_insert("rotation_euler", index=1, frame=f)
            h.location.z = 0.68 + (0.03 if i % 2 else 0); h.keyframe_insert("location", index=2, frame=f)
            f += rate; i += 1
        h.rotation_euler[1] = 0; h.keyframe_insert("rotation_euler", index=1, frame=f1 + 4)
        h.location.z = 0.8; h.keyframe_insert("location", index=2, frame=f1 + 4)
    def tilt(self, f, ang=-0.35):
        h = self.head
        for ff, a in ((f - 1, 0), (f + 5, ang * 1.15), (f + 9, ang)):
            h.rotation_euler[1] = a; h.keyframe_insert("rotation_euler", index=1, frame=ff)
    def untilt(self, f):
        h = self.head; h.rotation_euler[1] = 0; h.keyframe_insert("rotation_euler", index=1, frame=f)
    def hop(self, f, h=0.25):
        for ff, z in ((f, 0), (f + 5, h), (f + 10, 0)):
            self.bb.location.z = z; self.bb.keyframe_insert("location", index=2, frame=ff)
    def pop_head(self, f, s=1.2):
        h = self.head
        for ff, k in ((f - 1, 1), (f + 3, s), (f + 8, 0.95), (f + 12, 1)):
            h.scale = (k, k, k); h.keyframe_insert("scale", frame=ff)

ALL_TOONS = []; ALL_DOGS = []
def T_(name, loc, outfit, **kw):
    t = toon(name, loc, outfit, **kw); ALL_TOONS.append(t); return t
def D_(name, loc, face=1, scale=1.0):
    d = Dog(name, loc, face, scale); ALL_DOGS.append(d); return d


# ---------- ortak ekler ----------
OUTFITS["khaki"] = dict(shirt=(0.5, 0.45, 0.28), hat=None, hatc=None, belt=(0.35, 0.25, 0.12))
OUTFITS["grey"] = dict(shirt=(0.45, 0.48, 0.44), hat=None, hatc=None, belt=(0.15, 0.13, 0.1))
OUTFITS["labcoat"] = dict(shirt=(0.95, 0.95, 0.97), hat=None, hatc=None, belt=None)
OUTFITS["navy"] = dict(shirt=(0.12, 0.16, 0.35), hat=None, hatc=None, belt=None)
def hat_poly(t, key, pts, rgb, z=0.15, d=-0.04):
    h = _poly(t.name + "_" + key, pts, rgb, 0.03); h.parent = t.bb; h.location = (0, d, H + z); return h
def peaked_cap(t, rgb=(0.45, 0.4, 0.25)):
    hat_poly(t, "pcap", [(-0.27, 0), (0.27, 0), (0.24, 0.16), (-0.24, 0.16)], rgb, 0.17)
    hat_poly(t, "pvis", [(-0.05, 0), (0.36, -0.02), (0.3, 0.05), (-0.05, 0.05)], (0.2, 0.15, 0.08), 0.15, -0.05)
def spike_helmet(t, rgb=(0.5, 0.52, 0.46)):
    hat_poly(t, "phel", [(-0.27, 0), (0.27, 0), (0.24, 0.12), (0.14, 0.24), (0, 0.27), (-0.14, 0.24), (-0.24, 0.12)], rgb, 0.12)
    hat_poly(t, "pspk", [(-0.035, 0), (0.035, 0), (0, 0.16)], rgb, 0.38)
def captain_hat(t):
    hat_poly(t, "chat", [(-0.28, 0), (0.28, 0), (0.32, 0.14), (-0.32, 0.14)], (0.97, 0.97, 0.97), 0.17)
    hat_poly(t, "cband", [(-0.27, 0), (0.27, 0), (0.27, 0.06), (-0.27, 0.06)], (0.1, 0.12, 0.3), 0.15, -0.05)
    b = _star(t.name + "_cbadge", 0.05, GOLD); b.parent = t.bb; b.location = (0, -0.06, H + 0.24)
def T2(name, loc, outfit, hat=None, **kw):
    t = T_(name, loc, outfit, **kw)
    if hat: hat(t)
    return t
def make_ball(name, loc, s=1.0, parent=None, onhand=False, rgb=(0.55, 0.33, 0.15), patch=(0.4, 0.22, 0.08)):
    g = G2(name, loc, parent, onhand); g.scale = (s, s, s)
    gp(_ellipse(name + "_b", 0.17, 1, 1, rgb, 0.025), g, 0, 0)
    for k in range(3):
        gs(_stroke(name + "_s%d" % k, [(-0.16, -0.08 + k * 0.08), (0, -0.05 + k * 0.08), (0.16, -0.08 + k * 0.08)], 0.01, patch), g, 0, 0, 0.004)
    gs(_stroke(name + "_lace", [(-0.03, 0.12), (0.03, 0.12)], 0.02, (0.9, 0.85, 0.7)), g, 0, 0, 0.006)
    return g
def snow(name, cx, z0, width, f0, f1, n=80, seed=7, y=-0.6):
    r = random.Random(seed); g = EM(name, (cx, y, 0))
    for i in range(n):
        q = C(f"{name}{i}", r.uniform(0.02, 0.045), (1, 1, 1), (r.uniform(-width / 2, width / 2), r.uniform(-1.5, 2.5), 0), ol=0, parent=g)
        fall = r.uniform(0.006, 0.014); zs = z0 + r.uniform(0, 4)
        q.keyframe_insert("location", index=2, frame=f0)
        m = _fc(q, "location", 2).modifiers.new('GENERATOR'); m.coefficients = (zs + fall * f0, -fall)
        _wave_mod(q, "location", 0, 0.08, r.randint(40, 70), r.random() * 6)
    if f0 > 1 or f1: span(g, f0, f1)
    return g
def notes(name, loc, f0, f1, n=6, seed=12, rgb=(1, 0.95, 0.6)):
    r = random.Random(seed); g = EM(name, loc)
    for i in range(n):
        ng = G2(f"{name}{i}", (r.uniform(-0.6, 0.6), 0, 0), g)
        gp(_ellipse(f"{name}{i}_h", 0.07, 1.3, 1, rgb, 0.018), ng, 0, 0)
        gs(_stroke(f"{name}{i}_st", [(0.08, 0.0), (0.08, 0.28), (0.18, 0.22)], 0.02, rgb), ng, 0, 0, 0.002)
        st = f0 + i * 8
        keys(ng, "location", [(st, (ng.location.x, 0, 0)), (st + 45, (ng.location.x + r.uniform(-0.4, 0.4), 0, 1.3))])
        ng.scale = (0.001,) * 3; popin(ng, st, 1.0, 6); popout(ng, st + 40)
        _wave_mod(ng, "rotation_euler", 1, 0.3, 14, i)
    return g
def flash(name, loc, frames, size=0.5):
    o = _star(name, size, (1, 0.85, 0.3)); o.location = loc; _vis(o, False, 1)
    for f in frames: _vis(o, True, f); _vis(o, False, f + 3)
    return o
def finalize(SHOTS, path, shake=0.01):
    camera_shots(cam, SHOTS, shake=shake)
    objs = []
    for t in ALL_TOONS: objs += [t.root, t.bb] + list(t.p.values())
    for d in ALL_DOGS: objs += [d.root, d.bb, d.flip, d.head] + list(d.p.values())
    smooth(objs)
    for d in ALL_DOGS:
        for fc in _fcurves(d.root):
            if fc.data_path == "location":
                for k in fc.keyframe_points: k.interpolation = 'LINEAR'
    sc.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=path)
def sh(f0, f1, X, p0, p1, t0, t1=None):
    t1 = t1 or t0
    ad = lambda v: (v[0] + X, v[1], v[2])
    return (f0, f1, ad(p0), ad(p1), ad(t0), ad(t1))

# ---------- WhisperX kelime zamanları → kare (ifade/ağız/efekt senkronu) ----------
WORDS = None; TIMING = None
def load_words(words_json, timing_json):
    """words.json (ts2_align) + timing.json (beat başlangıçları) yükle."""
    global WORDS, TIMING
    import json as _j
    WORDS = _j.load(open(words_json, encoding="utf-8"))["words"]; TIMING = _j.load(open(timing_json, encoding="utf-8"))
def wf(beat, word, fps=30, end=False):
    """beat'teki kelimenin (indeks ya da metin parçası) söylendiği kare. ex(t,'shock',wf(1,'stolen'))"""
    ws = WORDS[beat]
    k = word if isinstance(word, int) else next(i for i, x in enumerate(ws) if word.lower() in x["w"].lower())
    return int(round((TIMING["starts"][beat] + ws[k]["e" if end else "s"]) * fps)) + 1
