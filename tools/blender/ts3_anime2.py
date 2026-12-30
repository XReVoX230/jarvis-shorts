# ts3_anime2.py: anime karakter v2. yuvarlak kafa, yüze oturan göz, ipeksi iri saç, dik yakalı mont
GZ = B+"goz2\\"
def _pf(t, q=3.7): return max(0, 1-abs(t)**q)**(1/q)
def yuz_ab(z, k=1.0):
    """z yüksekliğinde kafa yarı genişlikleri"""
    t = max(-1, min(1, (z-.27)/.272)); u = max(0, -t); return .3*k*_pf(t)*(1-.1*u**1.7), .272*k*_pf(t)*(1-.06*u**1.7)
def yuz_y(x, z): a, b = yuz_ab(z); return -b*max(0, 1-min(1, abs(x)/max(a, 1e-4))**2.7)**(1/2.7)
def kabuk(name, m, par, k=1.0, z0=0, front=None, n=64, r=40):
    """kafa yüzeyi; k>1 saç kabuğu, front: önde bu z'nin altı açık"""
    vs = []; fs = []; R0 = [-.998+1.996*(.5-.5*math.cos(math.pi*i/r)) for i in range(r+1)]
    for t in R0:
        z = .27+.272*t; a, b = yuz_ab(z, 1); z = .27+(z-.27)*k
        for j in range(n):
            q = 2*math.pi*j/n; ca, sa = math.cos(q), math.sin(q); p = 2/2.7; vs.append((a*k*math.copysign(abs(ca)**p, ca), b*k*math.copysign(abs(sa)**p, sa), z))
    for i in range(r):
        for j in range(n):
            f = (i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j)
            if front is not None:
                c = [sum(vs[q][w] for q in f)/4 for w in range(3)]
                if c[2] < front(c[0], c[1]): continue
            fs.append(f)
    fs += [tuple(range(r*n, r*n+n))]+([tuple(range(n))[::-1]] if front is None else []); return obj(name, vs, fs, m, par)
def gozmat(ir, P, w, em=.3):
    m = bpy.data.materials.new("gz"); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); N = lambda t: nt.nodes.new("ShaderNode"+t); L = nt.links.new; uv = N("UVMap")
    def im(fn, v): t = N("TexImage"); t.image = bpy.data.images.load(GZ+fn+".png", check_existing=True); t.extension = 'CLIP'; L(v, t.inputs[0]); return t
    mp = N("Mapping"); L(uv.outputs[0], mp.inputs[0]); a = im("ak2", uv.outputs[0]); i = im(ir, mp.outputs[0]); l = im("kirpik2", uv.outputs[0])
    def mix(f, x, y): q = N("Mix"); q.data_type = 'RGBA'; L(f, q.inputs[0]); L(x, q.inputs[6]); L(y, q.inputs[7]); return q.outputs[2]
    c = mix(l.outputs[1], mix(i.outputs[1], a.outputs[0], i.outputs[0]), l.outputs[0]); al = N("Math"); al.operation = 'MAXIMUM'; L(a.outputs[1], al.inputs[0]); L(l.outputs[1], al.inputs[1]); L(c, b.inputs["Base Color"]); L(c, b.inputs["Emission Color"]); L(al.outputs[0], b.inputs["Alpha"]); b.inputs["Emission Strength"].default_value = em; b.inputs["Roughness"].default_value = .9; b.inputs["Specular IOR Level"].default_value = 0
    return m, mp
def yama(n, m, par, cx, cz, py, w, h, off, flip=False, g=14):
    """yüz eğrisine oturan levha"""
    vs = []; fs = []; uv = []
    for i in range(g+1):
        for j in range(g+1): u, v = j/g, i/g; x, z = (2*u-1)*w, (2*v-1)*h; vs.append((x, yuz_y(cx+x, cz+z)-py-off, z)); uv.append((1-u if flip else u, v))
    for i in range(g):
        for j in range(g): q = i*(g+1)+j; fs.append((q, q+1, q+g+2, q+g+1))
    me = bpy.data.meshes.new(uq(n)); me.from_pydata(vs, [], fs); U = me.uv_layers.new(name="UVMap")
    for lp in me.loops: U.data[lp.index].uv = uv[lp.vertex_index]
    me.polygons.foreach_set("use_smooth", [True]*len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new(uq(n), me); sc.collection.objects.link(o); o.parent = par; o.visible_shadow = False; return o
def yuz2(g, ir="iris2_mor", brow="#2a2236", w=.098, ex=.128, ez=.225):
    H = g.head; n = g.n; restyle(g, 'C', brow); g.fz = .27; g.goz = []
    for o in list(H.children):
        if o.name.split('.')[0] in (n+"_skull", n+"_ck"): bpy.data.objects.remove(o)
    sk = mat("#ffdcc6" if not getattr(g, 'ten', None) else g.ten, .55, sss=.06); kabuk(n+"_skull", sk, H); g.sk2 = sk
    for E, P, _, Br, x in g.eyes:
        for o in list(E.children)+list(P.children)+list(Br.children):
            if o is not P: bpy.data.objects.remove(o)
        py = -.27; E.location = (x*ex, py, ez); f = x < 0; m, mp = gozmat(ir, P, w); yama(n+"_ey", m, E, x*ex, ez, py, w, w, .0035, f)
        for ax, s in ((0, (1 if f else -1)), (2, -1)):
            fc = mp.inputs["Location"].driver_add("default_value", 0 if ax == 0 else 1); d = fc.driver; d.type = 'SCRIPTED'; v = d.variables.new(); v.name = "v"; v.type = 'TRANSFORMS'; t = v.targets[0]; t.id = P; t.transform_type = 'LOC_X' if ax == 0 else 'LOC_Z'; t.transform_space = 'LOCAL_SPACE'; d.expression = "v*%f" % (s*2.6)
        # kaş: yüz eğrisinde, ince uçlu
        pts = [(-x*.058, -.012), (-x*.01, .01), (x*.045, .012), (x*.092, -.01)]; tube(n+"_br", [(px, yuz_y(x*.118+px, .335+pz)+.264-.006, -.068+pz) for px, pz in pts], .0062, mat(brow, .6), Br)
    q = bpy.data.materials.new("bn"); q.use_nodes = True; nt = q.node_tree; b = next(z for z in nt.nodes if z.type == 'BSDF_PRINCIPLED'); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(GZ+"burun.png", check_existing=True); nt.links.new(t.outputs[0], b.inputs["Base Color"]); nt.links.new(t.outputs[1], b.inputs["Alpha"]); yama(n+"_bn", q, H, 0, .165, 0, .05, .05, .002)
    for o in (g.mo, g.mu, g.sm): o.location.z = .098; o.location.y = yuz_y(0, .098)-.004
    g.sm.data.bevel_depth = .0055; return g
def sacmat(root, tip, sheen="#ffffff"):
    m = bpy.data.materials.new("sac"); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = "tip"; r = nt.nodes.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].color = hexc(root); e[0].position = .05; e[1].color = hexc(tip); e[1].position = .85
    nt.links.new(a.outputs["Fac"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .34; b.inputs["Anisotropic"].default_value = .6; b.inputs["Coat Weight"].default_value = .25; b.inputs["Coat Roughness"].default_value = .3; b.inputs["Sheen Weight"].default_value = .25; b.inputs["Sheen Tint"].default_value = hexc(sheen); return m
def tel(name, p, d, L, w, m, par, bend=(0, 0, 0), t=.42, side=None, K=12):
    """ipeksi saç dalgası: yassı, ortası dolgun, ucu sivri, bend ile kavisli"""
    d = V(d).normalized(); p = V(p); bend = V(bend); n = 12; vs = []; tp = []
    for j in range(K):
        q = j/(K-1); c = p+d*(L*q)+bend*(q*q); T = (d*L+bend*(2*q)).normalized(); up = V(side).normalized() if side else (c-V((0, .02, .27))); up = (up-T*up.dot(T)); up = up.normalized() if up.length > 1e-4 else V((0, 0, 1)); sd = T.cross(up).normalized(); W = max(.002, w*(.55+1.5*q-.55*q*q-1.5*q**3) if q < 1 else .002)
        for i in range(n): a = 2*math.pi*i/n; ca, sa = math.cos(a), math.sin(a); vs.append(tuple(c+sd*(W*ca)+up*(W*t*(sa if sa > 0 else sa*.4)))); tp.append(q)
    fs = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(K-1) for i in range(n)]+[tuple(range(n))[::-1], tuple(range((K-1)*n, K*n))]; o = obj(name, vs, fs, m, par); at_ = o.data.attributes.new("tip", 'FLOAT', 'POINT')
    if len(o.data.vertices) == len(tp): at_.data.foreach_set("value", tp)
    return o
def sac2(root="#8f93b8", tip="#f4f3ff", seed=5):
    def f(g):
        H = g.head; n = g.n; m = sacmat(root, tip); m0 = sacmat("#c9cae6", "#c9cae6"); rn = random.Random(seed); g.hm = m; u = lambda a, b: rn.uniform(a, b); K = lambda *a, **q: tel(n+"_lk", *a, **q)
        kabuk(n+"_lk", m0, H, 1.045, front=lambda x, y: .465 if y < -.02 else (.4-(y+.02)*1.7 if y < .17 else .08))
        # tepe tacı: tepeden her yöne dökülen iri dalgalar
        for i in range(21):
            a = R(-90+360*i/21+u(-6, 6)); c, s = math.cos(a), math.sin(a); fr = max(0, -s); K((c*.03+.02, s*.03+.04, .555), (c, s*.95, .3), u(.33, .38)+.05*(s > 0), u(.066, .086), m, H, (c*.04, s*.02, -.34-.05*(1-fr)+u(-.03, .03)))
        for i in range(11):
            a = R(-70+360*i/11+u(-9, 9)); c, s = math.cos(a), math.sin(a); K((c*.02, s*.02+.04, .575), (c, s, .42), u(.27, .34), u(.045, .062), m, H, (c*.04, s*.03, -.27+u(-.04, .04)))
        # kâkül: sağa taranmış iri tutamlar + ince teller
        for x, dx, L, w, bz, by in ((-.13, .75, .36, .085, -.24, .02), (-.1, .35, .34, .08, -.27, .03), (-.13, -.45, .3, .075, -.25, .03), (-.02, .8, .33, .07, -.2, .03), (.1, .7, .28, .075, -.22, .05), (-.17, -.8, .24, .07, -.26, .06), (-.2, -.35, .27, .075, -.24, .05), (-.24, -.6, .26, .07, -.27, .05), (.2, .5, .27, .075, -.25, .05), (-.2, -.15, .3, .09, -.23, .05), (-.15, .15, .3, .085, -.22, .04), (-.25, -.3, .28, .08, -.25, .05), (.15, .2, .28, .085, -.23, .05)): K((x, -.12, .54), (dx, -.75, -.12), L, w, m, H, (dx*.04, by+.06, bz))
        for x, dx, L, bz in ((-.1, .1, .33, -.3), (-.06, .5, .37, -.26), (.02, .3, .32, -.27), (.12, .3, .32, -.28), (-.17, -.25, .33, -.3), (.18, .5, .28, -.3), (-.2, -.5, .3, -.33)): K((x, -.14, .55), (dx, -.72, -.1), L, .026, m, H, (dx*.03, .1, bz), t=.5)
        # yanlar: şakaktan çeneye, uçları dışa kıvrık
        for s in (-1, 1):
            for y, L, w, o_ in ((-.17, .36, .06, .05), (-.1, .43, .075, .1), (-.01, .4, .08, .07), (.09, .46, .085, .12), (.19, .42, .085, .09)): K((s*.265, y, .46), (s*.17, -.06+y*.3, -1), L, w, m, H, (s*o_*.6, y*.2, .0), side=(s, y*1.5, .1))
            for y, L in ((-.21, .3), (-.14, .38), (.04, .5)): K((s*.27, y, .44), (s*.2, -.05, -1), L, .022, m, H, (s*u(.03, .13), -.02, 0), side=(s, 0, .1))
        for i in range(8): x = -.22+.063*i; K((x, .24, .44), (x*.6, .3, -1), u(.4, .52), .08, m, H, (x*.4, u(.04, .12), 0), side=(x, 1, 0))
        K((.0, .02, .59), (-.35, -.1, 1), .2, .024, m, H, (-.17, -.06, -.1), side=(0, -1, 0)); K((.02, .05, .59), (.5, .1, 1), .15, .018, m, H, (.15, .0, -.08), side=(0, -1, 0))
        for o in H.children:
            if o.name.split('.')[0] == n+"_lk" and hasattr(g, 'hp'): pass
    return f
def mont2(g, main="#1a1430", pipe="#ffc04a", lap="#ece6f7", acc="#7c4df0", cape=True):
    """dik yakalı, altın biyeli uzun mont + tek omuz pelerini"""
    t = g.tor; n = g.n+"_cl"; m = mat(main, .62, sss=0, bump=.03); lm = mat(lap, .6, bump=.03); go = mat(pipe, .28, metal=.85, coat=.4, emit=.1); dk = mat("#0e0a1c", .7); P = lambda pts, r=.007: tube(n, pts, r, go, t)
    rbox(n, (.555, .33, .6), m, t, (0, 0, .325), .06, 6); flat(n, [(-.085, .3), (.085, .3), (.13, 0), (0, -.11), (-.13, 0)][::-1], lm, t, (0, -.168, .34), .012)
    for s in (-1, 1):
        flat(n, [(s*.03, -.16), (s*.17, .06), (s*.225, .1), (s*.17, .3), (s*.08, .3)][::(1 if s > 0 else -1)], m, t, (0, -.174, .34), .02); P([(s*.035, -.187, .185), (s*.175, -.19, .4), (s*.225, -.186, .44), (s*.17, -.178, .63)]); P([(s*.03, -.187, .19), (s*.075, -.187, .3), (s*.1, -.186, .45), (s*.085, -.18, .64)], .005)
        rbox(n, (.11, .2, .15), m, t, (s*.15, -.05, .69), .03, 5).rotation_euler = (R(8), R(s*-14), R(s*24)); P([(s*.05, -.165, .74), (s*.13, -.14, .765), (s*.2, -.03, .775), (s*.19, .07, .77)], .006)
        rbox(n, (.29, .05, .5), m, t, (s*.155, .165, -.17), .02).rotation_euler = (R(10), 0, R(s*4)); rbox(n, (.05, .31, .5), m, t, (s*.285, .02, -.17), .02).rotation_euler = (0, R(-s*8), 0); P([(s*.33, -.14, -.405), (s*.335, .16, -.405)], .008); P([(s*.31, .2, -.42), (s*.02, .215, -.42)], .008)
        [ball(n, .015, go, t, (s*.12, -.184, .16-.075*i), 14) for i in range(3)]
    rbox(n, (.3, .07, .15), m, t, (0, .13, .69), .03, 5); rbox(n, (.57, .345, .05), mat("#2a1a12", .45, coat=.4), t, (0, 0, .1), .014); rbox(n, (.075, .025, .062), go, t, (0, -.18, .1), .01)
    for u_, l_, h_, x in g.ar:
        rbox(n, (.222, .222, .36), m, u_, (0, 0, .15), .055, 6); rbox(n, (.215, .215, .3), m, l_, (0, 0, .13), .05, 6); rbox(n, (.232, .232, .1), m, l_, (0, 0, .235), .03, 5); rbox(n, (.236, .236, .014), go, l_, (0, 0, .19), .006); rbox(n, (.236, .236, .01), go, l_, (0, 0, .278), .005)
    bolt(g.n+"_cl", .13, mat(pipe, .3, emit=1.4), t, (.0, -.2, .60)); loft(n, [(-.012, .062, .062), (.012, .062, .062)], go, t, (0, -.186, .6), axis='y', n=6); loft(n, [(-.016, .046, .046), (.0, .046, .046)], mat(acc, .2, coat=1, emit=.25), t, (0, -.186, .6), axis='y', n=6)
    P([(.05, -.19, .6), (.13, -.205, .5), (.22, -.2, .5), (.27, -.13, .6)], .006); P([(.05, -.19, .59), (.13, -.21, .45), (.235, -.205, .46), (.28, -.13, .59)], .006)
    if cape:
        vs = []; fs = []; A, Z = 16, 10
        for i in range(Z+1):
            q = i/Z
            for j in range(A+1): a = R(-212+140*j/A); r = .215+.15*q**.7+.018*math.sin(j*1.9)*q; vs.append((-.1+(r+.05)*math.sin(a)*.95, -(r*.92)*math.cos(a), .672-.72*q+.05*math.cos(a)*q))
        for i in range(Z):
            for j in range(A): q = i*(A+1)+j; fs.append((q, q+1, q+A+2, q+A+1))
        o = obj(n, vs, fs, m, t); so = o.modifiers.new("s", 'SOLIDIFY'); so.thickness = .014; so.offset = 0; e = vs[Z*(A+1):]; P([tuple(p) for p in e], .008)
    return g
