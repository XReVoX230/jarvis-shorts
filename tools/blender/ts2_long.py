# UZUN VİDEO (16:9) ortak parçaları. ts2_plus'tan sonra çalıştır. Kahraman = "sen".
sc.render.resolution_x = 1920; sc.render.resolution_y = 1080; cam.data.lens = 30
for k_, c_ in dict(kid=(0.35, 0.6, 0.9), stu=(0.25, 0.32, 0.55), khaki=(0.72, 0.6, 0.38), hero=(0.42, 0.5, 0.3), dad=(0.3, 0.26, 0.34), offc=(0.72, 0.28, 0.26), pj=(0.75, 0.85, 0.95), sol=(0.66, 0.56, 0.36)).items():
    OUTFITS[k_] = dict(shirt=c_, hat=None, hatc=None, belt=(0.3, 0.2, 0.15))
MS = (0.2, 0.14, 0.11)
def mous(t, f=None, rgb=MS):
    o = _poly(t.name + "_mous", [(-.17, .0), (-.13, .045), (-.04, .055), (0, .035), (.04, .055), (.13, .045), (.17, .0), (.08, .0), (0, .012), (-.08, .0)], rgb, 0.008)
    _bb(t, o, (0, -0.05, H - 0.1))
    if f: show(o, f)
    return o
def patch(t, f=None):
    g = EM(t.name + "_pt", (0, -0.05, 0), t.bb)
    S(t.name + "_pts", [(-.3, H + .2), (-.11, H + .04), (.24, H - .16)], 0.014, (0.05, 0.05, 0.06), (0, 0.004, 0), g)
    o = C(t.name + "_pto", 0.1, (0.05, 0.05, 0.06), (-0.115, -0.006, H + 0.03), 1, 1.05, 0.012, g)
    if f:
        g.scale = (0.001,) * 3
        for ff, k in ((f - 1, 0.001), (f, 1.0)): g.scale = (k,) * 3; g.keyframe_insert("scale", frame=ff)
    return g
def nohand(t, f=None):
    h = t.p["handL"]
    if f:
        for ff, k in ((f - 1, 1), (f, 0.001)): h.scale = (k,) * 3; h.keyframe_insert("scale", frame=ff)
    else: h.scale = (0.001,) * 3
def hero(n, loc, outfit="hero", kit="coat", hair=0, m=True, p=False, hand=True, hat=None, **kw):
    t = V2(n, loc, outfit, kit, hat, skin=0, hair=hair, **kw)
    if m: mous(t, None, MS if hair != "grey" else (0.7, 0.7, 0.72))
    if p: patch(t)
    if not hand: nohand(t)
    return t
def cap_o(t, rgb=(0.55, 0.45, 0.28)): return hat_poly(t, "cap", [(-0.3, 0), (0.36, 0), (0.36, 0.05), (0.3, 0.07), (0.32, 0.2), (-0.32, 0.2), (-0.3, 0.07)], rgb, 0.17)
def slouch(t): return hat_poly(t, "cap", [(-.5, .0), (.5, .0), (.48, .06), (.24, .08), (.2, .27), (-.2, .27), (-.24, .08), (-.48, .06)], (0.6, 0.48, 0.3), 0.17)
def tophat(t): return hat_poly(t, "cap", [(-.36, 0), (.36, 0), (.36, .05), (.22, .06), (.24, .42), (-.24, .42), (-.22, .06), (-.36, .05)], (0.13, 0.12, 0.16), 0.19)
def heart(n, loc, s=1.0, rgb=(0.95, 0.2, 0.28), parent=None):
    o = PL(n, [(0, -.2), (.2, .02), (.2, .13), (.12, .2), (.04, .18), (0, .11), (-.04, .18), (-.12, .2), (-.2, .13), (-.2, .02)], rgb, loc, 0.03, parent); o.scale = (s,) * 3; return o
def sign(n, loc, body, rgb=(0.75, 0.55, 0.34), w=1.3, h=0.42, size=0.24, trgb=(1, 1, 1), post=1.4, parent=None, right=0):
    g = EM(n, loc, parent)
    S(n + "_p", [(0, 0), (0, post)], 0.05, (0.42, 0.29, 0.18), (0, 0.03, 0), g)
    pts = [(-w/2, -h/2), (w/2, -h/2), (w/2 + .22 * (right > 0), 0), (w/2, h/2), (-w/2, h/2), (-w/2 - .22 * (right < 0), 0)]
    o = PL(n + "_b", pts, rgb, (0, 0, post), 0.035, g); reshade(o, rgb, 0.75); T(n + "_t", body, (0, -0.04, post), size, trgb, g); return g
def paper(n, loc, w, h, parent=None, rgb=(0.98, 0.96, 0.89)):
    g = EM(n, loc, parent); R(n + "_b", w, h, rgb, (0, 0, 0), 0.025, g); return g
def bang(n, loc, f, s=1.0):
    pts = []
    for i in range(20): a = i * math.pi / 10; r_ = (0.75 if i % 2 else 0.42) * s; pts.append((r_ * math.cos(a), r_ * math.sin(a)))
    g = EM(n, loc); PL(n + "_1", pts, (1, 0.8, 0.15), (0, 0, 0), 0.04, g); PL(n + "_2", [(x * .55, z * .55) for x, z in pts], (1, 0.97, 0.8), (0, -.02, 0), 0, g); show(g, f, f + 9, 1, 2); return g
def cloud(n, loc, s=1.0, rgb=(1, 1, 1), v=0.0):
    g = EM(n, (loc[0] - v * 1, loc[1], loc[2]))
    for k, (x, z, r_) in enumerate(((-.7, 0, .42), (0, .16, .6), (.7, 0, .45), (.25, -.08, .5), (-.3, -.06, .48))): C(f"{n}_{k}", r_ * s, rgb, (x * s, k * .01, z * s), 1.1, .8, 0, g)
    return g
def aeroplane(n, loc, s=1.0, rgb=(0.72, 0.6, 0.36)):
    g = EM(n, loc); g.scale = (s,) * 3
    o = PL(n + "_b", [(-1.3, .05), (-1.2, .2), (.7, .28), (1.0, .18), (1.05, -.1), (.8, -.25), (-.6, -.18)], rgb, (0, 0, 0), .04, g); reshade(o, rgb, .7)
    R(n + "_w1", 1.0, .1, (0.62, 0.5, 0.28), (.35, -.05, .75), .03, g); R(n + "_w2", 1.0, .1, (0.62, 0.5, 0.28), (.35, -.06, -.28), .03, g)
    for x in (0, .7): S(f"{n}_s{x}", [(x, -.25), (x, .72)], .02, (.3, .22, .15), (0, -.04, 0), g)
    PL(n + "_t", [(-1.3, .1), (-1.0, .15), (-1.15, .6), (-1.4, .6)], (0.85, 0.3, 0.25), (0, .02, 0), .03, g)
    pr = R(n + "_p", .07, 1.0, (.3, .2, .12), (1.12, -.03, .05), .01, g); pulse(pr, .7, 3); return g
def smoke(n, loc, f0, f1, d=(0, 0, 1.4), k=10, rgb=(.35, .35, .4), s=.2, y=0.05):
    r = random.Random(len(n) + f0)
    for i in range(k):
        o = C(f"{n}{i}", s * r.uniform(.7, 1.3), _mix(rgb, (1, 1, 1), r.uniform(0, .25)), loc, 1, 1, 0); f = f0 + int(i * (f1 - f0) / k)
        keys(o, "location", [(f, loc), (f + 22, (loc[0] + d[0] + r.uniform(-.3, .3), loc[1] + d[1], loc[2] + d[2] + r.uniform(-.2, .3)))]); show(o, f, f + 18, 1, 5)
def stext(name, body, f0, f1, size=0.4, rgb=(1, 0.82, 0.12), y=0.2, x=0.0):      # 16:9: x ±0.3 yana alır, can barı sol üstte
    o = T(name, body, (0, 0, 0), size, rgb); o.parent = cam; o.location = (x, y, -1.0); o.rotation_euler = (0, 0, 0)
    w_ = max(len(l) for l in body.split("\n")) * size * 0.66
    return show(o, f0, f1, min(1.0, (1.5 if not x else 1.25) / max(w_, 1e-3)) / 3)
def split_wide(SH, maxlen=62, z=0.86):      # yatayda daha yumuşak yakınlaşma
    out = []; side = 1
    for f0, f1, p0, p1, t0, t1 in SH:
        if f1 - f0 + 1 > maxlen * 1.3:
            m = (f0 + f1) // 2; P0, P1, T0, T1 = map(Vector, (p0, p1, t0, t1)); PM, TM = (P0 + P1) / 2, (T0 + T1) / 2
            out.append((f0, m, tuple(P0), tuple(PM), tuple(T0), tuple(TM)))
            out.append((m + 1, f1, tuple(TM + (PM - TM) * z + Vector((1.1 * side, 0, .1))), tuple(T1 + (P1 - T1) * (z - .06) + Vector((.3 * side, 0, .12))), tuple(TM), tuple(T1))); side = -side
        else: out.append((f0, f1, p0, p1, t0, t1))
    return out
def lie(t):
    for c in t.bb.constraints: c.influence = 0.0
def smoke(n, loc, f0, f1, d=(0, 0, 1.4), k=10, rgb=(.35, .35, .4), s=.2, y=0.05):
    r = random.Random(len(n) + f0)
    for i in range(k):
        q = s * r.uniform(3.2, 5); o = soft(f"{n}{i}", q, q, rgb, .75, loc); f = f0 + int(i * (f1 - f0) / k)
        keys(o, "location", [(f, loc), (f + 24, (loc[0] + d[0] + r.uniform(-.3, .3), loc[1] + d[1], loc[2] + d[2] + r.uniform(-.2, .3)))]); show(o, f, f + 20, 1, 6)
def title_screen(X, f0, f1, press, top, big, hero_t):
    """Serinin oyun açılış ekranı: büyük ad + yanıp sönen PRESS START. press = basılma karesi."""
    R("TS_bg", 40, 24, (0.13, 0.12, 0.24), (X, 5, 5)); rays("TS_ry", (X, 4.9, 1.0), 14, 18, (0.2, 0.17, 0.36), 1, None, .03)
    floor("TS_fl", X - 14, X + 14, -9, 5, 14, 7, (0.24, 0.2, 0.42), (0.19, 0.16, 0.35)); g_ = soft("TS_gl", 6, 5, (1, .55, .2), .55, (X, 3.5, 1.2)); pulse(g_, .1, 20)
    motes("TS_mo", X, 1.8, 8, 4, 40, 5, (1, .8, .4))
    a = T("TS_t1", top, (0, 0, 0), .4, (1, 1, 1)); b = T("TS_t2", big, (0, 0, 0), .4, (1, .8, .1)); p = T("TS_t3", "PRESS START", (0, 0, 0), .4, (1, 1, 1))
    for o, y, s, f in ((a, .265, .17, f0), (b, .165, .37, f0 + 2), (p, -.2, .15, f0 + 9)):
        o.parent = cam; o.location = (0, y, -1.0); o.rotation_euler = (0, 0, 0)
        show(o, f, f1, s, 5)
    k = f0 + 15; on = True
    while k < f1:      # yanıp sönme; basınca hızlanır
        on = not on; o = p; s = .15 if on else .001
        o.scale = (s,) * 3; o.keyframe_insert("scale", frame=k); k += 6 if k < press else 2
        o.keyframe_insert("scale", frame=min(k - 1, f1))
