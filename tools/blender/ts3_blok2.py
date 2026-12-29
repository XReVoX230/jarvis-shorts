# ts3_blok2.py: blok oyun karakteri (kendi tasarımımız): köşeli gövde, çizgi film yüzü, iri saç tutamları, katmanlı kıyafet
def rbox(name, s, m, par=None, loc=(0, 0, 0), r=.05, seg=4):
    o = box(name, s, m, par, loc, 0); x = o.modifiers.new("b", 'BEVEL'); x.width = r; x.segments = seg; x.limit_method = 'NONE'; o.data.polygons.foreach_set("use_smooth", [True]*len(o.data.polygons)); return o
def cloth(h, k=1.0):
    """kumaş: ince doku + büyük kıvrımlar"""
    m = mat(h, .861, bump=.301)
    if m.get("cl"): return m
    m["cl"] = 1; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); q0 = next(n for n in nt.nodes if n.type == 'BUMP'); tc = next(n for n in nt.nodes if n.type == 'TEX_COORD')
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (3.2, 3.2, 7.5); mp.inputs["Rotation"].default_value = (0, .45, .3); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 1.0; n.inputs["Detail"].default_value = 1.5; n.inputs["Distortion"].default_value = .8
    q = nt.nodes.new("ShaderNodeBump"); q.inputs["Strength"].default_value = .55*k; q.inputs["Distance"].default_value = .07; nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs["Vector"]); nt.links.new(n.outputs[0], q.inputs["Height"]); nt.links.new(q0.outputs[0], q.inputs["Normal"]); nt.links.new(q.outputs[0], b.inputs["Normal"]); return m
def hairmat(h):
    m = mat(h, .421, bump=.181)
    if m.get("hr"): return m
    m["hr"] = 1; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = "tip"; r = nt.nodes.new("ShaderNodeValToRGB"); c = hexc(h); e = r.color_ramp.elements; e[0].color = tuple(x*.38 for x in c[:3])+(1,); e[1].color = tuple(min(1, x*1.75+.015) for x in c[:3])+(1,); nt.links.new(a.outputs["Fac"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"]); return m
def lock(name, p, d, L, w, m, par, bend=(0, 0, 0), t=.55, side=None):
    """saç tutamı: p kökten d yönüne, bend ile kıvrılan sivri takoz"""
    d = V(d).normalized(); sd = V(side) if side else d.cross(V((0, 1, 0))); sd = sd.normalized() if sd.length > 1e-3 else V((1, 0, 0)); up = sd.cross(d).normalized(); n = 12; vs = []; fs = []; K = 7
    for j in range(K):
        q = j/(K-1); c = V(p)+d*(L*q)+V(bend)*(q*q); W = w*(.62+.75*q-1.32*q**2.2) if j < K-1 else .004; W = max(.004, W)
        for i in range(n):
            a = 2*math.pi*i/n; ca, sa = math.cos(a), math.sin(a); vs.append(tuple(c+sd*(W*math.copysign(abs(ca)**.7, ca))+up*(W*t*math.copysign(abs(sa)**.7, sa))))
    for j in range(K-1): fs += [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for i in range(n)]
    fs += [tuple(range(n))[::-1], tuple(range((K-1)*n, K*n))]; o = obj(name, vs, fs, m, par, sub=1)
    if len(o.data.vertices) == K*n: at = o.data.attributes.new("tip", 'FLOAT', 'POINT'); at.data.foreach_set("value", [j/(K-1) for j in range(K) for i in range(n)])
    return o
def flat(name, pts, m, par, loc, th=.012):
    o = prism(name, pts, th, m, par, loc, (R(90), 0, 0), th*.45); return o
def oval(w, h, n=28, p=2.3): return [(w*math.copysign(abs(math.cos(a))**(2/p), math.cos(a)), h*math.copysign(abs(math.sin(a))**(2/p), math.sin(a))) for a in [2*math.pi*i/n for i in range(n)]]
class Bx(Guy):
    L = dict(ua=.29, la=.31, ul=.3, ll=.3)
    def __init__(s, name, skin="#f0b98f", top="#f2762e", sleeve=None, pants="#33507f", shoe="#f4f1ea", eye="#5a3520", hair="#4a2a1b", girl=False):
        s.n = name; sk = mat(skin, .55, sss=.2); tp = cloth(top); sl = cloth(sleeve or top); pt = cloth(pants) if pants != skin else sk; s.sk = sk; s.hm = hairmat(hair); s.hair = hair; s.tp = tp
        s.root = empty(name); s.tor = empty(name+"_t", s.root, (0, 0, .64)); s.head = H = empty(name+"_h", s.tor, (0, 0, .64)); s.fz = .25
        rbox(name+"_body", (.52, .29, .62), tp, s.tor, (0, 0, .31), .045); rbox(name+"_pel", (.5, .275, .16), pt, s.tor, (0, 0, .0), .04); rbox(name+"_nk", (.2, .18, .12), sk, s.tor, (0, 0, .63), .03)
        rbox(name+"_skull", (.56, .5, .5), sk, H, (0, 0, .26), .12, 6)
        # yüz: ince, çizgi film
        s.eyes = []; wt = mat("#ffffff", .35); bk = mat("#17110f", .3); ir = mat(eye, .35); hl = mat("#ffffff", .3, emit=1.5); fy = -.252
        for x in (-1, 1):
            E = empty(name+"_E", H, (x*.118, fy, .265)); flat(name+"_ew", oval(.062, .083), wt, E, (0, 0, 0), .012)
            P = empty(name+"_P", E, (0, -.008, 0)); flat(name+"_ei", oval(.044, .064), ir, P, (0, 0, 0), .01); flat(name+"_ep", oval(.029, .046), bk, P, (0, -.005, .002), .01); flat(name+"_eg", oval(.014, .017), hl, P, (.014, -.011, .026), .006); flat(name+"_eg2", oval(.007, .009), hl, P, (-.014, -.011, -.026), .006)
            tube(name+"_ul", [(-.07, -.012, .045), (-.045, -.016, .082), (0, -.018, .094), (.045, -.016, .082), (.07, -.012, .045)], .0095, bk, E)
            if girl:
                for k in range(3): tube(name+"_ls", [(x*(.05+.012*k), -.014, .08-.022*k), (x*(.082+.01*k), -.02, .1-.03*k)], .0065, bk, E)
            B = empty(name+"_B", H, (x*.118, fy-.012, .4)); tube(name+"_br", [(-.062, 0, -.008), (-.02, -.004, .01), (.025, -.004, .01), (.062, 0, -.008)], .0135 if not girl else .009, s.hm, B)
            flat(name+"_ck", oval(.04, .024), mat("#f08a78" if skin != "#f0b98f" else "#f59a86", .8), H, (x*.19, fy+.002, .16), .006); s.eyes.append((E, P, None, B, x))
        s.mo = empty(name+"_M", H, (0, fy-.004, .125)); flat(name+"_mi", oval(.06, .044), mat("#4b111b", .7), s.mo, (0, 0, 0), .01); flat(name+"_tn", oval(.036, .017), mat("#e7606a", .6), s.mo, (0, -.004, -.022), .008); s.teeth = flat(name+"_te", [(-.042, -.009), (.042, -.009), (.045, .01), (-.045, .01)], mat("#ffffff", .4), s.mo, (0, -.004, .027), .008)
        s.mu = empty(name+"_MU", H, (0, fy-.004, .122)); flat(name+"_mi", [(.056*math.cos(math.pi*i/14), -.022+.062*math.sin(math.pi*i/14)) for i in range(15)]+[(-.034, -.012), (0, -.007), (.034, -.012)], mat("#4b111b", .7), s.mu, (0, 0, 0), .01); flat(name+"_tn", oval(.03, .013), mat("#e7606a", .6), s.mu, (0, -.004, .004), .008)
        s.sm = tube(name+"_sm", [(-.055, 0, .012), (-.025, -.003, -.004), (.025, -.003, -.004), (.055, 0, .012)], .008, mat("#5b2420", .7), H, (0, fy-.006, .125))
        s.ar = []; s.lg = []; L = s.L; W = .205
        for x in (-1, 1):
            u = empty(name+"_ua", s.root); rbox(name+"_uam", (W, W, L['ua']+.12), sl, u, (0, 0, L['ua']/2-.01), .045); l = empty(name+"_la", s.root); rbox(name+"_lam", (W*.98, W*.98, L['la']-.02), sl, l, (0, 0, L['la']/2-.05), .045); h = empty(name+"_hand", s.root)
            rbox(name+"_hd", (W*.9, W*.9, .16), sk, h, (0, 0, .0), .045); rbox(name+"_cf", (W*1.07, W*1.07, .05), sl, h, (0, 0, -.075), .018); s.ar.append((u, l, h, x))
            u = empty(name+"_ul", s.root); rbox(name+"_ulm", (.235, .25, L['ul']+.1), pt, u, (0, 0, L['ul']/2), .04); l = empty(name+"_ll", s.root); rbox(name+"_llm", (.23, .245, L['ll']-.02), pt, l, (0, 0, L['ll']/2-.05), .04); ft = empty(name+"_ft", s.root)
            sh = mat(shoe, .5); rbox(name+"_sho", (.25, .34, .13), sh, ft, (0, -.035, .02), .045); rbox(name+"_sol", (.262, .355, .045), mat("#f1ece0" if shoe != "#f4f1ea" else "#c9c3b5", .7), ft, (0, -.035, -.05), .016); s.lg.append((u, l, ft, x))
        s.T = dict(pos=[(0, (0, 0, 0))], turn=[(0, 0)], crouch=[(0, 0)], lean=[(0, (0, 0, 0))], head=[(0, (0, 0, 0))], hl=[(0, (-.38, -.03, .6))], hr=[(0, (.38, -.03, .6))], fl=[(0, (-.135, 0, .075))], fr=[(0, (.135, 0, .075))], eye=[(0, 1)], eyer=[(0, 1)], eyel=[(0, 1)], lid=[(0, 0)], gaze=[(0, (0, 0))], brow=[(0, (0, 0))], mouth=[(0, (1, 0))], smile=[(0, 1)]); s.blinks = []; s.hp = None
    def bake(s, f0, f1, st=1):
        T = s.T
        def k(o, ch, v, f): setattr(o, ch, v); o.keyframe_insert(ch, frame=f)
        for f in range(f0, f1+1, st):
            g = lambda n: track(T[n], f)
            br = math.sin(f*.13+hash(s.n) % 7); cr = g('crouch'); k(s.root, "location", g('pos'), f); k(s.root, "rotation_euler", (0, 0, R(g('turn'))), f)
            ln = g('lean'); tz = .66-cr+.003*br; te = Euler((R(-ln[0]), R(ln[1]), R(ln[2]))); k(s.tor, "location", (0, 0, tz), f); k(s.tor, "rotation_euler", te, f); k(s.tor, "scale", (1+.006*br, 1+.01*br, 1+cr*-.1), f)
            h = g('head'); k(s.head, "rotation_euler", (R(-h[0]+1.0*math.sin(f*.09)), R(h[1]), R(h[2]+1.0*math.sin(f*.07+1))), f)
            M = Matrix.Translation((0, 0, tz)) @ te.to_matrix().to_4x4()
            for (u, l, ha, x), n in zip(s.ar, ('hl', 'hr')):
                a = M @ V((x*.365, 0, .53)); b = V(g(n)); e, b = s.ik(a, b, s.L['ua'], s.L['la'], V((x*.5, .7, -.4))); tw = V((0, -1, 0)); s.put(u, a, e, f, tw); s.put(l, e, b, f, tw); s.put(ha, b, b+(b-e), f, tw)
            for (u, l, ft, x), n in zip(s.lg, ('fl', 'fr')):
                a = M @ V((x*.13, 0, -.02)); b = V(g(n)); sk_ = getattr(s, 'skirt', 0) and abs(b.y) < .34; b = V((b.x, b.y*.4, .075+(b.z-.075)*.45)) if sk_ else b; e, b2 = s.ik(a, b+V((0, .0, .05)), s.L['ul'], s.L['ll'], V((x, .15, 0)) if sk_ else V((x*.05, -1, 0))); s.put(u, a, e, f, V((0, -1, 0))); s.put(l, e, b2, f, V((0, -1, 0))); k(ft, "location", b, f)
            bl = max([0]+[1-abs(f-q)/2.5 for q in s.blinks]); ld = max(g('lid'), bl); ga = g('gaze'); bw = g('brow'); ey = g('eye')
            for E, P, lid, B, x in s.eyes:
                q = ey*g('eyer' if x > 0 else 'eyel'); k(E, "scale", (q*(1+.1*ld), 1, max(.07, q*(1-ld))), f); k(P, "location", (ga[0]*.02, -.008, ga[1]*.022), f)
                k(B, "location", (x*.118, -.264, .4+.03*bw[0]+.07*(q-1)-.02*ld), f); k(B, "rotation_euler", (0, R(-x*bw[1]), 0), f)
            yaw = R(g('turn')+h[2]); px = Vector(g('pos'))+Vector((math.sin(yaw)*0, 0, 0)); pv = getattr(s, '_pv', None)
            if pv is None or abs(yaw-pv[0]) > 1.2 or (px-pv[1]).length > .6: vy, vl, vz = 0, 0, 0; s._hy = s._hp = 0; s._vy = s._vp = 0
            else: vy, vz = yaw-pv[0], px.z-pv[1].z; vl = R(ln[1]+h[1])-pv[2]
            s._vy = (s._vy-.22*s._hy)*.8-vy*.42; s._hy += s._vy; s._vp = (s._vp-.25*s._hp)*.78+vz*.55; s._hp += s._vp; s._pv = (yaw, px, R(ln[1]+h[1]))
            if s.hp: k(s.hp, "rotation_euler", (max(-.2, min(.2, s._hp)), max(-.16, min(.16, -vl*.5)), max(-.3, min(.3, s._hy))), f)
            mw, mh = g('mouth'); sd = g('smile') < 0; ms = (mw*max(.02, min(1, mh*3)), 1, max(.02, mh)); k(s.mo, "scale", (.001,)*3 if sd else ms, f); k(s.mu, "scale", ms if sd else (.001,)*3, f); k(s.sm, "scale", (mw if mh < .12 else .001, 1, g('smile')), f)
# ---- saçlar ----
def cap(g, h=.27, back=.36, fr=.0): rbox(g.n+"_cap", (.6, .5, h), g.hm, g.head, (0, .035, .53-h/2+.03), .13, 6); rbox(g.n+"_capb", (.59, .2, back), g.hm, g.head, (0, .19, .53-back/2), .09, 5)
def h_messy(g):
    cap(g); m = g.hm; H = g.head; n = g.n; rn = random.Random(11)
    for x, L, bx, w in ((-.24, .2, -.06, .085), (-.15, .17, -.07, .09), (-.05, .19, -.05, .095), (.06, .16, .05, .09), (.15, .2, .07, .095), (.24, .19, .07, .08)): lock(n+"_lk", (x, -.2, .52), (bx*1.5, -.42, -.75), L+.03, w, m, H, (bx*.6, .06, -.05))
    for s in (-1, 1):
        for y, L in ((-.12, .24), (.02, .27), (.15, .28)): lock(n+"_lk", (s*.25, y, .47), (s*.45, -.05, -.85), L, .09, m, H, (s*.05, 0, -.03), side=(0, 1, 0))
    for i in range(17):
        a = i*2.39996; q = math.sqrt((i+.5)/17); x, y = .25*q*math.cos(a), .22*q*math.sin(a)+.04; lock(n+"_lk", (x, y, .52), (x*2.2+rn.uniform(-.3, .3), -.25+y*2+rn.uniform(-.2, .2), .8), rn.uniform(.16, .23), rn.uniform(.085, .11), m, H, (x*.2, -.04, -.07))
    for x in (-.2, -.07, .07, .2): lock(n+"_lk", (x, .26, .36), (x*.5, .5, -.8), .26, .1, m, H, (0, .0, -.05))
def h_swept(g, L=1):
    cap(g, .22, .3); m = g.hm; H = g.head; n = g.n
    for i, x in enumerate((-.24, -.14, -.03, .08, .19)): lock(n+"_lk", (x, -.2, .5), (.5, -.32, .42), .24*L, .1, m, H, (.08, .12, -.09))
    for i, (x, y) in enumerate([(-.22, -.05), (-.1, -.05), (.02, -.04), (.14, -.03), (-.2, .1), (-.06, .1), (.08, .1), (.2, .1)]): lock(n+"_lk", (x, y, .54), (.55, .15, .32), .24*L, .1, m, H, (.05, .08, -.1))
    for s in (-1, 1):
        for y in (-.13, 0, .13): lock(n+"_lk", (s*.275, y, .42), (s*.12, .1, -.9), .17, .08, m, H, side=(0, 1, 0))
def h_long(g):
    cap(g, .25, .5); m = g.hm; H = g.head; n = g.n
    for x, d, L in ((-.02, (-.75, -.25, -.42), .3), (-.05, (-.6, -.3, -.7), .27), (.03, (.75, -.25, -.4), .29), (.08, (.7, -.28, -.65), .25)): lock(n+"_lk", (x, -.21, .53), d, L, .1, m, H, (0, .03, -.06))
    for s in (-1, 1):
        for y, L, w in ((-.17, .62, .1), (-.05, .72, .12), (.08, .78, .13), (.2, .8, .13)): lock(n+"_lk", (s*.27, y, .46), (s*.18, -.02, -.95), L, w, m, H, (s*.07, -.03, 0), side=(0, 1, 0))
    for x in (-.2, -.07, .07, .2): lock(n+"_lk", (x, .27, .42), (x*.2, .16, -.95), .82, .135, m, H, (0, .05, 0))
def h_pig(g):
    cap(g, .24, .34); m = g.hm; H = g.head; n = g.n
    for x, d, L in ((-.2, (-.1, -.3, -.8), .19), (-.1, (-.05, -.35, -.8), .17), (0, (0, -.35, -.8), .16), (.1, (.05, -.35, -.8), .17), (.2, (.1, -.3, -.8), .19)): lock(n+"_lk", (x, -.21, .52), d, L, .085, m, H, (0, .03, -.02))
    for s in (-1, 1):
        rbox(n+"_bw", (.09, .1, .1), mat("#ffd34d", .5), H, (s*.31, .06, .42), .03)
        for k, (dx, dy) in enumerate(((.5, -.25), (.7, .1), (.35, .3), (.55, .0))): lock(n+"_lk", (s*.33, .06, .42), (s*dx, dy, -.62), .4-.03*k, .105, m, H, (s*-.02, 0, -.12), side=(0, 1, 0))
def h_slick(g):
    cap(g, .17, .34); m = g.hm; H = g.head; n = g.n
    for x in (-.22, -.11, 0, .11, .22): lock(n+"_lk", (x, -.22, .5), (x*.15, .75, .22), .42, .085, m, H, (0, .1, -.1))
    for s in (-1, 1): lock(n+"_lk", (s*.275, -.1, .44), (s*.05, .3, -.9), .24, .07, m, H, side=(0, 1, 0))
def b_stache(g, w=.115, m=None):
    for s in (-1, 1): lock(g.n+"_ms", (s*.008, -.262, .182), (s*.95, -.02, -.2), w, .042, m or g.hm, g.head, (s*.01, 0, .035), t=.5, side=(0, 0, 1))
# ---- kıyafet ----
def openjk(g, h, inner="#ffffff", col=None, long=.62):
    m = cloth(h); n = g.n; t = g.tor
    rbox(n+"_jb", (.565, .1, long), m, t, (0, .12, .62-long/2), .04)
    for s in (-1, 1): rbox(n+"_js", (.07, .31, long), m, t, (s*.252, 0, .62-long/2), .03); rbox(n+"_jf", (.17, .06, long), m, t, (s*.2, -.145, .62-long/2), .025); prism(n+"_jl", [(0, 0), (s*.11, .02), (s*.13, -.13), (s*.03, -.24)][::s], .03, mat(col or h, .8, bump=.3), t, (s*.07, -.178, .6), (R(88), 0, 0), .008)
    rbox(n+"_jc", (.4, .3, .07), mat(col or h, .8, bump=.3), t, (0, .02, .63), .03)
def b_tie(g, h="#c8322b"): flat(g.n+"_ti", [(-.028, 0), (.028, 0), (.048, -.3), (0, -.36), (-.048, -.3)], mat(h, .6), g.tor, (0, -.158, .55), .02); rbox(g.n+"_tk", (.07, .04, .055), mat(h, .6), g.tor, (0, -.16, .565), .015); [prism(g.n+"_co", [(0, 0), (s*.15, .04), (s*.13, -.07), (s*.03, -.1)][::s], .025, mat("#ffffff", .7), g.tor, (0, -.163, .6), (R(86), 0, 0), .006) for s in (-1, 1)]
def b_skirt(g, h):
    g.skirt = 1
    loft(g.n+"_skr", [(-.3, .42, .39), (-.29, .435, .405), (-.1, .37, .31), (.06, .275, .16), (.07, .22, .12)], cloth(h), g.tor, p=6, n=44, sub=1)
def b_glasses(g, h="#22262e", dark=False):
    m = mat(h, .25, coat=.7)
    for s in (-1, 1):
        c = (s*.122, -.282, .265); tube(g.n+"_gr", [(c[0]+x, c[1], c[2]+z) for x, z in oval(.092, .092, 18, 2.6)], .011, m, g.head, cyc=True); tube(g.n+"_ga", [(s*.21, -.275, .28), (s*.29, -.2, .285), (s*.295, .0, .28)], .009, m, g.head)
        if dark: flat(g.n+"_gg", oval(.09, .09, 28, 2.6), mat("#1a1420", .08, coat=1), g.head, (s*.122, -.284, .265), .008)
    tube(g.n+"_gb", [(-.034, -.283, .275), (0, -.288, .285), (.034, -.283, .275)], .01, m, g.head)
def chain(g):
    gd = mat("#ffb52a", .2, metal=.85, coat=.5, emit=.05)
    for i in range(13): a = R(-75+12.5*i); ball(g.n+"_ch", .026, gd, g.tor, (.17*math.sin(a), -.175, .58-.2*math.cos(a)), 12)
    loft(g.n+"_md", [(-.014, .06, .06), (.014, .07, .07), (.016, .05, .05)], gd, g.tor, (0, -.185, .33), axis='y')
def cast(k, name=None):
    g = cast_(k, name); H = g.head; hp = g.hp = empty(g.n+"_hp", H, (0, 0, .34))
    for o in list(H.children):
        if o.name.split('.')[0] in (g.n+"_lk", g.n+"_bw"): o.parent = hp; o.matrix_parent_inverse = Matrix.Translation((0, 0, -.34))
    return g
def cast_(k, name=None):
    n = name or k
    if k == 'ed': g = Bx(n, skin="#e8b088", top="#3f9e6a", pants="#6a5a48", shoe="#e8e2d6", hair="#c4501f", eye="#3f7a4a"); h_swept(g, .9); rbox(n+"_ln", (.525, .295, .09), cloth("#f4ead2"), g.tor, (0, 0, .36), .02); g.root.scale = (1.08,)*3
    if k in ('x1', 'x2', 'x3', 'x4'):
        c = dict(x1=("#e8b088", "#c94f6d", "#2f3b55", "#2a1c14", h_long, True), x2=("#8d5a3a", "#4a78c9", "#3a3a3f", "#1d1410", h_messy, False), x3=("#f0b98f", "#8fbf4d", "#5a4636", "#d9a441", h_swept, False), x4=("#c98d62", "#e0913a", "#4b3f66", "#6b2f1a", h_pig, True))[k]; g = Bx(n, skin=c[0], top=c[1], pants=c[2], hair=c[3], girl=c[5]); c[4](g)
    if k == 'bob':
        g = Bx(n, skin="#c98d62", top="#d94f6a", pants="#2f3b55", shoe="#f4f1ea", hair="#ff7ab8", eye="#3b2a20"); cap(g, .16, .2)
        for i in range(9): tube(n+"_sp", [((.2-.018*i)*math.cos(a), .03+(.18-.016*i)*math.sin(a), .56+.085*i) for a in [q*math.pi/6 for q in range(12)]], .062-.003*i, mat("#ff7ab8", .5) if i % 2 else mat("#ffd34d", .5), g.head, cyc=True)
        ball(n+"_tp", .06, mat("#ff7ab8", .5), g.head, (0, .03, 1.34))
    if k == 'kid': g = Bx(n, top="#ffffff", sleeve="#f2762e", pants="#35558c", hair="#5a3420", eye="#6b4226"); openjk(g, "#f2762e", col="#ff9a4d"); h_messy(g); b_glasses(g); flat(n+"_lg", oval(.055, .055, 5, 2), mat("#38b6a8", .7), g.tor, (0, -.15, .32), .006); g.root.scale = (.92,)*3
    if k == 'mom': g = Bx(n, top="#fff3e0", sleeve="#f0b429", pants="#f0b98f", shoe="#b23a5a", hair="#5a3420", eye="#6b4226", girl=True); openjk(g, "#f0b429", long=.56, col="#ffc94a"); b_skirt(g, "#7a4b8c"); h_long(g); g.root.scale = (1.06,)*3; [ball(n+"_pr", .018, mat("#ffffff", .15, coat=1), g.tor, (-.09+.03*i, -.155, .555-.012*(3-abs(i-3))), 10) for i in range(7)]
    if k == 'dad': g = Bx(n, top="#5b9bd8", pants="#4b4036", shoe="#3a2a20", hair="#3f2618", eye="#4a3020"); b_tie(g); h_swept(g); b_stache(g); rbox(n+"_be", (.53, .3, .055), mat("#2e2018", .5), g.tor, (0, 0, .045), .012); rbox(n+"_bu", (.08, .03, .06), mat("#ffc94d", .2, metal=1), g.tor, (0, -.15, .045), .01); g.root.scale = (1.14,)*3
    if k == 'sis': g = Bx(n, top="#ffe1ec", pants="#ffffff", shoe="#ef5d8f", hair="#5a3420", eye="#6b4226", girl=True); b_skirt(g, "#ef5d8f"); rbox(n+"_bib", (.34, .03, .3), mat("#ef5d8f", .85, bump=.35), g.tor, (0, -.15, .26), .012); [rbox(n+"_sp", (.065, .33, .03), mat("#ef5d8f", .85), g.tor, (s*.13, 0, .625), .012) for s in (-1, 1)]; [rbox(n+"_sv", (.065, .03, .26), mat("#ef5d8f", .85), g.tor, (s*.13, -.152, .5), .012) for s in (-1, 1)]; h_pig(g); g.root.scale = (.76,)*3
    if k == 'gary': g = Bx(n, skin="#f3c3a4", top="#ffd34d", sleeve="#7040b0", pants="#4c2b80", shoe="#ffb52a", hair="#f2ede2", eye="#3f6f9a"); openjk(g, "#7040b0", col="#ffb52a"); h_slick(g); b_stache(g, .15); b_glasses(g, "#ffb52a", True); chain(g); g.root.scale = (1.12,)*3
    if k == 'mayor':
        g = Bx(n, skin="#f3c3a4", top="#ffffff", sleeve="#262b45", pants="#262b45", shoe="#15161c", hair="#e8e2d6", eye="#3f6f9a"); openjk(g, "#262b45", col="#343b5e"); h_slick(g); H = g.head; bk = mat("#1c1e28", .4, bump=.15)
        loft(n+"_hb", [(.5, .4, .37), (.51, .43, .4), (.535, .43, .4), (.55, .3, .28)], bk, H, sub=1, n=40, p=2.6); loft(n+"_ht", [(.53, .27, .25), (.75, .26, .24), (.95, .29, .27), (.96, .25, .23)], bk, H, sub=1, n=40, p=3); loft(n+"_hr2", [(.55, .275, .256), (.63, .272, .252)], mat("#d8362e", .6), H, n=40, p=3)
        flat(n+"_sa", [(-.27, .28), (-.17, .28), (.27, -.24), (.17, -.24)], mat("#d8362e", .55), g.tor, (0, -.185, .33), .02); tq = mat("#38c1b8", .4); ball(n+"_om", (.115, .075, .095), mat("#bfe6ef", .1, alpha=.42, coat=1), H, (0, -.27, .125)); tube(n+"_or", [(x, -.268, .125+z) for x, z in oval(.115, .095, 16)], .014, tq, H, cyc=True)
        for i in range(5): pass
        tube(n+"_oh", [(0, -.345, .09), (.04, -.37, -.08), (.2, -.3, -.24), (.3, .1, -.3), (.2, .28, -.2)], .022, tq, H); [capsule(n+"_ot", .085, .085, .36, mat("#3fae5a", .3, coat=.6), g.tor, (s*.1, .26, .12)) for s in (-1, 1)]; [capsule(n+"_ov", .03, .025, .07, mat("#c9ced4", .25, metal=1), g.tor, (s*.1, .26, .56)) for s in (-1, 1)]; g.root.scale = (1.12,)*3
    return g
