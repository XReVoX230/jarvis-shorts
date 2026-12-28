# futbol sahası, seyirci, köpek, koşu: gerçek hikâye videoları için ortak
def tree_(o):
    r = [o]
    for c in o.children: r += tree_(c)
    return r
def osc(f0, f1, fn, st=2): return [(f, fn(f), 'l') for f in range(f0, f1+1, st)]
def person(n, scale=1, hairf=None, **k):
    g = Bx(n, **k); hairf and hairf(g); g.root.scale = (scale,)*3; H = g.head; hp = g.hp = empty(n+"_hp", H, (0, 0, .34)); CHR.append(g)
    for o in list(H.children):
        if o.name.split('.')[0] == n+"_lk": o.parent = hp; o.matrix_parent_inverse = Matrix.Translation((0, 0, -.34))
    return g
def cubes(name, L, m):
    vs = []; fs = []
    for (x, y, z), (a, b, c) in L:
        i = len(vs); vs += [(x+sx*a/2, y+sy*b/2, z+sz*c/2) for sz in (-1, 1) for sy in (-1, 1) for sx in (-1, 1)]; fs += [(i, i+2, i+3, i+1), (i+4, i+5, i+7, i+6), (i, i+1, i+5, i+4), (i+2, i+6, i+7, i+3), (i, i+4, i+6, i+2), (i+1, i+3, i+7, i+5)]
    return obj(name, vs, fs, m, None, (0, 0, 0), smooth=False)
def crowd(x0, x1, y0, rows=7, f0=0, f1=10, amp=.05, cols=("#ffd21f", "#ffd21f", "#2f5fc4", "#f4f1ea", "#d8433b"), seed=1, per=9, roof=True, x_=0):
    """tribün: basamak + küp seyirci, 4 grup zıplar"""
    rn = random.Random(seed); G = {}
    for r in range(rows):
        box("st", (x1-x0, .9, .5*(r+1)), mat("#8c93a3", .9), None, ((x0+x1)/2, y0+.45+.9*r, .25*(r+1)), 0); x = x0+.3
        while x < x1-.2:
            if rn.random() < .92: g = rn.randrange(4); c = rn.choice(cols); y = y0+.4+.9*r; z = .5*(r+1); s = rn.uniform(.9, 1.1); G.setdefault((g, c), []).append(((x, y, z+.33*s), (.46, .3, .66*s))); G.setdefault((g, rn.choice(("#f0b98f", "#c98d62", "#8d5a3a"))), []).append(((x, y, z+.88*s), (.36, .34, .36))); G.setdefault((g, rn.choice(("#4a2a1b", "#1d1410", "#c4501f", "#d9a441"))), []).append(((x, y+.03, z+1.07*s), (.39, .37, .12))); rn.random() < .5 and G.setdefault((g, c), []).append(((x+rn.choice((-.26, .26)), y-.05, z+.95*s), (.12, .12, .5)))
            x += rn.uniform(.55, .72)
    for (g, c), L in G.items(): o = cubes("crw", L, mat(c, .8)); amp and keyt(o, "location", osc(f0, f1, lambda f: (0, 0, amp*abs(math.sin(f*math.pi/per+g*.8)))), f0, f1, 2)
    if roof: box("rf", (x1-x0+1, .9*rows+1.5, .2), mat("#3a4a78", .6), None, ((x0+x1)/2, y0+.45*rows, .5*rows+3.2), 0); [capsule("rp", .07, .07, .5*rows+3, mat("#e7e9ee", .5), None, (x, y0+.1, 0)) for x in [x0+4*i for i in range(int((x1-x0)/4)+1)]]
def pitch(x0=-14, x1=14, y0=-14, y1=7.4, boards=True):
    for i, y in enumerate([y0+2.2*k for k in range(int((y1-y0)/2.2)+1)]): box("gr", (x1-x0+30, 2.2, .1), mat("#4fa33f" if i % 2 else "#5db84a", .95, bump=.6), None, ((x0+x1)/2, y+1.1, -.05), 0)
    box("ln", (x1-x0+30, .12, .012), mat("#ffffff", .8), None, ((x0+x1)/2, 5.6, .004), 0)
    if boards:
        for i in range(int((x1-x0)/3)): t, a, b = (("TEA & PIES", "#c8322b", "#fff3dc"), ("BIG BOOTS", "#20407a", "#ffd21f"), ("FISH + CHIPS", "#f4f1ea", "#20407a"), ("GOAL LORE", "#ffb020", "#26201a"))[i % 4]; rbox("bd", (2.9, .1, .8), mat(a, .6), None, (x0+1.5+3*i, y1-.1, .42), .02); text3("bt", t, .36, mat(b, .6), None, (x0+1.5+3*i, y1-.17, .43), ext=.01, bev=0)
def goal(x=0, y=5, w=5.4, h=2.3, d=1.5, rot=0):
    G = empty("goal", None, (x, y, 0), (0, 0, R(rot))); wt = mat("#ffffff", .4); [capsule("gp", .06, .06, h, wt, G, (s*w/2, 0, 0)) for s in (-1, 1)]; capsule("gb", .06, .06, w, wt, G, (-w/2, 0, h)).rotation_euler = (0, R(90), 0); nt = mat("#f4f6fa", .9); L = []
    for i in range(int(w/.3)+1): L.append(((-w/2+.3*i, d, h/2), (.018, .018, h))); L.append(((-w/2+.3*i, d/2, h), (.018, d, .018)))
    for i in range(int(h/.3)+1): L.append(((0, d, .3*i), (w, .018, .018))); L += [((s*w/2, d/2, .3*i), (.018, d, .018)) for s in (-1, 1)]
    for i in range(int(d/.3)+1): L.append(((0, .3*i, h), (w, .018, .018))); L += [((s*w/2, .3*i, h/2), (.018, .018, h)) for s in (-1, 1)]
    n = cubes("net", L, nt); n.parent = G; return G, n
def football(r=.17):
    e = empty("fb"); ball("f0", r, mat("#ffffff", .35, coat=.4), e, n=32); p = (1+5**.5)/2; V_ = [V(v).normalized() for a in (-1, 1) for b in (-p, p) for v in ((0, a, b), (a, b, 0), (b, 0, a))]
    for v in V_: o = loft("f1", [(-.012, r*.36, r*.36), (.006, r*.34, r*.34)], mat("#1c1e24", .4), e, tuple(v*r*.965), n=5); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('Z', 'Y')
    return e
def roll(b, ks, f0, f1, sp=.3, ax=(1, 0)):
    for f in range(f0, f1+1): b.location = track(ks, f); b.rotation_euler = (ax[0]*f*sp, ax[1]*f*sp, 0); b.keyframe_insert("location", frame=f); b.keyframe_insert("rotation_euler", frame=f)
def run(f0, f1, p, per=13, amp=.42, ph=0, st=1):
    """koşu: ayak, kol, gövde izleri; p(f) kök konumu"""
    a = lambda f: 2*math.pi*(f-f0)/per+ph; S, C = math.sin, math.cos
    return dict(pos=[(f, (p(f)[0], p(f)[1], p(f)[2]+.09*abs(S(a(f)))), 'l') for f in range(f0, f1+1, st)], fl=[(f, (-.12, -amp*S(a(f)), .09+.3*max(0, C(a(f)))), 'l') for f in range(f0, f1+1, st)], fr=[(f, (.12, amp*S(a(f)), .09+.3*max(0, -C(a(f)))), 'l') for f in range(f0, f1+1, st)],
        hl=[(f, (-.36, .36*S(a(f))-.1, 1.02-.12*S(a(f))), 'l') for f in range(f0, f1+1, st)], hr=[(f, (.36, -.36*S(a(f))-.1, 1.02+.12*S(a(f))), 'l') for f in range(f0, f1+1, st)], lean=(-13, 0, 0), crouch=.05)
DD = dict(pos=(0, 0, 0), turn=0, lean=(0, 0, 0), head=(0, 0, 0), jaw=0, gait=0, wag=0, ear=0, sit=0, eye=1, lid=0, gaze=(0, 0), brow=(0, 0), tongue=0)
class Dog:
    """blok polis köpeği; -y'ye bakar"""
    def __init__(s, n="dog", sc_=1.0):
        s.n = n; tan = hairmat("#c98544"); blk = hairmat("#2b2019"); cr = hairmat("#ecc48d"); s.root = empty(n); s.root.scale = (sc_,)*3; s.bd = empty(n+"_b", s.root, (0, .3, .5)); B = s.bd
        rbox(n+"_1", (.36, .86, .36), tan, B, (0, -.3, .06), .07); rbox(n+"_2", (.385, .62, .2), blk, B, (0, -.2, .17), .06); rbox(n+"_3", (.3, .2, .3), cr, B, (0, -.69, .02), .06)
        nk = rbox(n+"_4", (.26, .3, .36), tan, B, (0, -.66, .28), .06); nk.rotation_euler = (R(24), 0, 0); c = rbox(n+"_5", (.31, .33, .075), mat("#2f5fc4", .6), B, (0, -.71, .32), .02); c.rotation_euler = (R(24), 0, 0); s.tag = loft(n+"_tg", [(-.012, .06, .06), (.012, .06, .06)], mat("#ffc94d", .2, metal=.9, emit=.1), B, (0, -.92, .24), axis='y', n=24)
        s.head = H = empty(n+"_h", B, (0, -.74, .5)); rbox(n+"_sk", (.42, .38, .36), tan, H, (0, -.05, .1), .09, 6); rbox(n+"_mk", (.3, .1, .2), blk, H, (0, -.215, .03), .04); rbox(n+"_tp", (.3, .32, .06), blk, H, (0, -.04, .275), .028)
        rbox(n+"_sn", (.23, .3, .15), blk, H, (0, -.34, .01), .05); rbox(n+"_nz", (.11, .07, .075), mat("#0d0a0a", .15, coat=1), H, (0, -.5, .06), .03); [rbox(n+"_ck", (.06, .16, .2), cr, H, (x*.2, -.12, -.01), .025) for x in (-1, 1)]
        s.jaw = J = empty(n+"_j", H, (0, -.2, -.075)); rbox(n+"_jw", (.19, .26, .06), tan, J, (0, -.12, -.02), .025); rbox(n+"_mo", (.16, .23, .02), mat("#5a1520", .6), J, (0, -.12, .012), .005); s.tg = rbox(n+"_tn", (.11, .26, .025), mat("#ee7f8a", .45, coat=.4), J, (0, -.15, .025), .012); wt = mat("#ffffff", .3, coat=.3)
        for x in (-1, 1): prism(n+"_f1", [(-.018, 0), (.018, 0), (0, -.042)], .03, wt, H, (x*.08, -.46, -.055), (R(90), 0, 0), .003); prism(n+"_f2", [(-.015, 0), (.015, 0), (0, .03)], .03, wt, J, (x*.07, -.23, .015), (R(90), 0, 0), .003)
        s.ears = []; s.eyes = []
        for x in (-1, 1):
            e = empty(n+"_e", H, (x*.135, .03, .27)); prism(n+"_er", [(-.085, 0), (.085, 0), (.02*x, .25)], .06, blk, e, (0, 0, 0), (R(90), 0, 0), .015); prism(n+"_ei", [(-.05, .02), (.05, .02), (.015*x, .18)], .02, mat("#e2a08a", .8), e, (0, -.03, 0), (R(90), 0, 0), .004); s.ears.append((e, x))
            E = empty(n+"_E", H, (x*.108, -.268, .13)); flat(n+"_ew", oval(.058, .072), mat("#ffffff", .35), E, (0, 0, 0), .012); P = empty(n+"_P", E, (0, -.008, 0)); flat(n+"_ep", oval(.04, .055), mat("#2a160c", .25), P, (0, 0, 0), .01); flat(n+"_eg", oval(.014, .017), mat("#ffffff", .3, emit=1.5), P, (.012, -.008, .02), .006)
            Bw = empty(n+"_B", H, (x*.108, -.275, .235)); rbox(n+"_bw", (.1, .02, .026), cr, Bw, (0, 0, 0), .009); s.eyes.append((E, P, Bw, x))
        s.lg = []
        for y in (-.62, .06):
            for x in (-1, 1): L = empty(n+"_l", B, (x*.12, y, -.02)); rbox(n+"_l1", (.13, .16, .3), tan, L, (0, 0, -.12), .04); K = empty(n+"_k", L, (0, 0, -.24)); rbox(n+"_l2", (.105, .12, .26), cr, K, (0, 0, -.1), .035); rbox(n+"_pw", (.125, .17, .08), cr, K, (0, -.03, -.2), .03); s.lg.append((L, K, x, y))
        s.tail = empty(n+"_t", B, (0, .12, .16)); tube(n+"_t1", [(0, 0, 0), (0, .16, .02), (0, .32, .1), (0, .46, .26)], .06, blk, s.tail); s.T = {}; s.on = 0; s.blinks = []; CHR.append(s)
    def act(s, f0, **k):
        if not s.on: s.on = 1; s.T = {n: [(-5, v)] for n, v in DD.items()}
        for n, d in DD.items(): v = k.get(n, d); v = v if isinstance(v, list) else [(f0, v)]; s.T[n].append((f0, v[0][1], 'c')); s.T[n] += v[1:]
    def bake(s, f0, f1, st=1):
        def k(o, ch, v, f): setattr(o, ch, v); o.keyframe_insert(ch, frame=f)
        ph = 0
        for f in range(f0, f1+1):
            g = lambda n: track(s.T[n], f); gt = g('gait'); ph += .52*min(1, gt*1.5); st_ = g('sit'); ln = g('lean'); br = .006*math.sin(f*.3); S = math.sin
            k(s.root, "location", g('pos'), f); k(s.root, "rotation_euler", (0, 0, R(g('turn'))), f); k(s.bd, "location", (0, .3-.05*st_, .5-.35*st_+.05*gt*abs(S(ph))+br), f); k(s.bd, "rotation_euler", (R(-ln[0]-38*st_+gt*6*S(ph*1)), R(ln[1]), R(ln[2])), f)
            for i, (L, K, x, y) in enumerate(s.lg):
                fr = y < -.3; q = ph+(0 if fr else 2.4)+(.5 if x > 0 else 0); a = gt*48*S(q)
                if fr: k(L, "rotation_euler", (R(-a+38*st_), 0, 0), f); k(K, "rotation_euler", (R(max(0, 40*gt*math.cos(q))), 0, 0), f)
                else: k(L, "rotation_euler", (R(-a-52*st_), 0, 0), f); k(K, "rotation_euler", (R(max(0, 40*gt*math.cos(q))+90*st_*0), 0, 0), f); k(K, "scale", (1, 1, 1-.55*st_), f)
            h = g('head'); k(s.head, "rotation_euler", (R(-h[0]+40*st_+1.2*S(f*.11)), R(h[1]), R(h[2])), f); jw = g('jaw'); k(s.jaw, "rotation_euler", (R(38*jw), 0, 0), f); tn = g('tongue'); k(s.tg, "location", (0, -.14-.1*tn, .025+.012*tn*S(f*.9)), f)
            k(s.tail, "rotation_euler", (R(25*st_-10*gt), 0, R(g('wag')*38*S(f*.75))), f); er = g('ear')
            for e, x in s.ears: k(e, "rotation_euler", (R(-28*er), R(x*(8+22*max(0, er))), 0), f)
            bl = max([0]+[1-abs(f-q)/2.5 for q in s.blinks]); ld = max(g('lid'), bl); ga = g('gaze'); bw = g('brow'); ey = g('eye')
            for E, P, Bw, x in s.eyes: k(E, "scale", (ey, 1, max(.08, ey*(1-ld))), f); k(P, "location", (ga[0]*.018, -.008, ga[1]*.02), f); k(Bw, "location", (x*.108, -.275, .215+.03*bw[0]+.07*(ey-1)-.03*ld), f); k(Bw, "rotation_euler", (0, R(x*bw[1]), 0), f)
def finish(cuts=None):
    CUTS = sorted({q.frame for q in sc.timeline_markers}); lo, hi = max(F0, SEG[0]-3), min(F1, SEG[1]+3)
    for g in CHR:
        if not getattr(g, 'on', 0): (g.act(F0, pos=(0, -300, 0)) if isinstance(g, Dog) else act(g, F0, pos=(0, -300, 0)))
        g.bake(lo, hi)
    cutfix(CUTS)
    if globals().get('OPT', 1): optimize((-1e4, 1e4), SEG[0], SEG[1])
def confetti(c, w, f0, f1, n=70, h=5, cols=("#ffd21f", "#2f5fc4", "#ffffff", "#e8495f"), z0=0):
    for i in range(n):
        o = box("cf", (.09, .012, .06), mat(random.choice(cols), .6, emit=.15), None, (0, 0, 0), 0); x, y, z = c[0]+random.uniform(-w, w), c[1]+random.uniform(-w*.6, w*.6), random.uniform(.5, h); v = random.uniform(.025, .05)
        for f in range(f0, f1+1, 2): o.location = (x+.12*math.sin(f*.12+i), y, z0+(z-v*(f-f0)) % h); o.rotation_euler = (f*.2+i, f*.15, i); o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        show(o, f0, f1)

def kit(g, shorts, sock, boot="#1c1e24", trim="#ffffff", band=None, short=True, gloves=None):
    """gerçek forma: şort, çıplak diz, tozluk, krampon, kısa kol, kaleci eldiveni. person(..., pants=skin, shoe=boot) ile"""
    n = g.n; sh = cloth(shorts); tr = mat(trim, .7); sk_ = mat(sock, .95, bump=.5); bd = mat(band or trim, .9); bt = mat(boot, .35, coat=.5)
    rbox(n+"_shp", (.522, .297, .19), sh, g.tor, (0, 0, .0), .04); rbox(n+"_shw", (.528, .303, .035), tr, g.tor, (0, 0, .082), .01)
    for u, l, f, x in g.lg:
        rbox(n+"_shl", (.268, .295, .23), sh, u, (0, 0, .065), .035); rbox(n+"_she", (.274, .301, .026), tr, u, (0, 0, .168), .008); rbox(n+"_shs", (.012, .1, .2), tr, u, (x*.134, 0, .07), .004)
        rbox(n+"_sk1", (.262, .28, .235), sk_, l, (0, 0, .135), .03); rbox(n+"_sk2", (.274, .292, .05), bd, l, (0, 0, .035), .015)
        rbox(n+"_bt1", (.258, .19, .1), bt, f, (0, .05, .075), .03); rbox(n+"_bt2", (.13, .13, .03), tr, f, (0, -.075, .088), .01); [box(n+"_lc", (.12, .014, .012), bt, f, (0, -.04-.035*i, .106), 0) for i in range(3)]; rbox(n+"_bt3", (.266, .05, .075), tr, f, (0, -.02, .02), .008).rotation_euler = (R(28), 0, 0)
        [capsule(n+"_std", .022, .016, .03, tr, f, (sx*.075, y, -.1)) for sx in (-1, 1) for y in (-.15, -.03, .09)]
    if short:
        for u, l, h, x in g.ar:
            for o in list(l.children)+list(h.children):
                if o.type == 'MESH': o.data.materials.clear(); o.data.materials.append(g.sk)
            rbox(n+"_sc", (.222, .222, .035), tr, u, (0, 0, .285), .01)
    if gloves:
        gm = mat(gloves, .6, bump=.2); gd = mat("#1c1e24", .7)
        for u, l, h, x in g.ar:
            rbox(n+"_g1", (.24, .215, .2), gm, h, (0, 0, .015), .05); rbox(n+"_g2", (.235, .21, .06), gd, h, (0, 0, -.1), .02); [rbox(n+"_g3", (.05, .15, .1), gm, h, (-.084+.056*i, 0, .14), .022) for i in range(4)]; rbox(n+"_g4", (.06, .08, .13), gm, h, (-x*.13, -.03, .04), .025); rbox(n+"_g5", (.15, .012, .1), gd, h, (0, .108, .02), .004)
    return g
