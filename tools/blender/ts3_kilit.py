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
    if kucuk: tackral(g, .92); [setattr(q, 'hide_render', True) for u, l, f, x in g.lg for z in (u, l) for q in z.children if q.type == 'MESH']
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
# ---------- kraliçe v2 (asil) + şövalye final hâli
YT['Q'] = dict(ya=[(-.026, .034), (-.016, .068), (.012, .11), (.05, .156), (.1, .205), (.15, .243), (.21, .268), (.3, .28), (.4, .278), (.47, .25), (.515, .182), (.542, .05)], w=.104, ex=.122, sc=(1.0, 1.02, 1.07), az=.076)
def telw(name, p, d, L, w, m, par, bend=(0, 0, 0), A=.03, tur=1.6, ph=0, t=.42, side=(0, -1, 0), K=26):
    """dalgalı uzun saç tutamı"""
    d = V(d).normalized(); p = V(p); bend = V(bend); n = 10; vs = []; tp = []; S = V(side).normalized(); X = d.cross(S).normalized()
    cl = [p+d*(L*q)+bend*(q*q)+X*(A*q**.6*math.sin(6.283*tur*q+ph)) for q in [j/(K-1) for j in range(K)]]
    for j in range(K):
        q = j/(K-1); T = (cl[min(K-1, j+1)]-cl[max(0, j-1)]).normalized(); up = (S-T*S.dot(T)).normalized(); sd = T.cross(up).normalized(); W = max(.002, w*(.7+.9*q-.25*q*q)*(1 if q < .72 else max(0, 1-((q-.72)/.28)**2.2)))
        for i in range(n): a = 2*math.pi*i/n; ca, sa = math.cos(a), math.sin(a); vs.append(tuple(cl[j]+sd*(W*ca)+up*(W*t*(sa if sa > 0 else sa*.4)))); tp.append(q)
    fs = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(K-1) for i in range(n)]+[tuple(range(n))[::-1], tuple(range((K-1)*n, K*n))]; o = obj(name, vs, fs, m, par); at_ = o.data.attributes.new("tip", 'FLOAT', 'POINT')
    if len(o.data.vertices) == len(tp): at_.data.foreach_set("value", tp)
    return o
def sac_kralice(root="#8a4a1c", tip="#f6c878"):
    """ortadan ayrık, alnı açık, bele kadar dalgalı"""
    def f(g):
        H = g.head; n = g.n; m = sacmat(root, tip); m0 = sacmat(root, "#b87434"); rn = random.Random(12); g.hm = m; u = lambda a, b: rn.uniform(a, b); K = lambda *a, **q: tel(n+"_lk", *a, **q); D = lambda *a, **q: telw(n+"_lk", *a, **q); sx = lambda z, y=0: yuz_ab(z)[0]*max(.3, 1-min(1, abs(y)/.27)**2.7)**(1/2.7)
        kabuk(n+"_lk", m0, H, 1.045, front=lambda x, y: .46-.5*max(0, abs(x)-.1) if y < -.05 else (.44-(y+.05)*2.2 if y < .13 else .05))
        for s in (-1, 1):
            for i, (x, dx, L, bz) in enumerate(((.012, .62, .36, -.2), (.03, .78, .37, -.23), (.06, .95, .37, -.27), (.1, 1.15, .36, -.3))): K((s*x, -.1+.02*i, .556-.004*i), (s*dx, -.62+.1*i, .02), L, .056, m, H, (s*.03, .13, bz), t=.36)
            for dx, bx, bz, L, w in ((.1, .1, -.2, .3, .042), (.2, .14, -.25, .33, .05), (.32, .17, -.3, .36, .056), (.46, .18, -.36, .39, .06), (.62, .17, -.42, .41, .056)): K((s*.008, -.13, .556), (s*dx, -.74, -.04), L, w, m, H, (s*bx, .115, bz), t=.36)
            for i, (y, L, w) in enumerate(((-.2, .62, .034), (-.17, 1.0, .056), (-.1, 1.14, .07), (-.02, 1.2, .08), (.07, 1.24, .085), (.16, 1.26, .085))): D((s*(sx(.44, y)-.006), y, .47-.01*i), (s*(.12+.02*i), -.02+.03*i, -1), L, w, m, H, (s*(.05 if i < 2 else .1), -.05 if i < 3 else .06, 0), A=.034, tur=1.5, ph=s*(i*.9), side=(s, y*1.6-.35*(i < 3), .1))
        for i in range(11): x = -.23+.046*i; D((x, .235, .48), (x*.5, .2, -1), 1.3+u(-.05, .05), .075, m, H, (x*.2, .1, 0), A=.035, tur=1.6, ph=i*1.1, side=(x*.8, 1, 0))
        for i in range(20): a = R(-30+240*i/19); c, s_ = math.cos(a), math.sin(a); K((c*.02, s_*.03+.03, .572), (c, s_, .16), u(.31, .34), .07, m, H, (0, s_*.02, -.33), t=.3)
    return f
def tac_buyuk(g):
    H = g.head; c = g.n+"_tc"; go = altin("#f0c04a"); N = 13; r = .232; e = empty(c, H, (0, .035, .5), (R(-7), 0, 0)); P = lambda b, z, k=1: (r*k*math.cos(b), r*.98*k*math.sin(b), z); ye = mat("#19c47e", .08, coat=1, emit=.55); be = mat("#ffffff", .12, coat=1, emit=.35)
    for z, th, k in ((0, .018, 1), (.05, .014, 1.02)): tube(c, [P(2*math.pi*i/44, z, k) for i in range(44)], th, go, e, cyc=True)
    for i in range(N*2): a = 2*math.pi*(i+.5)/(N*2); ball(c, .013, be, e, P(a, .026, 1.06), 12)
    for i in range(N):
        a = R(-90+360*i/N); q = min(i, N-i); h = (.25, .2, .16, .125, .11, .1, .1)[q]; d = .235
        for s in (-1, 1): tube(c, [P(a+s*d, .05, 1.02), P(a+s*.2, h*.42, 1.06), P(a+s*.06, h*.62, 1.07), P(a, h, 1.1)], .0105, go, e)
        tube(c, [P(a, .05, 1.02), P(a, h*.6, 1.07)], .008, go, e); ball(c, .021 if q else .028, go, e, P(a, h+.014, 1.1), 16)
        ball(c, (.03, .03, .042) if q == 0 else (.019, .019, .027), ye if i % 2 == 0 else be, e, P(a, h*.45+.02, 1.09), 18)
def kralice2(n="kr"):
    g = kisi(n, 'Q', sac_kralice(), ir="iris2_yesil", kas="#7a4a22", olcek=1.13, pants="#0f3d2e", kiz=True, ust="#0f4a37")
    t = g.tor; c = g.n+"_cl"; H = g.head; go = altin("#f0c04a"); ye = mat("#19c47e", .08, coat=1, emit=.55); m = mat("#0c4a38", .7, bump=.1); m2 = mat("#083327", .8, bump=.1); kr = mat("#f5eddc", .75, bump=.08); kur = mat("#fbf7f0", 1, bump=.6); P = lambda pts, r=.008, cyc=False: tube(c, pts, r, go, t, cyc=cyc); Z = -.6
    loft(c, [(.09, .205, .145), (.2, .212, .15), (.36, .25, .165), (.52, .268, .165), (.6, .24, .15), (.64, .17, .12)], m, t, n=48, p=2.8, sub=1)                                        # ince belli korse
    for u, l, f, x in g.lg: [setattr(q, 'hide_render', True) for z in (u, l) for q in z.children if q.type == 'MESH']
    N = 96; K = 18; zz = lambda k: .14+(Z-.14)*k; rr = lambda k: .205+.42*k**.92; fl = lambda k, a: 1+.055*k*math.cos(13*a)
    def E_(k, a, s=1): return (rr(k)*fl(k, a)*s*math.cos(a), rr(k)*.88*fl(k, a)*s*math.sin(a)+.03*k, zz(k))
    vs = [E_(j/(K-1), 2*math.pi*i/N) for j in range(K) for i in range(N)]; FR = lambda i: abs((i+.5)/N*360-270) < 24
    for q, mm in ((False, m), (True, kr)): o = obj(c, vs, [(j*N+i, (j+1)*N+i, (j+1)*N+(i+1) % N, j*N+(i+1) % N) for j in range(K-1) for i in range(N) if FR(i) == q], mm, t); x = o.modifiers.new("s", 'SOLIDIFY'); x.thickness = .012
    for s in (-1, 1): P([E_(j/(K-1), R(270+s*24), 1.02) for j in range(K)], .013)
    P([E_(1, 2*math.pi*i/N, 1.01) for i in range(N)], .02, True); P([E_(.93, 2*math.pi*i/N, 1.015) for i in range(N)], .007, True)
    for j, k in enumerate((.3, .48, .66, .84)): w = 17; P([E_(k-.05*(1-abs(q)/w), R(270+q), 1.03) for q in range(-w, w+1, 2)][::1], .006); ball(c, .017, ye if j % 2 == 0 else go, t, E_(k-.05, R(270), 1.05), 14)
    flat(c, [(-.095, .2), (.095, .2), (.05, -.2), (0, -.27), (-.05, -.2)], kr, t, (0, -.158, .4), .014)
    for s in (-1, 1): P([(s*.1, -.165, .605), (s*.095, -.173, .5), (s*.052, -.17, .21), (0, -.168, .13)], .009)
    for i in range(4): z = .53-.09*i; w = .075-.011*i; P([(-w, -.176, z), (0, -.18, z-.035), (w, -.176, z)], .005)
    P([(.212*math.cos(a), .152*math.sin(a)-.0, .125-.035*max(0, -math.sin(a))**3) for a in [2*math.pi*i/40 for i in range(40)]], .016, True); ball(c, (.036, .02, .046), ye, t, (0, -.168, .09), 20)
    for u_, l_, h_, x in g.ar:
        s = x/abs(x); ball(c, (.135, .13, .14), m, u_, (0, 0, .04), 28); [tube(c, [(.135*math.cos(b)*math.cos(a), .13*math.sin(b), .04+.14*math.cos(b)*math.sin(a)) for b in [math.pi*q/10-math.pi/2 for q in range(11)]], .006, go, u_) for a in (0, R(90), R(180))]
        rbox(c, (.165, .165, .28), m, u_, (0, 0, .17), .07, 6); loft(c, [(-.04, .086, .086), (.1, .095, .095), (.2, .12, .12), (.25, .145, .135)], m, l_, n=32); tube(c, [(.145*math.cos(a), .135*math.sin(a), .25) for a in [2*math.pi*i/30 for i in range(30)]], .012, go, l_, cyc=True); loft(c, [(.1, .08, .08), (.262, .1, .095)], kr, l_, n=24)
    N2 = 40; K2 = 20; pv = []                                                                                                        # uzun pelerin, yerde kuyruk
    for j in range(K2):
        k = j/(K2-1)
        for i in range(N2):
            a = R(-20+220*i/(N2-1)); w = .27+.52*k**1.1+.02*k*math.cos(11*a); y = .05+(.16+.62*k**1.2+(1.0*max(0, k-.72)/.28 if k > .72 else 0)*max(0, math.sin(a))**.7)*math.sin(a) if math.sin(a) > 0 else .05+.16*math.sin(a); pv.append((w*math.cos(a), y, max(Z+.02, .64-1.42*k)))
    o = obj(c, pv, [(j*N2+i, j*N2+i+1, (j+1)*N2+i+1, (j+1)*N2+i) for j in range(K2-1) for i in range(N2-1)], m2, t); x = o.modifiers.new("s", 'SOLIDIFY'); x.thickness = .018
    tube(c, pv[-N2:], .045, kur, t); [tube(c, pv[i::N2], .04, kur, t) for i in (0, N2-1)]
    for i in (0, N2-1): [ball(c, (.012, .012, .02), mat("#1c1712", .9), t, V(pv[i+N2*j])+V((0, -.042, 0)), 8) for j in range(2, K2-1, 3)]
    rn = random.Random(2); tube(c, [(.27*math.sin(a), .02-.175*math.cos(a), .63+.035*(1-math.cos(a))) for a in [2*math.pi*i/30 for i in range(30)]], .062, kur, t, cyc=True); [ball(c, (.011, .011, .018), mat("#1c1712", .9), t, (.27*math.sin(a), .02-.238*math.cos(a), .635+.035*(1-math.cos(a))), 8) for a in [R(q) for q in range(-80, 81, 20) if q]]
    bx = [(.23*math.cos(a), .1+.12*math.sin(a), .66) for a in [R(q) for q in range(-5, 186, 10)]]; tp = [(.4*math.cos(a), .13+.2*math.sin(a), .8+.24*max(0, math.sin(a))**.8) for a in [R(q) for q in range(-5, 186, 10)]]; q = len(bx)   # dik yaka
    o = obj(c, bx+tp, [(i, i+1, q+i+1, q+i) for i in range(q-1)], m, t); x = o.modifiers.new("s", 'SOLIDIFY'); x.thickness = .014; P(tp, .013); P([bx[0], tp[0]], .011); P([bx[-1], tp[-1]], .011)
    ball(c, (.04, .02, .05), ye, t, (0, -.245, .6), 20); tube(c, [(.046*math.cos(a), -.24, .6+.056*math.sin(a)) for a in [2*math.pi*i/20 for i in range(20)]], .008, go, t, cyc=True)
    tac_buyuk(g); [(ball(c, .014, go, H, (s*.262, -.09, .19), 12), ball(c, (.018, .018, .034), ye, H, (s*.264, -.092, .14), 16)) for s in (-1, 1)]
    sneak(g, "#f3ecda", "#e8b23c"); return g
def sovalye(n="dm"):
    """final: demirci zırhlı, göğsünde eğri anahtar arması"""
    g = kisi(n, 'E', sac_dagin("#241008", "#9a4f28", seed=5), ir="iris2_yesil", kas="#32170c", olcek=1.12, pants="#2b2f3a", ust="#2b2f3a")
    t = g.tor; c = g.n+"_cl"; ce = mat("#c3cad6", .2, metal=.92, coat=.3); ko = mat("#7d8696", .32, metal=.9); go = altin("#f0c04a"); ye = mat("#0c4a38", .8, bump=.12); P = lambda pts, r=.008, cyc=False: tube(c, pts, r, go, t, cyc=cyc)
    loft(c, [(.1, .27, .18), (.2, .28, .195), (.38, .305, .215), (.52, .295, .2), (.61, .24, .17), (.65, .17, .14)], ce, t, n=56, p=2.9, sub=1); P([(.17*math.cos(a), .14*math.sin(a), .65) for a in [2*math.pi*i/30 for i in range(30)]], .016, True)
    loft(c, [(.62, .19, .16), (.7, .2, .175)], ko, t, n=36); anahtar(t, .4, (0, -.228, .385)); P([(.13*math.cos(a), -.222, .37+.17*math.sin(a)) for a in [2*math.pi*i/36 for i in range(36)]], .009, True)
    for i in range(3): loft(c, [(.11-.085*i, .282+.018*i, .2+.014*i), (.02-.085*i, .305+.018*i, .222+.014*i)], ce if i % 2 == 0 else ko, t, n=48, p=2.8); P([((.306+.018*i)*math.copysign(abs(math.cos(a))**.72, math.cos(a)), (.223+.014*i)*math.copysign(abs(math.sin(a))**.72, math.sin(a)), .02-.085*i) for a in [2*math.pi*q/44 for q in range(44)]], .007, True)
    rbox(c, (.6, .43, .06), mat("#4a2815", .6, bump=.2), t, (0, -.0, .13), .02); rbox(c, (.12, .03, .1), go, t, (0, -.22, .13), .015)
    for u_, l_, h_, x in g.ar:
        for i in range(3): ball(c, (.2-.018*i, .19-.016*i, .13), (ce, ko, ce)[i], u_, (0, 0, .0+.075*i), 32); tube(c, [((.2-.018*i)*math.cos(a), (.19-.016*i)*math.sin(a), .0+.075*i) for a in [2*math.pi*q/32 for q in range(32)]], .008, go, u_, cyc=True)
        rbox(c, (.2, .2, .2), ko, u_, (0, 0, .22), .05, 5); ball(c, (.135, .135, .12), ce, l_, (0, 0, -.01), 24); loft(c, [(.04, .105, .105), (.2, .118, .118), (.28, .15, .145)], ce, l_, n=32); tube(c, [(.15*math.cos(a), .145*math.sin(a), .28) for a in [2*math.pi*q/28 for q in range(28)]], .01, go, l_, cyc=True)
    cizme(g, "#5a6170", "#f0c04a")
    for u, l, f, x in g.lg:
        rbox(c, (.26, .26, .26), ko, u, (0, 0, .15), .05, 5); ball(c, (.12, .09, .1), ce, l, (0, -.1, .0), 24); rbox(c, (.272, .285, .24), ce, l, (0, -.005, .17), .055, 6); rbox(c, (.25, .3, .12), ce, f, (0, -.07, .045), .05, 5)
    N2 = 34; K2 = 14; pv = []
    for j in range(K2):
        k = j/(K2-1)
        for i in range(N2): a = R(-8+196*i/(N2-1)); w = .27+.3*k**.9+.02*k*math.cos(9*a); pv.append((w*math.cos(a), .08+(.15+.42*k**.9)*math.sin(a), .64-1.14*k))
    o = obj(c, pv, [(j*N2+i, j*N2+i+1, (j+1)*N2+i+1, (j+1)*N2+i) for j in range(K2-1) for i in range(N2-1)], ye, t); q = o.modifiers.new("s", 'SOLIDIFY'); q.thickness = .015; tube(c, pv[-N2:], .016, go, t); [ball(c, .04, go, t, (s*.21, -.13, .62), 18) for s in (-1, 1)]; P([(-.21, -.15, .62), (0, -.215, .575), (.21, -.15, .62)], .01)
    return g
