# ts3_kadro.py: Odd Powers kadrosu. yüz tipleri + saçlar + kıyafetler
YT = dict(
 A=dict(_=1), B=dict(ya=[(-.03, .03), (-.02, .06), (.01, .098), (.05, .142), (.1, .195), (.15, .24), (.21, .272), (.3, .284), (.4, .28), (.47, .25), (.515, .182), (.542, .05)], w=.099, ex=.124, sc=(1.1, 1.12, 1.17), az=.074),
 C=dict(ya=[(-.002, .12), (.008, .19), (.03, .232), (.065, .262), (.11, .282), (.16, .293), (.22, .299), (.3, .302), (.4, .298), (.47, .264), (.515, .19), (.542, .05)], w=.094, sc=(1.13, 1.13, 1.1)),
 D=dict(ya=[(-.004, .085), (.006, .14), (.035, .2), (.075, .243), (.125, .278), (.18, .298), (.24, .306), (.3, .307), (.4, .3), (.47, .264), (.515, .19), (.542, .05)], w=.112, ex=.131, sc=(1.16,)*3),
 E=dict(ya=[(-.02, .062), (-.012, .1), (.012, .142), (.045, .176), (.09, .222), (.13, .262), (.17, .278), (.22, .284), (.3, .288), (.4, .286), (.47, .254), (.515, .185), (.542, .05)], w=.087, ex=.118, sc=(1.1, 1.12, 1.15), az=.08))
_A0, _B0 = list(_YA), list(_YB); _yuz2 = yuz2
def kisi(n, tip, sac, ten="yuz_acik", ir="iris2_mor", kas="#4b4a66", olcek=1.0, pants="#2a2540", kiz=False, ust="#1a1430"):
    global yuz2
    q = YT[tip]; _YA[:] = q.get('ya', _A0); _YB[:] = _B0; _YB[0] = (_YA[0][0], .1); sk = {"yuz_acik": "#ffdcc6"}.get(ten, "#b9805a"); yuz2 = lambda g, i_, k_: _yuz2(g, i_, k_, w=q.get('w', .098), ex=q.get('ex', .128))
    g = person(n, olcek, sac, skin=sk, top=ust, pants=pants, shoe="#1a1420", hair="#888888"); yuz3(g, ten, ir, kas); g.head.scale = q.get('sc', (1.14,)*3); [setattr(o.location, 'z', q.get('az', .092)) for o in g.agizlar.values()]
    for o, (E, P, _, Br, x) in zip(g.kapali, g.eyes): o.location.x = x*q.get('ex', .128); o.scale = (q.get('w', .098)/.098,)*3
    return g
def sac_bob(root="#8a1f1a", tip="#ff7a4a", clip="#ffd23f"):
    """çene hizası küt, düz kâküllü"""
    def f(g):
        H = g.head; n = g.n; m = sacmat(root, tip); m0 = sacmat(root, tip); rn = random.Random(3); g.hm = m; u = lambda a, b: rn.uniform(a, b); K = lambda *a, **q: tel(n+"_lk", *a, **q)
        kabuk(n+"_lk", m0, H, 1.05, front=lambda x, y: .45 if y < -.04 else (.45-(y+.04)*2.2 if y < .12 else .06))
        for i in range(24):
            a = R(-90+360*i/24+u(-4, 4)); c, s = math.cos(a), math.sin(a); K((c*.03, s*.03+.03, .56), (c, s, .28), u(.35, .39), u(.075, .088), m, H, (c*.02, s*.02, -.42+u(-.03, .03)+.1*max(0, -s)))
        for i in range(11): x = -.235+.047*i; K((x*.8, -.13, .555), (x*.55, -.72, -.02), .3+u(-.015, .02), .052, m, H, (x*.08, .13, -.285+u(-.02, .02)), t=.36)
        for s in (-1, 1):
            for y, L, w in ((-.2, .36, .055), (-.14, .47, .075), (-.05, .5, .085), (.05, .52, .09), (.15, .5, .09), (.23, .48, .085)): K((s*.262, y, .47), (s*.3, y*.15, -1), L, w, m, H, (s*-.075, -y*.1, 0), side=(s, y*1.4, .1))
        for i in range(9): x = -.24+.06*i; K((x, .235, .46), (x*.4, .32, -1), .5, .085, m, H, (-x*.1, -.07, 0), side=(x*.8, 1, 0))
        K((-.05, .03, .585), (-.6, -.2, .8), .17, .02, m, H, (-.1, -.03, -.13), side=(0, -1, 0)); [rbox(n+"_lk", (.1, .02, .026), mat(clip, .3, coat=.7, emit=.15), H, (.215, -.262+.004*i, .36+.034*i), .008).__setattr__('rotation_euler', (0, R(-16), R(38))) for i in range(2)]
    return f
def sac_dagin(root="#0c0c16", tip="#3a4468", seed=11):
    """dağınık, bir gözün üstüne düşen koyu saç"""
    b = sac2(root, tip, seed)
    def f(g):
        b(g); m = g.hm; H = g.head; n = g.n; rn = random.Random(seed+1); u = lambda a, c: rn.uniform(a, c); K = lambda *a, **q: tel(n+"_lk", *a, **q)
        for o in H.children_recursive:
            if o.name.split('.')[0] == n+"_lk" and o.data.materials and o.data.materials[0].name.startswith("sac") and len(o.data.vertices) > 500: o.data.materials[0] = m
        for x, dx, L, w, bz in ((.04, .3, .5, .07, -.33), (.08, .42, .54, .07, -.34), (.13, .4, .5, .062, -.36), (.0, .25, .46, .05, -.32), (-.04, .2, .37, .06, -.28), (.17, .5, .38, .055, -.33)): K((x, -.13, .56), (dx, -.76, -.06), L, w, m, H, (dx*.02, .12, bz), t=.36)
        for i in range(16):
            a = R(360*i/16+u(-10, 10)); c, s = math.cos(a), math.sin(a); K((c*.08, s*.08+.03, .55), (c+u(-.3, .3), s+u(-.3, .3), u(.5, .95)), u(.22, .31), u(.04, .058), m, H, (c*.1+u(-.05, .05), s*.08, -.17+u(-.05, .05)))
    return f
def _kol(g, m, r=.222, cuff=None, cz=.24, ch=.08):
    n = g.n+"_cl"
    for u_, l_, h_, x in g.ar: rbox(n, (r, r, .36), m, u_, (0, 0, .15), .06, 6); rbox(n, (r+.004, r+.004, .3), m, l_, (0, 0, .13), .055, 6); rbox(n, (r+.018, r+.018, ch), cuff or m, l_, (0, 0, cz), .03, 5)
def yagmurluk(g, c="#ffc629", ic="#3b2a6a", dug="#3a2a14"):
    t = g.tor; n = g.n+"_cl"; m = mat(c, .28, coat=.55, bump=.02); d = mat(dug, .4, coat=.4); dk = mat("#d99a10", .4, coat=.4)
    loft(n, [(-.2, .42, .33), (-.19, .425, .335), (.05, .345, .25), (.3, .3, .195), (.52, .295, .185), (.6, .27, .175), (.655, .2, .15)], m, t, n=48, p=3.2, sub=1); loft(n, [(-.215, .428, .338), (-.17, .428, .338)], dk, t, n=48, p=3.2)
    box(n, (.075, .02, .74), dk, t, (0, -.232, .22), .006).rotation_euler = (R(-9.5), 0, 0)
    for i in range(4): z = .47-.15*i; y = -.205-.028*i; capsule(n, .016, .016, .07, d, t, (-.035, y-.01, z)).rotation_euler = (0, R(90), 0); [ball(n, .013, mat("#fff3cf", .5), t, (s*.045, y-.008, z), 10) for s in (-1, 1)]
    for s in (-1, 1): q = rbox(n, (.17, .035, .11), m, t, (s*.21, -.262, .02), .02); q.rotation_euler = (R(-10), 0, R(s*10)); q = rbox(n, (.18, .045, .035), dk, t, (s*.21, -.262, .08), .012); q.rotation_euler = (R(-10), 0, R(s*10))
    tube(n, [(.215*math.sin(a), -.02-.175*math.cos(a), .655+.05*(1-math.cos(a))) for a in [2*math.pi*i/18 for i in range(18)]], .055, m, t, cyc=True); ball(n, (.25, .13, .18), m, t, (0, .21, .57), 28); ball(n, (.17, .06, .12), mat(ic, .8), t, (0, .18, .69), 20); _kol(g, m, .226, dk)
    u_, l_, h_, x = g.ar[0]; rbox(n, (.262, .262, .05), mat("#2a1c3a", .5), h_, (0, 0, -.1), .02); [loft(n, [(-.02, r, r), (.02, r, r)], q, h_, (0, -.14-.012*i, -.1), n=28, axis='y') for i, (r, q) in enumerate(((.07, mat("#e8e2f4", .25, metal=.8)), (.055, mat("#3ff0ff", .3, emit=3))))]; return g
def kapson(g, c="#2f6b57", ic="#f0b64a", yazi="#f3efe2"):
    """başa geçmiş kapüşonlu sweat"""
    t = g.tor; n = g.n+"_cl"; m = mat(c, .85, bump=.12); rb = mat(c, .95, bump=.4); w = mat(yazi, .6); H = g.head
    rbox(n, (.585, .37, .56), m, t, (0, 0, .34), .085, 7); rbox(n, (.57, .355, .09), rb, t, (0, 0, .065), .035, 5); q = rbox(n, (.34, .05, .17), m, t, (0, -.178, .19), .035, 5); [tube(n, [(s*.17, -.2, .12), (s*.13, -.207, .27)], .006, rb, t) for s in (-1, 1)]
    bolt(g.n+"_cl", .17, mat(ic, .5, emit=.15), t, (0, -.192, .40)); _kol(g, m, .23, rb); tube(n, [(.2*math.sin(a), -.03-.17*math.cos(a), .65+.03*(1-math.cos(a))) for a in [2*math.pi*i/18 for i in range(18)]], .062, m, t, cyc=True)
    [(capsule(n, .011, .011, .2, w, t, (s*.06, -.2, .41)), capsule(n, .015, .015, .035, mat(ic, .3, metal=.7), t, (s*.06, -.202, .385))) for s in (-1, 1)]
    ball(n, (.27, .16, .2), m, t, (0, .22, .56), 28); ball(n, (.18, .07, .13), mat('#1c4438', .9), t, (0, .19, .7), 20); return g
def rozet(g):
    pass
def _karis(t):    # A ile B yüzü arası
    T = YT['B']['ya']; zs = [-.018, -.008, .015, .05, .1, .15, .21, .3, .4, .47, .515, .542]; return [(z, _ara(_A0, z)*(1-t)+_ara(T, z)*t if z > .004 else _ara(T, z)*(.55+.45*t)+_ara(_A0, max(z, -.002))*.45*(1-t)) for z in zs]
YT['G'] = dict(ya=_karis(.5), w=.101, ex=.124, sc=(1.12, 1.12, 1.15), az=.082)
def sac3(root="#8f93b8", tip="#f4f3ff", seed=7, boy=1.0):
    """yüze göre kesim: yanlar kafaya yapışık, tepe kabarık, kâkül yana ayrık"""
    def f(g):
        H = g.head; n = g.n; m = sacmat(root, tip); m0 = sacmat("#c9cae6" if tip == "#f4f3ff" else root, "#c9cae6" if tip == "#f4f3ff" else tip); rn = random.Random(seed); g.hm = m; u = lambda a, b: rn.uniform(a, b); K = lambda *a, **q: tel(n+"_lk", *a, **q); sx = lambda z, y=0: yuz_ab(z)[0]*max(.3, 1-min(1, abs(y)/.27)**2.7)**(1/2.7)
        kabuk(n+"_lk", m0, H, 1.03, front=lambda x, y: .512 if y < -.06 else (.512-(y+.06)*2.1 if y < .15 else .07))
        # tepe: kafayı saran kısa katlar (yanlara taşmaz)
        for i in range(20):
            a = R(-90+360*i/20+u(-6, 6)); c, s = math.cos(a), math.sin(a)
            if s < -.72: continue
            K((c*.03, s*.03+.04, .56), (c*.8, s*.95, .34), u(.27, .31)+.05*(s > 0), u(.06, .08), m, H, (c*.005, s*.02, -.3+u(-.03, .03)))
        # tepe kabarıklığı: arkaya ve yukarı yatan dalgalar
        for x, y, dx, dy, L, w in ((-.1, -.06, -.35, .25, .25, .07), (.02, -.08, .1, .2, .27, .075), (.12, -.05, .45, .3, .25, .07), (-.05, .04, -.2, .6, .26, .07), (.08, .05, .3, .6, .26, .07), (-.16, .02, -.6, .4, .22, .055), (.17, .03, .65, .45, .22, .055)): K((x, y, .53), (dx, dy, .8), L, w, m, H, (dx*.16, .1+dy*.1, -.13), side=(dx*.5, -1, .4))
        # kâkül: ayrım solda (-.07); sağa uzun süpürme, sola kısa
        for x, dx, L, w, bx, bz in ((-.06, .62, .4, .066, .045, -.21), (-.045, .36, .37, .062, .03, -.25), (-.05, .85, .4, .06, .05, -.17), (.05, .72, .32, .06, .04, -.22), (.11, .62, .29, .056, .03, -.25), (-.09, -.3, .33, .06, -.02, -.25), (-.1, -.62, .31, .06, -.035, -.24), (-.13, -.85, .26, .056, -.03, -.26), (.0, .5, .3, .07, .03, -.15), (-.07, .0, .26, .06, 0, -.17), (.08, .8, .27, .066, .04, -.17), (-.12, -.5, .25, .062, -.02, -.18)): K((x, -.115, .55), (dx, -.74, -.02), L, w, m, H, (bx, .1, bz), t=.36)
        for x, dx, L, bz in ((-.07, .1, .37, -.27), (-.04, .55, .43, -.24), (.06, .45, .36, -.27), (-.11, -.45, .36, -.28)): K((x, -.135, .55), (dx, -.72, -.02), L, .02, m, H, (dx*.05, .11, bz), t=.5)
        # yanlar: yüzün kenarını çerçeveler, uç hafif içe/dışa
        for s in (-1, 1):
            for y, z, L, w, o1, o2 in ((-.195, .45, .34, .05, .02, -.035), (-.15, .47, .42, .062, .05, -.02), (-.08, .48, .37, .07, .07, .015), (.0, .48, .43, .075, .06, .035), (.09, .48, .39, .078, .08, .03), (.17, .46, .43, .075, .06, .04)): K((s*(sx(z-.05, y)-.015), y, z), (s*o1*2, y*.12, -1), L+u(-.02, .02), w, m, H, (s*o2, y*.1, 0), side=(s, y*1.8, .08))
            for y, L, o_ in ((-.21, .4, -.05), (-.03, .46, .05), (.13, .47, .07)): K((s*(sx(.42, y)+.004), y, .45), (s*.1, -.03, -1), L, .019, m, H, (s*o_, 0, 0), side=(s, 0, .1))
        for i in range(9): x = -.21+.0525*i; K((x, .225, .45), (x*.35, .26, -1), u(.4, .5), .072, m, H, (x*.22, u(.02, .07), 0), side=(x, 1, 0))
        K((-.03, .0, .575), (-.3, -.15, 1), .16, .02, m, H, (-.13, -.05, -.07), side=(0, -1, 0))
    return f
