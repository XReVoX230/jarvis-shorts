# Karakter seçenekleri: aynı iskelet, farklı yüz/saç/kıyafet
def shell(name, r, m, par, loc=(0, 0, 0), tilt=0, cover=90):
    """üst göz kapağı: yarım kabuk"""
    n = 9; rg = [(r[2]*math.sin(R(90-cover)+(R(cover))*i/n), max(.001, r[0]*math.cos(R(90-cover)+R(cover)*i/n)), max(.001, r[1]*math.cos(R(90-cover)+R(cover)*i/n))) for i in range(n+1)]
    o = loft(name, rg, m, par, loc, 30); o.rotation_euler = (R(tilt), 0, 0); x = o.modifiers.new("so", 'SOLIDIFY'); x.thickness = .012; return o
def rm(g, *keys):
    for o in list(g.root.children_recursive):
        if any(o.name.split('.')[0] == g.n+k for k in keys): bpy.data.objects.remove(o, do_unlink=True)
def lids(g, tilt=-32, skin=None):
    for E, P, lid, Bq, x in g.eyes: shell(g.n+"_ul2", (.124, .08, .145), skin or g.sk, E, (0, .004, 0), tilt)
def freckles(g):
    rn = random.Random(3); m = mat("#b9704a", .7)
    for x in (-1, 1):
        for i in range(6): a = x*(.2+.11*rn.random()); z = .2+.075*rn.random(); ball(g.n+"_fr", .0095, m, g.head, (a, -math.sqrt(max(0, 1-(a/.372)**2))*.352-.004, z), 10)
def curls(g, h="#3a2013", n=95, r0=.095, low=.42):
    rn = random.Random(8); m = mat(h, .7, bump=.5)
    for i in range(n):
        u = (i+.5)/n; z = 1-u*1.12; a = i*2.39996; q = math.sqrt(max(0, 1-z*z)); x, y = q*math.cos(a), q*math.sin(a); X, Y, Z = x*.375, y*.36+.03, .37+z*.36
        if Y < -.1 and Z < .6: continue
        if Z < low and Y < .06: continue
        r = r0*rn.uniform(.8, 1.25); ball(g.n+"_cu", (r, r, r*.95), m, g.head, (X, Y, Z), 14)
def swoop(g, h="#5b3219"):
    m = mat(h, .5, bump=.25)
    for i, (x, y, z, r, L, rx, ry, rz) in enumerate([(-.26, -.2, .6, .13, .36, 62, 62, 0), (-.12, -.27, .66, .14, .42, 60, 66, 8), (.04, -.27, .7, .14, .4, 52, 68, 12), (.16, -.2, .7, .13, .36, 40, 72, 14), (-.1, -.1, .76, .14, .4, 20, 70, 0), (.05, .04, .77, .14, .38, -10, 72, 0), (-.3, -.06, .55, .1, .26, 10, 150, 0), (.32, -.06, .52, .09, .24, 0, 172, 0)]):
        loft(g.n+"_sw", [(-.05*L, .01, .01), (.05*L, r*.55, r*.42), (.35*L, r*.72, r*.5, .01, .01), (.65*L, r*.6, r*.4, .03, .02), (.88*L, r*.3, r*.2, .07, .03), (L, .006, .006, .11, .03)], m, g.head, (x, y, z), sub=1).rotation_euler = (R(rx), R(ry), R(rz))
def beanie(g, h="#f2b632", h2="#d8941c"):
    m = mat(h, .9, bump=.9)
    loft(g.n+"_bn", [(.5, .4, .385, 0, .015), (.6, .39, .375, 0, .02), (.7, .33, .32, 0, .03), (.79, .22, .22, 0, .05), (.85, .09, .09, 0, .07), (.86, .01, .01, 0, .07)], m, g.head, sub=1).rotation_euler = (R(-6), 0, 0)
    loft(g.n+"_bb", [(.47, .39, .375, 0, .01), (.475, .425, .41, 0, .01), (.53, .435, .42, 0, .01), (.59, .425, .41, 0, .01), (.595, .39, .375, 0, .01)], mat(h2, .9, bump=.9), g.head, sub=1).rotation_euler = (R(-6), 0, 0)
    ball(g.n+"_pm", .1, mat("#fff3da", .95, bump=1), g.head, (0, .13, .9), 18)
def glasses(g, h="#22262e"):
    m = mat(h, .25, coat=.7)
    for x in (-1, 1):
        e = empty(g.n+"_gl", g.head, (x*.15, -.405, .375), (0, 0, x*R(12))); tube(g.n+"_gr", [(.135*math.cos(a), 0, .135*math.sin(a)) for a in [i*math.pi/9 for i in range(18)]], .015, m, e, cyc=True)
        loft(g.n+"_gg", [(-.002, .13, .13), (.002, .13, .13)], mat("#e8f6ff", .02, alpha=.05, coat=1), e, axis='y', n=30); tube(g.n+"_ga", [(x*.28, -.37, .39), (x*.36, -.2, .39), (x*.4, -.02, .37)], .012, m, g.head)
    tube(g.n+"_gb", [(-.03, -.435, .385), (0, -.445, .4), (.03, -.435, .385)], .014, m, g.head)
def straps(g, h="#8a4b2a"):
    m = mat(h, .7, bump=.4)
    for x in (-1, 1): loft(g.n+"_st", [(-.02, .035, .012), (.02, .038, .014)], m, g.tor); tube(g.n+"_sp", [(x*.13, -.185, .1), (x*.135, -.205, .25), (x*.13, -.2, .42), (x*.13, -.1, .58), (x*.13, .06, .6), (x*.13, .18, .45)], .026, m, g.tor); box(g.n+"_bk2", (.05, .02, .05), mat("#e9c46a", .25, metal=1), g.tor, (x*.135, -.235, .27), .006)
    box(g.n+"_bp", (.36, .2, .42), m, g.tor, (0, .28, .28), .07)
def jacket(g, h="#7a4a2b", in_="#f4ead2"):
    m = mat(h, .75, bump=.5)
    for x in (-1, 1): loft(g.n+"_jk", [(-.1, .13, .03), (-.03, .145, .035), (.2, .14, .035), (.42, .11, .035), (.5, .08, .03)], m, g.tor, (x*.155, -.16, 0), p=3, sub=1).rotation_euler = (0, 0, x*R(24)); tube(g.n+"_cl", [(x*.06, -.19, .4), (x*.13, -.17, .5), (x*.17, -.05, .57), (x*.12, .1, .59)], .035, m, g.tor); box(g.n+"_pk", (.1, .012, .1), m, g.tor, (x*.17, -.212, .3), .012).rotation_euler = (0, 0, x*R(24))
def scarf(g, h="#c8322b"):
    m = mat(h, .9, bump=.9)
    for k, z in enumerate((.57, .62)): tube(g.n+"_sc", [(.165*math.sin(a), .015-.15*math.cos(a), z+.012*math.sin(a*2)) for a in [i*math.pi/6 for i in range(12)]], .05, m, g.tor, cyc=True)
    loft(g.n+"_se", [(-.26, .05, .012), (-.25, .062, .016), (0, .052, .025)], m, g.tor, (.09, -.215, .56), p=3).rotation_euler = (R(-7), R(-8), 0)
def variant(k, name):
    if k == 'A': g = Guy(name, grip=(1, 1)); g.head.scale = (.93,)*3; lids(g)
    if k == 'B': g = Guy(name, skin="#c98a5e", hair="#2c1a12", top="#1f9d8f", pants="#3a3f55", grip=(1, 1)); rm(g, "_tf", "_hr"); curls(g); glasses(g); straps(g); g.head.scale = (.93,)*3; lids(g, -38)
    if k == 'C': g = Guy(name, skin="#f0b48c", hair="#a8461d", top="#2d4f8f", pants="#5b4a3a", shoe="#d8432f", grip=(1, 1)); rm(g, "_tf"); beanie(g); freckles(g); g.head.scale = (.95,)*3; lids(g)
    if k == 'C':
        for i, (x, ry) in enumerate(((-.2, 40), (-.08, 25), (.06, -20), (.19, -40))): loft(g.n+"_fg2", [(-.13, .008, .008), (-.08, .035, .025), (0, .06, .04), (.05, .05, .04)], mat("#a8461d", .55), g.head, (x, -.335+abs(x)*.3, .5), sub=1).rotation_euler = (R(8), R(ry), 0)
    if k == 'D': g = Guy(name, hair="#5b3219", top="#8a5630", pants="#6d6a4a", shoe="#5a3a25", hood=False, grip=(1, 1)); rm(g, "_tf"); swoop(g); scarf(g); straps(g, "#3f5a3a"); g.head.scale = (.93,)*3; lids(g, -36)
    return g
# ---------- blok karakter (kendi tasarımımız: yuvarlatılmış küp kafa, 3D göz, parmaklı el) ----------
_loft0 = loft
def blok(name, top="#f2762e", skin="#e9a77c", hair="#3a2013", pants="#2f4a78", shoe="#f4f1ea", style="tuft"):
    global loft
    KP = ("_body", "_hem", "_pel", "_skull", "_ua", "_la", "_ul", "_ll", "_cuff", "_hr", "_sho", "_sole")
    def sq(nm, rings, m, par=None, loc=(0, 0, 0), n=28, axis='z', p=2.0, sub=0):
        if any(nm == name+k for k in KP): p = 5.0; n = 40
        return _loft0(nm, rings, m, par, loc, n, axis, p, sub)
    loft = sq
    try: g = Guy(name, skin=skin, hair=hair, top=top, pants=pants, shoe=shoe, grip=(1, 1))
    finally: loft = _loft0
    rm(g, "_nose", "_ear", "_ear2", "_neck", "_hood", "_tf"); H = g.head; tp = mat(top, .8, bump=.35)
    rm(g, "_skull"); _loft0(name+"_skull", [(-.035, .2, .19), (-.03, .27, .255), (.0, .335, .32), (.06, .37, .352), (.14, .38, .362), (.36, .38, .362), (.52, .378, .36), (.6, .355, .335), (.645, .28, .265), (.655, .1, .1)], g.sk, H, p=4.2, n=48, sub=1)
    for o in H.children:
        b = o.name.split('.')[0]
        if b in (name+"_E", name+"_LD"): o.location.y -= .05; o.rotation_euler.z *= .3
        if b == name+"_chk": o.location.y = -.362; o.location.x *= 1.0; o.rotation_euler.z = 0
    _loft0(name+"_hood2", [(.5, .2, .15, 0, .02), (.53, .255, .2, 0, .02), (.6, .26, .21, 0, .02), (.64, .2, .16, 0, .02)], tp, g.tor, p=4, n=36, sub=1)
    if style == "tuft":
        m = mat(hair, .55, bump=.25); rn = random.Random(5)
        for i in range(44):
            a = i*2.39996; q = math.sqrt((i+.5)/44); X, Y = .36*q*math.cos(a), .34*q*math.sin(a)+.03; out = math.degrees(q)*1.35
            if Y < -.16 and q > .72: continue
            d = V((math.cos(a)*math.sin(R(out)), math.sin(a)*math.sin(R(out)), math.cos(R(out)))); r = rn.uniform(.085, .12); L = rn.uniform(.2, .3)
            o = _loft0(name+"_tf2", [(-.06, .02, .02), (0, r*.8, r*.6), (L*.4, r*.85, r*.6), (L*.75, r*.45, r*.32, .02, .01), (L, .006, .006, .04, .02)], m, H, (X, Y, .64-.1*q*q), sub=1); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(d)
    elif style == "curl": rm(g, "_hr"); curls(g, hair, 120, .1, .45); glasses(g); straps(g)
    for o in H.children:
        if o.name.split('.')[0] == name+"_M" or o.name.split('.')[0] == name+"_sm": o.location.y -= .03
    lids(g, -34); H.scale = (.98, .98, .95); return g
