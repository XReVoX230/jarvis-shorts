import bpy,sys,traceback,os
D=r"C:\Users\burak\Desktop\Claude\ts2"+"\\"
a=sys.argv[sys.argv.index("--")+1:]; FN,KL,S,FR=a; O=D+KL+"\\kg\\"; os.makedirs(O,exist_ok=True)
try:
    g={'__name__':'x','SET':S,'GUC':1}; exec(compile(open(D+FN,encoding="utf-8").read(),FN,"exec"),g); s=bpy.context.scene; r=s.render; r.resolution_x,r.resolution_y=540,960; s.eevee.taa_render_samples=24; r.image_settings.media_type='IMAGE'; r.image_settings.file_format='JPEG'
    for f in map(int,FR.split(",")): s.frame_set(f); s.camera=max((m for m in s.timeline_markers if m.frame<=f),key=lambda m:m.frame).camera; r.filepath=O+"%s_%04d.jpg"%(S,f); bpy.ops.render.render(write_still=True)
except Exception: print("SETERR",traceback.format_exc()[-1500:],flush=True)
print("ALLDONE",flush=True)
