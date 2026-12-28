# kuyruk: JOB = [(SET, [kareler] | (f0, f1), genişlik, etiket)]; her tikte bir iş, Blender kilitlenmez
import bpy, traceback, os, time
D = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"; OUT = D+"golge\\"; os.makedirs(OUT, exist_ok=True); Q_ = []; T0 = time.time()
def log(s): open(OUT+"log.txt", "a").write("%d %s\n" % (time.time()-T0, s))
open(OUT+"log.txt", "w").write("")
def build(S, seg):
    g = {'__name__': 'x', 'SET': S, 'SEG': seg}; exec(open(D+globals().get('FILE', 'ts3_golge.py'), encoding="utf-8").read(), g); log("kuruldu %s %s" % (S, bpy.context.scene.get("opt")))
def still(f, w, tag):
    s = bpy.context.scene; s.render.resolution_x = w; s.render.resolution_y = w*16//9; s.eevee.taa_render_samples = 16; s.render.image_settings.media_type = 'IMAGE'; s.render.image_settings.file_format = 'JPEG'; s.frame_set(f)
    cs = [m for m in s.timeline_markers if m.frame <= f]; s.camera = max(cs, key=lambda m: m.frame).camera; s.render.filepath = OUT+"%s%04d.jpg" % (tag, f); bpy.ops.render.render(write_still=True); log("k %d" % f)
def movie(f0, f1, tag):
    s = bpy.context.scene; s.render.resolution_x = 1080; s.render.resolution_y = 1920; s.eevee.taa_render_samples = 24; s.render.use_motion_blur = True; s.render.motion_blur_shutter = .45; s.frame_start = f0; s.frame_end = f1; s.render.image_settings.media_type = 'VIDEO'; s.render.image_settings.file_format = 'FFMPEG'; s.render.ffmpeg.format = 'MPEG4'; s.render.ffmpeg.codec = 'H264'; s.render.ffmpeg.constant_rate_factor = 'HIGH'; s.render.ffmpeg.audio_codec = 'NONE'
    s.render.filepath = OUT+"%s.mp4" % tag; bpy.ops.render.render(animation=True); log("video %s" % tag)
SH = []
def sheet(tag, cols=8):
    import numpy as np
    A = []
    for f in SH:
        im = bpy.data.images.load(OUT+"%s%04d.jpg" % (tag, f), check_existing=False); w, h = im.size; a = np.empty(w*h*4, np.float32); im.pixels.foreach_get(a); A.append(a.reshape(h, w, 4)[::-1]); bpy.data.images.remove(im)
    h, w = A[0].shape[:2]
    while len(A) % cols: A.append(np.zeros((h, w, 4), np.float32)+(0, 0, 0, 1))
    M = np.vstack([np.hstack(A[i:i+cols]) for i in range(0, len(A), cols)]).astype(np.float32); H, W = M.shape[:2]; o = bpy.data.images.new("sh", W, H); o.pixels.foreach_set(M[::-1].ravel()); o.file_format = 'JPEG'; o.filepath_raw = OUT+"sayfa.jpg"; o.save(); bpy.data.images.remove(o); log("sayfa")
for S, fr, w, tag in JOB:
    if isinstance(fr, tuple): Q_ += [(build, (S, fr)), (movie, (fr[0], fr[1], tag))]
    else: Q_ += [(build, (S, (min(fr), max(fr))))]+[(still, (f, w, tag)) for f in fr]; SH += fr
if SH: Q_.append((sheet, (JOB[0][3],)))
def tick():
    if not Q_: log("BITTI"); return None
    fn, a = Q_.pop(0)
    try: fn(*a)
    except Exception:
        log("HATA "+traceback.format_exc()[-900:])
        if fn is build:
            while Q_ and Q_[0][0] is not build: Q_.pop(0)
    return .2
bpy.app.timers.register(tick, first_interval=.3)
