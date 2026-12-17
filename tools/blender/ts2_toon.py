# 2D "kesme kağıt" karakterler (orijinal tasarım, JARVIS): düz renk, kalın siyah kontur, kameraya dönük.
# 3D sahnenin içine yerleşir. Pozlar, göz/ağız/kaş çeşitleri, yürüme, sese göre ağız hareketi.
import bpy, math, bmesh, wave, array
from mathutils import Vector

BLACK = (0.02, 0.02, 0.02)
H = 1.42  # kafa merkezi yüksekliği

def flat(name, rgb, strength=1.0):
    key = "TF_" + name
    m = bpy.data.materials.get(key)
    if m: return m
    m = bpy.data.materials.new(key); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*rgb, 1); e.inputs[1].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0])
    return m

def _col(rgb): return "%.2f_%.2f_%.2f" % tuple(rgb)

def _link(o): bpy.context.scene.collection.objects.link(o); return o

def _poly(name, verts2d, rgb, outline=0.03):
    def mk(nm, pts, mat):
        me = bpy.data.meshes.new(nm); bm = bmesh.new()
        vs = [bm.verts.new((x, y, 0)) for x, y in pts]; bm.faces.new(vs); bm.to_mesh(me); bm.free()
        o = _link(bpy.data.objects.new(nm, me)); me.materials.append(mat); return o
    o = mk(name, verts2d, flat(_col(rgb), rgb)); o.rotation_euler = (math.radians(90), 0, 0)
    if outline:
        cx = sum(p[0] for p in verts2d) / len(verts2d); cy = sum(p[1] for p in verts2d) / len(verts2d)
        big = []
        for x, y in verts2d:
            d = Vector((x - cx, y - cy)); L = d.length or 1
            big.append((x + d.x / L * outline, y + d.y / L * outline))
        ol = mk(name + "_ol", big, flat("black", BLACK)); ol.parent = o; ol.location = (0, 0, -0.004)
    return o

def _ellipse(name, r, rx=1.0, ry=1.0, rgb=(1, 1, 1), outline=0.035, seg=40):
    pts = [(math.cos(2 * math.pi * i / seg) * r * rx, math.sin(2 * math.pi * i / seg) * r * ry) for i in range(seg)]
    return _poly(name, pts, rgb, outline)

def _star(name, r, rgb=(1, 0.85, 0.1)):
    pts = []
    for i in range(10):
        a = math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    return _poly(name, pts, rgb, 0.018)

def _stroke(name, pts, width=0.035, rgb=BLACK):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = width; cu.bevel_resolution = 2; cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = (p[0], 0, p[1]); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = _link(bpy.data.objects.new(name, cu)); cu.materials.append(flat(_col(rgb), rgb))
    return o

def _vis(o, show, frame):
    for x in [o] + list(o.children_recursive):
        x.hide_render = not show; x.hide_viewport = not show
        x.keyframe_insert("hide_render", frame=frame); x.keyframe_insert("hide_viewport", frame=frame)

OUTFITS = {
    "soldier":  dict(shirt=(0.36, 0.42, 0.2), hat="helmet", hatc=(0.3, 0.36, 0.17), belt=(0.25, 0.18, 0.1)),
    "villager": dict(shirt=(0.62, 0.45, 0.28), hat="straw", hatc=(0.86, 0.72, 0.38), belt=(0.35, 0.22, 0.12)),
    "samurai":  dict(shirt=(0.72, 0.18, 0.15), hat="topknot", hatc=(0.08, 0.06, 0.05), belt=(0.9, 0.75, 0.3), stripes=True),
    "worker":   dict(shirt=(0.2, 0.38, 0.65), hat="hardhat", hatc=(0.98, 0.78, 0.1), belt=(0.3, 0.3, 0.3)),
    "citizen":  dict(shirt=(0.55, 0.2, 0.2), hat=None, hatc=None, belt=None),
}
SKINS = [(0.98, 0.86, 0.72), (0.86, 0.66, 0.48), (0.62, 0.43, 0.3), (0.42, 0.28, 0.19)]
HAIRS = [(0.12, 0.08, 0.05), (0.35, 0.2, 0.08), (0.08, 0.06, 0.05), (0.55, 0.38, 0.18)]
MOUTHS = {"smile": [(-0.13, 0.02), (0, -0.07), (0.13, 0.02)], "flat": [(-0.09, 0), (0.09, 0)], "frown": [(-0.11, -0.05), (0, 0.01), (0.11, -0.05)],
          "grin": [(-0.15, 0.04), (0, -0.09), (0.15, 0.04)]}

class Toon:
    ARM = {"down": ((0.31, 0.8), (0.38, 0.62)), "up": ((0.36, 1.18), (0.4, 1.45)), "point": ((0.38, 1.02), (0.6, 1.1)),
           "wave1": ((0.36, 1.1), (0.46, 1.38)), "wave2": ((0.4, 1.12), (0.3, 1.4)), "hold": ((0.3, 0.84), (0.34, 0.95)),
           "hips": ((0.36, 0.84), (0.2, 0.7)), "shrug": ((0.36, 0.9), (0.46, 1.02))}

    def __init__(self, name, loc, outfit="soldier", skin=0, hair=0, scale=1.0, cam=None):
        self.name = name; o = OUTFITS[outfit]
        skin = SKINS[skin] if isinstance(skin, int) else skin; hair = HAIRS[hair] if isinstance(hair, int) else hair
        self.root = _link(bpy.data.objects.new(name, None)); self.root.location = loc; self.root.scale = (scale,) * 3
        self.bb = _link(bpy.data.objects.new(name + "_bb", None)); self.bb.parent = self.root
        if cam:
            c = self.bb.constraints.new('DAMPED_TRACK'); c.target = cam; c.track_axis = 'TRACK_NEGATIVE_Y'
            c2 = self.bb.constraints.new('LIMIT_ROTATION'); c2.use_limit_x = True; c2.use_limit_y = True
        P = self.p = {}
        def add(key, obj, loc):
            obj.parent = self.bb; obj.location = loc; P[key] = obj; return obj
        add("legL", _stroke(name + "_legL", [(-0.08, 0.55), (-0.1, 0.27), (-0.12, 0.03)]), (0, 0.01, 0))
        add("legR", _stroke(name + "_legR", [(0.08, 0.55), (0.1, 0.27), (0.12, 0.03)]), (0, 0.01, 0))
        add("footL", _ellipse(name + "_footL", 0.07, 1.4, 0.65, BLACK, 0), (-0.15, 0.005, 0.03))
        add("footR", _ellipse(name + "_footR", 0.07, 1.4, 0.65, BLACK, 0), (0.15, 0.005, 0.03))
        add("body", _ellipse(name + "_body", 0.22, 1.0, 1.35, o["shirt"]), (0, 0, 0.78))
        if o.get("belt"):
            add("belt", _poly(name + "_belt", [(-0.215, -0.03), (0.215, -0.03), (0.2, 0.03), (-0.2, 0.03)], o["belt"], 0), (0, -0.006, 0.62))
        if o.get("stripes"):
            for i, z in enumerate((0.72, 0.82, 0.92)):
                add("str%d" % i, _stroke(name + "_str%d" % i, [(-0.19, z), (0.19, z)], 0.012), (0, -0.007, 0))
        add("armL", _stroke(name + "_armL", [(-0.17, 0.98), (-0.31, 0.8), (-0.38, 0.62)]), (0, -0.003, 0))
        add("armR", _stroke(name + "_armR", [(0.17, 0.98), (0.31, 0.8), (0.38, 0.62)]), (0, -0.003, 0))
        add("handL", _ellipse(name + "_handL", 0.05, 1, 1, skin, 0.022), (-0.38, -0.012, 0.62))
        add("handR", _ellipse(name + "_handR", 0.05, 1, 1, skin, 0.022), (0.38, -0.012, 0.62))
        add("head", _ellipse(name + "_head", 0.33, 1.0, 1.0, skin), (0, -0.02, H))
        add("hair", _ellipse(name + "_hair", 0.33, 1.02, 0.5, hair, 0), (0, -0.024, H + 0.2))
        hat = o.get("hat")
        if hat == "helmet":
            add("hat", _ellipse(name + "_hat", 0.3, 1.2, 0.42, o["hatc"]), (0, -0.03, H + 0.3))
        elif hat == "straw":
            add("hat", _poly(name + "_hat", [(-0.52, 0), (0.52, 0), (0.08, 0.26), (-0.08, 0.26)], o["hatc"]), (0, -0.03, H + 0.24))
        elif hat == "topknot":
            add("hat", _ellipse(name + "_hat", 0.09, 1.0, 0.8, o["hatc"]), (0, -0.026, H + 0.38))
            add("hat2", _stroke(name + "_hat2", [(-0.03, H + 0.32), (0.03, H + 0.32)], 0.03), (0, -0.027, 0))
        elif hat == "hardhat":
            add("hat", _poly(name + "_hat", [(-0.4, 0), (0.4, 0), (0.3, 0.08), (0.24, 0.26), (-0.24, 0.26), (-0.3, 0.08)], o["hatc"]), (0, -0.03, H + 0.18))
        for sd, x in (("L", -0.11), ("R", 0.11)):
            e = add("eye" + sd, _ellipse(name + "_eye" + sd, 0.05, 1, 1.25, BLACK, 0), (x, -0.032, H + 0.03))
            hl = _ellipse(name + "_hl" + sd, 0.016, 1, 1, (1, 1, 1), 0); hl.parent = e; hl.rotation_euler = (0, 0, 0); hl.location = (0.014, 0.02, 0.003)
            w = add("wide" + sd, _ellipse(name + "_wide" + sd, 0.085, 1, 1.15, (1, 1, 1), 0.02), (x * 1.1, -0.032, H + 0.04))
            pu = _ellipse(name + "_pupil" + sd, 0.032, 1, 1, BLACK, 0); pu.parent = w; pu.rotation_euler = (0, 0, 0); pu.location = (0, 0, 0.004)
            add("star" + sd, _star(name + "_star" + sd, 0.085), (x * 1.1, -0.034, H + 0.04))
            add("shut" + sd, _stroke(name + "_shut" + sd, [(x - 0.05, H + 0.02), (x, H + 0.0), (x + 0.05, H + 0.02)], 0.014), (0, -0.033, 0))
            add("brow" + sd, _stroke(name + "_brow" + sd, [(x - 0.06, H + 0.15), (x + 0.06, H + 0.165)], 0.017), (0, -0.034, 0))
        for k, pts in MOUTHS.items():
            add("m_" + k, _stroke(name + "_m_" + k, [(x, H + y - 0.14) for x, y in pts], 0.018), (0, -0.035, 0))
        add("m_open", _ellipse(name + "_m_open", 0.085, 1.1, 0.8, (0.45, 0.08, 0.08), 0.02), (0, -0.035, H - 0.15))
        add("m_O", _ellipse(name + "_m_O", 0.05, 0.9, 1.1, (0.45, 0.08, 0.08), 0.02), (0, -0.035, H - 0.15))
        self.eyes("dot", 1); self.mouth("smile", 1); self.brows("neutral", 1)

    def mouth(self, which, frame):
        for k in list(MOUTHS) + ["open", "O"]:
            _vis(self.p["m_" + k], k == which, frame)

    def eyes(self, which, frame):
        for sd in "LR":
            _vis(self.p["eye" + sd], which == "dot", frame); _vis(self.p["wide" + sd], which == "wide", frame)
            _vis(self.p["star" + sd], which == "star", frame); _vis(self.p["shut" + sd], which == "shut", frame)

    def brows(self, which, frame):
        shapes = {"neutral": (0.15, 0.165), "up": (0.21, 0.22), "angry": (0.11, 0.2), "sad": (0.2, 0.13)}
        a, b = shapes[which]
        for sd, x in (("L", -0.11), ("R", 0.11)):
            sp = self.p["brow" + sd].data.splines[0].bezier_points
            inner_x = x + (0.06 if sd == "L" else -0.06); outer_x = x + (-0.06 if sd == "L" else 0.06)
            ii, oo = (1, 0) if sd == "L" else (0, 1)
            sp[ii].co = (inner_x, 0, H + a); sp[oo].co = (outer_x, 0, H + b)
            for p in sp: p.keyframe_insert("co", frame=frame)

    def expr(self, name, frame):
        E = {"happy": ("dot", "smile", "neutral"), "shock": ("wide", "O", "up"), "greedy": ("star", "grin", "up"),
             "angry": ("dot", "frown", "angry"), "sad": ("dot", "frown", "sad"), "smug": ("shut", "smile", "neutral"),
             "neutral": ("dot", "flat", "neutral")}
        e, m, b = E[name]; self.eyes(e, frame); self.mouth(m, frame); self.brows(b, frame)

    def blink(self, f0, f1, every=80):
        f = f0 + 25
        while f < f1:
            for sd in "LR":
                e = self.p["eye" + sd]
                for ff, s in ((f, 1), (f + 2, 0.1), (f + 4, 1)):
                    e.scale = (1, s, 1); e.keyframe_insert("scale", frame=ff)
            f += every

    def talk_audio(self, wav_path, f_start, fps=30, rest="smile", open_thr=0.06):
        with wave.open(wav_path) as w:
            sr = w.getframerate(); n = w.getnframes(); data = array.array('h', w.readframes(n))
        step = int(sr * 2 / fps); state = None; f = f_start
        for i in range(0, len(data), step):
            chunk = data[i:i + step]
            rms = (sum(x * x for x in chunk) / max(1, len(chunk))) ** 0.5 / 32768
            s = "open" if rms > open_thr else ("O" if rms > open_thr * 0.5 else rest)
            if s != state: self.mouth(s, f); state = s
            f += 2
        self.mouth(rest, f + 1)
        return f

    def arm(self, side, pose, frame):
        sx = -1 if side == "L" else 1; (ex, ez), (hx, hz) = self.ARM[pose]
        sp = self.p["arm" + side].data.splines[0].bezier_points
        sp[1].co = (sx * ex, 0, ez); sp[2].co = (sx * hx, 0, hz)
        sp[1].keyframe_insert("co", frame=frame); sp[2].keyframe_insert("co", frame=frame)
        h = self.p["hand" + side]; h.location = (sx * hx, -0.012, hz); h.keyframe_insert("location", frame=frame)

    def arms(self, pose, frame): self.arm("L", pose, frame); self.arm("R", pose, frame)

    def wave(self, side, f0, f1, rate=6):
        f = f0; i = 0
        while f < f1:
            self.arm(side, "wave1" if i % 2 == 0 else "wave2", f); f += rate; i += 1
        self.arm(side, "down", f1 + 4)

    def _leg(self, side, knee, foot, frame):
        sp = self.p["leg" + side].data.splines[0].bezier_points
        sp[1].co = (knee[0], 0, knee[1]); sp[2].co = (foot[0], 0, foot[1])
        sp[1].keyframe_insert("co", frame=frame); sp[2].keyframe_insert("co", frame=frame)
        ft = self.p["foot" + side]; ft.location = (foot[0] + (-0.03 if side == "L" else 0.03), 0.005, foot[1]); ft.keyframe_insert("location", frame=frame)

    def walk(self, f0, f1, dx, dy=0, step=8):
        r = self.root; start = r.location.copy(); r.keyframe_insert("location", frame=f0)
        r.location = start + Vector((dx, dy, 0)); r.keyframe_insert("location", frame=f1)
        f = f0; i = 0
        while f <= f1:
            a = 1 if i % 2 == 0 else -1
            self._leg("L", (-0.1 + 0.08 * a, 0.3), (-0.12 + 0.16 * a, 0.03 + (0.06 if a > 0 else 0)), f)
            self._leg("R", (0.1 - 0.08 * a, 0.3), (0.12 - 0.16 * a, 0.03 + (0.06 if a < 0 else 0)), f)
            self.bb.location.z = 0.04 if i % 2 else 0.0; self.bb.keyframe_insert("location", index=2, frame=f)
            f += step; i += 1
        self._leg("L", (-0.1, 0.27), (-0.12, 0.03), f1 + 4); self._leg("R", (0.1, 0.27), (0.12, 0.03), f1 + 4)
        self.bb.location.z = 0; self.bb.keyframe_insert("location", index=2, frame=f1 + 4)

    def hop(self, frame, h=0.25):
        for f, z in ((frame, 0), (frame + 5, h), (frame + 10, 0)):
            self.bb.location.z = z; self.bb.keyframe_insert("location", index=2, frame=f)

    def idle(self, f0, f1, period=40):
        f = f0; i = 0
        while f < f1:
            self.bb.scale = (1, 1, 1.0 if i % 2 == 0 else 1.015); self.bb.keyframe_insert("scale", frame=f); f += period // 2; i += 1

def campfire(loc=(0, 0, 0), frames=400):
    import random
    rr = random.Random(7)
    def lowcone(nm, r, d, z, rgb, emit=None, seg=7):
        me = bpy.data.meshes.new(nm); bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=0.0, depth=d); bm.to_mesh(me); bm.free()
        o = _link(bpy.data.objects.new(nm, me)); o.location = (loc[0], loc[1], loc[2] + z + d / 2)
        mt = bpy.data.materials.new(nm); mt.use_nodes = True; p = mt.node_tree.nodes["Principled BSDF"]
        p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = 0.9
        if emit: p.inputs["Emission Color"].default_value = (*emit, 1); p.inputs["Emission Strength"].default_value = 6
        me.materials.append(mt); return o
    for i in range(5):
        a = i * 2 * math.pi / 5
        lg = lowcone("log%d" % i, 0.07, 0.6, 0, (0.25, 0.14, 0.06), seg=6); lg.rotation_euler = (math.radians(70), 0, a)
        lg.location.x += math.cos(a) * 0.15; lg.location.y += math.sin(a) * 0.15
    fl = lowcone("flame", 0.25, 0.7, 0.05, (1, 0.45, 0.05), emit=(1, 0.45, 0.05)); fl2 = lowcone("flame2", 0.14, 0.5, 0.1, (1, 0.85, 0.2), emit=(1, 0.8, 0.2))
    for f in range(1, frames, 4):
        s = 0.85 + rr.random() * 0.3; fl.scale = (1, 1, s); fl.keyframe_insert("scale", frame=f); fl2.scale = (1, 1, s * 1.1); fl2.keyframe_insert("scale", frame=f)
    lt = _link(bpy.data.objects.new("FireLight", bpy.data.lights.new("FireLight", "POINT"))); lt.location = (loc[0], loc[1], loc[2] + 0.6)
    lt.data.color = (1, 0.55, 0.2); lt.data.shadow_soft_size = 0.3
    for f in range(1, frames, 3):
        lt.data.energy = 900 + rr.random() * 500; lt.data.keyframe_insert("energy", frame=f)
    return fl

# =================== AKICILIK (Ricks ölçümüne göre) ===================
# Ricks ölçümü: ortalama hareket ~16, durgun kare %3, en uzun durgun an 0.8 sn, ~2 sn'de bir kesme.
def _fcurves(idblock):
    ad = idblock.animation_data
    if not ad or not ad.action: return []
    try: return [fc for l in ad.action.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    except Exception: return list(ad.action.fcurves)

def _wave_mod(obj, path, index, amp, period_frames, phase=0.0, offset=0.0):
    """Anahtar kare olmadan sürekli sinüs hareketi (FModifier)."""
    obj.keyframe_insert(path, index=index, frame=1)
    fc = next(f for f in _fcurves(obj) if f.data_path == path and f.array_index == index)
    m = fc.modifiers.new('FNGENERATOR'); m.function_type = 'SIN'; m.amplitude = amp
    m.phase_multiplier = 2 * math.pi / period_frames; m.phase_offset = phase; m.value_offset = offset; m.use_additive = True
    return m

def alive(t, seed=0):
    """Karakter hiç donmasın: gövde sallanır, nefes alır, kafa hafif oynar."""
    import random
    r = random.Random(seed or hash(t.name) & 0xffff)
    _wave_mod(t.root, "rotation_euler", 1, 0.045, r.randint(44, 60), r.random() * 6)
    _wave_mod(t.bb, "scale", 2, 0.018, r.randint(36, 48), r.random() * 6)
    _wave_mod(t.p["head"], "location", 0, 0.012, r.randint(50, 70), r.random() * 6)
    _wave_mod(t.p["head"], "rotation_euler", 1, 0.06, r.randint(55, 75), r.random() * 6)

def idle_arms(t, f0, f1, every=18):
    """Kollar boşta bile salınsın (iki hafif farklı 'aşağı' pozu arasında)."""
    import random
    r = random.Random(hash(t.name) & 0xfff); f = f0; i = 0
    while f < f1:
        for side, sx in (("L", -1), ("R", 1)):
            sp = t.p["arm" + side].data.splines[0].bezier_points; h = t.p["hand" + side]
            k = 0.03 * (1 if (i + (side == "R")) % 2 else -1)
            sp[1].co = (sx * (0.31 + k), 0, 0.8 + k); sp[2].co = (sx * (0.38 + k * 1.6), 0, 0.62 + abs(k))
            sp[1].keyframe_insert("co", frame=f); sp[2].keyframe_insert("co", frame=f)
            h.location = (sx * (0.38 + k * 1.6), -0.012, 0.62 + abs(k)); h.keyframe_insert("location", frame=f)
        f += every + r.randint(-3, 3); i += 1

def pop(t, frame, s=1.14):
    """İfade değişince kafa 'pıt' diye büyüyüp oturur (squash & stretch)."""
    hd = t.p["head"]
    for ff, k in ((frame - 1, 1.0), (frame + 3, s), (frame + 8, 0.97), (frame + 12, 1.0)):
        hd.scale = (k, 1 / k ** 0.5 if k > 1 else 1, 1); hd.keyframe_insert("scale", frame=ff)

def smooth(objs):
    """Tüm anahtarlara yumuşak geçiş; poz değişimlerine hafif 'fazla gidip geri gelme' (overshoot)."""
    for o in objs:
        targets = [o] + ([o.data] if o.type == 'CURVE' else [])
        for idb in targets:
            for fc in _fcurves(idb):
                if fc.data_path.startswith(("hide_", )): 
                    for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
                    continue
                for k in fc.keyframe_points:
                    if ".co" in fc.data_path or fc.data_path.endswith("co"):
                        k.interpolation = 'BACK'; k.easing = 'EASE_OUT'; k.back = 1.2
                    else:
                        k.interpolation = 'BEZIER'

def camera_shots(cam, shots, shake=0.012):
    """shots: [(f0, f1, (pos0), (pos1), (hedef0), (hedef1)), ...]. Her çekim hareketli, ease-in-out; üstüne el kamerası titreşimi."""
    for f0, f1, p0, p1, t0, t1 in shots:
        for f, p, tg in ((f0, p0, t0), (f1, p1, t1)):
            cam.location = p; cam.rotation_euler = (Vector(tg) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
            cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    for fc in _fcurves(cam):
        pts = fc.keyframe_points
        for i, k in enumerate(pts):
            # SINE ease: tutamaçsız yumuşak geçiş; kesmenin öbür tarafındaki çekim eğriyi bozmaz
            k.interpolation = 'SINE'; k.easing = 'EASE_IN_OUT'
            # kesme: bir çekimin son karesi ile sonrakinin ilk karesi arası anında geçsin
            if i + 1 < len(pts) and pts[i + 1].co.x - k.co.x <= 1.01: k.interpolation = 'CONSTANT'
        if fc.data_path == "rotation_euler" and shake:
            n = fc.modifiers.new('NOISE'); n.scale = 22; n.strength = shake; n.phase = fc.array_index * 7.3

def motion_settings(sc):
    try:
        sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.5
        sc.render.motion_blur_position = 'START'  # CENTER kesme karesinde önceki çekimi bulaştırıyor
    except Exception: pass

# =================== ELDE TUTULAN EŞYALAR ===================
def prop(kind, name):
    """2D eşyalar (kontur + düz renk). Elin merkezine göre çizilir."""
    if kind == "torch":
        o = _poly(name, [(-0.025, -0.25), (0.025, -0.25), (0.03, 0.12), (-0.03, 0.12)], (0.45, 0.28, 0.12), 0.02)
        f = _poly(name + "_f", [(-0.07, 0.12), (0.07, 0.12), (0.03, 0.26), (0, 0.36), (-0.04, 0.24)], (1, 0.55, 0.1), 0.02); f.parent = o; f.rotation_euler = (0, 0, 0); f.location = (0, 0, 0.002)
        return o
    if kind == "bag":
        o = _ellipse(name, 0.1, 1.0, 0.95, (0.72, 0.55, 0.3), 0.022)
        k = _ellipse(name + "_k", 0.03, 1.4, 0.6, (0.45, 0.3, 0.15), 0.015); k.parent = o; k.rotation_euler = (0, 0, 0); k.location = (0, 0.1, 0.002)
        return o
    if kind == "paper":
        o = _poly(name, [(-0.09, -0.12), (0.09, -0.12), (0.09, 0.12), (-0.09, 0.12)], (0.97, 0.95, 0.86), 0.018)
        for i, y in enumerate((0.06, 0.02, -0.02, -0.06)):
            l = _poly(name + "_l%d" % i, [(-0.06, y - 0.006), (0.06, y - 0.006), (0.06, y + 0.006), (-0.06, y + 0.006)], (0.3, 0.3, 0.3), 0); l.parent = o; l.rotation_euler = (0, 0, 0); l.location = (0, 0, 0.002)
        return o
    if kind == "coin":
        return _ellipse(name, 0.06, 1, 1, (1, 0.8, 0.15), 0.018)
    if kind == "radio":
        o = _poly(name, [(-0.05, -0.1), (0.05, -0.1), (0.05, 0.1), (-0.05, 0.1)], (0.15, 0.17, 0.12), 0.018)
        a = _stroke(name + "_a", [(0.03, 0.1), (0.05, 0.28)], 0.008); a.parent = o; a.rotation_euler = (math.radians(-90), 0, 0)
        return o

def hold(t, side, kind, f_on=1, f_off=None):
    """Eşyayı karakterin eline bağlar (el nereye giderse eşya da oraya)."""
    p = prop(kind, t.name + "_" + kind + side); h = t.p["hand" + side]
    p.parent = h; p.rotation_euler = (0, 0, 0); p.location = (0, 0.08 if kind == "torch" else 0.02, -0.003)
    if f_on > 1: _vis(p, False, 1); _vis(p, True, f_on)
    if f_off: _vis(p, False, f_off)
    return p
