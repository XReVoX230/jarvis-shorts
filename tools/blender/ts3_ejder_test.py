B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; SET = 'X'; import time
_m = open(B+"ts3_key2.py", encoding="utf-8").read(); _m = _m[:_m.index("# ================= P:")].replace("SP2 = dict(", "SP2 = dict(X=(0, 60), "); exec(_m); exec(open(B+"ts3_ejder.py", encoding="utf-8").read())
NIGHT.update(warm="#ffb98a"); night(.006); ground("#2f2a38"); t = time.time(); D = Ejder(1.0); print("EJSURE", round(time.time()-t, 1), flush=True); D.k.location = (0, 0, 1.25)
D.kanat([(0, (4, 14, 8)), (60, (4, 14, 8))]); D.don("cene", [(0, (0, 0, 0)), (20, (0, 0, 0)), (28, (26, 0, 0))]); D.don("bas", [(0, (4, 0, 0)), (20, (4, 0, 0)), (28, (12, 0, 0))]); D.kuyruk()
J = hacim('alev', 7, .07, 1.25, None, (0, -3.3, 2.5+0), (R(108), 0, 0), [(0, -.2), (22, -.2), (32, 1.2)]); D.bagla(J, "bas"); hacim('duman', 8, .7, 2.2, None, (-3.5, 5, 0))
area((-4, -6, 5), (0, -1, 2.4), 700, 2.5, "#ffc890"); area((5, -3, 4), (0, -1, 2.5), 350, 2, "#8fa4ff"); area((2, 6, 6), (0, 0, 2.5), 1500, 3, "#ff8a3a"); area((-5, 4, 5), (0, 0, 2.5), 900, 3, "#ff6a2a")
r = sc.render; r.resolution_x, r.resolution_y = 1080, 1350; r.resolution_percentage = 100; sc.eevee.taa_render_samples = 32; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'; OPT = 0
for i, (f, p, a, l) in enumerate(((10, (-3.6, -9.5, 2.6), (0, -.4, 3.2), 38), (10, (-1.5, -6.4, 3.9), (0, -2.7, 3.95), 62), (50, (-5.5, -11.5, 3), (.0, -2.8, 2.9), 40))):
    c = bpy.data.cameras.new("c"); c.lens = l; o = bpy.data.objects.new("c", c); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (V(a)-V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = o; sc.frame_set(f); r.filepath = B+"ejt%d.jpg" % i; t = time.time(); bpy.ops.render.render(write_still=True); print("KARE", i, round(time.time()-t, 1), flush=True)
