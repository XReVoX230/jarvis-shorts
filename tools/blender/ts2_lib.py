import bpy, math, bmesh

def mat(name, rgb, rough=0.6, metal=0.0, emit=None, strength=3.0):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    if emit:
        p.inputs["Emission Color"].default_value = (*emit, 1); p.inputs["Emission Strength"].default_value = strength
    return m

def act(name):
    return bpy.data.actions.get("Rig|Rig|" + name) or bpy.data.actions.get(name)

def setact(r, action, offset=0, start=1):
    a = act(action); r.animation_data_create(); ad = r.animation_data
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    ad.action = None
    tr = ad.nla_tracks.new(); s = tr.strips.new(action, int(start), a)
    s.action_frame_start = a.frame_range[0] + offset if offset < (a.frame_range[1] - a.frame_range[0]) else a.frame_range[0]
    s.repeat = 60; s.extrapolation = 'HOLD'
    return s

def helmet_src():
    h = bpy.data.objects.get("HelmetSrc")
    if h: return h
    me = bpy.data.meshes.new("HelmetSrc"); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=0.15)
    for v in bm.verts:
        if v.co.z < -0.01: v.co.z = -0.01
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    h = bpy.data.objects.new("HelmetSrc", me); h.scale = (1.1, 1.2, 0.9)
    me.materials.append(mat("Helmet", (0.18, 0.22, 0.11), 0.5))
    return h

def soldier(name, loc, rot_z=0, action="Idle_Loop", offset=0, color=(0.22, 0.27, 0.14)):
    src = bpy.data.objects["Rig"]; srcm = bpy.data.objects["Mannequin"]
    r = src.copy(); r.name = name; r.hide_render = False; r.hide_viewport = False; bpy.context.scene.collection.objects.link(r)
    m = srcm.copy(); m.data = srcm.data.copy(); m.name = name + "_m"; m.parent = r; m.hide_render = False; m.hide_viewport = False
    bpy.context.scene.collection.objects.link(m)
    for mod in m.modifiers:
        if mod.type == 'ARMATURE': mod.object = r
    m.data.materials.clear()
    m.data.materials.append(mat("Uniform", color, 0.8)); m.data.materials.append(mat("Joints", (0.12, 0.13, 0.08), 0.8))
    root = bpy.data.objects.new(name + "_root", None); bpy.context.scene.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, math.radians(rot_z))
    r.parent = root; r.location = (0, 0, 0); r.rotation_euler = (0, 0, 0)
    setact(r, action, offset)
    h = helmet_src(); hh = bpy.data.objects.new(name + "_helmet", h.data); hh.scale = h.scale
    bpy.context.scene.collection.objects.link(hh)
    hh.parent = r; hh.parent_type = 'BONE'; hh.parent_bone = "Head"
    hb = r.data.bones["Head"]
    hh.location = (0, hb.length * 0.55, -0.01); hh.rotation_euler = (math.radians(-90), 0, 0)
    return r

def _join(parts, name):
    for p in parts:
        for mod in list(p.modifiers):
            with bpy.context.temp_override(object=p, active_object=p):
                bpy.ops.object.modifier_apply(modifier=mod.name)
    with bpy.context.temp_override(active_object=parts[0], selected_editable_objects=parts, selected_objects=parts):
        bpy.ops.object.join()
    o = parts[0]; o.name = name
    for p in o.data.polygons: p.use_smooth = True
    return o

def _cube(loc, scale, bev):
    me = bpy.data.meshes.new("c"); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("c", me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.scale = scale
    with bpy.context.temp_override(object=o, active_object=o, selected_editable_objects=[o]):
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bev:
        b = o.modifiers.new("bev", "BEVEL"); b.width = bev; b.segments = 6
    return o

def _cyl(loc, r, d, rot=(0, 0, 0), bev=0):
    me = bpy.data.meshes.new("y"); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r, radius2=r, depth=d); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("y", me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = rot
    if bev:
        b = o.modifiers.new("bev", "BEVEL"); b.width = bev; b.segments = 5
    return o

def tank_src():
    t = bpy.data.objects.get("TankSrc")
    if t: return t
    parts = [_cube((0, 0, 0.55), (3.2, 1.7, 0.8), 0.32), _cyl((-0.1, 0, 1.18), 0.62, 0.5, bev=0.18),
             _cyl((1.2, 0, 1.2), 0.1, 1.8, rot=(0, math.radians(90), 0))]
    for s in (-1, 1): parts.append(_cube((0, s * 0.88, 0.33), (3.4, 0.32, 0.62), 0.26))
    o = _join(parts, "TankSrc"); o.data.materials.append(mat("TankRubber", (0.16, 0.21, 0.08), 0.3))
    bpy.context.scene.collection.objects.unlink(o)
    return o

def tank(name, loc, rot_z=0, s=1.0):
    src = tank_src(); o = bpy.data.objects.new(name, src.data); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, math.radians(rot_z)); o.scale = (s, s, s)
    return o

def key_scale(o, f, sc):
    o.scale = sc; o.keyframe_insert("scale", frame=f)

def text(name, body, loc, size=1.0, rgb=(1, 0.85, 0.2), extrude=0.08, rot=(90, 0, 0), emit=True, strength=2.0):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size; cu.extrude = extrude
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.bevel_depth = 0.01
    t = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(t)
    t.location = loc; t.rotation_euler = tuple(math.radians(x) for x in rot)
    cu.materials.append(mat("T_" + name, rgb, 0.4, emit=rgb if emit else None, strength=strength))
    return t

def box(name, loc, scale, rgb, bev=0.05, rough=0.6):
    o = _cube(loc, scale, bev); o.name = name
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(mat("M_" + name, rgb, rough))
    return o
