# Uzun bölümü parçalara bölüp hızlı render: render_parts(script, klasör, [(kare0, kare1, "tutulacak sahne harfleri", "dosya"), ...])
import bpy, re, traceback
def render_parts(script, folder, parts, pct=100, taa=16):
    parts = list(parts); bpy.app.driver_namespace["parts_err"] = ""
    def nxt():
        try:
            if bpy.app.is_job_running('RENDER'): return 1.5
            if not parts: bpy.app.driver_namespace["parts_left"] = 0; return None
            a, b, keep, fn = parts.pop(0); bpy.app.driver_namespace["parts_left"] = len(parts) + 1
            g = {"__name__": "__main__"}; exec(open(script, encoding="utf-8").read(), g)
            dead = [o for o in bpy.data.objects if re.match(r"^[A-Z]_", o.name) and o.name[0] not in keep]; bpy.data.batch_remove(dead)
            s = bpy.context.scene; r = s.render; r.image_settings.media_type = 'VIDEO'; r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'; r.use_file_extension = False
            r.resolution_percentage = pct; s.eevee.taa_render_samples = taa; s.frame_start = a; s.frame_end = b; r.filepath = folder + "\\" + fn
            bpy.ops.render.render('INVOKE_DEFAULT', animation=True); return 3.0
        except Exception:
            bpy.app.driver_namespace["parts_err"] = traceback.format_exc()[-800:]; return None
    bpy.app.timers.register(nxt, first_interval=0.5)
