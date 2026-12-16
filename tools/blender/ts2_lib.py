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

# ---------------- Rocketbox (MIT) ----------------
import os
RB = r"C:\Users\burak\Desktop\Claude\rocketbox"
RB_ANIMS = ["m_cell_phone_talk_01", "m_cheer_01", "m_cheer_04", "m_crouch_gestic", "m_dancing_silly", "m_gestic_laugh_loud",
            "m_gestic_presentation_right_01", "m_gestic_talk_excited_01", "m_gestic_talk_neutral_01", "m_gestic_thoughtful_01",
            "m_idle_look_around_01", "m_idle_nervous_03", "m_walk_neutral", "m_work_mid"]

def _fcs(a):
    try: return [fc for l in a.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]
    except Exception: return list(a.fcurves)

def _win():
    win = bpy.context.window_manager.windows[0]; area = [a for a in win.screen.areas if a.type == 'VIEW_3D'][0]
    return win, area

def rb_load_anims():
    win, area = _win()
    for stem in RB_ANIMS:
        if bpy.data.actions.get("RB_" + stem): continue
        before = set(bpy.data.objects.keys()); bacts = set(bpy.data.actions.keys())
        with bpy.context.temp_override(window=win, area=area):
            bpy.ops.import_scene.fbx(filepath=os.path.join(RB, "animations", stem + ".fbx"))
        for k in set(bpy.data.objects.keys()) - before: bpy.data.objects.remove(bpy.data.objects[k])
        for k in set(bpy.data.actions.keys()) - bacts:
            a = bpy.data.actions[k]
            if sum(1 for c in _fcs(a) if c.data_path.startswith('pose.bones')) > 20:
                a.name = "RB_" + stem; a.use_fake_user = True
            else:
                bpy.data.actions.remove(a)

def _khaki(mt):
    nt = mt.node_tree; p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not p: return
    for l in list(nt.links):
        if l.to_node == p and l.to_socket.name in ("Specular IOR Level", "Roughness", "Specular"): nt.links.remove(l)
    p.inputs["Roughness"].default_value = 0.8; p.inputs["Specular IOR Level"].default_value = 0.25
    lk = next((l for l in nt.links if l.to_node == p and l.to_socket.name == "Base Color"), None)
    if not lk: return
    src = lk.from_socket
    sep = nt.nodes.new("ShaderNodeSeparateColor"); sep.mode = 'HSV'; nt.links.new(src, sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.16; mr.inputs["From Max"].default_value = 0.30
    mr.inputs["To Min"].default_value = 1.0; mr.inputs["To Max"].default_value = 0.0; nt.links.new(sep.outputs[1], mr.inputs["Value"])
    tint = nt.nodes.new("ShaderNodeMix"); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'; tint.inputs["Factor"].default_value = 1.0
    val = nt.nodes.new("ShaderNodeCombineColor"); val.mode = 'RGB'
    for i in range(3): nt.links.new(sep.outputs[2], val.inputs[i])
    nt.links.new(val.outputs[0], tint.inputs[6]); tint.inputs[7].default_value = (0.62, 0.66, 0.36, 1)
    gm = nt.nodes.new("ShaderNodeMath"); gm.operation = 'MULTIPLY'; gm.inputs[1].default_value = 1.0; nt.links.new(mr.outputs[0], gm.inputs[0])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'; nt.links.new(gm.outputs[0], mix.inputs["Factor"])
    nt.links.new(src, mix.inputs[6]); nt.links.new(tint.outputs[2], mix.inputs[7])
    nt.links.new(mix.outputs[2], p.inputs["Base Color"])

def rb_load_model(model):
    key = "SRC_" + model
    if bpy.data.objects.get(key + "_arm"): return bpy.data.objects[key + "_arm"]
    win, area = _win(); d = os.path.join(RB, model); before = set(bpy.data.objects.keys())
    with bpy.context.temp_override(window=win, area=area):
        bpy.ops.import_scene.fbx(filepath=os.path.join(d, model + "_facial.fbx"))
    new = [bpy.data.objects[k] for k in set(bpy.data.objects.keys()) - before]
    arm = [o for o in new if o.type == 'ARMATURE'][0]; mesh = [o for o in new if o.type == 'MESH'][0]
    for o in new:
        if o not in (arm, mesh): bpy.data.objects.remove(o)
    arm.name = key + "_arm"; mesh.name = key + "_mesh"
    for im in bpy.data.images:
        stem = os.path.splitext(os.path.basename(im.filepath.replace('\\', '/')))[0]
        for ext in ('.jpg', '.png'):
            pth = os.path.join(d, stem + ext)
            if stem and os.path.exists(pth) and not im.filepath.startswith(d):
                im.filepath = pth; im.reload()
                if 'normal' in stem or 'specular' in stem: im.colorspace_settings.name = 'Non-Color'
    # remove knife faces
    for i, s in enumerate(mesh.material_slots):
        if s.material and 'knife' in s.material.name.lower():
            bm = bmesh.new(); bm.from_mesh(mesh.data)
            bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index == i], context='FACES'); bm.to_mesh(mesh.data); bm.free()
    for s in mesh.material_slots:
        if s.material and not s.material.get("khaki"): _khaki(s.material); s.material["khaki"] = 1
    arm.location = (0, 0, -200); arm.hide_render = True; mesh.hide_render = True
    return arm

EXPR = {
    "neutral": {},
    "surprised": {"AK_03_BrowInnerUp": 1.4, "AK_04_BrowOuterUpLeft": 1.4, "AK_05_BrowOuterUpRight": 1.4, "AK_21_EyeWideLeft": 1.3, "AK_22_EyeWideRight": 1.3, "AK_25_JawOpen": 0.75, "AK_32_MouthFunnel": 0.35},
    "smile": {"AK_44_MouthSmileLeft": 1.4, "AK_45_MouthSmileRight": 1.4, "AK_07_CheekSquintLeft": 0.8, "AK_08_CheekSquintRight": 0.8, "AK_19_EyeSquintLeft": 0.4, "AK_20_EyeSquintRight": 0.4, "AK_25_JawOpen": 0.25, "AK_03_BrowInnerUp": 0.4},
    "worried": {"AK_03_BrowInnerUp": 1.4, "AK_01_BrowDownLeft": 0.4, "AK_02_BrowDownRight": 0.4, "AK_30_MouthFrownLeft": 1.1, "AK_31_MouthFrownRight": 1.1, "AK_46_MouthStretchLeft": 0.5, "AK_47_MouthStretchRight": 0.5},
    "proud": {"AK_44_MouthSmileLeft": 0.9, "AK_45_MouthSmileRight": 0.9, "AK_04_BrowOuterUpLeft": 0.6, "AK_05_BrowOuterUpRight": 0.6, "AK_19_EyeSquintLeft": 0.3, "AK_20_EyeSquintRight": 0.3},
}

def rb_soldier(name, loc, rot_z=0, action="m_idle_look_around_01", expr="neutral", model="Military_Male_02", offset=0, start=1, rep=60, f0=1, f1=1100):
    src = rb_load_model(model); srcm = bpy.data.objects["SRC_" + model + "_mesh"]
    root = bpy.data.objects.new(name + "_root", None); bpy.context.scene.collection.objects.link(root)
    root.location = loc; root.rotation_euler = (0, 0, math.radians(rot_z))
    a = src.copy(); a.name = name; a.parent = root; a.location = (0, 0, 0); a.hide_render = False; a.hide_viewport = False
    bpy.context.scene.collection.objects.link(a)
    m = srcm.copy(); m.data = srcm.data.copy(); m.name = name + "_m"; m.parent = a; m.hide_render = False; m.hide_viewport = False
    bpy.context.scene.collection.objects.link(m)
    for mod in m.modifiers:
        if mod.type == 'ARMATURE': mod.object = a
    act = bpy.data.actions["RB_" + action]
    a.animation_data_create(); ad = a.animation_data; ad.action = None
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    tr = ad.nla_tracks.new(); s = tr.strips.new(action, int(start), act)
    fr = act.frame_range; s.action_frame_start = min(fr[0] + offset, fr[1] - 2); s.repeat = rep; s.extrapolation = 'HOLD'
    kb = m.data.shape_keys.key_blocks
    for k in kb:
        k.slider_max = 2.0
        if k.name != "Basis": k.value = 0
    for n, v in EXPR.get(expr, {}).items(): kb[n].value = v
    # blink every ~3s
    import random
    rr = random.Random(hash(name) & 0xffff); f = f0 + rr.randint(10, 60)
    for side in ("AK_09_EyeBlinkLeft", "AK_10_EyeBlinkRight"):
        kb[side].value = 0; kb[side].keyframe_insert("value", frame=f0)
    while f < f1:
        for side in ("AK_09_EyeBlinkLeft", "AK_10_EyeBlinkRight"):
            kb[side].value = 0; kb[side].keyframe_insert("value", frame=f)
            kb[side].value = 1; kb[side].keyframe_insert("value", frame=f + 3)
            kb[side].value = 0; kb[side].keyframe_insert("value", frame=f + 6)
        f += rr.randint(70, 110)
    return a

def set_expr(m, expr, frame, blend=4):
    kb = m.data.shape_keys.key_blocks
    names = set(EXPR[expr].keys()) | {n for e in EXPR.values() for n in e}
    for n in names:
        kb[n].keyframe_insert("value", frame=frame - blend)
        kb[n].value = EXPR[expr].get(n, 0); kb[n].keyframe_insert("value", frame=frame)
