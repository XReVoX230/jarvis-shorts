# arka plan render: blender -b --python ts3_kos.py -- <senaryo.py> <klasör> still|movie [SETLER]
import bpy, sys, time, traceback, os
D = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; a = sys.argv[sys.argv.index("--")+1:]; FN, KL, MO = a[:3]; KR = [int(x) for x in a[4].split(',')] if len(a) > 4 else None; SETS = a[3] if len(a) > 3 else "ABQCDEFGHIJKTLMN"; O = D+KL+"\\"; os.makedirs(O+"k", exist_ok=True); src = compile(open(D+FN, encoding="utf-8").read(), FN, "exec")
for S in SETS:
    t = time.time()
    try:
        g = {'__name__': 'x', 'SET': S}; exec(src, g); f0, f1 = g['F0'], g['F1']; s = bpy.context.scene; ims = s.render.image_settings; r = s.render; r.use_file_extension = True
        if MO == 'still':
            r.resolution_x, r.resolution_y = 360, 640; s.eevee.taa_render_samples = 10; ims.media_type = 'IMAGE'; ims.file_format = 'JPEG'; ks = sorted(m.frame for m in s.timeline_markers)
            ends = ks[1:]+[f1+1]; fr = sorted({int(x+(y-x)*q) for x, y in zip(ks, ends) for q in (.25, .85)}); fr = list(range(f0, f1+1, 3)) if S == 'T' else fr; fr = [f for f in KR if f0 <= f <= f1] if KR else fr
            for f in fr: s.frame_set(f); s.camera = max((m for m in s.timeline_markers if m.frame <= f), key=lambda m: m.frame).camera; r.filepath = O+"k\\%s_%04d.jpg" % (S, f); bpy.ops.render.render(write_still=True)
        else:
            r.resolution_x, r.resolution_y = 1080, 1920; s.eevee.taa_render_samples = 24; r.use_motion_blur = True; r.motion_blur_shutter = .45; s.frame_start, s.frame_end = {('ts3_pele2.py','C'):(260,359),('ts3_pele2.py','H'):(972,1057),('ts3_top2.py','E'):(483,584),('ts3_samoa2.py','H'):(755,796)}.get((FN,S),(f0,f1)); ims.media_type = 'VIDEO'; ims.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.audio_codec = 'NONE'; r.use_file_extension = False; r.filepath = O+"p_%s.mp4" % S; bpy.ops.render.render(animation=True)
        print("SETDONE", S, f0, f1, s.get("opt"), round(time.time()-t, 1), flush=True)
    except Exception: print("SETERR", S, traceback.format_exc()[-1500:], flush=True)
print("ALLDONE", flush=True)
