# yeniden zamanlanmış çizim: blender -b -P ts3_yavas.py -- <senaryo> <klasör> <SETLER>   (lose_plan.json: [yeni kare, set, eski kare, esneme])
import bpy, sys, json, traceback, os, time
D = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; FN, KL, SS = sys.argv[sys.argv.index("--")+1:][:3]; PLN = "lose_plan2.json"; O = D+KL+"\\y3\\"; os.makedirs(O, exist_ok=True); PL = json.load(open(D+PLN)); src = compile(open(D+FN, encoding="utf-8").read(), FN, "exec")
for S in SS:
    t = time.time()
    try:
        g = {'__name__': 'x', 'SET': S, 'GUC': 1}; exec(src, g); s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y = 1080, 1920; s.eevee.taa_render_samples = 24; r.use_motion_blur = True; r.image_settings.media_type = 'IMAGE'; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; ms = sorted(s.timeline_markers, key=lambda m: m.frame)
        for n, q, f, k in PL:
            if q != S or os.path.exists(O+"%04d.jpg" % n): continue
            i = int(f); s.camera = [m for m in ms if m.frame <= i][-1].camera; [setattr(m, 'camera', s.camera) for m in ms] if False else None; r.motion_blur_shutter = .45/max(1, k)
            bl = s.timeline_markers; s.frame_set(i, subframe=f-i); r.filepath = O+"%04d.jpg" % n; bpy.ops.render.render(write_still=True)
        print("SETDONE", S, round(time.time()-t, 1), flush=True)
    except Exception: print("SETERR", S, traceback.format_exc()[-1500:], flush=True)
print("ALLDONE", flush=True)
