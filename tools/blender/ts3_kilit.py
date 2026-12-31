# ts3_kilit.py: Eğri Anahtar kadrosu (demirci, kraliçe, çocuk hâlleri, çekiç, eğri anahtar)
def cizme(g, col="#3a2417", toka="#c9a24a"):
    m = mat(col, .6, bump=.12); so = mat("#1c120c", .8); k = mat(toka, .3, metal=.8)
    for u, l, f, x in g.lg:
        for o in list(f.children): bpy.data.objects.remove(o)
        n = g.n+"_cl"; rbox(n, (.27, .39, .055), so, f, (0, -.045, -.047), .024); rbox(n, (.25, .36, .13), m, f, (0, -.04, .035), .05, 5); rbox(n, (.262, .272, .2), m, l, (0, 0, .2), .045, 5); rbox(n, (.278, .288, .05), mat(col, .8, bump=.3), l, (0, 0, .1), .02); rbox(n, (.27, .285, .03), mat("#241309", .6), f, (0, -.03, .085), .01); rbox(n, (.06, .02, .05), k, f, (0, -.19, .085), .008)
def demirci(n="dm", kucuk=False):
    if kucuk: g = kisi(n, 'A', sac_dagin("#2c130a", "#a8592c", seed=8), ir="iris2_yesil", kas="#3a1c10", olcek=.74, pants="#5a4634", ust="#e9dcc0")
    else: g = kisi(n, 'E', sac_dagin("#241008", "#9a4f28", seed=5), ir="iris2_yesil", kas="#32170c", olcek=1.1, pants="#4a3a2e", ust="#e9dcc0")
    t = g.tor; c = g.n+"_cl"; ke = cloth("#e9dcc0"); de = mat("#7a4524", .55, bump=.18, coat=.12); dk = mat("#4a2815", .6, bump=.2); go = mat("#d9a441", .3, metal=.85)
    rbox(c, (.57, .34, .6), ke, t, (0, 0, .33), .07, 6); tube(c, [(.17*math.sin(a), -.03-.15*math.cos(a), .64+.025*(1-math.cos(a))) for a in [2*math.pi*i/18 for i in range(18)]], .035, ke, t, cyc=True)
    for u_, l_, h_, x in g.ar: rbox(c, (.228, .228, .34), ke, u_, (0, 0, .14), .07, 6); rbox(c, (.25, .25, .1), ke, l_, (0, 0, .03), .045, 5); rbox(c, (.212, .212, .15), de, l_, (0, 0, .225), .03, 5); [rbox(c, (.22, .22, .018), dk, l_, (0, 0, z), .006) for z in (.18, .27)]
    flat(c, [(-.17, .27), (.17, .27), (.2, .1), (.285, -.02), (.285, -.14), (-.285, -.14), (-.285, -.02), (-.2, .1)], de, t, (0, -.2, .27), .035); q = flat(c, [(-.285, 0), (.285, 0), (.325, -.42), (-.325, -.42)], de, t, (0, -.215, .15), .03); q.rotation_euler = (R(90-13), 0, 0)          # deri önlük
    for s in (-1, 1): tube(c, [(s*.15, -.205, .52), (s*.17, -.17, .63), (s*.16, .02, .665), (s*.1, .18, .55)], .024, dk, t); ball(c, .02, go, t, (s*.15, -.222, .5), 12)
    rbox(c, (.61, .43, .075), dk, t, (0, -.02, .135), .025); rbox(c, (.11, .03, .1), go, t, (0, -.24, .135), .015); rbox(c, (.07, .034, .06), dk, t, (0, -.243, .135), .008)
    rbox(c, (.2, .03, .15), dk, t, (.15, -.285, -.08), .015).__setattr__('rotation_euler', (R(-13), 0, 0)); [capsule(c, .012, .012, .16, mat("#8d929c", .3, metal=.9), t, (.1+.05*i, -.28, -.06)) for i in range(3)]
    cizme(g); return g
def altin(h="#e8b23c"): return mat(h, .24, metal=.9, coat=.4, emit=.1)
def tackral(g, s=1):
    H = g.head; c = g.n+"_tc"; go = altin(); N = 11; r = .245*s; z0 = .5; e = empty(c, H, (0, .03, z0+(.045 if s < 1 else 0)), (R(-6), 0, 0))
    tube(c, [(r*math.cos(a), r*.98*math.sin(a), 0) for a in [2*math.pi*i/40 for i in range(40)]], .017*s, go, e, cyc=True); tube(c, [(r*math.cos(a), r*.98*math.sin(a), .035*s) for a in [2*math.pi*i/40 for i in range(40)]], .009*s, go, e, cyc=True)
    for i in range(N):
        a = R(-90+360*i/N); h = (.17 if i == 0 else .12 if i in (1, N-1) else .085)*s; p = lambda b, z, k=1: (r*k*math.cos(b), r*.98*k*math.sin(b), z); d = .27
        tube(c, [p(a-d, .02), p(a-.09, h*.5, 1.03), p(a, h, 1.06), p(a+.09, h*.5, 1.03), p(a+d, .02)], .011*s, go, e); ball(c, .02*s, go, e, p(a, h+.012, 1.06), 14)
        ball(c, (.022*s, .022*s, .03*s), mat("#1fd08a" if i % 2 == 0 else "#ffffff", .1, coat=1, emit=.5), e, p(a, .045*s, 1.05), 16)
def etek(g, m, tr, z1=-.56, r1=.5, n=11):
    """kıvrımlı uzun etek"""
    t = g.tor; c = g.n+"_cl"; N = 88; K = 14; vs = []; fs = []; zz = lambda k: .15+(z1-.15)*k
    for j in range(K):
        k = j/(K-1); rx = .285+(r1-.285)*(k**.8); ry = .18+(r1*.86-.18)*(k**.8)
        for i in range(N): a = 2*math.pi*i/N; f = 1+.07*k*math.cos(n*a); vs.append((rx*f*math.cos(a), ry*f*math.sin(a), zz(k)))
    fs = [(j*N+i, (j+1)*N+i, (j+1)*N+(i+1) % N, j*N+(i+1) % N) for j in range(K-1) for i in range(N)]; o = obj(c, vs, fs, m, t); q = o.modifiers.new("s", 'SOLIDIFY'); q.thickness = .012
    for k, th in ((1, .02), (.9, .009)): tube(c, [((.285+(r1-.285)*(k**.8))*(1+.07*k*math.cos(n*a))*1.01*math.cos(a), (.18+(r1*.86-.18)*(k**.8))*(1+.07*k*math.cos(n*a))*1.01*math.sin(a), zz(k)) for a in [2*math.pi*i/N for i in range(N)]], th, tr, t, cyc=True)
def kralice(n="kr", kucuk=False):
    if kucuk: g = kisi(n, 'D', sac_bob("#a35a1c", "#ffd98a", "#1fd08a"), ir="iris2_yesil", kas="#7a4312", olcek=.7, pants="#f4efe4", kiz=True, ust="#2c9a6c")
    else: g = kisi(n, 'D', sac_uzun("#9a4f18", "#ffce78"), ir="iris2_yesil", kas="#6e3a10", olcek=1.03, pants="#0f3d2e", kiz=True, ust="#0f4a37")
    t = g.tor; c = g.n+"_cl"; go = altin(); y1 = "#2c9a6c" if kucuk else "#0e4d39"; m = mat(y1, .82, bump=.12); kr = mat("#f3ecda", .7, bump=.05); P = lambda pts, r=.008: tube(c, pts, r, go, t)
    rbox(c, (.545, .32, .52), m, t, (0, 0, .39), .06, 6); etek(g, m, go, z1=-.52 if not kucuk else -.45, r1=.5 if not kucuk else .47)
    flat(c, [(-.1, .2), (.1, .2), (.065, -.23), (0, -.29), (-.065, -.23)], kr, t, (0, -.166, .42), .012)
    for s in (-1, 1): P([(s*.1, -.178, .625), (s*.105, -.18, .5), (s*.067, -.182, .2), (0, -.184, .125)])
    for i in range(4): z = .54-.095*i; w = .085-.012*i; P([(-w, -.182, z), (0, -.186, z-.045), (w, -.182, z)], .005)
    rbox(c, (.575, .355, .05), go, t, (0, 0, .13), .018); ball(c, (.045, .02, .05), mat("#1fd08a", .1, coat=1, emit=.6), t, (0, -.187, .13), 20)
    for u_, l_, h_, x in g.ar:
        ball(c, (.17, .165, .16), m, u_, (0, 0, .05), 28); rbox(c, (.215, .215, .3), m, u_, (0, 0, .17), .06, 6); rbox(c, (.218, .218, .3), m, l_, (0, 0, .12), .05, 6); rbox(c, (.238, .238, .035), go, l_, (0, 0, .255), .012); rbox(c, (.228, .228, .018), go, u_, (0, 0, .19), .006)
    if kucuk: tackral(g, .92)
    else:
        for s in (-1, 1): q = rbox(c, (.12, .2, .15), m, t, (s*.15, -.02, .7), .03, 5); q.rotation_euler = (R(6), R(s*-14), R(s*20)); P([(s*.05, -.14, .755), (s*.13, -.115, .785), (s*.205, .0, .79), (s*.19, .09, .78)], .007)
        cp = mat("#0a3327", .75, bump=.08); vs = []; N = 30; K = 12                                                                                    # pelerin
        for j in range(K):
            k = j/(K-1)
            for i in range(N): a = R(-12+204*i/(N-1)); w = .3+.3*k**.9+.022*k*math.cos(9*a); vs.append((w*math.cos(a), .06+(.17+.42*k**.9)*math.sin(a)*(1+.04*k*math.cos(9*a)), .62-1.18*k))
        o = obj(c, vs, [(j*N+i, j*N+i+1, (j+1)*N+i+1, (j+1)*N+i) for j in range(K-1) for i in range(N-1)], cp, t); q = o.modifiers.new("s", 'SOLIDIFY'); q.thickness = .015; tube(c, vs[-N:], .02, go, t)
        [tube(c, vs[i::N], .012, go, t) for i in (0, N-1)]; P([(-.2, -.17, .6), (0, -.2, .545), (.2, -.17, .6)], .009); ball(c, .035, mat("#1fd08a", .1, coat=1, emit=.6), t, (0, -.205, .54), 18); tackral(g)
    sneak(g, "#f3ecda", "#e8b23c"); return g
def cekic(par=None, s=1, loc=(0, 0, 0), rot=(0, 0, 0)):
    """orijin = tutma yeri, sap +z"""
    e = empty("ck", par, loc, rot); e.scale = (s,)*3; w = mat("#8a5a30", .6, bump=.25); d = mat("#6d7480", .3, metal=.9, bump=.12); a = mat("#a9b0bc", .22, metal=.95); capsule("ck", .034, .03, .8, w, e, (0, 0, -.18)); [rbox("ck", (.078, .078, .03), mat("#3a2417", .7), e, (0, 0, -.12+.06*i), .012) for i in range(5)]
    rbox("ck", (.42, .2, .2), d, e, (0, 0, .66), .035, 5); [rbox("ck", (.05, .23, .23), a, e, (x, 0, .66), .025, 5) for x in (-.21, .21)]; rbox("ck", (.1, .215, .215), altin("#c08a2e"), e, (0, 0, .66), .02); return e
def anahtar(par=None, s=1, loc=(0, 0, 0), rot=(0, 0, 0), egri=True):
    """eğri anahtar: halka yukarıda, diş aşağıda"""
    e = empty("an", par, loc, rot); e.scale = (s,)*3; m = mat("#a4622e" if egri else "#e8b23c", .34, metal=.88, bump=.3 if egri else .02, coat=.2, emit=.05); q = .1 if egri else 0
    tube("an", [(.13*math.cos(a)*(1+(.16*math.sin(a+.6) if egri else 0)), 0, .3+.13*math.sin(a)) for a in [2*math.pi*i/28 for i in range(28)]], .032, m, e, cyc=True)
    tube("an", [(q*.0, 0, .17), (q*.7, 0, .02), (q*1.1, 0, -.14), (q*.2, 0, -.3), (-q*.7, 0, -.44)], .034, m, e); x = -q*.55; r = (-14, 9) if egri else (0, 0)
    for i, (z, L) in enumerate(((-.4, .15), (-.29, .11))): rbox("an", (L, .05, .055), m, e, (x+L/2+(.05 if egri and i else 0), 0, z), .014).rotation_euler = (0, R(r[i]), 0)
    [ball("an", .05, m, e, (q*.2, 0, .14), 14)]; return e
