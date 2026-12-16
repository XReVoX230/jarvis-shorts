import bpy, math
from mathutils import Vector
exec(open(r"C:\Users\burak\Desktop\Claude\ts2\ts2_lib.py").read(), globals())
sc = bpy.context.scene
for o in list(bpy.data.objects):
    if o.name not in ("Rig", "Mannequin"): bpy.data.objects.remove(o)
for a in list(bpy.data.actions):
    if not (a.name.startswith("Rig|") or a.name.startswith("RB_")): bpy.data.actions.remove(a)
rb_load_anims()
sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = 1047
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920
rig = bpy.data.objects["Rig"]; rig.location = (0, 0, -100); rig.hide_render = True; bpy.data.objects["Mannequin"].hide_render = True
SH = [1, 150, 240, 341, 500, 646, 796, 884, 966, 1048]

box("Ground", (270, 0, -0.05), (700, 160, 0.1), (0.12, 0.2, 0.06), 0, 0.95)

def strip_at(r, f, rep=1):
    s = r.animation_data.nla_tracks[0].strips[0]; s.repeat = rep; s.frame_start = f
    return s

# S0: soldier + tank (tank wobbles on "full of air")
X = 0
t0 = tank("S0_tank", (X, 0, 0), rot_z=-20)
for f, z in [(1, 1), (92, 1), (100, 0.84), (108, 1.1), (116, 0.95), (124, 1.03), (132, 1)]:
    t0.scale = (1, 1, z); t0.keyframe_insert("scale", frame=f)
s0 = rb_soldier("S0_sol", (X - 2.4, -2.6, 0), rot_z=-15, action="m_gestic_talk_excited_01", expr="neutral", f0=1, f1=150)
set_expr(bpy.data.objects["S0_sol_m"], "surprised", 96)

# S1: four soldiers lift the tank
X = 60
t1 = tank("S1_tank", (X, 0, 0), rot_z=90, s=0.9)
for f, z in [(150, 0), (170, 0), (190, 1.9), (239, 1.85)]:
    t1.location.z = z; t1.keyframe_insert("location", index=2, frame=f)
for i, (dx, dy, rz) in enumerate([(-1.0, -1.9, 180), (1.0, -1.9, 180), (-1.0, 1.9, 0), (1.0, 1.9, 0)]):
    rb_soldier(f"S1_sol{i}", (X + dx * 1.1, dy * 0.75, 0), rot_z=rz, action="m_cheer_04", expr="smile" if i % 2 else "proud", model="Military_Male_01" if i % 2 else "Military_Male_02", offset=i * 5, start=150, f0=150, f1=240)

# S2: night, tanks inflate one after another
X = 120
for i in range(7):
    tx = X - 9 + i * 3.1; ty = (i % 2) * 5 - 0.5 + (i % 3)
    tk = tank(f"S2_tank{i}", (tx, ty, 0), rot_z=10 * i - 30, s=0.85)
    f0 = 244 + i * 11
    for f, sz in [(240, 0.03), (f0, 0.03), (f0 + 10, 1.14), (f0 + 15, 0.94), (f0 + 19, 1.0)]:
        tk.scale = (0.85, 0.85, 0.85 * sz); tk.keyframe_insert("scale", frame=f)
for i in range(3):
    r = rb_soldier(f"S2_sol{i}", (X - 5 + i * 5, -3.4, 0), rot_z=-90, action="m_walk_neutral", model="Military_Male_01" if i == 1 else "Military_Male_02", offset=i * 9, start=240, f0=240, f1=341)
    rt = r.parent; rt.keyframe_insert("location", frame=240); rt.location.x -= 4.6; rt.keyframe_insert("location", frame=340)

# S3: speaker truck + sound rings (night)
X = 180
box("S3_truck", (X, 0, 1.3), (5.0, 2.2, 2.2), (0.24, 0.28, 0.17), 0.12)
box("S3_cab", (X + 3.2, 0, 1.0), (1.6, 2.1, 1.6), (0.24, 0.28, 0.17), 0.12)
for s in (-1, 1):
    for wx in (-1.6, 1.6, 3.3):
        w = _cyl((X + wx, s * 1.1, 0.45), 0.45, 0.35, rot=(math.radians(90), 0, 0)); w.data.materials.append(mat("Tire", (0.03, 0.03, 0.03), 0.9))
for k, sx in enumerate((-1.2, 1.0)):
    box(f"S3_spk{k}", (X + sx, 0, 3.1), (1.4, 1.2, 1.4), (0.08, 0.08, 0.08), 0.08)
    c = _cyl((X + sx, -0.62, 3.1), 0.5, 0.06, rot=(math.radians(90), 0, 0)); c.data.materials.append(mat("Cone", (0.35, 0.35, 0.35), 0.4))
    c.name = f"S3_cone{k}"
    for f in range(341, 500, 6):
        c.scale = (1, 1, 1); c.keyframe_insert("scale", frame=f); c.scale = (1.12, 1.12, 1); c.keyframe_insert("scale", frame=f + 3)
ring_mat = mat("Ring", (0.4, 0.9, 1.0), 0.3, emit=(0.4, 0.9, 1.0), strength=6)
import bmesh
for j in range(6):
    me = bpy.data.meshes.new("ring"); bm = bmesh.new()
    bmesh.ops.create_circle(bm, segments=64, radius=1.0); bm.to_mesh(me); bm.free()
    rg = bpy.data.objects.new(f"S3_ring{j}", me); sc.collection.objects.link(rg)
    sk = rg.modifiers.new("sk", "SKIN"); rg.modifiers.new("sub", "SUBSURF")
    for v in me.skin_vertices[0].data: v.radius = (0.04, 0.04)
    me.materials.append(ring_mat)
    rg.location = (X - 0.1, -0.9, 3.1); rg.rotation_euler = (math.radians(90), 0, 0)
    f0 = 350 + j * 24
    for f, s in [(341, 0.01), (f0, 0.3), (f0 + 30, 4.0), (f0 + 31, 0.01)]:
        rg.scale = (s, s, s); rg.keyframe_insert("scale", frame=f)
for i in range(2):
    rb_soldier(f"S3_sol{i}", (X - 1.8 + i * 3.6, -2.8, 0), rot_z=-25 if i == 0 else 30, action="m_gestic_presentation_right_01" if i == 0 else "m_gestic_laugh_loud", expr="proud" if i == 0 else "smile", model="Military_Male_01" if i else "Military_Male_02", offset=60, start=341, f0=341, f1=500)

# S4: radio desk + patches
X = 240
box("S4_desk", (X, 0, 0.75), (2.4, 1.1, 0.08), (0.35, 0.22, 0.12), 0.02)
for lx in (-1.1, 1.1):
    for ly in (-0.45, 0.45): box(f"S4_leg{lx}{ly}", (X + lx, ly, 0.37), (0.08, 0.08, 0.74), (0.3, 0.19, 0.1), 0.01)
box("S4_radio", (X - 0.75, 0.1, 1.02), (0.8, 0.45, 0.45), (0.2, 0.24, 0.16), 0.04)
for k in range(4):
    kn = _cyl((X - 1.05 + k * 0.18, -0.13, 0.98), 0.06, 0.05, rot=(math.radians(90), 0, 0)); kn.data.materials.append(mat("Knob", (0.05, 0.05, 0.05), 0.5))
lamp = _cyl((X - 0.45, -0.13, 1.15), 0.05, 0.04, rot=(math.radians(90), 0, 0)); lamp.data.materials.append(mat("Lamp", (1, 0.2, 0.1), 0.3, emit=(1, 0.2, 0.1), strength=8))
rb_soldier("S4_sol", (X + 0.2, 0.85, 0.0), rot_z=0, action="m_cell_phone_talk_01", expr="proud", offset=40, start=500, f0=500, f1=646)
cols = [(0.85, 0.15, 0.15), (0.15, 0.35, 0.85), (0.95, 0.75, 0.1)]
for k in range(3):
    p = _cyl((X - 1.6 + k * 1.6, 0.4, 2.7), 0.42, 0.05, rot=(math.radians(90), 0, 0), bev=0.02); p.name = f"S4_patch{k}"
    p.data.materials.append(mat(f"Patch{k}", cols[k], 0.5, emit=cols[k], strength=1.2))
    for f, s in [(500, 0.01), (520 + k * 18, 0.01), (530 + k * 18, 1.15), (536 + k * 18, 1.0)]:
        p.scale = (s, s, s); p.keyframe_insert("scale", frame=f)
    p.rotation_euler = (math.radians(90), 0, 0); p.keyframe_insert("rotation_euler", frame=500)
    p.rotation_euler = (math.radians(90), 0, math.radians(360)); p.keyframe_insert("rotation_euler", frame=645)
fake = text("S4_fake", "FAKE", (X, 0.4, 3.6), size=0.6, rgb=(1, 0.3, 0.2))
for f, s in [(500, 0.01), (600, 0.01), (608, 1.2), (612, 1.0)]:
    fake.scale = (s, s, s); fake.keyframe_insert("scale", frame=f)

# S5: aerial, big fake army
X = 300
for i in range(6):
    for j in range(5):
        tank(f"S5_t{i}_{j}", (X - 12 + i * 4.6, -10 + j * 4.8, 0), rot_z=90 + (i * 7 + j * 3) % 15 - 7, s=0.8)
enemy = text("S5_eye", "!", (X + 22, 0, 2), size=3, rgb=(1, 0.2, 0.15))

# S6: TOP SECRET folder
X = 360
box("S6_table", (X, 0, 0.75), (3.0, 2.0, 0.1), (0.3, 0.19, 0.1), 0.03)
box("S6_folder", (X, 0, 0.83), (1.4, 1.0, 0.04), (0.78, 0.62, 0.36), 0.01)
stamp = text("S6_stamp", "TOP SECRET", (X, 0, 0.87), size=0.28, rgb=(0.9, 0.1, 0.1), extrude=0.01, rot=(0, 0, 8), strength=1.5)
for f, s in [(796, 3.0), (812, 3.0), (818, 0.9), (822, 1.0)]:
    stamp.scale = (s, s, s); stamp.keyframe_insert("scale", frame=f)
yrs = text("S6_years", "~50 YEARS", (X, 0.55, 0.87), size=0.16, rgb=(0.1, 0.1, 0.1), extrude=0.005, rot=(0, 0, 0), emit=False)

# S7: question mark over tanks
X = 420
for i in range(5): tank(f"S7_t{i}", (X - 8 + i * 4, 4 + (i % 2) * 2, 0), rot_z=80, s=0.9)
q = text("S7_q", "?", (X, 0, 4.0), size=4.0, rgb=(1, 0.85, 0.2), extrude=0.25, strength=3)
for f, rz in [(884, -15), (965, 15)]:
    q.rotation_euler = (math.radians(90), 0, math.radians(rz)); q.keyframe_insert("rotation_euler", frame=f)

# S8: reveal
X = 480
for i in range(5): tank(f"S8_t{i}", (X - 8 + i * 4, 5 + (i % 2) * 2, 0), rot_z=80, s=0.9)
rv = text("S8_title", "GHOST\nARMY", (X, 0, 3.3), size=1.6, rgb=(0.55, 1.0, 0.75), extrude=0.2, strength=3)
for f, s in [(966, 0.01), (972, 1.2), (977, 0.95), (981, 1.0)]:
    rv.scale = (s, s, s); rv.keyframe_insert("scale", frame=f)
rb_soldier("S8_sol", (X - 2.2, -2.4, 0), rot_z=-20, action="m_cheer_01", expr="smile", offset=20, start=966, f0=966, f1=1048)

# camera shots: (start pos, end pos, target)
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 24
SHOTS = [
    ((0 - 3.2, -8.5, 1.9), (0 - 2.3, -4.9, 1.65), (0 - 1.7, -1.2, 1.35)),
    ((60 + 4, -6.0, 1.3), (60 + 2.5, -5.2, 2.2), (60, 0, 1.4)),
    ((120 - 9, -9, 2.2), (120 + 5, -9, 2.8), None),
    ((180 - 3, -8.0, 1.8), (180 - 1, -6.5, 2.2), (180, 0, 2.3)),
    ((240 + 1.6, -4.4, 1.9), (240 + 0.6, -3.5, 1.8), (240, 0.6, 1.4)),
    ((300, -2, 18), (300, -4, 34), (300, 0, 0)),
    ((360 + 0.2, -1.4, 3.2), (360, -0.9, 2.4), (360, 0, 0.85)),
    ((420 - 2, -8, 1.8), (420 + 2, -8, 2.2), (420, 0, 2.8)),
    ((480 - 1.0, -8.5, 2.2), (480 - 0.6, -7.0, 2.4), (480 - 0.6, 0, 2.3)),
]
def aim(p, t):
    d = Vector(t) - Vector(p); return d.to_track_quat('-Z', 'Y').to_euler()
for k, (a, b, t) in enumerate(SHOTS):
    f0, f1 = SH[k], SH[k + 1] - 1
    ta = t or (a[0] + 2, 0, 1.0); tb = t or (b[0] + 2, 0, 1.0)
    cam.location = a; cam.rotation_euler = aim(a, ta); cam.keyframe_insert("location", frame=f0); cam.keyframe_insert("rotation_euler", frame=f0)
    cam.location = b; cam.rotation_euler = aim(b, tb); cam.keyframe_insert("location", frame=f1); cam.keyframe_insert("rotation_euler", frame=f1)

# lights + world, night for shots 2-3
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")); sc.collection.objects.link(sun)
sun.rotation_euler = (math.radians(48), math.radians(12), math.radians(35))
w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
def light(f, energy, col, sky, sstr):
    sun.data.energy = energy; sun.data.color = col; sun.data.keyframe_insert("energy", frame=f); sun.data.keyframe_insert("color", frame=f)
    bg.inputs[0].default_value = (*sky, 1); bg.inputs[1].default_value = sstr
    bg.inputs[0].keyframe_insert("default_value", frame=f); bg.inputs[1].keyframe_insert("default_value", frame=f)
DAY = (3.2, (1, 0.93, 0.82), (0.35, 0.55, 0.9), 0.45); NIGHT = (2.0, (0.55, 0.68, 1.0), (0.04, 0.07, 0.18), 0.7)
for k in range(9):
    L = NIGHT if k in (2, 3, 7) else DAY
    light(SH[k], *L); light(SH[k + 1] - 1, *L)
for o in [cam] + [sun.data]:
    pass
for fc_owner in (cam, sun.data, w.node_tree):
    ad = fc_owner.animation_data
    if not ad or not ad.action: continue
    try:
        cbs = ad.action.layers[0].strips[0].channelbags
        fcs = [fc for cb in cbs for fc in cb.fcurves]
    except Exception:
        fcs = list(getattr(ad.action, "fcurves", []))
    for fc in fcs:
        for kp in fc.keyframe_points: kp.interpolation = 'BEZIER' if fc_owner is cam else 'CONSTANT'
sc.render.engine = 'BLENDER_EEVEE'
try:
    sc.eevee.use_shadows = True
except Exception: pass
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
sc.render.film_transparent = False
bpy.ops.wm.save_as_mainfile(filepath=r"C:\Users\burak\Desktop\Claude\ts2\ts2_ghost.blend")

sc.render.fps = 30; sc.render.fps_base = 1.0  # FBX importu fps degistirebiliyor
bpy.ops.wm.save_mainfile()
