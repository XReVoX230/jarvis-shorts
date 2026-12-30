# ts3_film.py: film görünümü. bloom, hacimli sis, gölgeli spot, shader ateş, kıvılcım, şimşek
def film(bloom=.55, size=.55, thr=1.2, look='Khronos PBR Neutral', expo=0.0):
    g = bpy.data.node_groups.get("FILM") or bpy.data.node_groups.new("FILM", "CompositorNodeTree"); g.nodes.clear(); g.interface.clear(); g.interface.new_socket(name="Image", in_out='OUTPUT', socket_type='NodeSocketColor')
    a = g.nodes.new("CompositorNodeRLayers"); b = g.nodes.new("CompositorNodeGlare"); o = g.nodes.new("NodeGroupOutput")
    b.inputs["Type"].default_value = 'Bloom'; b.inputs["Quality"].default_value = 'High'; b.inputs["Threshold"].default_value = thr; b.inputs["Smoothness"].default_value = .3; b.inputs["Strength"].default_value = bloom; b.inputs["Size"].default_value = size; b.inputs["Clamp"].default_value = True; b.inputs["Maximum"].default_value = 12
    g.links.new(a.outputs["Image"], b.inputs["Image"]); g.links.new(b.outputs["Image"], o.inputs[0]); sc.compositing_node_group = g; sc.render.use_compositing = True
    try: sc.eevee.shadow_pool_size = '1024'
    except Exception: pass
    sc.eevee.shadow_resolution_scale = .6
    for v in (look, 'AgX'):
        try: sc.view_settings.view_transform = v; break
        except Exception: pass
    sc.view_settings.look = 'None'; sc.view_settings.exposure = expo
def fog(d=.03, col="#ffffff", lo=(-12, -8, 0), hi=(12, 30, 9), aniso=.35, end=40):
    m = bpy.data.materials.new("fog"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); v = nt.nodes.new("ShaderNodeVolumePrincipled"); o = nt.nodes.new("ShaderNodeOutputMaterial"); v.inputs["Density"].default_value = d; v.inputs["Color"].default_value = hexc(col); v.inputs["Anisotropy"].default_value = aniso; nt.links.new(v.outputs[0], o.inputs["Volume"])
    s = [h-l for l, h in zip(lo, hi)]; c = [(h+l)/2 for l, h in zip(lo, hi)]; b = box("fogb", s, m, None, c, 0); b.visible_shadow = False; b.keyframe_insert("location", frame=F0)
    e = sc.eevee; e.volumetric_tile_size = '4'; e.volumetric_samples = 64; e.volumetric_start = .1; e.volumetric_end = end; e.use_volumetric_shadows = True; return b
def spot(loc, aim, e, ang=50, col="#ffffff", blend=.5, r=.08):
    d = bpy.data.lights.new("sp", 'SPOT'); d.energy = e; d.spot_size = R(ang); d.spot_blend = blend; d.color = hexc(col)[:3]; d.shadow_soft_size = r; o = bpy.data.objects.new("sp", d); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (V(aim)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def point(loc, e, col, r=.15): d = bpy.data.lights.new("pt", 'POINT'); d.energy = e; d.color = hexc(col)[:3]; d.shadow_soft_size = r; o = bpy.data.objects.new("pt", d); sc.collection.objects.link(o); o.location = loc; return o
def energy(o, ks):
    for f, v in ks: o.data.energy = v; o.data.keyframe_insert("energy", frame=f)
_fm = [0]
def firemat(seed, tint=None, em=1.1, speed=.055):
    """shader ateş: yükselen gürültü, keskin renk bantları"""
    m = bpy.data.materials.new("fire%d" % seed); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new("ShaderNode"+t); L = nt.links.new
    def mth(op, a, b=None, c=None):
        n = N("Math"); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    uv = N("UVMap"); s = N("SeparateXYZ"); L(uv.outputs[0], s.inputs[0]); u, v = s.outputs[0], s.outputs[1]; mp = N("Mapping"); L(uv.outputs[0], mp.inputs[0]); mp.inputs["Scale"].default_value = (2.1, 1.5, 1)
    for f in (F0, F1): mp.inputs["Location"].default_value = (seed*3.7, -speed*(f-F0)-seed, seed*1.3+.012*(f-F0)); mp.inputs["Location"].keyframe_insert("default_value", frame=f)
    n = N("TexNoise"); L(mp.outputs[0], n.inputs[0]); n.inputs["Scale"].default_value = 1.7; n.inputs["Detail"].default_value = 2.2; n.inputs["Distortion"].default_value = .35; nz = mth('SUBTRACT', n.outputs[0], .5)
    x = mth('ADD', mth('MULTIPLY', mth('SUBTRACT', u, .5), 2), mth('MULTIPLY', mth('MULTIPLY', nz, v), 1.5)); x2 = mth('MULTIPLY', mth('MULTIPLY', x, x), mth('ADD', mth('MULTIPLY', v, 5.5), 1.5))
    I = mth('ADD', mth('SUBTRACT', mth('SUBTRACT', 1.0, mth('MULTIPLY', v, .98)), x2), mth('MULTIPLY', nz, mth('ADD', mth('MULTIPLY', v, 1.5), .25))); I = mth('MULTIPLY', I, mth('MINIMUM', mth('MULTIPLY', v, 9), 1))
    r = N("ValToRGB"); cr = r.color_ramp; cols = tint or ("#e02800", "#ff6a00", "#ffae12", "#ffe45a"); cr.elements[0].position = .16; cr.elements[0].color = hexc(cols[0]); cr.elements[1].position = .25; cr.elements[1].color = hexc(cols[1])
    for p, c in ((.4, cols[2]), (.6, cols[3])): e = cr.elements.new(p); e.color = hexc(c)
    L(I, r.inputs[0]); em_ = N("Emission"); L(r.outputs[0], em_.inputs[0]); L(mth('ADD', mth('MULTIPLY', I, em), .85), em_.inputs[1]); tr = N("BsdfTransparent"); mx = N("MixShader"); al = N("MapRange"); al.inputs[1].default_value = .13; al.inputs[2].default_value = .19; L(I, al.inputs[0]); L(al.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(em_.outputs[0], mx.inputs[2]); o = N("OutputMaterial"); L(mx.outputs[0], o.inputs[0]); m.surface_render_method = 'BLENDED'; return m
def fire(par, loc, w=.55, h=1.1, k=3, tint=None, em=1.1):
    e = empty("fire", par, loc); e.keyframe_insert("location", frame=F0)
    for i in range(k):
        _fm[0] += 1; q = 1-.2*i; me = bpy.data.meshes.new(uq("fp")); x = w*q*.95; z = h*(1-.24*i); me.from_pydata([(-x, 0, -.12), (x, 0, -.12), (x, 0, z), (-x, 0, z)], [], [(0, 1, 2, 3)]); uvl = me.uv_layers.new(name="UVMap")
        for l, c in zip(uvl.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
        me.materials.append(firemat(_fm[0], tint, em)); o = bpy.data.objects.new(uq("fp"), me); sc.collection.objects.link(o); o.parent = e; o.location = ((i-1)*w*.2 if k > 1 else 0, .1-.09*i, 0); o.visible_shadow = False
    return e
def sparks(c, f0, f1, n=30, col="#ffa030", r=.3, up=.05, size=.014, em=9, life=26, seed=1, spread=.012):
    rn = random.Random(seed); m = mat(col, .5, emit=em)
    for i in range(n):
        s0 = int(rn.uniform(f0, max(f0+1, f1-6))); lf = int(life*rn.uniform(.6, 1.3)); a = rn.uniform(0, 6.28); q = r*rn.random(); p = (c[0]+q*math.cos(a), c[1]+q*math.sin(a)*.6, c[2]); vx, vy, vz = spread*rn.uniform(-1, 1), spread*rn.uniform(-1, .6), up*rn.uniform(.5, 1.4); ph = rn.uniform(0, 6)
        o = box("spk", (size, size, size*1.9), m, None, p, 0); o.visible_shadow = False; L = [(f, (p[0]+vx*(f-s0)+.05*math.sin(f*.35+ph), p[1]+vy*(f-s0), p[2]+vz*(f-s0))) for f in range(s0, s0+lf+1, 2)]
        for f, v in L: o.location = v; o.keyframe_insert("location", frame=f); t = (f-s0)/lf; o.scale = (max(.02, 1-t**2),)*3; o.keyframe_insert("scale", frame=f)
        show(o, s0, s0+lf)
def shower(c, f, n=26, col="#ffd070", v=.11, size=.022, em=10, life=26, seed=3, floor=.03):
    """patlayan lamba kıvılcımı: yerçekimiyle düşer, seker"""
    rn = random.Random(seed); m = mat(col, .5, emit=em)
    for i in range(n):
        a = rn.uniform(0, 6.28); s = v*rn.uniform(.25, 1); vz = v*rn.uniform(-.2, 1.1); o = box("shw", (size, size, size*2.4), m, None, c, 0); o.visible_shadow = False; z = c[2]; lf = int(life*rn.uniform(.6, 1.2))
        for t in range(lf+1):
            o.location = (c[0]+math.cos(a)*s*t, c[1]+math.sin(a)*s*t, z); o.keyframe_insert("location", frame=f+t); vz -= .0095; z += vz
            if z < floor: z = floor; vz = -vz*.4
        show(o, f, f+lf)
def zap(p0, p1, frames, col="#7fe8ff", r=.012, em=14, amp=.12, seed=5, n=7, th=1):
    rn = random.Random(seed); m = mat(col, .3, emit=em); p0, p1 = V(p0), V(p1)
    for f in frames:
        pts = [tuple(p0.lerp(p1, i/n)+(V((rn.uniform(-1, 1), rn.uniform(-.6, .6), rn.uniform(-1, 1)))*amp*math.sin(math.pi*i/n))) for i in range(n+1)]
        for a, b in zip(pts, pts[1:]):
            d = V(b)-V(a); o = capsule("zp", r, r*.8, d.length, m, None, a); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.visible_shadow = False; show(o, f, f+th)
def dust(lo, hi, n=40, col="#ffffff", size=.006, em=.9, seed=9, v=(.004, 0, .003)):
    rn = random.Random(seed); m = mat(col, .8, emit=em)
    for i in range(n):
        p = [rn.uniform(a, b) for a, b in zip(lo, hi)]; o = ball("dst", size*rn.uniform(.5, 1.4), m, None, p, 8); o.visible_shadow = False; ph = rn.uniform(0, 6); q = rn.uniform(.5, 1.5)
        for f in (F0, F1): o.location = [a+b*q*(f-F0)+.05*math.sin(ph) for a, b in zip(p, v)]; o.keyframe_insert("location", frame=f)
