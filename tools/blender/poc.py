# Blender (ekransız) deneme sahnesi: iskeletli karakter yürür, durur, şaşırır, sevinir; kamera süzülür.
# Kullanım: blender -b -P tools/blender/poc.py -- <çıkış_klasörü> <ilk_kare> <son_kare>
# Karakter ve animasyonlar: KayKit (Kay Lousberg), CC0.
import bpy, math, os, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUT, F0, F1 = argv[0], int(argv[1]), int(argv[2])
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
KK = os.path.join(ROOT, "assets", "kaykit")
FPS = 30

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, 300

def mat(name, rgb, rough=0.8):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    return m

def box(name, loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); o.data.materials.append(m); return o

def cone(loc, r, d, m, verts=4, rot=0):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, depth=d, location=loc, rotation=(0, 0, rot))
    o = bpy.context.object; o.data.materials.append(m); return o

# ---------- dünya: küçük kasaba ----------
G = mat("grass", (0.36, 0.62, 0.28)); ROAD = mat("road", (0.78, 0.70, 0.55))
WALLS = [mat("w1", (0.93, 0.86, 0.74)), mat("w2", (0.85, 0.62, 0.45)), mat("w3", (0.70, 0.78, 0.86))]
ROOF = mat("roof", (0.72, 0.25, 0.18)); TRUNK = mat("trunk", (0.40, 0.26, 0.15)); LEAF = mat("leaf", (0.22, 0.52, 0.22))
bpy.ops.mesh.primitive_plane_add(size=200); bpy.context.object.data.materials.append(G)
box("road", (0, 10, 0.01), (3.2, 60, 0.02), ROAD)
for i, y in enumerate(range(-4, 30, 5)):
    for side in (-1, 1):
        x = side * 4.6; w = WALLS[(i + (side > 0)) % 3]
        h = 2.6 + ((i * 7 + side * 3) % 3) * 0.5
        box(f"house{i}{side}", (x, y, h / 2), (3.0, 3.6, h), w)
        r = cone((x, y, h + 0.9), 2.5, 1.8, ROOF, verts=4, rot=math.pi / 4); r.scale = (1.0, 1.15, 1.0)
        box(f"door{i}{side}", (x - side * 1.51, y, 0.75), (0.05, 0.8, 1.5), TRUNK)
for k, (x, y) in enumerate([(-7.5, 2), (7.8, 6), (-8, 13), (8.2, 18), (-7.6, 24), (2.4, 31), (-2.6, 33)]):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.15, depth=1.4, location=(x, y, 0.7)); bpy.context.object.data.materials.append(TRUNK)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1.1, location=(x, y, 2.0)); bpy.context.object.data.materials.append(LEAF)

# ---------- karakter + animasyonlar ----------
before = set(bpy.data.objects)
bpy.ops.import_scene.gltf(filepath=os.path.join(KK, "Mannequin_Medium.glb"))
hero_objs = [o for o in bpy.data.objects if o not in before]
arm = next(o for o in hero_objs if o.type == "ARMATURE")
# renk: gömlek mavi, pantolon koyu, ten
for o in hero_objs:
    if o.type == "MESH":
        for slot in o.material_slots:
            if slot.material:
                n = slot.material.name.lower()
                col = (0.25, 0.48, 0.80) if any(k in n for k in ("body", "torso", "shirt")) else (0.95, 0.76, 0.6)
                bsdf = slot.material.node_tree.nodes.get("Principled BSDF") if slot.material.use_nodes else None
                if bsdf and not bsdf.inputs["Base Color"].is_linked:
                    bsdf.inputs["Base Color"].default_value = (*col, 1)

def load_actions(fname):
    b = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(KK, fname))
    for o in [o for o in bpy.data.objects if o not in b]:
        bpy.data.objects.remove(o, do_unlink=True)
for f in ("Rig_Medium_General.glb", "Rig_Medium_MovementBasic.glb", "Rig_Medium_Simulation.glb"):
    load_actions(f)
def act(name):
    for a in bpy.data.actions:
        if a.name == name or a.name.startswith(name + "_") or a.name.split("|")[-1] == name:
            a.use_fake_user = True; return a
    raise KeyError(name + " | " + ", ".join(a.name for a in bpy.data.actions)[:400])

arm.animation_data_create(); arm.animation_data.action = None
def strip(name, start, end, blend=8, repeat=True):
    # her klip kendi izinde: çakışan kısımlarda üstteki iz yumuşakça devralır (blend_in/out)
    tr = arm.animation_data.nla_tracks.new(); tr.name = name
    a = act(name); s = tr.strips.new(name, int(start), a)
    length = a.frame_range[1] - a.frame_range[0]
    s.repeat = max(1.0, (end - start) / max(1, length)) if repeat else 1.0
    s.blend_in = s.blend_out = blend; s.use_auto_blend = False; s.extrapolation = "HOLD_FORWARD"  # boşlukta T-pozuna düşmesin; üstteki iz devralır
    return s
# zaman çizelgesi (30 fps): 0-4.2 sn yürür, 4.2-5.6 sn durup bakar, 5.6-7 sn şaşırır (geri sıçrar), 7-10 sn sevinir
strip("Walking_A", 1, 126)
strip("Idle_B", 120, 170, repeat=False)
strip("Hit_A", 165, 210, repeat=False)
strip("Cheering", 205, 300, repeat=False)
# yer değiştirme: karakter bir "taşıyıcı" boş nesneye bağlı; klipler karakterin kendi dönüşünü ezse de taşıyıcı yön ve konumu belirler
mover = bpy.data.objects.new("mover", None); sc.collection.objects.link(mover)
arm.parent = mover
mover.rotation_euler = (0, 0, math.pi)  # yürüdüğü yöne (+Y) baksın
mover.location = (0, -6, 0); mover.keyframe_insert("location", frame=1)
mover.location = (0, 2.4, 0); mover.keyframe_insert("location", frame=126)
mover.location = (0, 2.0, 0); mover.keyframe_insert("location", frame=185)  # şaşırınca hafif geri adım
def fcurves(obj):
    # Blender 4: action.fcurves; Blender 5: katmanlı (slotted) eylemler
    a = obj.animation_data.action if obj.animation_data else None
    if not a: return []
    if hasattr(a, "fcurves"): return list(a.fcurves)
    out = []
    for layer in a.layers:
        for st in layer.strips:
            for cb in st.channelbags: out += list(cb.fcurves)
    return out
for fc in fcurves(mover):
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"

# ---------- kamera: hiç durmayan, süzülen ----------
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam
cam.data.lens = 32
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
con = cam.constraints.new("TRACK_TO"); con.target = tgt; con.track_axis = "TRACK_NEGATIVE_Z"; con.up_axis = "UP_Y"
def key(f, cpos, tpos):
    cam.location = cpos; cam.keyframe_insert("location", frame=f)
    tgt.location = tpos; tgt.keyframe_insert("location", frame=f)
key(1, (2.2, 5.0, 3.0), (0, -5, 1.0))        # önden çapraz geniş plan: karakter bize doğru yürüyor
key(110, (2.3, 6.8, 2.1), (0, 1.0, 1.0))     # karakteri takip eder, yavaşça yaklaşır
key(165, (1.6, 6.4, 1.5), (0, 2.4, 1.1))     # yüz yüze orta plan
key(210, (1.2, 5.6, 1.45), (0, 2.1, 1.1))    # şaşırma: hafif yaklaşma
key(300, (2.3, 7.4, 2.1), (0, 2.1, 1.3))     # sevinç: yavaşça açılır
for o in (cam, tgt):
    for fc in fcurves(o):
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"; kp.easing = "AUTO"
# darbe anı (şaşırma, kare 168): 7 karelik sert titreme
for i, f in enumerate(range(168, 175)):
    d = 0.06 * (1 - i / 7) * (1 if i % 2 == 0 else -1)
    cam.delta_location = (d, 0, d * 0.5); cam.keyframe_insert("delta_location", frame=f)
cam.delta_location = (0, 0, 0); cam.keyframe_insert("delta_location", frame=175); cam.keyframe_insert("delta_location", frame=167)

# ---------- ışık + dünya + render ----------
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), math.radians(10), math.radians(35)))
sun = bpy.context.object; sun.data.energy = 3.2; sun.data.angle = math.radians(6)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.75, 0.95, 1); w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.9
r = sc.render
r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(os.environ.get("SAMPLES", 24)); sc.cycles.use_denoising = True
sc.cycles.max_bounces = 4
r.resolution_x, r.resolution_y, r.resolution_percentage = 720, 1280, 100
r.use_motion_blur = True; r.motion_blur_shutter = 0.4
r.use_freestyle = True; r.line_thickness_mode = "ABSOLUTE"; r.line_thickness = 1.4  # mürekkep çizgisi
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
r.image_settings.file_format = "JPEG"; r.image_settings.quality = 92
os.makedirs(OUT, exist_ok=True)
for f in range(F0, F1 + 1):
    sc.frame_set(f); r.filepath = os.path.join(OUT, f"f{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"kare {f} tamam", flush=True)
