# 2D "kesme kağıt" (cutout) karakterler: düz renk, kalın siyah kontur, kameraya dönük. Orijinal tasarım (JARVIS).
import bpy, math, bmesh
from mathutils import Vector

def flat(name, rgb):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*rgb, 1); e.inputs[1].default_value = 1.0
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(e.outputs[0], o.inputs[0])
    return m

BLACK = (0.02, 0.02, 0.02)

def _disc(name, r, rx=1.0, ry=1.0, rgb=(1, 1, 1), z=0.0, outline=0.035, seg=48):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=seg, radius=r); bm.to_mesh(me); bm.free()
    for v in me.vertices: v.co.x *= rx; v.co.y *= ry
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(flat("TF_" + name.split("_")[-1] + str(rgb), rgb))
    o.rotation_euler = (math.radians(90), 0, 0); o.location.y = -z
    if outline:
        me2 = bpy.data.meshes.new(name + "_ol"); bm = bmesh.new()
        bmesh.ops.create_circle(bm, cap_ends=True, segments=seg, radius=r + outline); bm.to_mesh(me2); bm.free()
        for v in me2.vertices: v.co.x *= (r * rx + outline) / (r + outline); v.co.y *= (r * ry + outline) / (r + outline)
        ol = bpy.data.objects.new(name + "_ol", me2); bpy.context.scene.collection.objects.link(ol)
        me2.materials.append(flat("TF_black", BLACK)); ol.parent = o; ol.location = (0, 0, -0.004)
    return o

def _stroke(name, pts, width=0.035, rgb=BLACK):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = width; cu.bevel_resolution = 2; cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = (p[0], 0, p[1]); bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(flat("TF_black", BLACK) if rgb == BLACK else flat("TF_s" + str(rgb), rgb))
    return o

def _par(o, p, loc):
    o.parent = p; o.location = Vector(loc) + (o.location if o.parent is None else Vector((0, 0, 0)))
    o.location = loc

MOUTHS = {
    "smile": [(-0.13, 0.02), (0, -0.07), (0.13, 0.02)],
    "flat": [(-0.09, 0), (0.09, 0)],
    "frown": [(-0.11, -0.05), (0, 0.01), (0.11, -0.05)],
}

def toon(name, loc, skin=(0.98, 0.86, 0.72), shirt=(0.36, 0.42, 0.2), hair=(0.12, 0.08, 0.05), hat=None, scale=1.0, rot_z=0, cam=None):
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root); root.location = loc; root.scale = (scale,) * 3
    bb = bpy.data.objects.new(name + "_bb", None); bpy.context.scene.collection.objects.link(bb); bb.parent = root
    if cam:
        c = bb.constraints.new('DAMPED_TRACK'); c.target = cam; c.track_axis = 'TRACK_NEGATIVE_Y'
        c2 = bb.constraints.new('LIMIT_ROTATION'); c2.use_limit_x = True; c2.use_limit_y = True
    parts = {}
    def add(o, l, key=None):
        o.parent = bb; o.location = l
        if key: parts[key] = o
        return o
    # legs + arms (sticks)
    add(_stroke(name + "_legL", [(-0.08, 0.55), (-0.1, 0.25), (-0.12, 0.0)]), (0, 0.01, 0), "legL")
    add(_stroke(name + "_legR", [(0.08, 0.55), (0.1, 0.25), (0.12, 0.0)]), (0, 0.01, 0), "legR")
    add(_disc(name + "_footL", 0.07, 1.4, 0.7, BLACK, outline=0), (-0.15, 0.0, 0.03))
    add(_disc(name + "_footR", 0.07, 1.4, 0.7, BLACK, outline=0), (0.15, 0.0, 0.03))
    body = add(_disc(name + "_body", 0.22, 1.0, 1.35, shirt), (0, 0, 0.78), "body")
    armL = add(_stroke(name + "_armL", [(-0.18, 0.95), (-0.32, 0.8), (-0.4, 0.62)]), (0, -0.002, 0), "armL")
    armR = add(_stroke(name + "_armR", [(0.18, 0.95), (0.32, 0.8), (0.4, 0.62)]), (0, -0.002, 0), "armR")
    add(_disc(name + "_handL", 0.05, 1, 1, skin, outline=0.025), (-0.4, -0.01, 0.6), "handL")
    add(_disc(name + "_handR", 0.05, 1, 1, skin, outline=0.025), (0.4, -0.01, 0.6), "handR")
    H = 1.42
    head = add(_disc(name + "_head", 0.33, 1.0, 1.0, skin), (0, -0.02, H), "head")
    add(_disc(name + "_hair", 0.33, 1.02, 0.5, hair, outline=0), (0, -0.024, H + 0.2))
    if hat:
        add(_disc(name + "_hat", 0.3, 1.18, 0.42, hat), (0, -0.03, H + 0.3))
    for sd, x in (("L", -0.11), ("R", 0.11)):
        e = add(_disc(name + "_eye" + sd, 0.05, 1, 1.25, BLACK, outline=0), (x, -0.032, H + 0.03), "eye" + sd)
        hl = _disc(name + "_hl" + sd, 0.016, 1, 1, (1, 1, 1), outline=0); hl.parent = e; hl.rotation_euler = (0, 0, 0); hl.location = (0.014, 0.02, 0.003)
        add(_stroke(name + "_brow" + sd, [(x - 0.06, H + 0.15), (x + 0.06, H + 0.165)], 0.016), (0, -0.033, 0), "brow" + sd)
    for k, pts in MOUTHS.items():
        add(_stroke(name + "_m_" + k, [(x, H + y - 0.14) for x, y in pts], 0.018), (0, -0.034, 0), "m_" + k)
    add(_disc(name + "_m_open", 0.085, 1.1, 0.8, (0.45, 0.08, 0.08), outline=0.02), (0, -0.034, H - 0.15), "m_open")
    root["parts"] = list(parts.keys())
    root["_p"] = {k: v.name for k, v in parts.items()}
    mouth(root, "smile", 1)
    return root

def P(root, k): return bpy.data.objects[root["_p"][k]]

def mouth(root, which, frame):
    for k in ("smile", "flat", "frown", "open"):
        o = P(root, "m_" + k); v = (k != which)
        o.hide_render = v; o.hide_viewport = v; o.keyframe_insert("hide_render", frame=frame); o.keyframe_insert("hide_viewport", frame=frame)
        for c in o.children:
            c.hide_render = v; c.keyframe_insert("hide_render", frame=frame)

def talk(root, f0, f1, rest="smile", rate=4):
    f = f0; i = 0
    while f < f1:
        mouth(root, "open" if i % 2 == 0 else rest, f); f += rate + (i % 3); i += 1
    mouth(root, rest, f1)

def blink(root, f0, f1, every=75):
    f = f0 + 20
    for s in ("eyeL", "eyeR"):
        P(root, s).scale = (1, 1, 1); P(root, s).keyframe_insert("scale", frame=f0)
    while f < f1:
        for s in ("eyeL", "eyeR"):
            e = P(root, s); e.scale = (1, 1, 1); e.keyframe_insert("scale", frame=f); e.scale = (1, 0.1, 1); e.keyframe_insert("scale", frame=f + 2); e.scale = (1, 1, 1); e.keyframe_insert("scale", frame=f + 4)
        f += every

def bob(root, f0, f1, amp=0.03, period=16):
    for f in range(f0, f1, period // 2):
        root.location.z = (amp if (f // (period // 2)) % 2 else 0); root.keyframe_insert("location", index=2, frame=f)

def wave_arm(root, side, f0, f1):
    a = P(root, "arm" + side); h = P(root, "hand" + side)
    sp = a.data.splines[0].bezier_points; sx = -1 if side == "L" else 1
    for f, up in [(f0, 0), (f0 + 6, 1), (f1 - 6, 1), (f1, 0)]:
        sp[1].co = (sx * (0.32 + 0.05 * up), 0, 0.8 + 0.35 * up); sp[2].co = (sx * (0.4 + 0.05 * up), 0, 0.62 + 0.75 * up)
        sp[1].keyframe_insert("co", frame=f); sp[2].keyframe_insert("co", frame=f)
        h.location = (sx * (0.4 + 0.05 * up), -0.01, 0.6 + 0.75 * up); h.keyframe_insert("location", frame=f)
