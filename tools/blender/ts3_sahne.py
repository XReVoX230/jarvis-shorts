# sahneleme yardımcıları
DEF = dict(pos=(0, -300, 0), turn=0, crouch=0, lean=(0, 0, 0), head=(0, 0, 0), hl=(-.38, -.04, .58), hr=(.38, -.04, .58), fl=(-.14, 0, .075), fr=(.14, 0, .075), eye=1, eyer=1, eyel=1, lid=0, gaze=(0, 0), brow=(0, 0), mouth=(1, 0), smile=1)
def act(g, f0, **k):
    if not getattr(g, "on", 0): g.on = 1; g.T = {n: [(-5, v)] for n, v in DEF.items()}; g.sg = []
    if any(k): g.sg.append(f0)
    for n, d in DEF.items():
        v = k.get(n, d); v = v if isinstance(v, list) else [(f0, v)]; g.T[n].append((f0, v[0][1], 'c')); g.T[n] += v[1:]
def off(g, f0): act(g, f0)
def say(ws, end, a=.8, w=1.0):
    o = []
    for f in ws: o += [(f-1, (w*.95, .12)), (f+2, (w*(.85+.25*random.random()), a*(.6+.4*random.random()))), (f+5, (w*.95, .14))]
    o.append((end, (w, 0))); return [q for i, q in enumerate(o) if i == 0 or q[0] > o[i-1][0]]
def burst(c, t0, n, cols, v=.12, up=.14, size=.09, life=40):
    for i in range(n):
        a = random.uniform(0, 6.28); d = rbox("bst", tuple(size*random.uniform(.6, 1.6) for _ in range(3)), mat(random.choice(cols), .8), None, (0, 0, 0), .01, 1); vx = v*random.uniform(.4, 1.3); vz = up*random.uniform(.2, 1.3); sp = random.uniform(.1, .4); r0 = random.uniform(1.2, 1.9)
        for f in range(t0-1, t0+life+1): t = max(0, f-t0); d.location = (c[0]+math.cos(a)*(r0+vx*t), c[1]+math.sin(a)*(r0+vx*t), c[2]+vz*t-.009*t*t); d.rotation_euler = (t*sp, t*sp*.7+i, a); d.keyframe_insert("location", frame=f); d.keyframe_insert("rotation_euler", frame=f)
        show(d, t0, t0+life)
def counter(R_, w, states, y=-1.55, z=1.75, s=1):
    """çatıda kat sayacı: states [(kare, 'sayı')]"""
    c = empty("cnt", R_, (0, y, z)); c.scale = (s,)*3; rbox("cb", (1.5, .16, .95), mat("#20242e", .4, coat=.4), c, (0, 0, 0), .07); rbox("cf", (1.62, .1, 1.07), mat("#ffcf3f", .4, coat=.3), c, (0, .05, 0), .09); text3("cl", "FLOORS", .19, mat("#ffcf3f", .5, emit=.6), c, (0, -.1, .3), ext=.02, bev=0); [capsule("cp", .035, .035, .8, mat("#8d939c", .4, metal=.6), c, (x, .06, -1.2)) for x in (-.5, .5)]
    for i, (f, t) in enumerate(states):
        o = text3("cn", t, .56, mat("#ffffff", .5, emit=1.3), c, (0, -.1, -.13), ext=.02, bev=.004); show(o, f, states[i+1][0]-1 if i+1 < len(states) else None)
        if f > 2: keyt(o, "scale", [(f, (1.7,)*3), (f+7, (1, 1, 1), 'b')], f, f+8)
    return c
def night_cloud(c, m):
    for o in c.children: o.data.materials.clear(); o.data.materials.append(m)
    return c

def optimize(reg, f0, f1):
    """bölge dışını sil, aynı hareketli ataya bağlı parçaları tek ağda birleştir (çizim çok hızlanır)"""
    S = bpy.context.scene; GT_ = {'MESH', 'CURVE', 'FONT'}
    anim = lambda o: bool(o.animation_data and o.animation_data.action)
    def cx(o):
        b = [o.matrix_world @ V(c) for c in o.bound_box]; return min(p.x for p in b), max(p.x for p in b)
    chars = {g.root for g in CHR}
    def isch(o):
        while o: 
            if o in chars: return True
            o = o.parent
        return False
    keep = set(); obs = [o for o in S.objects if o.type in GT_ or o.type == 'LIGHT']
    for f in (f0, (f0+f1)//2, f1):
        S.frame_set(f)
        for o in obs:
            a, b = cx(o) if o.type != 'LIGHT' else (o.matrix_world.translation.x,)*2
            if b > reg[0] and a < reg[1] or o.type == 'LIGHT' and o.data.type == 'SUN': keep.add(o)
    bpy.data.batch_remove([o for o in obs if o not in keep and not isch(o)])
    S.frame_set(f0); dg = bpy.context.evaluated_depsgraph_get(); grp = {}
    for o in list(S.objects):
        if o.type not in GT_ or anim(o) or o.children: continue
        a = o.parent
        while a and not anim(a): a = a.parent
        grp.setdefault(a, []).append(o)
    n0 = len(S.objects)
    for a, L in grp.items():
        if len(L) < 2: continue
        new = []
        for o in L:
            m = o.matrix_local.copy(); p = o.parent
            while p and p is not a: m = p.matrix_local @ m; p = p.parent
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(m)
            q = bpy.data.objects.new("J", me); q.visible_shadow = o.visible_shadow; S.collection.objects.link(q); new.append(q)
        with bpy.context.temp_override(active_object=new[0], object=new[0], selected_objects=new, selected_editable_objects=new): bpy.ops.object.join()
        if a: new[0].parent = a
    bpy.data.batch_remove([o for L in grp.values() if len(L) > 1 for o in L])
    S["opt"] = "%d->%d" % (n0, len(S.objects))
