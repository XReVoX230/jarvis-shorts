# ts3_guc.py: güç ışını tarifi. beyaz çekirdek + yırtık kenar + zemini boyayan ışık + saçılma dikenleri + kaya
_gm = {}
def isinmat(col, sd=0, hiz=.16, yirt=1.0):
    """şerit gölgelendirici: u boyunca akar, v kenarları yırtılır, ortası beyaz"""
    m = bpy.data.materials.new("isn"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new("ShaderNode"+t); K = nt.links.new
    def M(op, a, b=None, c=None, cl=False):
        n = N("Math"); n.operation = op; n.use_clamp = cl
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: K(v, n.inputs[i])
        return n.outputs[0]
    uv = N("UVMap"); s = N("SeparateXYZ"); K(uv.outputs[0], s.inputs[0]); u, v = s.outputs[0], s.outputs[1]; r = M('ABSOLUTE', M('MULTIPLY', M('SUBTRACT', v, .5), 2.0))
    def nz(sx, sy, h, dt): mp = N("Mapping"); K(uv.outputs[0], mp.inputs[0]); mp.inputs["Scale"].default_value = (sx, sy, 1); mp.inputs["Location"].default_value = (0, sd*2.3, sd*1.7); d = mp.inputs["Location"].driver_add("default_value", 0).driver; d.type = 'SCRIPTED'; d.expression = "%.3f-frame*%.4f" % (sd*1.3, h); n = N("TexNoise"); K(mp.outputs[0], n.inputs[0]); n.inputs["Scale"].default_value = 1; n.inputs["Detail"].default_value = dt; return M('SUBTRACT', n.outputs[0], .5)
    n1 = nz(3.2, 3.0, hiz*3.2, 3); n2 = nz(9, 6, hiz*9, 2); uc = M('MINIMUM', M('MULTIPLY', M('SUBTRACT', 1.0, u), 16.0), 1.0); bas = M('MINIMUM', M('ADD', M('MULTIPLY', u, 7.0), .35), 1.0); w = M('MULTIPLY', M('MULTIPLY', M('ADD', .52, M('ADD', M('MULTIPLY', n1, 1.15*yirt), M('MULTIPLY', n2, .55*yirt))), uc), bas); d = M('SUBTRACT', w, r)
    cek = M('MULTIPLY', M('SUBTRACT', M('ADD', .2, M('MULTIPLY', n1, .3)), r), 9.0, cl=True); a = M('MULTIPLY', d, 11.0, cl=True); c = hexc(col); cr = N("MixRGB"); K(cek, cr.inputs[0]); cr.inputs[1].default_value = c; cr.inputs[2].default_value = (1, .97, .9, 1); em = N("Emission"); K(cr.outputs[0], em.inputs[0]); K(M('ADD', 1.7, M('ADD', M('MULTIPLY', cek, 5.0), M('MULTIPLY', d, 1.5))), em.inputs[1]); tr = N("BsdfTransparent"); mx = N("MixShader"); K(a, mx.inputs[0]); K(tr.outputs[0], mx.inputs[1]); K(em.outputs[0], mx.inputs[2]); o = N("OutputMaterial"); K(mx.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'; return m
def serit(p0, p1, w, m):
    d = (V(p1)-V(p0)); L = d.length; x = d.normalized(); z = x.cross(V((0, 1, 0))).normalized(); me = bpy.data.meshes.new(uq("sr")); me.from_pydata([tuple(-z*w), tuple(x*L-z*w), tuple(x*L+z*w), tuple(z*w)], [], [(0, 1, 2, 3)]); ul = me.uv_layers.new(name="UVMap")
    for l, c in zip(ul.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    me.materials.append(m); o = bpy.data.objects.new(uq("sr"), me); sc.collection.objects.link(o); o.location = p0; o.visible_shadow = False; return o
def isin(p0, p1, f0, f1, col="#ff5a00", w=.42, guc=1.0, sd=1, dis=None):
    """f0'da çıkar 3 karede varır, f1'de söner. iki kat: dış renk + iç"""
    X = [serit(tuple(V(p0)+V((0, .05, 0))), tuple(V(p1)+V((0, .05, 0))), w*1.5, isinmat(dis or col, sd, .2, 1.5)), serit(p0, p1, w, isinmat(col, sd+3, .16, 1.0))]
    for i, o in enumerate(X): keyt(o, "scale", [(f0, (.04, .04, .04)), (f0+2, (1, 1, 1), 'l'), (max(f0+3, f1-1), (1, 1, 1)), (f1, (1, 1, .03), 'l')], f0, f1); show(o, f0, f1)
    for t in (.12, .38, .64, .9): q = V(p0)+(V(p1)-V(p0))*t; p = point((q.x, q.y-.35, max(.3, q.z*.55)), 0, col, .25); energy(p, [(f0-1, 0), (f0+1, 95*guc), ((f0+f1)//2, 120*guc), (f1, 90*guc), (f1+1, 0)])
    c = ball("cek", w*.42, isik("#fff4dc", 9), None, p0, 20); c.visible_shadow = False; keyt(c, "scale", [(f0-4, (.05,)*3), (f0, (1.15,)*3), (f1-1, (.8,)*3), (f1, (.05,)*3)], f0-4, f1); show(c, f0-4, f1); return X
def sacil(c, f, s=1.0, col="#ff7a1a", n=16, L=8, son=None, yon=(0, 0, 0)):
    """çarpma: sivri enerji dikenleri + beyaz öz + yerde renk"""
    rn = random.Random(int(f)*7+n); son = son or f+L
    for i in range(n):
        a = 6.283*i/n+rn.uniform(-.2, .2); d = V((math.cos(a), rn.uniform(-.35, .15), math.sin(a)))+V(yon)*.7; d.normalize(); l = s*rn.uniform(.55, 1.35); r = .075*s*rn.uniform(.7, 1.4); o = loft("dk_", [(0, r*.5, r*.5), (l*.22, r, r), (l, .003, .003)], isik("#ffffff" if i % 3 == 0 else col, 7), None, tuple(V(c)+d*.12*s), n=8); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.visible_shadow = False; t = f+rn.randint(0, 1); keyt(o, "scale", [(t, (.6, .6, .1)), (t+2, (1.2, 1.2, 1.1), 'l'), (min(son, t+L), (.02, .02, 1.5))], t, min(son, t+L)); show(o, t, min(son, t+L))
    o = ball("oz", .15*s, isik("#fffaf0", 9), None, c, 22); o.visible_shadow = False; keyt(o, "scale", [(f, (.3,)*3), (f+1, (1.35,)*3, 'l'), (min(son, f+6), (.02,)*3)], f, min(son, f+6)); show(o, f, min(son, f+6)); p = point((c[0], c[1]-.5, c[2]*.7), 0, col, .3); energy(p, [(f-1, 0), (f, 420*s), (f+3, 190*s), (min(son, f+L), 0)])
_ates0, _pat0 = ates_topu, patlama
def ates_topu(p0, p1, f0, f1, s=1.0, col=("#ff5a00", "#ffd94a"), tint=None):
    isin(p0, p1, f0, f1, col[0], .3*s, 1.0*s, int(f0) % 9)
def patlama(c, f, s=1.0, col=("#ffe9a0", "#ff8a1f", "#ff4a00"), n=16, duman=True, son=None):
    sacil(c, f, 1.0*s, col[1], 14, 8, son); _pat0(c, f, s, (col[0], col[1], col[2]), n, duman, son)
exec(open(B+"ts3_ejder.py", encoding="utf-8").read())
