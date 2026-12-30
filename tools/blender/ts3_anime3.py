# ts3_anime3.py: yüz hatları v3. ince çene, boyalı gölge, burun, kalın kaş, ağız ifadeleri, gerçek göz kırpma
G3 = B+"goz3\\"
_YA = [(-.002, .07), (.006, .105), (.03, .145), (.07, .192), (.115, .236), (.16, .268), (.22, .291), (.3, .3), (.4, .296), (.47, .262), (.515, .19), (.542, .05)]; _YB = [(-.002, .12), (.01, .175), (.05, .222), (.1, .247), (.2, .268), (.35, .27), (.46, .236), (.515, .16), (.542, .05)]
def _ara(T, z):    # yumuşak (catmull) ara değer
    z = max(T[0][0], min(T[-1][0], z)); i = max(k for k in range(len(T)-1) if T[k][0] <= z); g = lambda k: T[max(0, min(len(T)-1, k))]; (a, A), (b, Bv) = g(i), g(i+1); h = b-a; t = (z-a)/h; m = lambda k: (g(k+1)[1]-g(k-1)[1])/max(1e-6, g(k+1)[0]-g(k-1)[0]); t2, t3 = t*t, t*t*t; return A*(2*t3-3*t2+1)+Bv*(3*t2-2*t3)+h*(m(i)*(t3-2*t2+t)+m(i+1)*(t3-t2))
def yuz_ab(z, k=1.0): return _ara(_YA, z)*k, _ara(_YB, z)*k
def dokumat(fn, em=0, alpha=True, rough=.6, spec=.2, sss=0):
    m = bpy.data.materials.new("d_"+fn); m.use_nodes = True; nt = m.node_tree; b = next(z for z in nt.nodes if z.type == 'BSDF_PRINCIPLED'); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(G3+fn+".png", check_existing=True); t.extension = 'CLIP' if alpha else 'EXTEND'; nt.links.new(t.outputs[0], b.inputs["Base Color"]); alpha and nt.links.new(t.outputs[1], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = spec
    if em: nt.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = em
    return m
def yuz3(g, ten="yuz_acik", ir="iris2_mor", kas="#4b4a66"):
    yuz2(g, ir, kas); H = g.head; n = g.n
    for o in list(H.children):
        if o.name.split('.')[0] in (n+"_skull", n+"_bn"): bpy.data.objects.remove(o)
    s = kabuk(n+"_skull", dokumat(ten, .06, False, .62), H); u = s.data.uv_layers.new(name="UVMap")
    for lp in s.data.loops: v = s.data.vertices[lp.vertex_index].co; u.data[lp.index].uv = ((v.x+.34)/.68, v.z/.55)
    nb = ball(n+"_nb", (.0135, .013, .019), mat({"yuz_acik": "#ffdcc6"}.get(ten, "#c98a5e"), .6), H, (0, yuz_y(0, .168)+.001, .168), 20); nb.visible_shadow = False
    g.acik = []; g.kapali = []; kp = dokumat("kapali", 0, True, .9, 0)
    for E, P, _, Br, x in g.eyes:
        f = x < 0; g.acik += [o for o in E.children if o.name.split('.')[0] == n+"_ey"]; c = yama(n+"_kp", kp, H, x*.128, .225, 0, .098, .098, .0045, f); c.location = (x*.128, 0, .225); g.kapali.append(c)
        for o in list(Br.children): bpy.data.objects.remove(o)
        N = 14; vs = []
        for i in range(N+1):
            t = i/N; px = x*(.05+.17*t); pz = .309+.03*math.sin(math.pi*min(1, t*1.25)/2)-.03*max(0, t-.55)**1.4*2.2; th = .0145*(1-t**1.7)+.0012
            for s_ in (-1, 1): vs.append((px-x*.118, yuz_y(px, pz+s_*th)-.0055+.264, pz+s_*th-.4))
        fs = [(2*i, 2*i+2, 2*i+3, 2*i+1)[::(1 if x > 0 else -1)] for i in range(N)]; o = obj(n+"_br", vs, fs, mat(kas, .7), Br); q = o.modifiers.new("s", 'SOLIDIFY'); q.thickness = .006; q.offset = -1; o.visible_shadow = False
    for o in list(g.mo.children)+list(g.mu.children)+[g.sm]: o.hide_render = True
    g.agizlar = {k: yama(n+"_ag"+k, dokumat("agiz_"+k, .05, True, .8, 0), H, 0, .092, 0, .082, .082, .003) for k in ("notr", "yan", "uzgun", "dis", "saskin", "bagir", "kon1", "kon2")}; [setattr(o, "location", (0, 0, .092)) for o in g.agizlar.values()]; agiz(g, [(F0, "notr")]); kirp(g, []); return g
def _gor(o, ks):   # ks: [(kare, görünür mü)]
    if o.animation_data: o.animation_data_clear()
    for f, v in ks: o.hide_render = not v; o.keyframe_insert("hide_render", frame=f)
def agiz(g, ks):
    """[(kare, ifade)]"""
    for k, o in g.agizlar.items(): _gor(o, [(f, q == k) for f, q in ks])
def konus(g, ws, son, dinlen="notr"):
    """kelime karelerinde ağız oynat"""
    L = []
    for i, f in enumerate(ws): L += [(f, ("kon1", "kon2", "kon1", "saskin")[i % 4]), (f+4, "kon2")]
    return sorted({a: b for a, b in L+[(son, dinlen)]}.items())
def kirp(g, fr, d=3):
    ks = sorted([(F0-1, 1)]+[(f, 0) for f in fr]+[(f+d, 1) for f in fr])
    for o in g.acik: _gor(o, ks)
    for o in g.kapali: _gor(o, [(f, not v) for f, v in ks])
