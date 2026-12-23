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
def onhand(n, t, side="L"):      # el (düz çokgen) 90° dönük: çocukları düzeltilmiş boşluğa bağla
    e = EM(n, (0, 0, .03), t.p["hand" + side]); e.rotation_euler = (-math.pi / 2, 0, 0); return e
def turn(o, fr, i=1):
    for f, a in fr: o.rotation_euler[i] = a; o.keyframe_insert("rotation_euler", index=i, frame=f)
def camel(n, loc, s=1.0, rgb=(0.86, 0.66, 0.4)):
    g = EM(n, loc); g.scale = (s,) * 3; dk = tuple(c * .82 for c in rgb)
    for k, x in enumerate((-.62, -.42, .45, .65)):
        l = S(f"{n}_l{k}", [(0, 0), (.02, -.42), (0, -.84)], .075, dk if k % 2 else rgb, (x, .03 * (k % 2), .92), g); _wave_mod(l, "rotation_euler", 1, .35, 9, k * 2.2)
        C(f"{n}_ft{k}", .1, (.4, .28, .18), (0, -.01, -.84), 1.2, .6, .015, l)
    b = PL(n + "_b", [(-.95, .0), (-.85, .3), (-.55, .42), (-.3, .5), (-.12, .78), (.1, .86), (.3, .76), (.45, .46), (.75, .4), (.95, .12), (.85, -.2), (.3, -.32), (-.4, -.32), (-.85, -.22)], rgb, (0, 0, 1.12), .045, g); reshade(b, rgb, .7)
    nk = EM(n + "_nE", (.68, -.02, 1.22), g); PL(n + "_n", [(.0, 0), (.28, -.12), (.62, .25), (.68, .8), (.5, .84), (.42, .42), (.18, .28)], rgb, (0, 0, 0), .04, nk); _wave_mod(nk, "rotation_euler", 1, .07, 13)
    hd = EM(n + "_hE", (.56, -.02, .86), nk); PL(n + "_h", [(-.2, .1), (-.05, .2), (.2, .14), (.46, .02), (.44, -.12), (.1, -.14), (-.16, -.1)], rgb, (0, 0, 0), .035, hd); C(n + "_e", .05, (1, 1, 1), (.02, -.03, .06), 1, 1, .012, hd); C(n + "_e2", .025, (.05, .05, .05), (.03, -.04, .06), 1, 1, 0, hd)
    PL(n + "_er", [(-.05, 0), (.05, 0), (-.02, .16)], dk, (-.12, .01, .16), .02, hd); S(n + "_m", [(.22, -.06), (.42, -.05)], .015, (.35, .2, .12), (0, -.03, 0), hd)
    S(n + "_tl", [(0, 0), (-.2, -.2), (-.24, -.5)], .04, dk, (-.93, .02, 1.25), g); PL(n + "_sd", [(-.42, .5), (.42, .5), (.36, .0), (-.36, .0)], (.78, .2, .22), (.05, -.03, 1.3), .03, g); return g
def desert(p, X, sky=(1.0, 0.8, 0.46), sand=(0.93, 0.76, 0.46)):
    R(p + "sk", 60, 30, sky, (X, 14, 8)); C(p + "sn", 1.5, (1, .97, .7), (X + 3.4, 13.4, 5.4), 1, 1, 0); g_ = soft(p + "sg", 8, 8, (1, .95, .6), .6, (X + 3.4, 13.45, 5.4)); pulse(g_, .08, 22)
    for k in range(6): C(f"{p}dn{k}", 3.4, _mix(sand, (.8, .55, .32), .25 + .15 * (k % 2)), (X - 11 + k * 4.5, 10 - k % 2, -1.7), 1.5, .8, .045)
    floor(p + "fl", X - 16, X + 16, -9, 9, 1, 9, sand, tuple(c * .95 for c in sand))
def fort(n, loc, s=1.0):
    g = EM(n, loc); g.scale = (s,) * 3; c = (.8, .6, .38); pts = [(-1.6, 0), (1.6, 0), (1.6, 1.7)]
    for k in range(7): x = 1.6 - k * .457; pts += [(x, 2.0), (x - .23, 2.0), (x - .23, 1.7)] if k < 7 else []
    pts += [(-1.6, 1.7)]; o = PL(n + "_b", pts, c, (0, 0, 0), .05, g); reshade(o, c, .7); R(n + "_d", .7, 1.0, (.36, .22, .14), (0, -.02, .5), .04, g)
    for x in (-1, 1): R(f"{n}_w{x}", .22, .34, (.2, .13, .1), (x, -.02, 1.2), .03, g)
    S(n + "_fp", [(0, 0), (0, 1.0)], .04, (.4, .28, .18), (0, .02, 1.9), g); f = PL(n + "_f", [(0, 0), (.7, -.08), (.62, -.24), (.7, -.4), (0, -.42)], (.25, .5, .35), (0, 0, 2.9), .03, g); _wave_mod(f, "rotation_euler", 1, .12, 11); return g
def shot_line(n, p0, p1, f):
    b = R(n, .42, .07, (1, .9, .4), p0, .012); b.rotation_euler[1] = -math.atan2(p1[2] - p0[2], p1[0] - p0[0]); keys(b, "location", [(f, p0), (f + 7, p1)]); show(b, f, f + 6, 1, 1)


def grenade(n, loc, s=1.0, parent=None, pin=True):
    g = EM(n, loc, parent); g.scale = (s,) * 3
    o = C(n + "_b", .16, (.32, .42, .24), (0, 0, 0), .85, 1.1, .025, g); [S(f"{n}_g{k}", [(-.12, k * .08), (.12, k * .08)], .01, (.2, .28, .15), (0, -.015, 0), g) for k in (-1, 0, 1)]; S(n + "_gv", [(0, -.15), (0, .15)], .01, (.2, .28, .15), (0, -.015, 0), g)
    R(n + "_t", .12, .08, (.55, .56, .6), (0, -.01, .19), .015, g); S(n + "_lv", [(.05, .22), (.17, .12), (.17, -.06)], .018, (.6, .62, .66), (0, -.02, 0), g)
    p = EM(n + "_pn", (-.1, -.02, .2), g)
    if pin: S(n + "_pr", [(.07 * math.cos(a * .7) - .07, .07 * math.sin(a * .7)) for a in range(10)], .014, (1, .8, .2), (0, 0, 0), p)
    return g, p
def soldier(n, loc, outfit="sol", hat=None, skin=0, hair=1, face="neutral", f=1, pose="hips", **kw):
    t = V2(n, loc, outfit, "coat", hat or cap_o, skin=skin % 3, hair=hair % 4, **kw); ex(t, face, f, False); t.arms(pose, f); return t
def horse(n, loc, s=1.0, rgb=(.5, .32, .2)):
    g = EM(n, loc); g.scale = (s,) * 3; dk = tuple(c * .7 for c in rgb)
    for k, x in enumerate((-.6, -.42, .4, .58)):
        l = S(f"{n}_l{k}", [(0, 0), (.04, -.36), (-.02, -.74)], .07, dk if k % 2 else rgb, (x, .03 * (k % 2), .8), g); _wave_mod(l, "rotation_euler", 1, .75, 6, k * 1.9)
    b = PL(n + "_b", [(-.85, .1), (-.75, .32), (-.3, .3), (.2, .28), (.55, .4), (.75, .2), (.7, -.12), (.2, -.2), (-.4, -.18), (-.78, -.12)], rgb, (0, 0, .98), .04, g); reshade(b, rgb, .7)
    nk = EM(n + "_nE", (.58, -.02, 1.2), g); PL(n + "_n", [(-.12, -.1), (.16, -.14), (.42, .42), (.36, .62), (.14, .58)], rgb, (0, 0, 0), .035, nk); PL(n + "_h", [(.12, .62), (.3, .68), (.66, .4), (.62, .26), (.46, .28), (.24, .4)], rgb, (0, -.01, 0), .035, nk); PL(n + "_er", [(.14, .6), (.24, .62), (.17, .8)], dk, (0, 0, 0), .02, nk); C(n + "_e", .045, (1, 1, 1), (.32, -.03, .54), 1, 1, .01, nk); C(n + "_e2", .022, (0, 0, 0), (.33, -.04, .54), 1, 1, 0, nk)
    PL(n + "_mn", [(-.12, 0), (.0, .02), (.2, .6), (.1, .66), (-.1, .4)], dk, (-.02, .01, 0), .015, nk); _wave_mod(nk, "rotation_euler", 1, .14, 6)
    tl = PL(n + "_tl", [(0, .05), (-.45, .12), (-.6, -.12), (-.3, -.06), (0, -.08)], dk, (-.82, .02, 1.12), .025, g); _wave_mod(tl, "rotation_euler", 1, .25, 6); return g
def duck(n, loc, s=1.0, rgb=(.95, .95, .92), v=0.0):
    g = EM(n, loc); g.scale = (s if v >= 0 else -s, s, s); C(n + "_b", .22, rgb, (0, 0, .1), 1.4, .7, .025, g); C(n + "_h", .12, (.2, .55, .35), (.26, -.01, .32), 1, 1, .022, g); PL(n + "_k", [(0, .04), (.16, 0), (0, -.05)], (1, .7, .2), (.36, -.02, .32), .015, g); C(n + "_e", .02, (0, 0, 0), (.29, -.03, .35), 1, 1, 0, g); _wave_mod(g, "location", 2, .03, 14, loc[0])
    if v: linear(g, "location", 0, v)
    return g

def xs(n, loc, f, f1):
    g = EM(n, loc); [S(f"{n}{k}", [(-.1, -.1 * k), (.1, .1 * k)], .035, (.9, .15, .15), (0, 0, 0), g) for k in (-1, 1)]; return show(g, f, f1, 1, 4)
def scribble(n, x0, x1, z, f0, f1, parent, rgb=(.25, .3, .5), w=.014, seed=1, y=-.035, amp=.045, pen=None, pen_y=-.12):
    """El yazısı gibi karalama: f0-f1 arasında çizilerek belirir. pen verilirse kalem ucu yazıyı takip eder (aynı parent)."""
    r = random.Random(seed); pts = []; x = x0; up = 1; gap = 0
    while x < x1: pts.append((x, z + up * amp * r.uniform(.4, 1.0))); up = -up; x += r.uniform(.028, .05); gap += 1
    o = S(n, pts, w, rgb, (0, y, 0), parent); cu = o.data
    for f, v in ((f0, 0.0), (f1, 1.0)): cu.bevel_factor_end = v; cu.keyframe_insert("bevel_factor_end", frame=f)
    show(o, f0, None, 1, 1)
    if pen: keys(pen, "location", [(f0 + (f1 - f0) * k / 6, (x0 + (x1 - x0) * k / 6, pen_y, z + (.03 if k % 2 else -.03))) for k in range(7)])
    return o

GREY = (.72, .72, .75)
def me(n, loc, f, face="smug", hat=cap_o, outfit="hero", hair=0, kit="coat", **kw):
    t = hero(n, loc, outfit, kit, hair=hair, m=hair == 0, p=True, hand=False, hat=hat, **kw)
    if hair != 0: mous(t, None, (.8, .8, .82))
    ex(t, face, f, False); return t
def field(p, X, sky=(.62, .66, .74), g1=(.5, .42, .32)):
    R(p + "sk", 60, 30, sky, (X, 14, 8)); [C(f"{p}hl{k}", 3, _mix(g1, sky, .25 + .12 * (k % 2)), (X - 9 + k * 4.4, 10 - k % 2, -1.5), 1.4, .75, .04) for k in range(5)]
    floor(p + "fl", X - 16, X + 16, -9, 9, 1, 9, g1, tuple(c * .92 for c in g1)); r = random.Random(3)
    for k in range(9): C(f"{p}cr{k}", .5, tuple(c * .72 for c in g1), (X - 6 + r.uniform(0, 12), 1.5 + r.uniform(0, 5), .02), 1.3, .3, 0)
def house(n, loc, s=1.0, c=(.86, .74, .6), rf=(.66, .32, .26), broke=False, parent=None):
    g = EM(n, loc, parent); g.scale = (s,) * 3; o = R(n + "_b", 1.5, 1.1, c, (0, 0, .55), .04, g); reshade(o, c, .75); PL(n + "_r", [(-.9, 0), (.9, 0), (.1 if broke else 0, .75), (-.12 if broke else 0, .45 if broke else .75)] if broke else [(-.9, 0), (.9, 0), (0, .75)], rf, (0, -.01, 1.1), .04, g)
    R(n + "_d", .32, .6, (.38, .25, .18), (-.3, -.02, .3), .025, g); R(n + "_w", .34, .34, (.55, .75, .85), (.35, -.02, .65), .03, g); return g

def swamp(p, X, sky, water, f0, f1, dusk=0):
    R(p + "sk", 60, 30, sky, (X, 14, 8)); C(p + "sn", 1.3, (1, .95, .7), (X - 2.6, 13.4, 4.0), 1, 1, 0); g_ = soft(p + "sg", 7, 7, (1, .9, .6), .6, (X - 2.6, 13.45, 4.0)); pulse(g_, .06, 30)
    for k in range(14): PL(f"{p}tl{k}", [(-.6, 0), (.6, 0), (.3, .7), (.42, .7), (0, 2.1), (-.42, .7), (-.3, .7)], _mix((.22, .42, .36), sky, .2 + .2 * (k % 2)), (X - 9 + k * 1.4, 10 + k % 2, .3), .035)
    floor(p + "wt", X - 18, X + 18, -9, 10, 1, 14, water, tuple(c * .93 for c in water)); r = random.Random(4)
    for k in range(26): w_ = S(f"{p}rp{k}", [(-.3, 0), (.3, 0)], .018, tuple(min(1, c * 1.35) for c in water), (X - 6 + r.uniform(0, 12), r.uniform(-1, 7), .03)); _wave_mod(w_, "location", 0, .25, 30 + k, k)
    for k in range(18):
        x = X - 6.5 + r.uniform(0, 13); y = r.uniform(1.5, 6); g = EM(f"{p}rd{k}", (x, y, 0)); [S(f"{p}ra{k}{i}", [(0, 0), (i * .06, .5), (i * .16, 1.0)], .025, (.35, .55, .3), (0, 0, 0), g) for i in (-1, 0, 1)]; C(f"{p}rb{k}", .06, (.5, .32, .2), (.0, -.01, 1.0), .8, 2.2, .012, g); _wave_mod(g, "rotation_euler", 1, .06, 26 + k, k)
    for k in range(6): b_ = S(f"{p}bi{k}", [(-.18, .09), (0, 0), (.18, .09)], .028, (.2, .25, .3), (X - 7 - k * .5, 9, 3.4 + (k % 3) * .4)); linear(b_, "location", 0, .035); b_.location[0] -= f0 * 0; pulse(b_, .25, 9, k)

def old(n, loc, f, face="smug", hat=cap_o, outfit="hero", **kw): return me(n, loc, f, face, hat, outfit, GREY, **kw)
def noeye(t, f=None, rgb=(.98, .8, .7)):      # bant yok, sol göz kapalı
    a = C(t.name + "_ne", .115, rgb, (0, 0, 0), 1, 1.05, 0); _bb(t, a, (-.115, -.052, H + .03)); b = S(t.name + "_nl", [(-.07, .015), (0, -.015), (.07, .015)], .012, (.1, .08, .08)); _bb(t, b, (-.115, -.058, H + .02))
    if f: show(a, f, None, 1, 1); show(b, f, None, 1, 1)
def wave_strip(n, X, y, z, rgb, amp=.12, per=1.1, sp=.02, w=15, deep=4, ol=.03):
    k = int(2 * w / per * 6); pts = [(-w + i * 2 * w / k, amp * math.sin((-w + i * 2 * w / k) * 2 * math.pi / per)) for i in range(k + 1)]
    o = PL(n, pts + [(w, -deep), (-w, -deep)], rgb, (X, y, z), 0); S(n + "_f", pts, .025, _mix(rgb, (1, 1, 1), .6), (0, 0, 0)).parent = None
    f = bpy.data.objects[n + "_f"]; f.location = (X, y - .01, z)
    for q in (o, f): _wave_mod(q, "location", 0, per * .5, 34 if sp > 0 else 41, y); _wave_mod(q, "location", 2, .04, 23, y * 2)
    return o
def ondeath(t, f, side=1, z=.32):      # vurulup düşme
    for q in t.bb.constraints:
        for ff, v in ((f - 1, 1.0), (f, 0.0)): q.influence = v; q.keyframe_insert("influence", frame=ff)
    turn(t.root, [(f, 0), (f + 5, .7 * side), (f + 11, 1.5 * side)]); keys(t.root, "location", [(f, 0), (f + 5, .5), (f + 11, z)], 2)
def bomber(n, loc, s=1.0, rgb=(.38, .42, .36), props=True):
    g = EM(n, loc); g.scale = (s,) * 3; o = PL(n + "_b", [(-1.9, .12), (-1.75, .2), (.6, .34), (1.3, .26), (1.75, .02), (1.5, -.2), (.4, -.28), (-1.2, -.06)], rgb, (0, 0, 0), .045, g); reshade(o, rgb, .7)
    PL(n + "_t", [(-1.85, .15), (-1.35, .18), (-1.6, .85), (-1.95, .85)], rgb, (0, .02, 0), .04, g); PL(n + "_c", [(.75, .28), (1.25, .24), (1.1, .5), (.8, .5)], (.65, .85, .95), (0, -.01, 0), .03, g); [R(f"{n}_w{k}", .2, .16, (.65, .85, .95), (-.6 + k * .4, -.02, .1), .02, g) for k in range(3)]
    ps = []
    for k, (x, y, z) in enumerate(((.42, -.13, -.28), (.12, -.15, -.58))): PL(f"{n}_e{k}", [(-.5, -.1), (.35, -.12), (.45, 0), (.35, .12), (-.5, .08)], tuple(c * .8 for c in rgb), (x, y, z), .035, g); p = R(f"{n}_p{k}", .06, .85, (.15, .15, .17), (x + .5, y - .01, z), .01, g); ps.append(p)
    PL(n + "_wg", [(-.55, 0), (.5, 0), (.05, -.62), (-.45, -.62)], tuple(c * .9 for c in rgb), (.1, -.1, -.12), .04, g); return g, ps
def enemy(n, loc, f=1, face="neutral", skin=0, hair=1, gun=True):
    t = V2(n, loc, "enemy", "coat", None, skin=skin, hair=hair); hat_poly(t, "hel", [(-.34, 0), (.34, 0), (.3, .14), (.16, .27), (-.16, .27), (-.3, .14)], (.36, .4, .36), .13); ex(t, face, f, False); t.arms("hold", f)
    if gun: g = EM(n + "_gn", (.1, -.09, .92), t.bb); S(n + "_g1", [(-.4, -.12), (.5, .16)], .035, (.35, .24, .16), (0, 0, 0), g); S(n + "_g2", [(.2, .07), (.72, .23)], .02, (.3, .32, .35), (0, -.01, 0), g)
    return t
OUTFITS["enemy"] = dict(shirt=(.42, .46, .44), hat=None, hatc=None, belt=(.2, .16, .13)); OUTFITS["farm"] = dict(shirt=(.62, .4, .26), hat=None, hatc=None, belt=(.3, .2, .12))
def straw(t): return hat_poly(t, "cap", [(-.52, 0), (.52, 0), (.46, .06), (.22, .08), (.18, .26), (-.18, .26), (-.22, .08), (-.46, .06)], (.93, .78, .42), .17)
def sit(t, f, drop=.2, lift=.0):      # oturma: gövde iner, dizler yana-öne, ayaklar yerde
    t.root.location.z -= drop
    for s_, sx in (("L", -1), ("R", 1)): t._leg(s_, (sx * .27, .5 + lift), (sx * .25, .03 + drop), f)
def armchair(n, loc, c=(.42, .36, .58)):
    X, y, z = loc; dk = tuple(v * .8 for v in c); g = EM(n, loc)
    o = PL(n + "_bk", [(-.62, .3), (.62, .3), (.66, 1.35), (.45, 1.6), (-.45, 1.6), (-.66, 1.35)], dk, (0, .3, 0), .05, g); reshade(o, dk, .75); R(n + "_fr", 1.15, .42, dk, (0, -.02, .23), .04, g); o = R(n + "_st", 1.2, .2, c, (0, .0, .5), .05, g); reshade(o, c, .8)
    for sx in (-1, 1): o = PL(f"{n}_a{sx}", [(-.16, 0), (.16, 0), (.17, .74), (.1, .84), (-.1, .84), (-.17, .74)], c, (sx * .72, -.12, 0), .045, g); reshade(o, c, .75)
    return g
