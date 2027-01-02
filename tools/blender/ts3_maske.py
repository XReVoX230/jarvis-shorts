# kahraman maskesi: -- <senaryo> <klasör> <SETLER> <kök adı>. beyaz = kahraman, çıktı k_X.mp4
import bpy, sys, time, traceback
D = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; FN, KL, SETS, AD = sys.argv[sys.argv.index("--")+1:][:4]; O = D+KL+"\\"; src = compile(open(D+FN, encoding="utf-8").read(), FN, "exec")
def em(n, v):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); e = t.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (v, v, v, 1); o = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(e.outputs[0], o.inputs[0]); return m
def ait(o):
    while o: 
        if o.name.split('.')[0] == AD: return True
        o = o.parent
    return False
for S in SETS:
    t0 = time.time()
    try:
        g = {'__name__': 'x', 'SET': S}; exec(src, g); f0, f1 = g['F0'], g['F1']; s = bpy.context.scene; r = s.render; W, K = em("bb", 1), em("ss", 0); n = [0, 0]
        for o in list(s.objects):
            if o.type == 'LIGHT': o.data.energy = 0; o.hide_render = True; continue
            if o.type not in ('MESH', 'CURVE', 'FONT'): continue
            h = ait(o); n[h] += 1
            if o.data.users > 1: o.data = o.data.copy()
            k = max(1, len(o.data.materials))
            for i in range(len(o.data.materials)): o.data.materials[i] = W if h else K
            if not len(o.data.materials): o.data.materials.append(W if h else K)
        s.world.use_nodes = True; nt = s.world.node_tree; nt.nodes.clear(); b = nt.nodes.new("ShaderNodeBackground"); b.inputs[0].default_value = (0, 0, 0, 1); q = nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(b.outputs[0], q.inputs[0])
        s.compositing_node_group = None; s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = 0
        r.resolution_x, r.resolution_y = 540, 960; s.eevee.taa_render_samples = 8; r.use_motion_blur = True; r.motion_blur_shutter = .45; s.frame_start, s.frame_end = f0, f1; r.use_file_extension = True; im = r.image_settings; im.media_type = 'VIDEO'; im.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.filepath = O+"k_%s.mp4" % S; bpy.ops.render.render(animation=True)
        print("SETDONE", S, n, round(time.time()-t0, 1), flush=True)
    except Exception: print("SETERR", S, traceback.format_exc()[-1200:], flush=True)
print("ALLDONE", flush=True)
