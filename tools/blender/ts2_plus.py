# TS2 ek kütüphane: sis, temas gölgesi, konuşan ağız, sık göz kırpma, alan derinliği, yumuşak yazı girişi.
# Kullanım: ts2_story.py exec edildikten sonra exec et. (shake <= 0.015, hareket nesnelerden gelir)
def amp_shots(SH, minmove=0.9, k=1.3):
    out = []
    for f0, f1, p0, p1, t0, t1 in SH:
        P0, P1, T0 = Vector(p0), Vector(p1), Vector(t0); d = (P1 - P0) * k
        if d.length < minmove: d = d + (T0 - P0).normalized() * (minmove - d.length)
        out.append((f0, f1, tuple(P0), tuple(P0 + d), t0, t1))
    return out
def show(o, f0, f1=None, s=1.0, d=7):
    """Yumuşak giriş: zıplama yok, büyüyüp durur."""
    for ff, k in ((f0 - 1, 0.001), (f0 + d, s)):
        o.scale = (k, k, k); o.keyframe_insert("scale", frame=int(ff))
    if f1:
        for ff, k in ((f1 - 1, s), (f1 + 4, 0.001)):
            o.scale = (k, k, k); o.keyframe_insert("scale", frame=int(ff))
    return o
def stext(name, body, f0, f1, size=0.3, rgb=(1, 0.85, 0.2), y=1.05):
    o = T(name, body, (0, 0, 0), size, rgb); o.parent = cam; o.location = (0, y, -3.0); o.rotation_euler = (0, 0, 0)
    w_ = max(len(l) for l in body.split("\n")) * size * 0.66
    return show(o, f0, f1, min(1.0, 1.5 / max(w_, 1e-3)))
def _lin(idb):
    for fc in _fcurves(idb):
        for k in fc.keyframe_points: k.interpolation = 'LINEAR'
def fogmat(name, rgb, alpha, scale=0.35, drift=0.06, thin=0.45):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.clear(); L = nt.links
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    out = N.new('ShaderNodeOutputMaterial'); mix = N.new('ShaderNodeMixShader'); tr = N.new('ShaderNodeBsdfTransparent'); em = N.new('ShaderNodeEmission')
    em.inputs[0].default_value = (*[max(0, x) ** 2.2 for x in rgb], 1)
    g = N.new('ShaderNodeNewGeometry'); mp = N.new('ShaderNodeMapping'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = scale; nz.inputs['Detail'].default_value = 3
    rp = N.new('ShaderNodeMapRange'); rp.inputs[1].default_value = 0.35; rp.inputs[2].default_value = 0.65; rp.inputs[3].default_value = thin
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.name = "ALPHA"; mu.inputs[1].default_value = alpha
    L.new(g.outputs['Position'], mp.inputs[0]); L.new(mp.outputs[0], nz.inputs[0]); L.new(nz.outputs[0], rp.inputs[0]); L.new(rp.outputs[0], mu.inputs[0])
    L.new(mu.outputs[0], mix.inputs[0]); L.new(tr.outputs[0], mix.inputs[1]); L.new(em.outputs[0], mix.inputs[2]); L.new(mix.outputs[0], out.inputs[0])
    lo = mp.inputs['Location']
    for f, v in ((1, 0), (END, drift * END)):
        lo.default_value = (v, 0, v * 0.25); lo.keyframe_insert("default_value", frame=f)
    return m
def fog(name, X, y, z=2.5, w=40, h=12, rgb=(0.9, 0.93, 0.96), alpha=0.6, drift=0.06, scale=0.35, thin=0.45, akeys=None):
    o = _poly(name, [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)], rgb, 0); o.location = (X, y, z)
    m = fogmat(name + "_m", rgb, alpha, scale, drift, thin); o.data.materials.clear(); o.data.materials.append(m)
    if akeys:
        s_ = m.node_tree.nodes["ALPHA"].inputs[1]
        for f, v in akeys: s_.default_value = v; s_.keyframe_insert("default_value", frame=f)
    _lin(m.node_tree); return o
def wisps(name, X, y0, y1, n, seed, z0=0.3, z1=2.6, rgb=(0.97, 0.98, 1), speed=0.03, w=14):
    """Kameranın önünden akan sis tutamları (hareketin ana kaynağı)."""
    r = random.Random(seed)
    for i in range(n):
        o = C(f"{name}{i}", r.uniform(0.35, 0.8), rgb, (X + r.uniform(-w/2, w/2), r.uniform(y0, y1), r.uniform(z0, z1)), r.uniform(1.8, 3.2), r.uniform(0.35, 0.6), 0)
        m = bpy.data.materials.get(name + "_wm")
        if not m:
            m = bpy.data.materials.new(name + "_wm"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
            try: m.surface_render_method = 'BLENDED'
            except Exception: pass
            ou = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = 0.42
            e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (*rgb, 1)
            nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); nt.links.new(e.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], ou.inputs[0])
        o.data.materials.clear(); o.data.materials.append(m)
        _wave_mod(o, "location", 0, r.uniform(1.0, 2.2), r.randint(70, 130), r.random() * 6); _wave_mod(o, "location", 2, 0.15, r.randint(40, 70), r.random() * 6)
def shadow(t, k=1.0):
    s_ = _ellipse(t.name + "_shd", 0.3 * k, 1.25, 0.4, (0.16, 0.24, 0.2), 0); s_.parent = t.root; s_.location = (0, 0.02, 0.012); s_.rotation_euler = (0, 0, 0); return s_
def talk(t, f0, f1, rest="flat", every=4):
    i = 0
    for f in range(f0, f1, every): t.mouth(("open", "O", "open", "flat")[i % 4], f); i += 1
    t.mouth(rest, f1)
def laugh(t, f0, f1, every=9):
    i = 0
    for f in range(f0, f1, every): t.mouth("open" if i % 2 == 0 else "grin", f); t.hop(f, 0.09); i += 1
def fastblink(t, f0, f1, seed=0):
    r = random.Random(t.name + str(seed)); f = f0 + 10
    while f < f1:
        for sd in "LR":
            e = t.p["eye" + sd]
            for ff, s_ in ((f, 1), (f + 2, 0.1), (f + 4, 1)): e.scale = (1, s_, 1); e.keyframe_insert("scale", frame=ff)
        f += r.randint(28, 60)
def dof(shots):
    """shots: [(f0, f1, odak_mesafesi | None)]. None = net."""
    cd_ = cam.data; cd_.dof.use_dof = True
    for f0, f1, d in shots:
        cd_.dof.focus_distance = d or 5; cd_.dof.aperture_fstop = 0.12 if d else 64
        for f in (f0, f1): cd_.dof.keyframe_insert("focus_distance", frame=f); cd_.dof.keyframe_insert("aperture_fstop", frame=f)
    for fc in _fcurves(cd_):
        for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
def cross(name, loc, f, s=0.5, f1=None):
    g = EM(name, loc)
    for k in (-1, 1): S(f"{name}{k}", [(-s, -s * k), (s, s * k)], 0.13, (0.95, 0.15, 0.15), (0, 0, 0), g)
    return show(g, f, f1, 1.0, 5)
def split_shots(SH, maxlen=44):
    out = []; side = 1
    for f0, f1, p0, p1, t0, t1 in SH:
        if f1 - f0 + 1 > maxlen * 1.5:
            m = (f0 + f1) // 2
            P0, P1, T0, T1 = Vector(p0), Vector(p1), Vector(t0), Vector(t1)
            PM, TM = (P0 + P1) / 2, (T0 + T1) / 2
            out.append((f0, m, tuple(P0), tuple(PM), tuple(T0), tuple(TM)))
            Q0 = T1 + (PM - T1) * 0.62 + Vector((0.9 * side, 0, 0.12)); Q1 = T1 + (PM - T1) * 0.5 + Vector((0.5 * side, 0, 0.18))
            out.append((m + 1, f1, tuple(Q0), tuple(Q1), tuple(TM), tuple(T1))); side = -side
        else:
            out.append((f0, f1, p0, p1, t0, t1))
    return out

# ==================== TS2+ KARAKTER v2 (kendi tasarımımız): degrade gölge, kulak, burun, yanak, saç parlaması, kıyafet detayı ====================
def _g(c): return tuple(max(0.0, x) ** 2.2 for x in c)
def flat(name, rgb, strength=1.0):          # renkler artık sRGB gibi yorumlanır → canlı, soluk değil
    key = "TV_" + name; m = bpy.data.materials.get(key)
    if m: return m
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*_g(rgb), 1); e.inputs[1].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0]); return m
def shade_mat(rgb, k=0.66, tint=(0.92, 0.9, 1.08)):
    """Sol üst aydınlık → sağ alt serin gölge."""
    key = "TG_" + _col(rgb) + f"_{k}"; m = bpy.data.materials.get(key)
    if m: return m
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.clear(); L = nt.links
    tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sp.inputs[0])
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = -0.55; L.new(sp.outputs[0], a.inputs[0])
    b = N.new('ShaderNodeMath'); b.operation = 'MULTIPLY'; b.inputs[1].default_value = 0.75; L.new(sp.outputs[1], b.inputs[0]); L.new(b.outputs[0], a.inputs[2])
    rp = N.new('ShaderNodeValToRGB'); r_ = rp.color_ramp; c = _g(rgb)
    r_.elements[0].position = 0.0; r_.elements[0].color = (*[min(1, x * k * t_) for x, t_ in zip(c, tint)], 1)
    r_.elements[1].position = 0.62; r_.elements[1].color = (*[min(1, x * 1.12 + 0.015) for x in c], 1)
    md = r_.elements.new(0.24); md.color = (*c, 1)
    L.new(a.outputs[0], rp.inputs[0]); a.use_clamp = True
    e = N.new('ShaderNodeEmission'); L.new(rp.outputs[0], e.inputs[0]); o = N.new('ShaderNodeOutputMaterial'); L.new(e.outputs[0], o.inputs[0]); return m
def reshade(o, rgb, k=0.66): o.data.materials[0] = shade_mat(rgb, k)
def _handles(sp, frame=None):
    P = sp.bezier_points; n = len(P); c = [p.co.copy() for p in P]
    for i, p in enumerate(P):
        t_ = (c[min(n - 1, i + 1)] - c[max(0, i - 1)]) / (6 if 0 < i < n - 1 else 3)
        p.handle_left_type = p.handle_right_type = 'FREE'; p.handle_left = c[i] - t_; p.handle_right = c[i] + t_
        if frame: p.keyframe_insert("handle_left", frame=frame); p.keyframe_insert("handle_right", frame=frame)
_arm0, _leg0 = Toon.arm, Toon._leg
def _arm1(self, side, pose, frame): _arm0(self, side, pose, frame); _handles(self.p["arm" + side].data.splines[0], frame)
def _leg1(self, side, knee, foot, frame): _leg0(self, side, knee, foot, frame); _handles(self.p["leg" + side].data.splines[0], frame)
def _walk1(self, f0, f1, dx, dy=0, step=8):
    r = self.root; start = r.location.copy(); r.keyframe_insert("location", frame=f0)
    r.location = start + Vector((dx, dy, 0)); r.keyframe_insert("location", frame=f1)
    d = 1 if dx >= 0 else -1; side = abs(dx) > abs(dy); f = f0; i = 0
    if f0 > 6 and not getattr(self, "_walked", False): self._leg("L", (-0.1, 0.27), (-0.12, 0.03), f0 - 4); self._leg("R", (0.1, 0.27), (0.12, 0.03), f0 - 4)   # yürüyüşten önce düz dur
    self._walked = True
    while f <= f1:
        a = 1 if i % 2 == 0 else -1
        for sd, sx, s_ in (("L", -1, a), ("R", 1, -a)):
            up = 0.1 if s_ > 0 else 0.0; sw = (0.13 if side else 0.02) * s_ * d
            self._leg(sd, (sx * 0.09 + sw * 0.8 + 0.03 * d * (up > 0), 0.3 + up * 0.5), (sx * 0.11 + sw, 0.03 + up), f)
        self.bb.location.z = 0.05 if i % 2 else 0.0; self.bb.keyframe_insert("location", index=2, frame=f); f += step; i += 1
    self._leg("L", (-0.1, 0.27), (-0.12, 0.03), f1 + 4); self._leg("R", (0.1, 0.27), (0.12, 0.03), f1 + 4)
    self.bb.location.z = 0; self.bb.keyframe_insert("location", index=2, frame=f1 + 4)
Toon.arm, Toon._leg, Toon.walk = _arm1, _leg1, _walk1
def _bb(t, o, loc): o.parent = t.bb; o.location = loc; return o
def _mix(a, b, k): return tuple(x * (1 - k) + y * k for x, y in zip(a, b))
def glam(t, shirt, skin, hair, kit=None):
    n = t.name
    reshade(t.p["body"], shirt, 0.55); reshade(t.p["head"], skin, 0.74); reshade(t.p["hair"], hair, 0.5)
    for sd in "LR": reshade(t.p["hand" + sd], skin, 0.8)
    for sx in (-1, 1):
        reshade(_bb(t, _ellipse(f"{n}_ear{sx}", 0.075, 0.85, 1.15, skin, 0.03), (sx * 0.335, -0.004, H - 0.02)), _mix(skin, (0.9, 0.5, 0.4), 0.25))
        _bb(t, _ellipse(f"{n}_chk{sx}", 0.055, 1.25, 0.8, _mix(skin, (1, 0.35, 0.35), 0.38), 0), (sx * 0.2, -0.029, H - 0.075))
    _bb(t, _ellipse(n + "_nose", 0.032, 1.15, 0.85, _mix(skin, (0.75, 0.3, 0.2), 0.4), 0), (0, -0.033, H - 0.035))
    _bb(t, _stroke(n + "_shine", [(-0.2, 0.0), (-0.12, 0.05), (-0.03, 0.065)], 0.016, _mix(hair, (1, 1, 1), 0.35)), (0, -0.0285, H + 0.255))
    dk = _mix(shirt, (0.05, 0.03, 0.12), 0.45)
    if kit == "foot":      # forma: beyaz yaka + kol şeridi + şort
        _bb(t, _poly(n + "_vn", [(-0.1, 0), (0.1, 0), (0, -0.1)], (0.97, 0.97, 0.95), 0.012), (0, -0.012, 1.045))
        for x in (-0.115, 0.115): _bb(t, _stroke(f"{n}_ln{x}", [(x, 0.62), (x * 1.1, 0.78), (x * 0.85, 0.97)], 0.012, _mix(shirt, (1, 1, 1), 0.75)), (0, -0.008, 0))
        sh_ = _bb(t, _poly(n + "_shr", [(-0.2, 0.62), (0.2, 0.62), (0.215, 0.42), (0.03, 0.42), (0, 0.5), (-0.03, 0.42), (-0.215, 0.42)], (0.96, 0.96, 0.97), 0.028), (0, -0.006, 0)); reshade(sh_, (0.96, 0.96, 0.97), 0.72)
    elif kit == "coat":    # ceket: yaka, kravat, düğme, mendil
        _bb(t, _poly(n + "_shv", [(-0.1, 0), (0.1, 0), (0, -0.2)], (0.98, 0.97, 0.94), 0.012), (0, -0.010, 1.05))
        _bb(t, _poly(n + "_tie", [(-0.028, 0), (0.028, 0), (0.035, -0.17), (0, -0.21), (-0.035, -0.17)], (0.72, 0.15, 0.18), 0.008), (0, -0.013, 1.03))
        for sx in (-1, 1): _bb(t, _poly(f"{n}_lap{sx}", [(sx * 0.1, 0), (sx * 0.16, -0.05), (sx * 0.02, -0.24), (0, -0.21)], dk, 0.01), (0, -0.012, 1.05))
        for z in (0.74, 0.64): _bb(t, _ellipse(f"{n}_bt{z}", 0.018, 1, 1, (0.92, 0.75, 0.3), 0.007), (0, -0.012, z))
        _bb(t, _poly(n + "_pk", [(-0.035, 0), (0.035, 0), (0.02, 0.035), (0, 0.015), (-0.02, 0.035)], (1, 1, 1), 0.006), (0.115, -0.012, 0.86))
    elif kit == "knit":    # kaleci kazağı: örgü yaka + bilek + sırt çizgisi
        _bb(t, _ellipse(n + "_rol", 0.13, 1.0, 0.36, shirt, 0.022), (0, -0.014, 1.06))
        for i, z in enumerate((0.64, 0.72, 0.8, 0.88)): _bb(t, _stroke(f"{n}_kn{i}", [(-0.17, z), (-0.06, z - 0.018), (0.06, z), (0.17, z - 0.018)], 0.009, _mix(shirt, (0.5, 0.25, 0.05), 0.4)), (0, -0.008, 0))
        sh_ = _bb(t, _poly(n + "_shr", [(-0.2, 0.6), (0.2, 0.6), (0.215, 0.4), (0.03, 0.4), (0, 0.48), (-0.03, 0.4), (-0.215, 0.4)], (0.96, 0.96, 0.97), 0.028), (0, -0.006, 0)); reshade(sh_, (0.96, 0.96, 0.97), 0.72)
    return t
SKINS[:] = [(1.0, 0.89, 0.8), (0.95, 0.78, 0.64), (0.74, 0.54, 0.42), (0.52, 0.37, 0.28)]
HAIRS[:] = [(0.26, 0.17, 0.13), (0.5, 0.31, 0.17), (0.17, 0.15, 0.19), (0.85, 0.65, 0.33)]
def V2(name, loc, outfit, kit=None, hat=None, skin=0, hair=0, **kw):
    t = T2(name, loc, outfit, hat=hat, skin=skin, hair=hair, **kw)
    glam(t, OUTFITS[outfit]["shirt"], SKINS[skin] if isinstance(skin, int) else skin, HAIRS[hair] if isinstance(hair, int) else hair, kit)
    shadow(t); fastblink(t, 1, END); return t
def softmat(name, rgb, alpha):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; N.clear(); L = nt.links
    try: m.surface_render_method = 'BLENDED'
    except Exception: pass
    tc = N.new('ShaderNodeTexCoord'); vm = N.new('ShaderNodeVectorMath'); vm.operation = 'DISTANCE'; L.new(tc.outputs['UV'], vm.inputs[0]); vm.inputs[1].default_value = (0.5, 0.5, 0)
    rp = N.new('ShaderNodeMapRange'); rp.interpolation_type = 'SMOOTHSTEP'; rp.inputs[1].default_value = 0.05; rp.inputs[2].default_value = 0.5; rp.inputs[3].default_value = alpha; rp.inputs[4].default_value = 0.0; L.new(vm.outputs['Value'], rp.inputs[0])
    mx = N.new('ShaderNodeMixShader'); e = N.new('ShaderNodeEmission'); e.inputs[0].default_value = (*_g(rgb), 1); ou = N.new('ShaderNodeOutputMaterial')
    L.new(rp.outputs[0], mx.inputs[0]); L.new(N.new('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], ou.inputs[0]); return m
def soft(name, w_, h_, rgb, alpha, loc, parent=None):
    """Kenarı yumuşak leke (sis, buhar, ışık halesi)."""
    me = bpy.data.meshes.new(name); me.from_pydata([(-w_/2, 0, -h_/2), (w_/2, 0, -h_/2), (w_/2, 0, h_/2), (-w_/2, 0, h_/2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new(name="UVMap")
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc; o.parent = parent
    me.materials.append(softmat(f"SF_{_col(rgb)}_{alpha}", rgb, alpha)); return o
def wisps(name, X, y0, y1, n, seed, z0=0.2, z1=2.6, rgb=(0.93, 0.95, 0.98), alpha=0.55, w=12, **kw):
    r = random.Random(seed)
    for i in range(n):
        o = soft(f"{name}{i}", r.uniform(2.4, 5.0), r.uniform(0.7, 1.5), rgb, alpha, (X + r.uniform(-w/2, w/2), r.uniform(y0, y1), r.uniform(z0, z1)))
        _wave_mod(o, "location", 0, r.uniform(1.2, 2.4), r.randint(60, 110), r.random() * 6); _wave_mod(o, "location", 2, 0.18, r.randint(40, 70), r.random() * 6)
def stext(name, body, f0, f1, size=0.3, rgb=(1, 0.82, 0.12), y=0.35):
    o = T(name, body, (0, 0, 0), size, rgb); o.parent = cam; o.location = (0, y, -1.0); o.rotation_euler = (0, 0, 0)
    w_ = max(len(l) for l in body.split("\n")) * size * 0.66
    return show(o, f0, f1, min(1.0, 1.5 / max(w_, 1e-3)) / 3)
_fin0 = finalize
def finalize(SHOTS, path, shake=0.012):
    _fin0(SHOTS, path, shake)
    for t in ALL_TOONS:
        for k_ in ("armL", "armR", "legL", "legR"):
            for fc in _fcurves(t.p[k_].data):
                for k in fc.keyframe_points: k.interpolation = 'BEZIER'
        for sd in "LR":
            pass
    bpy.ops.wm.save_as_mainfile(filepath=path)
def motes(name, cx, cz, w, h, n, seed, rgb=(1, 1, 0.92), y0=-1.2, y1=1.4):
    r = random.Random(seed)
    for i in range(n):
        m = C(f"{name}{i}", r.uniform(0.02, 0.045), rgb, (cx + r.uniform(-w / 2, w / 2), r.uniform(y0, y1), cz + r.uniform(-h / 2, h / 2)), ol=0)
        _wave_mod(m, "location", 0, r.uniform(0.2, 0.4), r.randint(30, 60), r.random() * 6)
        _wave_mod(m, "location", 2, r.uniform(0.2, 0.4), r.randint(40, 70), r.random() * 6)
def cull(SHOTS, step=60):
    """Ekranda olmayan sahneleri render'dan gizle. X'leri step katı olan sahneler için; finalize'dan sonra çağır."""
    segs = {}
    for s_ in sorted(SHOTS):
        L = segs.setdefault(round(s_[4][0] / step), [])
        if L and s_[0] <= L[-1][1] + 2: L[-1][1] = max(L[-1][1], s_[1])     # bitişik çekimler tek aralık
        else: L.append([s_[0], s_[1]])
    sc.frame_set(1); bpy.context.view_layer.update(); n = 0
    for o in list(bpy.data.objects):
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        p = o
        while p.parent: p = p.parent
        if p == cam or p.type == 'CAMERA': continue
        ad = o.animation_data
        if ad and ad.action and any(fc.data_path == "hide_render" for fc in _fcurves(o)): continue
        if p == o: x = sum((o.matrix_world @ Vector(c)).x for c in o.bound_box) / 8     # zemin gibi orijini 0'da olanlar
        else: x = p.location.x
        k = round(x / step)
        if k not in segs: continue
        ks = {0: True}
        for a, b in segs[k]: ks[b + 1] = True
        for a, b in segs[k]: ks[max(1, a - 1)] = False
        for f in sorted(ks): o.hide_render = ks[f]; o.keyframe_insert("hide_render", frame=f)
        n += 1
    return n
