# ts3_ekip.py: parmaklı el, kelimeye göre ağız, ince pantolon, LOSE kartı, kağıt taç
def elpar(g, i, poz='tut', ten=None, eldiven=None):
    """i: 0 sol, 1 sağ. poz: tut / acik / yumruk. kutu eli avuç + 4 parmak + baş parmağa çevirir"""
    u_, l_, h_, x = g.ar[i]; n = g.n+"_cl"
    for o in list(h_.children):
        if o.name.split('.')[0] == g.n+"_hd" or (eldiven and o.name.split('.')[0] == n and o.dimensions.x < .2): bpy.data.objects.remove(o)
    m = mat(eldiven or ten or "#ffdcc6", .62, bump=.04); rbox(n, (.165, .098, .14), m, h_, (0, 0, -.015), .038, 5)
    a = {'tut': (38, 58), 'acik': (4, 8), 'yumruk': (82, 88)}[poz]
    for k in range(4):
        sp = (k-1.5)*(5 if poz == 'acik' else 1.5); L = (.058, .066, .064, .052)[k]; f1 = empty(n+"f", h_, ((k-1.5)*.0415, -.005, .05), (R(a[0]), R(sp), 0)); capsule(n, .0225, .0225, L, m, f1, (0, 0, .004)); f2 = empty(n+"f", f1, (0, 0, L+.004), (R(a[1]), 0, 0)); capsule(n, .0205, .0195, L*.8, m, f2, (0, 0, 0))
    t1 = empty(n+"f", h_, (-x/abs(x)*.078, -.02, -.02), (R(18), R(-x/abs(x)*(42 if poz != 'yumruk' else 10)), 0)); capsule(n, .026, .024, .058, m, t1, (0, 0, 0)); t2 = empty(n+"f", t1, (0, 0, .06), (R(20), R(x/abs(x)*24), 0)); capsule(n, .023, .021, .042, m, t2, (0, 0, 0))
def konus2(W, t0, son, dinlen="notr", vurgu=()):
    """W: [{'w','s','e'}] sn. sesli harfe göre ağız; m/b/p'de kapanır. t0: kare"""
    SES = dict(a="bagir", o="saskin", u="saskin", e="kon2", i="dis", y="dis", w="saskin"); K = []
    for q in W:
        s = [c for c in q['w'].lower() if c.isalpha()]; g_ = []
        if len(s) > 2 and s[-1] == 'e' and s[-2] not in 'aeiou': s = s[:-1]
        for c in s:
            v = SES.get(c) or ("notr" if c in "mbp" else "dis" if c in "sz" else "kon1" if c in "lrntdhkgcj" else "kon2")
            if v == "bagir" and q['w'].strip('.,!?') not in vurgu: v = "kon1"
            if not g_ or g_[-1] != v: g_.append(v)
        d = (q['e']-q['s'])*30; mx = max(1, int(d/2)); 
        if len(g_) > mx: ses = [v for v in g_ if v != "kon1"] or g_; g_ = ses[:mx]
        for k, v in enumerate(g_): K.append((round(t0+q['s']*30+d*k/len(g_))-1, v))
        K.append((round(t0+q['e']*30), "notr" if q['w'][-1] in ".,!?" else "kon2"))
    K.append((son, dinlen)); D = {}
    for f, v in K:
        if D and f-max(D) < 2 and max(D) != f: continue
        D[f] = v
    D.setdefault(son, dinlen); return [(F0, dinlen)]+sorted(D.items()) if min(D) > F0 else sorted(D.items())
def pantol(g, col="#241f3a", biye="#ffc04a"):
    m = cloth(col); n = g.n+"_cl"; b = mat(biye, .35, metal=.7, emit=.08)
    for u, l, f, x in g.lg:
        s = x/abs(x); rbox(n, (.008, .035, .3), b, u, (s*.128, 0, .16), .003); rbox(n, (.008, .035, .24), b, l, (s*.126, 0, .13), .003)
def kaybet(s=1, yazi="LOSE", loc=(0, 0, 0), rot=(0, 0, 0), par=None):
    c = empty("cd", par, loc, rot); c.scale = (s,)*3; rbox("k1", (.62, .035, .9), mat("#c9a24a", .3, metal=.8, coat=.5), c, (0, 0, 0), .05); rbox("k2", (.545, .02, .825), mat("#f6efe0", .7), c, (0, -.013, 0), .035); [rbox("k3", (.46, .004, .012), mat("#2b2350", .7), c, (0, -.0245, z), .002) for z in (-.33, .33)]
    text3("k4", yazi, .215, mat("#c8202f", .55, emit=.25), c, (0, -.026, -.005), ext=.008, bev=.002); rbox("k5", (.545, .02, .825), mat("#3b2478", .5, coat=.3), c, (0, .013, 0), .035); q = bolt("k6", .42, mat("#ffc04a", .35, metal=.5, emit=.2), c, (0, .03, 0)); rbox("k7", (.48, .004, .012), mat("#ffc04a", .4, metal=.6), c, (0, .0245, .34), .002); rbox("k7", (.48, .004, .012), mat("#ffc04a", .4, metal=.6), c, (0, .0245, -.34), .002); return c
def tac(par, r=.235, h=.17, col="#ffcf3f"):
    N = 60; vs = []; fs = []
    for i in range(N):
        a = 2*math.pi*i/N; k = abs((i/N*7) % 1-.5)*2; vs += [(r*math.cos(a), r*.95*math.sin(a), 0), (r*1.07*math.cos(a), r*1.02*math.sin(a), h*(.45+.55*k))]
    for i in range(N): j = (i+1) % N; fs.append((2*i, 2*j, 2*j+1, 2*i+1))
    o = obj("tac", vs, fs, mat(col, .75, bump=.2), par, smooth=False); q = o.modifiers.new("s", 'SOLIDIFY'); q.thickness = .008; return o
# ---------------- sahne yardımcıları ----------------
def tasi(g, ks, rot=None):
    """karakteri gövde ortasından taşı/döndür. act pos=(0,0,-1) ile kullan. ks: [(kare,(x,y,z merkez))]"""
    E = empty(g.n+"_T"); g.root.parent = E; keyt(E, "location", ks, F0, F1); rot and keyt(E, "rotation_euler", [(q[0], tuple(R(a) for a in q[1]))+tuple(q[2:]) for q in rot], F0, F1); return E
_IS = {}
def isik(col, em):
    """rengi solmayan ışık: taban siyah, yalnız yayım"""
    k = (col, round(em, 2))
    if k in _IS:
        try: _IS[k].name; return _IS[k]
        except ReferenceError: pass
    m = bpy.data.materials.new("isik"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); e = nt.nodes.new("ShaderNodeEmission"); o = nt.nodes.new("ShaderNodeOutputMaterial"); e.inputs[0].default_value = hexc(col); e.inputs[1].default_value = min(2.6, .75+em*.2); nt.links.new(e.outputs[0], o.inputs[0]); _IS[k] = m; return m
def alev(par, loc, s=1, sd=0, tint=("#ff3300", "#ff8000", "#ffd21f")):
    """doygun renkli çizgi alev"""
    e = empty("al", par, loc)
    def dil(x, y, r, h, i, bx=0): o = loft("f1", [(-.12*s, r*.45*s, r*.45*s), (0, r*s, r*s), (h*.3*s, r*.9*s, r*.9*s, bx*.2*s, 0), (h*.6*s, r*.55*s, r*.55*s, bx*.6*s, 0), (h*.85*s, r*.22*s, r*.22*s, bx*.5*s, 0), (h*s, .005, .005, bx*.2*s, 0)], isik(tint[i], (1, 2.5, 4)[i]), e, (x*s, y*s, 0), n=18, sub=1); o.visible_shadow = False
    dil(0, .04, .17, .62, 0, .06); dil(-.12, .02, .1, .4, 0, -.08); dil(.13, .02, .1, .44, 0, .1); dil(0, -.1, .115, .4, 1, -.04); dil(-.08, -.1, .06, .26, 1, -.05); dil(.01, -.17, .065, .23, 2, .02)
    keyt(e, "scale", osc(F0, F1, lambda f: (1+.1*math.sin(f*1.3+sd), 1+.1*math.sin(f*1.7+sd), 1+.25*math.sin(f*1.05+sd))), F0, F1, 2); keyt(e, "rotation_euler", osc(F0, F1, lambda f: (0, .12*math.sin(f*.8+sd), 0)), F0, F1, 2); return e
def catlak(c, r=1.5, n=11, col="#2a2036", seed=3, f0=None):
    rn = random.Random(seed); m = mat(col, 1); _n0 = set(bpy.data.objects.keys()); loft("is", [(0, r*.55, r*.55), (.004, r*.5, r*.5)], mat("#3d3048", 1), None, c, n=40)
    for i in range(n):
        a = 2*math.pi*i/n+rn.uniform(-.15, .15); L = r*rn.uniform(.75, 1.35); pts = [(0, 0)]
        for k in range(1, 5): q = L*k/4; pts.append((q*math.cos(a+rn.uniform(-.13, .13)), q*math.sin(a+rn.uniform(-.13, .13))))
        for k, (u_, v_) in enumerate(zip(pts, pts[1:])):
            w = .045*(1-k/4.2); d = V((v_[0]-u_[0], v_[1]-u_[1], 0)); q = V((-d.y, d.x, 0)).normalized()*w; w2 = q*(1-(k+1)/4.2)/max(.05, 1-k/4.2); obj("ct", [(c[0]+u_[0]-q.x, c[1]+u_[1]-q.y, c[2]+.008), (c[0]+u_[0]+q.x, c[1]+u_[1]+q.y, c[2]+.008), (c[0]+v_[0]+w2.x, c[1]+v_[1]+w2.y, c[2]+.008), (c[0]+v_[0]-w2.x, c[1]+v_[1]-w2.y, c[2]+.008)], [(0, 3, 2, 1)], m, smooth=False)
    if f0: [show(o, f0) for o in bpy.data.objects if o.name not in _n0]
def halka(c, f, r=2.2, col="#ffd070", life=10, rot=(0, 0, 0), em=6, th=.05, son=None):
    o = loft("hk", [(-.01, 1, 1), (-.01, 1+th*2, 1+th*2), (.01, 1+th*2, 1+th*2), (.01, 1, 1)], isik(col, em), None, c, n=56); o.data.polygons  # içi boş
    me = o.data; import bmesh as _b; bm = _b.new(); bm.from_mesh(me); _b.ops.delete(bm, geom=[p for p in bm.faces if len(p.verts) > 4], context='FACES_ONLY'); bm.to_mesh(me); bm.free()
    o.rotation_euler = [R(a) for a in rot]; o.visible_shadow = False; keyt(o, "scale", [(f, (.15,)*3), (f+life*.5, (r*.8, r*.8, 1)), (f+life, (r, r, .05))], f, f+life); show(o, f, min(f+life, son or 9999)); return o
def hizciz(c, d, f0, f1, n=26, col="#ffffff", L=1.6, r=(.7, 2.4), v=.8, em=2.2, seed=4, th=.008, span=7):
    rn = random.Random(seed); d = V(d).normalized(); a = d.cross(V((0, 0, 1))); a = a.normalized() if a.length > .1 else V((1, 0, 0)); b = d.cross(a); m = isik(col, em); q = d.to_track_quat('Z', 'Y').to_euler(); c = V(c)
    for i in range(n):
        t = rn.uniform(0, 6.28); k = rn.uniform(*r); o = box("hz", (th, th, L*rn.uniform(.5, 1.2)), m, None, (0, 0, 0), 0); o.visible_shadow = False; o.rotation_euler = q; s0 = rn.uniform(0, span); w = rn.uniform(.8, 1.3)*v
        for f in range(f0, f1+1): o.location = c+a*(k*math.cos(t))+b*(k*math.sin(t))+d*(((s0-w*(f-f0)) % span)-span/2); o.keyframe_insert("location", frame=f)
        for fc in _fcs(o): [setattr(kp, 'interpolation', 'CONSTANT' if abs(kp.co.y-fc.evaluate(kp.co.x+1)) > span*.4 else 'LINEAR') for kp in fc.keyframe_points]
        show(o, f0, f1)
def _fcs(o):
    for l in o.animation_data.action.layers:
        for st in l.strips:
            for cb in st.channelbags: yield from cb.fcurves
def ates_topu(p0, p1, f0, f1, s=1.0, col=("#ff5a00", "#ffd94a"), tint=None):
    e = empty("at"); d = V(p1)-V(p0); e.rotation_euler = d.to_track_quat('X', 'Z').to_euler(); keyt(e, "location", [(f0, p0), (f1, p1, 'l')], f0, f1); ball("a1", .11*s, isik(col[1], 6), e, (0, 0, 0), 18)
    for i in range(3): q = empty("aq", e, (0, 0, 0), (R(120*i), 0, 0)); a = alev(q, (.1*s, 0, 0), 1.25*s, i, tint or ("#ff3300", "#ff8000", "#ffd21f")); w = empty("aw", q, (.1*s, 0, 0), (0, R(-90), 0)); a.parent = w; a.location = (0, 0, 0)
    p = point((0, 0, 0), 60*s, col[0], .1); p.parent = e; energy(p, [(f0-1, 0), (f0, 60*s), (f1, 60*s), (f1+1, 0)]); show(e, f0, f1); return e
def patlama(c, f, s=1.0, col=("#ffe9a0", "#ff8a1f", "#ff4a00"), n=16, duman=True, son=None):
    rn = random.Random(f)
    for i in range(n):
        a = rn.uniform(0, 6.28); b = rn.uniform(-.6, 1.2); r = rn.uniform(.5, 1.1)*s; o = ball("pt", .2*s*rn.uniform(.6, 1.2), mat(col[i % 3], .7, emit=.55), None, c, 14); o.visible_shadow = False; lf = rn.randint(7, 13); keyt(o, "location", [(f, c), (f+lf, (c[0]+r*math.cos(a)*math.cos(b), c[1]+r*math.sin(a)*math.cos(b)*.6, c[2]+r*math.sin(b)))], f, f+lf); keyt(o, "scale", [(f, (.3,)*3), (f+3, (1.2,)*3), (f+lf, (.02,)*3)], f, f+lf); show(o, f, min(f+lf, son or 9999))
    halka(c, f, 2.0*s, col[1], 10, (90, 0, 0), son=son); shower(c, f, 26, col[0], .13*s, .02, 9, min(24, int((son-f)/1.2)) if son else 24, f); duman and smoke((c[0], c[1], c[2]-.2), f+4, 7, 26, "#5a4a5e", .16*s, .03); p = point(c, 0, col[1], .3); energy(p, [(f-1, 0), (f, 170*s), (f+4, 40*s), (f+6, 0)])
def aura(c, col, f0, f1, n=26, r=(.42, .8), h=2.3, em=4, seed=1, v=.07, w=.011):
    """c: sabit nokta ya da kare->nokta"""
    rn = random.Random(seed); m = isik(col, em); C = c if callable(c) else (lambda f: c)
    for i in range(n):
        a = rn.uniform(0, 6.28); k = rn.uniform(*r); L = rn.uniform(.18, .5); o = capsule("au", w*rn.uniform(.6, 1.3), .002, L, m, None, (0, 0, 0)); o.visible_shadow = False; s0 = rn.uniform(0, h); q = v*rn.uniform(.7, 1.4)
        for f in range(f0, f1+1, 1): p = C(f); z = (s0+q*(f-f0)) % h; t = z/h; o.location = (p[0]+k*(1-.25*t)*math.cos(a), p[1]+k*(1-.25*t)*math.sin(a), p[2]+z); o.scale = (1, 1, max(.05, math.sin(math.pi*t))); o.keyframe_insert("location", frame=f); o.keyframe_insert("scale", frame=f)
        show(o, f0, f1)
def yorunge(c, kinds, f0, f1, r=1.0, z=1.2, sp=.09, s=.42, giris=10, eg=.12, col="#ffc24a"):
    C = c if callable(c) else (lambda f: c); O = []
    for i, k in enumerate(kinds):
        q = card(k, s) if isinstance(k, str) else k; ph = 2*math.pi*i/len(kinds); rbox("yg", (.68, .015, .96), isik(col, 2.2), q, (0, .02, 0), .05)
        for f in range(f0, f1+1): t = min(1, (f-f0)/giris); e = back(t) if t < 1 else 1; a = ph+sp*(f-f0); p = C(f); q.location = (p[0]+r*e*math.cos(a), p[1]+r*e*math.sin(a)*.8, p[2]+z+eg*math.sin(a*1.0+i)+(1-e)*-.6); q.rotation_euler = (R(-4), R(10*math.sin(a+i)), R(16*math.cos(a))); q.scale = (s*max(.02, min(1, t*1.4)),)*3; [q.keyframe_insert(x, frame=f) for x in ("location", "rotation_euler", "scale")]
        show(q, f0, f1); O.append(q)
    return O
def yazi3(t, size, f, loc, col="#ffd23f", f1=None, em=1.6, arka="#3b1a6e"):
    e = empty("yz", None, loc); text3("y1", t, size, isik(col, 1), e, (0, 0, 0), ext=.09, bev=.004); text3("y2", t, size, isik(arka, 0), e, (0, .16*size, 0), ext=.05, bev=.085); keyt(e, "scale", [(f, (2.6,)*3), (f+5, (.92,)*3), (f+8, (1, 1, 1))], f, f+9); show(e, f, f1); return e
def yuru(f0, f1, a=.24, h=.13, p=.42):
    fl = osc(f0, f1, lambda f: (-.13, -a*math.sin(f*p), .075+h*max(0, math.cos(f*p))), 1); fr = osc(f0, f1, lambda f: (.13, a*math.sin(f*p), .075+h*max(0, -math.cos(f*p))), 1); return fl, fr
def gozisik(g, col, ks, s=.021, em=9):
    """göz bebeğinde parıltı + ince ışık çizgisi. ks: [(kare, 0..1)]"""
    for E, P, _, Br, x in g.eyes:
        T = [loft("gi", [(-.004, s*.55, s*.55), (0, s, s), (.004, s*.55, s*.55)], isik(col, em), P, (0, -.016, 0), axis='y', n=24)]; o = loft("gc", [(-.17, .0004, .0004), (0, .0065, .004), (.17, .0004, .0004)], isik(col, 4), P, (0, -.02, 0), n=10); o.rotation_euler = (0, R(90), 0); T.append(o)
        for o in T: o.visible_shadow = False; keyt(o, "scale", [(f, (max(.001, v),)*3)+tuple(q) for f, v, *q in ks], F0, F1)
# ---------------- kadro: yeni yüzlü eski dostlar ----------------
def sac_dik(root="#0a6f66", tip="#22d3bd"):
    """abinin arkaya yatık turkuaz saçı"""
    def f(g):
        H = g.head; n = g.n; m = sacmat(root, tip); m0 = sacmat(root, root); rn = random.Random(4); g.hm = m; u = lambda a, b: rn.uniform(a, b); K = lambda *a, **q: tel(n+"_lk", *a, **q)
        kabuk(n+"_lk", m0, H, 1.035, front=lambda x, y: .47 if y < -.04 else (.47-(y+.04)*2.2 if y < .14 else .12))
        for y, L, up in ((-.2, .36, .62), (-.13, .38, .55), (-.05, .36, .45), (.05, .33, .35), (.14, .3, .15)):
            for i in range(6): x = -.21+.084*i+u(-.015, .015); K((x, y, .5+.03*(1-abs(x)*3)), (x*.9+.18, .75, up+u(-.1, .1)), L+u(-.04, .05), u(.06, .078), m, H, (x*.15+.03, .1, -.1), side=(x*.4, -.5, 1))
        for x in (-.16, -.05, .07): K((x, -.2, .5), (.5+x, -.45, .55), .2, .035, m, H, (.12, -.06, -.16), t=.5, side=(0, -1, .4))
        for s in (-1, 1):
            for y in (-.16, -.08, 0, .09, .17): K((s*.262, y, .45), (s*.12, .45, -.9), u(.17, .22), .055, m, H, (s*.0, .05, 0), side=(s, 0, .1))
        for i in range(8): x = -.2+.057*i; K((x, .24, .42), (x*.5, .4, -1), u(.2, .27), .07, m, H, (0, -.04, 0), side=(x*.8, 1, 0))
    return f
def sac_ikili(root="#24100e", tip="#6b2f22", toka="#ffd34d"):
    b = sac_bob(root, tip, toka)
    def f(g):
        b(g); H = g.head; n = g.n; m = g.hm; rn = random.Random(8); u = lambda a, c: rn.uniform(a, c)
        for o in list(H.children_recursive):
            if o.name.split('.')[0] == n+"_lk" and o.type == 'MESH' and len(o.data.vertices) < 400 and min(v.co.z for v in o.data.vertices) < .02: bpy.data.objects.remove(o)
        for s in (-1, 1):
            rbox(n+"_bw", (.085, .1, .1), mat(toka, .4, coat=.4), H, (s*.315, .07, .42), .03)
            for k in range(7): a = 6.28*k/7; tel(n+"_lk", (s*.33, .07+.02*math.cos(a), .42+.02*math.sin(a)), (s*(.75+.2*math.cos(a)), .3*math.sin(a)+.15, -.35), .42+u(-.05, .06), .062, m, H, (s*-.05, .02, -.2), side=(s*math.cos(a), math.sin(a), .5))
    return f
def sac_uzun(root="#120c22", tip="#4a22b8"):
    """şampiyon: uzun düz siyah-mor saç, ince kâkül"""
    def f(g):
        H = g.head; n = g.n; m = sacmat(root, tip); m0 = sacmat(root, "#1a1230"); rn = random.Random(6); g.hm = m; u = lambda a, b: rn.uniform(a, b); K = lambda *a, **q: tel(n+"_lk", *a, **q); sx = lambda z, y=0: yuz_ab(z)[0]*max(.3, 1-min(1, abs(y)/.27)**2.7)**(1/2.7)
        kabuk(n+"_lk", m0, H, 1.045, front=lambda x, y: .43 if y < -.05 else (.43-(y+.05)*2.2 if y < .13 else .05))
        for i in range(22):
            a = R(-90+360*i/22); c, s = math.cos(a), math.sin(a); K((c*.02, s*.03+.03, .572), (c, s, .16), u(.31, .34), .07, m, H, (0, s*.02, -.33), t=.3)
        for x, dx, L, bz in ((-.02, -.05, .37, -.29), (.025, .12, .36, -.28), (-.07, -.22, .37, -.3), (.075, .28, .37, -.3), (-.115, -.42, .37, -.31), (.12, .45, .37, -.31), (-.16, -.62, .37, -.33), (.16, .62, .37, -.33), (.0, .3, .32, -.22), (-.05, -.3, .32, -.22), (.1, .55, .33, -.25), (-.1, -.55, .33, -.25)): K((x, -.12, .553), (dx, -.74, -.02), L, .05, m, H, (dx*.05, .105, bz), t=.34)
        for s in (-1, 1):
            for y, L, w, o_ in ((-.215, .5, .05, -.05), (-.185, .66, .055, -.02), (-.13, .9, .07, .02), (-.04, 1.0, .085, .03), (.06, 1.04, .09, .03), (.16, 1.06, .09, .02)): K((s*(sx(.42, y)-.004), y, .46), (s*.05, .02, -1), L+u(-.04, .04), w, m, H, (s*o_, .06, 0), side=(s, y*1.4, .1))
        for i in range(12): x = -.25+.0455*i; K((x, .225, .47), (x*.3, .26, -1), 1.05+u(-.06, .06), .08, m, H, (x*.08, .02, 0), side=(x*.7, 1, 0))
        tube(n+"_lk", [(.13, -.262, .47), (.2, -.235, .455), (.262, -.16, .44)], .008, mat("#ffc04a", .3, metal=.8, emit=.2), H); bolt(n+"_lk", .09, isik("#ffc04a", 1), H, (.205, -.245, .455)).rotation_euler = (R(90), 0, R(38))
    return f
def abi(n="br"):
    g = kisi(n, 'E', sac_dik(), ir="iris2_guc", kas="#063b36", olcek=1.1, pants="#4a4f63", ust="#23252f"); prism(g.n+"_fl", [(-.075, -.11), (.075, -.11), (.1, 0), (.04, .03), (.035, .14), (-.04, .06), (-.09, .02)], .03, mat(OR, .5, emit=.5), g.tor, (0, -.155, .33), (R(90), 0, 0), .008); bomber(g, "#8a231c", "#2a1012", OR, False); cargo(g, "#4a4f63", OR); sneak(g, "#f4f4f8", OR); return g
def ucan(n="fy"):
    g = kisi(n, 'D', sac_ikili(), ten="yuz_esmer", ir="iris2_mor", kas="#24100e", olcek=.93, pants="#33405e", kiz=True, ust="#ffffff"); bomber(g, "#ff5fa2", "#c23a78", "#ffffff", False); sneak(g, "#ffffff", "#ff5fa2"); return g
def sampiyon(n="sm"):
    g = kisi(n, 'D', sac_uzun(), ir="iris2_guc", kas="#14101f", olcek=1.03, pants="#f0ecfa", kiz=True, ust="#f4f0ff"); mont2(g, "#f1edfb", "#ffb52e", "#2a1f55", "#ff3d5a"); pantol(g, "#f0ecfa"); sneak(g, "#2a1f55", "#ffb52e", "#ffffff"); gloves(g, "#2a1f55"); return g
