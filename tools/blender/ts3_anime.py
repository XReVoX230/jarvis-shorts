# ts3_anime.py: anime yüz (doku göz), tel tel saç, subay montu, kopya kalabalık
_ig = {}
def imgmat(fn, em=.35):
    if fn in _ig: return _ig[fn]
    m = bpy.data.materials.new("im_"+fn); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(B+"goz\\"+fn+".png", check_existing=True); t.extension = 'CLIP'
    nt.links.new(t.outputs[0], b.inputs["Base Color"]); nt.links.new(t.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = em; b.inputs["Roughness"].default_value = .35; nt.links.new(t.outputs[1], b.inputs["Alpha"]); _ig[fn] = m; return m
def quad(n, m, par, w, h, y, flip=False):
    me = bpy.data.meshes.new(uq(n)); me.from_pydata([(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name="UVMap")
    for l, c in zip(u.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = (1-c[0], c[1]) if flip else c
    me.materials.append(m); o = bpy.data.objects.new(uq(n), me); sc.collection.objects.link(o); o.parent = par; o.location = (0, y, 0); o.visible_shadow = False; return o
def aface(g, ir="iris", brow="#17111f", w=.118, h=.118):
    H = g.head; n = g.n; restyle(g, 'C', brow)
    for E, P, _, Br, x in g.eyes:
        E.location.x = x*.15; E.location.y -= .008; E.location.z = .235
        for o in list(E.children)+list(P.children)+list(Br.children):
            if o is not P: bpy.data.objects.remove(o)
        f = x < 0; quad(n+"_ew", imgmat("ak"), E, w, h, 0, f); quad(n+"_ei", imgmat(ir, .6), P, w*.9, h*.9, -.012, f); quad(n+"_ul", imgmat("kirpik", 0), E, w, h, -.034, f)
        prism(n+"_br", [(-x*.075, -.002), (-x*.01, .02), (x*.1, .002), (-x*.005, .003), (-x*.078, -.018)][::-x], .012, mat(brow, .7), Br, (0, -.05, -.02), (R(90), 0, 0), .002)
    return g
def h_anime(c2="#ffb347", seed=4, L=1.0):
    def f(g):
        cap(g, .22, .36); m = g.hm; m2 = hairmat(c2); H = g.head; n = g.n; rn = random.Random(seed); k = lambda *a, **q: lock(n+"_lk", *a, **q)
        for i, (x, dx, l, w) in enumerate(((-.26, -.12, .3, .06), (-.2, .1, .27, .06), (-.14, -.1, .31, .055), (-.08, .22, .25, .055), (-.02, -.14, .3, .055), (.04, .1, .22, .05), (.09, .3, .27, .055), (.15, .05, .24, .055), (.21, .22, .3, .06), (.27, .08, .28, .055))): k((x*.95, -.15, .6), (dx*.8, -.62, -.42), l*L*1.12, w*1.12, m2 if i in (3, 6) else m, H, (dx*.16, .12, -.17), t=.34)
        for i in range(8): x = -.25+.07*i; k((x, -.12, .62), (rn.uniform(-.4, .4), -.7, -.2), rn.uniform(.22, .3), .042, m2 if i == 3 else m, H, (0, .07, -.13), t=.34)
        for s in (-1, 1):
            for j, y in enumerate((-.2, -.13, -.05, .04, .13, .22)): k((s*.275, y, .5), (s*(.3+.12*(j % 2)), -.05+.1*j*.4, -.9), rn.uniform(.3, .4)*L, .062, m, H, (s*.07, .02, -.03), t=.45, side=(0, 1, 0))
        for i in range(30):
            a = i*2.39996; q = math.sqrt((i+.5)/30); x, y = .27*q*math.cos(a), .24*q*math.sin(a)+.04; k((x, y, .53), (x*2.6+.25+rn.uniform(-.25, .25), y*2.0+rn.uniform(-.25, .25), .62), rn.uniform(.22, .33)*L, rn.uniform(.05, .075), m2 if i in (9, 14) else m, H, (x*.35+.03, y*.2, -.12), t=.45)
        for i in range(9): x = -.24+.06*i; k((x, .27, .42), (x*.7, .45, -.85), rn.uniform(.28, .38)*L, .06, m, H, (x*.2, .06, -.05), t=.45)
    return f
def subay(g, main="#ece4d6", trim="#ffbe3a", in_="#2b1748", sc_="#7a35d8"):
    """fildişi uzun mont, altın sırma, mor atkı"""
    coat(g, main, trim); scarf(g, sc_); go = mat("#ffb52e", .25, metal=.9, coat=.4, emit=.12); t = g.tor; n = g.n+"_cl"; _t(g, (.24, .04, .56), cloth(in_), (0, -.15, .32), .01)
    for s in (-1, 1):
        [ball(n, .02, go, t, (s*.15, -.205, .5-.09*i), 12) for i in range(4)]; [tube(n, [(s*.15, -.206, .5-.09*i), (s*.09, -.2, .485-.09*i), (s*.03, -.178, .5-.09*i)], .006, go, t) for i in range(4)]
        rbox(n, (.17, .25, .035), go, t, (s*.29, 0, .655), .015).rotation_euler = (0, R(s*12), 0); [capsule(n, .011, .009, .07, go, t, (s*.37, -.1+.04*i, .57)) for i in range(6)]
    tube(n, [(-.29, -.12, .62), (-.24, -.215, .5), (-.14, -.225, .45), (-.06, -.21, .53)], .008, go, t); tube(n, [(-.29, -.12, .62), (-.25, -.225, .45), (-.13, -.235, .39), (-.06, -.21, .52)], .008, go, t)
    rbox(n, (.6, .37, .06), mat("#3a1d10", .5, coat=.3), t, (0, .0, .08), .015); rbox(n, (.1, .03, .08), go, t, (0, -.2, .08), .012)
def sablon(g, extra=()):
    """pozlanmış karakteri tek ağa çevir (kalabalık kopyaları için)"""
    g.bake(F0, F0+1); sc.frame_set(F0); dg = bpy.context.evaluated_depsgraph_get(); L = []
    for o in list(g.root.children_recursive)+[c for e in extra for c in e.children_recursive]:
        if o.type not in ('MESH', 'CURVE', 'FONT') or o.hide_render: continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q = bpy.data.objects.new(uq("sb"), me); q.matrix_world = o.matrix_world.copy(); sc.collection.objects.link(q); L.append(q)
    a = L[0]; print("SB", g.n, [(q.name[:6], [m_.name for m_ in q.data.materials]) for q in L[:3]], flush=True); me = a.data; me.transform(a.matrix_world); a.matrix_world = Matrix()
    with bpy.context.temp_override(active_object=a, object=a, selected_objects=L, selected_editable_objects=L): bpy.ops.object.join()
    for r_ in [g.root]+list(extra):
        for o in list(r_.children_recursive)+[r_]: bpy.data.objects.remove(o, do_unlink=True)
    CHR.remove(g); out = a.data; print("SB2", [m_.name for m_ in out.materials], flush=True); bpy.data.objects.remove(a); return out
