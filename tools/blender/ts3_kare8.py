# deneme kareleri: blender -b -P ts3_kare7.py -- SETLER [adım]  -> ts2\clip\k
import bpy, sys, traceback, os
D = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; a = sys.argv[sys.argv.index("--")+1:]; O = D+"nufus\\k\\"; os.makedirs(O, exist_ok=True); src = compile(open(D+"ts3_nufus.py", encoding="utf-8").read(), "ts3_nufus.py", "exec")
for S in a[0]:
    try:
        g = {'__name__': 'x', 'SET': S}; exec(src, g); s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y = 360, 640; s.eevee.taa_render_samples = 10; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'; ks = sorted(m.frame for m in s.timeline_markers); ends = ks[1:]+[g['F1']+1]
        for f in sorted({int(x+(y-x)*q) for x, y in zip(ks, ends) for q in (.04, .5, .93)}): s.frame_set(f); s.camera = max((m for m in s.timeline_markers if m.frame <= f), key=lambda m: m.frame).camera; r.filepath = O+"%04d.jpg" % f; bpy.ops.render.render(write_still=True)
        print("SETDONE", S, flush=True)
    except Exception: print("SETERR", S, traceback.format_exc()[-1500:], flush=True)
print("ALLDONE", flush=True)
