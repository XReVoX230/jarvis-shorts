# ts3_parts.py: kola kutusu, savaş uçağı, mahalle
def can(par=None, loc=(0, 0, 0), s=1, lab=True):
    c = empty("can", par, loc); c.scale = (s,)*3; al = mat("#d8dde2", .22, metal=1); r = .13
    loft("cb", [(-.205, r*.72, r*.72), (-.2, r*.8, r*.8), (-.17, r, r), (.16, r, r), (.195, r*.84, r*.84)], mat("#12a7a0", .22, coat=.8, metal=.35), c, n=40)
    loft("cr", [(.19, r*.84, r*.84), (.2, r*.88, r*.88), (.212, r*.88, r*.88), (.214, r*.8, r*.8), (.2, r*.78, r*.78)], al, c, n=40); loft("cbm", [(-.212, r*.7, r*.7), (-.2, r*.78, r*.78)], al, c, n=40)
    loft("bnd", [(-.125, r+.0005, r+.0005), (-.124, r+.002, r+.002), (-.096, r+.002, r+.002), (-.095, r+.0005, r+.0005)], mat("#ffb020", .3, coat=.6), c, n=40)
    tube("tab", [(-.03, -.03, .216), (.03, -.03, .216), (.03, .03, .216), (-.03, .03, .216)], .007, al, c, cyc=True)
    if lab: text3("lb", "FIZZO", .092, mat("#fff8e8", .3, coat=.5), c, (0, 0, .03), ext=.02, bev=.004, wrap=r+.001)
    return c
def jet(name='jet'):
    J = empty(name)
    gr = mat("#8d9aa5", .42, metal=.25, coat=.25); dk = mat("#59656f", .45, metal=.3); bl = mat("#20262b", .5)
    loft("fus", [(-3.6, .01, .01, 0, -.04), (-3.45, .06, .06, 0, -.04), (-3.0, .19, .19, 0, -.02), (-2.3, .34, .34), (-1.4, .46, .48, 0, .03), (-.6, .55, .52, 0, .03), (.6, .55, .5, 0, .03), (1.8, .42, .42, 0, .06), (2.8, .24, .27, 0, .12), (3.3, .12, .15, 0, .16)], gr, J, axis='y', p=2.3, sub=1)
    loft("nosec", [(-3.62, .005, .005, 0, -.04), (-3.45, .063, .063, 0, -.04), (-3.02, .192, .192, 0, -.02)], bl, J, axis='y', sub=1); capsule("pit", .012, .012, .5, dk, J, (0, -3.55, -.04)).rotation_euler = (R(90), 0, 0)
    ball("cnp", (.27, .85, .36), mat("#2b5468", .04, coat=1, metal=.5), J, (0, -1.75, .38)); tube("cnf", [(0, -2.55, .42), (0, -1.75, .755), (0, -.95, .5)], .018, dk, J)
    for s in (-1, 1):
        loft("int", [(-1.05, .23, .4), (-1.0, .25, .42), (-.2, .24, .4), (.9, .12, .25)], gr, J, (s*.58, 0, -.03), axis='y', p=2.6, sub=1); loft("ink", [(-1.06, .19, .35), (-1.055, .19, .35)], bl, J, (s*.58, 0, -.03), axis='y', p=2.6)
        w = prism("wng", [(0, -.75), (s*2.5, .75), (s*2.5, 1.2), (0, 1.25)][::s], .09, gr, J, (s*.45, 0, .3), (0, R(s*9), 0)); prism("wtip", [(s*2.05, .47), (s*2.52, .75), (s*2.52, 1.22), (s*2.05, 1.24)][::s], .095, mat("#e2572c", .45), J, (s*.45, 0, .302), (0, R(s*9), 0))
        prism("stb", [(0, 0), (s*1.15, .6), (s*1.15, .95), (0, .8)][::s], .06, gr, J, (s*.12, 2.35, .2), (0, R(s*12), 0)); ball("tnk", (.13, .62, .13), dk, J, (s*1.7, .55, -.17)); box("pyl", (.05, .5, .2), dk, J, (s*1.7, .55, -.02))
        for y in (-.45, .75): loft("noz", [(-.24, .11, .11), (-.1, .15, .15), (.08, .14, .14)], bl, J, (s*.66, y, -.42)); q = ball("glw", (.09, .09, .05), mat("#ff9a3c", .4, emit=9), J, (s*.66, y, -.66), 16)
        capsule("lgw", .03, .03, .42, dk, J, (s*1.45, .9, -.42)); 
    prism("fin", [(0, 0), (1.0, 0), (1.15, 1.25), (.72, 1.25)], .07, gr, J, (0, 2.05, .35), (R(90), 0, R(90))); prism("fint", [(.62, 1.02), (1.12, 1.02), (1.15, 1.25), (.72, 1.25)], .078, mat("#e2572c", .45), J, (0, 2.05, .35), (R(90), 0, R(90)))
    for y, x in ((-2.0, 0), (1.0, 0), (.9, -1.45), (.9, 1.45)): capsule("leg", .035, .035, .5, dk, J, (x, y, -.75)); q = loft("whl", [(-.07, .12, .12), (-.06, .17, .17), (.06, .17, .17), (.07, .12, .12)], bl, J, (x, y, -.82), n=24); q.rotation_euler = (0, R(90), 0)
    return J
def yard(end):
    # yer
    obj("lawn", [(-40, -20, 0), (40, -20, 0), (40, 60, 0), (-40, 60, 0)], [(0, 1, 2, 3)], mat("#5c9e3a", .95))
    drive = lambda x, y: -3.6 < x < -1.5 and y < 11.7
    grass(-7, 8, -5.5, 12, 120000, .12, hole=drive); box("drv", (2.1, 26, .06), mat("#b9b3a8", .95, bump=.5), None, (-2.55, -4.8, .0), .01)
    house((.2, 14, 0)); house((-10, 16, 0), "#cfe3ea", "#5b6f8c"); house((10.5, 17, 0), "#f3c9b0", "#6d4b3d")
    for i, (x, y, s) in enumerate([(-5.4, 11.5, 1.35), (5.7, 12, 1.5), (-7, 20, 2), (3.8, 21, 2.2), (14, 9, 1.6), (-14, 9, 1.7)]): tree((x, y, 0), s, seed=i)
    for i, (x, y, z, s) in enumerate([(-9, 45, 15, 2.6), (6, 50, 20, 3.2), (15, 45, 12, 2.4), (-2, 55, 28, 3)]): keyt(cloud((x, y, z), s, i), "location", [(0, (x, y, z)), (end, (x+1.2, y, z), 'l')], 0, end, 8)
    for i in range(16):
        x = 1.2+i*.42
        prism("pk", [(-.12, 0), (.12, 0), (.12, .72), (0, .86), (-.12, .72)], .05, mat("#ffffff", .7), None, (x+1.4, 10.8, .03), (R(90), 0, 0), .01)
    box("rl", (6.8, .05, .09), mat("#ffffff", .7), None, (5.8, 10.86, .5))

def cutfix(cuts):
    """kesmelerde hareket bulanıklığı sızmasın: kesmeden önceki anahtar sabit"""
    bpy.context.scene.render.motion_blur_position = 'START'; C = {c-1 for c in cuts}
    for a in bpy.data.actions:
        for l in a.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for k in fc.keyframe_points:
                            if round(k.co.x) in C: k.interpolation = 'CONSTANT'
def coins(n, m, pos, seed=1, r=.075):
    """tek ağda n para: pos(i, rn) -> (x, y, z, eğim)"""
    rn = random.Random(seed); vs = []; fs = []
    for i in range(n):
        x, y, z, tl = pos(i, rn); M = Matrix.Translation((x, y, z)) @ Euler((rn.uniform(-tl, tl), rn.uniform(-tl, tl), rn.uniform(0, 6.28))).to_matrix().to_4x4(); b = len(vs); N = 18
        for rr, zz in ((r*.8, -.011), (r, -.011), (r, .011), (r*.86, .011), (r*.8, .005)): vs += [tuple(M @ V((rr*math.cos(6.2832*q/N), rr*math.sin(6.2832*q/N), zz))) for q in range(N)]
        for k in range(4): fs += [(b+k*N+q, b+k*N+(q+1) % N, b+(k+1)*N+(q+1) % N, b+(k+1)*N+q) for q in range(N)]
        fs += [tuple(b+4*N+q for q in range(N)), tuple(b+q for q in range(N))[::-1]]
    return obj("coins", vs, fs, m, smooth=False)
def dustmat(col, a=.8):
    m = mat(col, .97, alpha=.551)
    if m.get("soft"): return m
    m["soft"] = 1; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .5; r = nt.nodes.new("ShaderNodeMapRange"); r.interpolation_type = 'SMOOTHSTEP'
    r.inputs[1].default_value = .12; r.inputs[2].default_value = .92; r.inputs[3].default_value = a; r.inputs[4].default_value = 0; nt.links.new(lw.outputs["Facing"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Alpha"]); m.surface_render_method = 'DITHERED'; return m
def puff(c, t0, n, end, rad=1.0, seed=2, col="#efe3cb", life=34):
    rn = random.Random(seed)
    for i in range(n):
        a = rn.uniform(0, 6.28); d = ball("dst", 1, dustmat(col), None, n=24); s0 = t0+rn.random()*10; v = rn.uniform(.05, .12)
        for f in range(max(0, t0-2), end+1):
            t = max(0, f-s0+(6 if t0 <= 0 else 0)); r = .001 if (f < s0 and t0 > 0) or t > life else (.16+.5*(1-math.exp(-t/9)))*max(.001, 1-t/life); e = .5+v*22*rad*(1-math.exp(-t/14)); d.location = (c[0]+math.cos(a)*e, c[1]+math.sin(a)*e, c[2]+rn.uniform(.05, .06)*0+.12+t*.012); d.scale = (r, r, r*.8); d.keyframe_insert("location", frame=f); d.keyframe_insert("scale", frame=f)
        show(d, max(0, t0-1), end)

def debris(c, t0, n, end, seed=3, cols=("#5fa838", "#86bf45", "#7a5a36", "#5b4228"), v=1.0, up=1.0):
    """savrulan çim ve toprak parçaları"""
    rn = random.Random(seed); L = 2
    for i in range(n):
        a = rn.uniform(0, 6.28); w = rn.uniform(.012, .035); h = rn.uniform(.05, .13); k = i % len(cols)
        d = obj("deb", [(-w, 0, -h), (w, 0, -h), (w*.6, .02, h), (-w*.6, .02, h)], [(0, 1, 2, 3)], mat(cols[k], .9), None) if k < 2 else ball("deb", (w*1.5, w*1.2, w), mat(cols[k], .95), None, n=8)
        s0 = t0+rn.random()*9; r0 = rn.uniform(.3, 1.3); vr = rn.uniform(.05, .17)*v; vz = rn.uniform(.06, .2)*up; sp = rn.uniform(.2, .7)
        for f in range(max(0, t0-1), end+1):
            t = max(0, f-s0); e = r0+vr*(1-math.exp(-t*.05))/.05; d.location = (c[0]+math.cos(a)*e, c[1]+math.sin(a)*e, max(.03, .06+vz*t-.0035*t*t)); d.rotation_euler = (t*sp, t*sp*.7+i, a); d.keyframe_insert("location", frame=f); d.keyframe_insert("rotation_euler", frame=f)
        show(d, max(0, t0), end)
