# ts3_kit.py: 3D karakter ve sahne kiti (oyuncak/vinil tarzı, kendi tasarımımız)
import bpy, math, random
from mathutils import Vector, Euler, Quaternion, Matrix
V = Vector; R = math.radians
_cnt = [0]
def uq(n): _cnt[0] += 1; return "%s.%06d" % (n, _cnt[0])
def reset(end=200):
    bpy.data.batch_remove(list(bpy.data.objects))
    for c in (bpy.data.meshes, bpy.data.materials, bpy.data.curves, bpy.data.lights, bpy.data.cameras, bpy.data.actions): bpy.data.batch_remove(list(c))
    _m.clear()
    s = bpy.context.scene; s.timeline_markers.clear(); s.frame_start = 0; s.frame_end = end; s.render.fps = 30
    s.use_nodes = False if hasattr(s, "use_nodes") else None
    s.render.engine = 'BLENDER_EEVEE'; s.render.resolution_x = 1080; s.render.resolution_y = 1920; s.render.film_transparent = False
    e = s.eevee; e.use_raytracing = True; e.use_shadows = True; e.taa_render_samples = 24; e.shadow_ray_count = 2
    s.view_settings.view_transform = 'AgX'
    for l in ('AgX - Punchy', 'AgX - Medium High Contrast', 'None'):
        try: s.view_settings.look = l; break
        except Exception: pass
    s.view_settings.exposure = 0.6
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    return s
def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (1,)
_m = {}
def mat(h, rough=.55, sss=0, coat=0, metal=0, emit=0, bump=0, alpha=1, trans=0):
    k = (h, rough, sss, coat, metal, emit, bump, alpha, trans)
    if k in _m:
        try: _m[k].name; return _m[k]
        except ReferenceError: pass
    m = bpy.data.materials.new("m"+h); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); c = hexc(h)
    def st(n, v):
        if n in b.inputs: b.inputs[n].default_value = v
    st("Base Color", c); st("Roughness", rough); st("Subsurface Weight", sss); st("Subsurface Radius", (.25, .1, .06)); st("Subsurface Scale", .12); st("Coat Weight", coat); st("Metallic", metal); st("Transmission Weight", trans); st("Alpha", alpha)
    if emit: st("Emission Color", c); st("Emission Strength", emit)
    if bump:
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 90; q = nt.nodes.new("ShaderNodeBump"); q.inputs["Strength"].default_value = bump; q.inputs["Distance"].default_value = .01
        tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); nt.links.new(n.outputs[0], q.inputs["Height"]); nt.links.new(q.outputs[0], b.inputs["Normal"])
    if alpha < 1: m.surface_render_method = 'BLENDED'
    _m[k] = m; return m
def obj(name, vs, fs, m, par=None, loc=(0, 0, 0), smooth=True, sub=0, bev=0):
    name = uq(name); me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs], [], fs); me.update()
    if smooth: me.polygons.foreach_set("use_smooth", [True]*len(me.polygons))
    if m: me.materials.append(m)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = loc
    if par: o.parent = par
    if bev: x = o.modifiers.new("b", 'BEVEL'); x.width = bev; x.segments = 3; x.limit_method = 'ANGLE'
    if sub: x = o.modifiers.new("s", 'SUBSURF'); x.levels = sub; x.render_levels = sub
    return o
def empty(name, par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new(uq(name), None); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = par; o.empty_display_size = .1; return o
def loft(name, rings, m, par=None, loc=(0, 0, 0), n=28, axis='z', p=2.0, sub=0):
    """rings: (t, rx, ry, cx, cy); p>2 köşeli kesit"""
    vs = []; fs = []
    for t, rx, ry, *c in rings:
        cx, cy = (c+[0, 0])[:2]
        for i in range(n):
            a = 2*math.pi*i/n; ca, sa = math.cos(a), math.sin(a)
            x = cx+rx*math.copysign(abs(ca)**(2/p), ca); y = cy+ry*math.copysign(abs(sa)**(2/p), sa)
            vs.append((x, y, t) if axis == 'z' else (x, t, y))
    k = len(rings)
    for j in range(k-1):
        for i in range(n):
            q = (j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i); fs.append(q if axis == 'z' else q[::-1])
    a = tuple(range(n))[::-1]; b = tuple(range((k-1)*n, k*n)); fs += [a, b] if axis == 'z' else [a[::-1], b[::-1]]
    return obj(name, vs, fs, m, par, loc, sub=sub)
def ball(name, r, m, par=None, loc=(0, 0, 0), n=28):
    r = (r, r, r) if not hasattr(r, '__len__') else r
    return loft(name, [(-r[2]*math.cos(math.pi*(j+.02)/(n//2+.04)), r[0]*math.sin(math.pi*(j+.02)/(n//2+.04)), r[1]*math.sin(math.pi*(j+.02)/(n//2+.04))) for j in range(n//2+1)], m, par, loc, n)
def capsule(name, r0, r1, L, m, par=None, loc=(0, 0, 0)):
    a = [(-r0*math.cos(t), r0*math.sin(t)+.0005, r0*math.sin(t)+.0005) for t in [math.pi/2*i/6 for i in range(6)]]
    b = [(L+r1*math.sin(t), r1*math.cos(t)+.0005, r1*math.cos(t)+.0005) for t in [math.pi/2*i/6 for i in range(1, 7)]]
    return loft(name, a+[(0, r0, r0), (L*.5, (r0+r1)/2, (r0+r1)/2), (L, r1, r1)]+b, m, par, loc, 20)
def box(name, s, m, par=None, loc=(0, 0, 0), bev=.02):
    x, y, z = [a/2 for a in s]
    return obj(name, [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)],
               [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, par, loc, smooth=False, bev=bev)
def prism(name, pts, th, m, par=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.02):
    """xy çokgeni, z kalınlık"""
    n = len(pts); vs = [(x, y, -th/2) for x, y in pts]+[(x, y, th/2) for x, y in pts]
    fs = [tuple(range(n))[::-1], tuple(range(n, 2*n))]+[(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]
    o = obj(name, vs, fs, m, par, loc, smooth=False, bev=bev); o.rotation_euler = rot; return o
def tube(name, pts, r, m, par=None, loc=(0, 0, 0), cyc=False):
    name = uq(name); c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True
    s = c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    s.use_endpoint_u = not cyc; s.use_cyclic_u = cyc; s.order_u = 3; c.materials.append(m)
    o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = par; return o
def text3(name, t, size, m, par=None, loc=(0, 0, 0), rot=(R(90), 0, 0), ext=.05, bev=.012, wrap=0):
    name = uq(name); c = bpy.data.curves.new(name, 'FONT'); c.body = t; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = ext*size; c.bevel_depth = bev*size; c.bevel_resolution = 2; c.materials.append(m)
    for f in (r"C:\Windows\Fonts\ariblk.ttf", r"C:\Windows\Fonts\arialbd.ttf"):
        try: c.font = bpy.data.fonts.load(f, check_existing=True); break
        except Exception: pass
    o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o)
    if wrap:
        dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
        for v in me.vertices:
            x, y, z = v.co; a = x/wrap; q = wrap+z; v.co = (q*math.sin(a), -q*math.cos(a), y)
        o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); rot = (0, 0, 0)
    o.location = loc; o.rotation_euler = rot; o.parent = par; return o
# ---------- zamanlama ----------
def ease(t): return t*t*(3-2*t)
def back(t): s = 1.9; t -= 1; return t*t*((s+1)*t+s)+1
def track(ks, f):
    """[(kare, değer[, 'b'])] : 'b' o kareye sekerek varır, 'c' keser"""
    if f <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if f <= b[0]:
            t = (f-a[0])/max(1e-6, b[0]-a[0]); md = b[2] if len(b) > 2 else ''
            t = (1 if f >= b[0] else 0) if md == 'c' else back(t) if md == 'b' else t if md == 'l' else ease(t)
            if hasattr(a[1], '__len__'): return tuple(x+(y-x)*t for x, y in zip(a[1], b[1]))
            return a[1]+(b[1]-a[1])*t
    return ks[-1][1]
def keyt(o, ch, ks, f0, f1, st=1):
    for f in range(f0, f1+1, st): setattr(o, ch, track(ks, f)); o.keyframe_insert(ch, frame=f)
def show(o, f0, f1=None):
    """o ve çocukları yalnız f0..f1 arası görünür"""
    for x in [o]+list(o.children_recursive):
        for f, h in ((f0-1, True), (f0, False))+(((f1+1, True),) if f1 else ()):
            x.hide_render = h; x.keyframe_insert("hide_render", frame=max(f, -1))
            x.hide_viewport = h; x.keyframe_insert("hide_viewport", frame=max(f, -1))
# ---------- karakter ----------
class Guy:
    L = dict(ua=.27, la=.25, ul=.3, ll=.3)
    def __init__(s, name, skin="#e9a77c", hair="#4a2a1b", top="#f2762e", pants="#2f4a78", shoe="#f4f1ea", hood=True, grip=(0, 0)):
        s.n = name; s.T = {}; sk = mat(skin, .5, sss=.25); tp = mat(top, .8, bump=.35); pt = mat(pants, .85, bump=.3); sh = mat(shoe, .5); hr = mat(hair, .6); s.sk = sk
        s.root = empty(name); s.tor = empty(name+"_t", s.root, (0, 0, .62)); s.head = empty(name+"_h", s.tor, (0, 0, .66))
        loft(name+"_body", [(-.13, .05, .05), (-.12, .19, .15), (-.03, .235, .19), (.12, .24, .2), (.3, .235, .19), (.45, .225, .165), (.54, .17, .13), (.6, .1, .09), (.61, .02, .02)], tp, s.tor, sub=1)
        loft(name+"_hem", [(-.1, .2, .16), (-.09, .242, .2), (-.04, .248, .205), (-.03, .2, .17)], tp, s.tor, sub=1)
        loft(name+"_pel", [(-.2, .06, .05), (-.18, .17, .14), (-.06, .21, .17), (0, .1, .1)], pt, s.tor, sub=1)
        if hood:
            tube(name+"_hood", [(.17*math.sin(a), .03-.15*math.cos(a), .55+.05*math.cos(a)*-1) for a in [i*math.pi/6 for i in range(12)]], .062, tp, s.tor, cyc=True)
            for x in (-.06, .06): tube(name+"_str", [(x, -.17, .52), (x*1.2, -.2, .44), (x*1.1, -.21, .33)], .011, mat("#fff6e6", .7), s.tor)
            tube(name+"_poc", [(-.15, -.165, .02), (-.1, -.2, .15), (.1, -.2, .15), (.15, -.165, .02)], .008, mat(top, .9), s.tor)
        capsule(name+"_neck", .075, .075, .12, sk, s.tor, (0, 0, .56))
        # kafa (merkez z=.36)
        H = s.head; s.fz = .37
        loft(name+"_skull", [(-.02, .05, .05, 0, -.03), (.0, .17, .16, 0, -.04), (.06, .28, .27, 0, -.035), (.15, .355, .335, 0, -.02), (.27, .385, .36), (.4, .385, .37), (.53, .345, .345), (.63, .25, .26), (.69, .12, .13), (.705, .02, .02)], sk, H, sub=1)
        for x in (-1, 1):
            e = ball(name+"_ear", (.055, .085, .11), sk, H, (x*.39, .02, .32)); e.rotation_euler = (0, x*R(12), 0)
            ball(name+"_ear2", (.03, .05, .065), mat("#d4845f", .6, sss=.2), H, (x*.425, -.03, .32))
            ball(name+"_chk", (.075, .025, .05), mat("#ec8c70", .6, sss=.3), H, (x*.235, -.29, .2)).rotation_euler = (0, 0, x*R(38))
        ball(name+"_nose", (.062, .07, .055), mat("#e39468", .45, sss=.3), H, (0, -.4, .275))
        # saç
        loft(name+"_hr", [(.3, .37, .2, 0, .19), (.42, .41, .3, 0, .11), (.52, .4, .36, 0, .045), (.62, .32, .33, 0, .01), (.71, .2, .22), (.76, .06, .08), (.765, .01, .01)], hr, H, sub=1)
        for i, (x, y, z, r, rx, ry) in enumerate([(-.2, -.24, .6, .14, -50, -35), (-.04, -.29, .63, .16, -58, -8), (.13, -.27, .62, .15, -52, 22), (.25, -.17, .57, .13, -30, 48), (-.29, -.12, .56, .12, -25, -55), (.02, -.08, .74, .14, -20, 10), (-.1, .05, .74, .12, 20, -20)]):
            loft(name+"_tf", [(-.08, .02, .02), (-.05, r*.62, r*.5), (.03, r*.68, r*.5, 0, .01), (.12, r*.4, r*.3, .02, .03), (.19, .01, .01, .05, .06)], hr, H, (x, y, z), sub=1).rotation_euler = (R(-rx), R(ry), 0)
        # gözler
        s.eyes = []; wt = mat("#ffffff", .15, coat=.6); bk = mat("#17110f", .1, coat=1); ir = mat("#5a3520", .2, coat=.6)
        for x in (-1, 1):
            E = empty(name+"_E", H, (x*.145, -.315, .385), (0, 0, x*R(14))); ball(name+"_ew", (.118, .07, .138), wt, E)
            P = empty(name+"_P", E, (0, -.045, 0)); ball(name+"_ei", (.062, .034, .066), ir, P); ball(name+"_ep", (.041, .02, .045), bk, P, (0, -.022, 0)); ball(name+"_eg", .014, mat("#ffffff", .3, emit=2), P, (.02, -.036, .025), 12)
            lid = empty(name+"_LD", H, (x*.145, -.315, .385), (0, 0, x*R(14))); L1 = ball(name+"_lid", (.128, .083, .148), sk, lid); B = empty(name+"_B", H, (x*.15, -.385, .565), (0, 0, x*R(16)))
            tube(name+"_br", [(-.095, .012, -.012), (-.04, -.006, .018), (.04, -.006, .018), (.095, .012, -.012)], .024, hr, B)
            s.eyes.append((E, P, lid, B, x))
        # ağız: koyu oyuk + diş + dil
        s.mo = empty(name+"_M", H, (0, -.345, .135)); ball(name+"_mi", (.1, .035, .06), mat("#5b1420", .6), s.mo); ball(name+"_tn", (.062, .03, .026), mat("#e7606a", .4, sss=.3), s.mo, (0, -.012, -.03)); s.teeth = box(name+"_te", (.12, .03, .024), mat("#fffdf5", .25), s.mo, (0, -.02, .036), .01)
        s.sm = tube(name+"_sm", [(-.1, .012, .03), (-.05, -.012, -.005), (.05, -.012, -.005), (.1, .012, .03)], .011, mat("#7a2f28", .6), H, (0, -.358, .13))
        # uzuvlar
        s.ar = []; s.lg = []; L = s.L
        for x in (-1, 1):
            u = capsule(name+"_ua", .088, .078, L['ua'], tp, s.root); l = capsule(name+"_la", .08, .07, L['la']-.03, tp, s.root); h = empty(name+"_hand", s.root)
            loft(name+"_cuff", [(-.075, .06, .06), (-.07, .08, .08), (-.03, .08, .08), (-.025, .06, .06)], tp, h, sub=1)
            loft(name+"_palm", [(-.04, .04, .035), (0, .062, .046), (.06, .075, .05), (.11, .07, .045), (.14, .04, .03)], sk, h, sub=1)
            for i in range(4): capsule(name+"_fg", .025, .022, .062, sk, h, (-.054+.036*i, -.008, .11)).rotation_euler = (R(105 if grip[x > 0] else 28), R(0 if grip[x > 0] else -10+7*i), 0)
            capsule(name+"_th", .028, .024, .06, sk, h, (-x*.06, -.02, .04)).rotation_euler = (R(25), -x*R(55), 0); s.ar.append((u, l, h, x))
            u = capsule(name+"_ul", .112, .095, L['ul'], pt, s.root); l = capsule(name+"_ll", .098, .085, L['ll'], pt, s.root); ft = empty(name+"_ft", s.root)
            loft(name+"_sho", [(-.2, .03, .02, 0, -.0), (-.19, .07, .045, 0, .0), (-.12, .105, .065, 0, .01), (0, .1, .085, 0, .03), (.08, .085, .085, 0, .03), (.11, .04, .04, 0, .02)], sh, ft, axis='y', sub=1); loft(name+"_sole", [(-.07, .09, .15, 0, -.045), (-.065, .108, .172, 0, -.045), (-.035, .108, .172, 0, -.045), (-.03, .09, .15, 0, -.045)], mat("#d9d4c6", .7), ft, sub=1); s.lg.append((u, l, ft, x))
        s.T = dict(pos=[(0, (0, 0, 0))], turn=[(0, 0)], crouch=[(0, 0)], lean=[(0, (0, 0, 0))], head=[(0, (0, 0, 0))], hl=[(0, (-.36, -.06, .62))], hr=[(0, (.36, -.06, .62))], fl=[(0, (-.13, 0, .075))], fr=[(0, (.13, 0, .075))],
                   handrot=[(0, (0, 0))], eye=[(0, 1)], eyer=[(0, 1)], eyel=[(0, 1)], lid=[(0, 0)], gaze=[(0, (0, 0))], brow=[(0, (0, 0))], mouth=[(0, (1, 0))], smile=[(0, 1)])
        s.blinks = []
    def set(s, **k): s.T.update(k); return s
    @staticmethod
    def ik(a, b, l1, l2, pole):
        d = b-a; L = min(d.length, (l1+l2)*.998); d = d.normalized() if d.length > 1e-6 else V((0, 0, -1)); b = a+d*L
        x = (l1*l1-l2*l2+L*L)/(2*L); h = math.sqrt(max(0, l1*l1-x*x)); p = pole-d*pole.dot(d); p = p.normalized() if p.length > 1e-6 else V((1, 0, 0)); return a+d*x+p*h, b
    @staticmethod
    def put(o, a, b, f, tw=None):
        d = (b-a).normalized(); q = V((0, 0, 1)).rotation_difference(d)
        if tw is not None:   # avuç yönü
            m = Matrix.Identity(3); z = d; y = -(tw-z*tw.dot(z)); y = y.normalized() if y.length > 1e-4 else V((0, 1, 0)); x_ = y.cross(z); m.col[0] = x_; m.col[1] = y; m.col[2] = z; q = m.to_quaternion()
        o.rotation_mode = 'QUATERNION'
        if q.dot(o.rotation_quaternion) < 0: q.negate()
        o.location = a; o.rotation_quaternion = q; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_quaternion", frame=f)
    def bake(s, f0, f1, st=1):
        T = s.T
        def k(o, ch, v, f): setattr(o, ch, v); o.keyframe_insert(ch, frame=f)
        for f in range(f0, f1+1, st):
            g = lambda n: track(T[n], f)
            br = math.sin(f*.13); cr = g('crouch'); k(s.root, "location", g('pos'), f); k(s.root, "rotation_euler", (0, 0, R(g('turn'))), f)
            ln = g('lean'); tz = .62-cr+.004*br; te = Euler((R(-ln[0]), R(ln[1]), R(ln[2]))); k(s.tor, "location", (0, 0, tz), f); k(s.tor, "rotation_euler", te, f); k(s.tor, "scale", (1+.008*br, 1+.012*br, 1+cr*-.12), f)
            h = g('head'); k(s.head, "rotation_euler", (R(-h[0]+1.2*math.sin(f*.09)), R(h[1]), R(h[2]+1.2*math.sin(f*.07+1))), f)
            M = Matrix.Translation((0, 0, tz)) @ te.to_matrix().to_4x4()
            for (u, l, ha, x), n in zip(s.ar, ('hl', 'hr')):
                a = M @ V((x*.215, 0, .47)); b = V(g(n)); e, b = s.ik(a, b, s.L['ua'], s.L['la'], V((x*.7, .5, -.7))); s.put(u, a, e, f); s.put(l, e, b, f); s.put(ha, b, b+(b-e), f, V((0, -1, 0)))
            for (u, l, ft, x), n in zip(s.lg, ('fl', 'fr')):
                a = M @ V((x*.115, 0, -.08)); b = V(g(n)); e, b2 = s.ik(a, b+V((0, .02, .06)), s.L['ul'], s.L['ll'], V((x*.15, -1, 0))); s.put(u, a, e, f); s.put(l, e, b2, f); k(ft, "location", b, f)
            bl = max([0]+[1-abs(f-q)/2.5 for q in s.blinks]); ld = max(g('lid'), bl); ga = g('gaze'); bw = g('brow'); ey = g('eye')
            for E, P, lid, B, x in s.eyes:
                q = ey*g('eyer' if x > 0 else 'eyel'); k(E, "scale", (q, q, q), f); k(P, "location", (ga[0]*.045, -.045+.012*abs(ga[0]), ga[1]*.05), f)
                k(lid, "rotation_euler", (R(-105+105*ld), 0, x*R(14)), f); k(lid, "scale", (q, q, q) if ld > .05 else (.01, .01, .01), f)
                k(B, "location", (x*.15, -.385, .565+.03*bw[0]+.08*(q-1)), f); k(B, "rotation_euler", (0, R(-x*bw[1]), x*R(16)), f)
            mw, mh = g('mouth'); k(s.mo, "scale", (mw*max(.02, min(1, mh*3)), 1, max(.02, mh)), f); k(s.sm, "scale", (mw if mh < .12 else .001, 1, g('smile')), f)
def talk(words, end, amp=.8):
    """kelime karelerinden ağız izi"""
    ks = [(0, (1, 0))]
    for f in words: ks += [(f, (.95, .1)), (f+2, (.85+.25*random.random(), amp*(.55+.45*random.random()))), (f+6, (.95, .12))]
    ks.append((end, (1, 0))); return [k for i, k in enumerate(ks) if i == 0 or k[0] > ks[i-1][0]]
# ---------- ışık, kamera ----------
def lights(sun=(46, 0, -34), power=6.8, sky="#2f9bff", warm="#ffedcc", fill=.7):
    w = bpy.context.scene.world or bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputWorld"); b = nt.nodes.new("ShaderNodeBackground"); r = nt.nodes.new("ShaderNodeValToRGB"); g = nt.nodes.new("ShaderNodeSeparateXYZ"); c = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(c.outputs["Generated"], g.inputs[0]); nt.links.new(g.outputs["Z"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs[0]); nt.links.new(b.outputs[0], o.inputs[0]); b.inputs[1].default_value = fill
    r.color_ramp.elements[0].position = 0; r.color_ramp.elements[0].color = hexc("#e3f1ff"); r.color_ramp.elements[1].position = .45; r.color_ramp.elements[1].color = hexc(sky)
    d = bpy.data.lights.new("sun", 'SUN'); d.energy = power; d.angle = R(3); d.color = hexc(warm)[:3]; s = bpy.data.objects.new("sun", d); bpy.context.scene.collection.objects.link(s); s.rotation_euler = [R(a) for a in sun]; return s
def area(loc, aim, e, size, col="#ffffff"):
    d = bpy.data.lights.new("a", 'AREA'); d.energy = e; d.size = size; d.color = hexc(col)[:3]; o = bpy.data.objects.new("a", d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (V(aim)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def cam(f0, f1, pos, aim, lens=35, focus=None, fstop=2.8, shake=None, st=1):
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("cam%d" % f0, c); sc = bpy.context.scene; sc.collection.objects.link(o); c.lens = lens; c.sensor_width = 36; o.rotation_mode = 'QUATERNION'
    if focus: c.dof.use_dof = True; c.dof.aperture_fstop = fstop
    pr = None
    for f in range(f0, f1+1, st):
        p = V(track(pos, f)); a = V(track(aim, f)); k = track(shake, f) if shake else 0
        p += V((math.sin(f*.21)*.012+k*math.sin(f*2.7), 0, math.sin(f*.17+1)*.01+k*math.sin(f*3.3+1)))
        q = (a-p).to_track_quat('-Z', 'Y'); 
        if pr and q.dot(pr) < 0: q.negate()
        pr = q.copy(); o.location = p; o.rotation_quaternion = q; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_quaternion", frame=f)
        if focus: c.dof.focus_distance = (V(track(focus, f))-p).length; c.dof.keyframe_insert("focus_distance", frame=f)
    m = sc.timeline_markers.new("c%d" % f0, frame=f0); m.camera = o
    if not sc.camera: sc.camera = o
    return o
# ---------- dekor ----------
def grass(x0, x1, y0, y1, n, h=.13, seed=1, hole=None, c1="#4f9a35", c2="#93c94c"):
    rn = random.Random(seed); vs = []; fs = []
    for _ in range(n):
        x = rn.uniform(x0, x1); y = rn.uniform(y0, y1)
        if hole and hole(x, y): continue
        a = rn.uniform(0, 6.28); w = .013; H = h*rn.uniform(.6, 1.3); b = rn.uniform(.1, .5)*H; dx, dy = math.cos(a), math.sin(a); i = len(vs); e = rn.uniform(0, 6.28)
        vs += [(x-dx*w, y-dy*w, 0), (x+dx*w, y+dy*w, 0), (x+math.cos(e)*b*.4+dx*w*.7, y+math.sin(e)*b*.4+dy*w*.7, H*.6), (x+math.cos(e)*b*.4-dx*w*.7, y+math.sin(e)*b*.4-dy*w*.7, H*.6), (x+math.cos(e)*b, y+math.sin(e)*b, H)]
        fs += [(i, i+1, i+2, i+3), (i+3, i+2, i+4)]
    m = bpy.data.materials.new("grass"); m.use_nodes = True; nt = m.node_tree; b = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs["Roughness"].default_value = .7
    g = nt.nodes.new("ShaderNodeNewGeometry"); r = nt.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = hexc(c1); r.color_ramp.elements[1].color = hexc(c2); nt.links.new(g.outputs["Random Per Island"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"])
    return obj("grass", vs, fs, m)
def tree(loc, s=1, col="#5aa63c", seed=0):
    rn = random.Random(seed); t = empty("tree", None, loc); t.scale = (s, s, s); capsule("trk", .13, .09, 1.3, mat("#7a4f30", .9, bump=.5), t)
    for i in range(9): r = rn.uniform(.45, .7); ball("lf", (r, r, r*.9), mat(col if i % 3 else "#7cc24a", .85, bump=.6), t, (rn.uniform(-.55, .55), rn.uniform(-.5, .5), 1.7+rn.uniform(-.25, .75)), 18)
    return t
def cloud(loc, s=1, seed=0):
    rn = random.Random(seed); c = empty("cl", None, loc); c.scale = (s, s*.6, s*.7)
    for i in range(7): r = rn.uniform(.6, 1.1); ball("cb", r, mat("#ffffff", .9, emit=.35), c, ((i-3)*.62, rn.uniform(-.3, .3), rn.uniform(-.1, .4)+(.4 if 1 < i < 5 else 0)), 18)
    return c
def house(loc, wall="#f5e3bd", roof="#b9523d", w=6, d=4, h=2.7):
    H = empty("house", None, loc); box("wall", (w, d, h), mat(wall, .9, bump=.2), H, (0, 0, h/2)); y = -d/2
    for sx in (-1, 1): a = box("roof", (w*.64, d+.8, .16), mat(roof, .85, bump=.5), H, (sx*w*.27, 0, h+.78), .04); a.rotation_euler = (0, sx*R(27), 0)
    prism("gab", [(-w/2, 0), (w/2, 0), (0, w*.255)], d-.02, mat(wall, .9, bump=.2), H, (0, 0, h), (R(90), 0, 0), .01)
    fr = mat("#ffffff", .6); gl = mat("#9fd8ef", .08, coat=1, emit=.25)
    for x in (-w*.31, w*.31):
        box("wf", (1.25, .12, 1.15), fr, H, (x, y-.03, 1.55)); box("wg", (1.05, .1, .95), gl, H, (x, y-.07, 1.55)); box("wm", (.05, .1, .95), fr, H, (x, y-.1, 1.55)); box("wn", (1.05, .1, .05), fr, H, (x, y-.1, 1.55)); box("ws", (1.4, .25, .08), fr, H, (x, y-.1, .94))
        for i in range(5): ball("bsh", (.3, .28, .3), mat("#4d9436", .9, bump=.6), H, (x-.65+i*.32, y-.4, .25), 16)
    box("df", (1.12, .12, 2.12), fr, H, (0, y-.03, 1.05)); box("dr", (.9, .1, 1.95), mat("#2f86a6", .45), H, (0, y-.08, 1)); ball("knob", .05, mat("#f0c14b", .25, metal=1), H, (.33, y-.17, .95), 14); box("stp", (1.5, .8, .16), mat("#c9c2b4", .9), H, (0, y-.4, .08))
    box("chm", (.5, .5, 1.2), mat("#a8583f", .9, bump=.5), H, (w*.28, .4, h+1.35)); return H
