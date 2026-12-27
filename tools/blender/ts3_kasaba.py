# "In this town..." kadrosu ve kasabası (kendi blok tasarımımız)
def bald(g): rm(g, "_hr", "_tf2")
def cluster(g, m, c, n, R0, r0, seed=1, nm="_cu"):
    rn = random.Random(seed)
    for i in range(n):
        z = 1-2*(i+.5)/n; a = i*2.39996; q = math.sqrt(1-z*z); r = r0*rn.uniform(.8, 1.2); ball(g.n+nm, r, m, g.head, (c[0]+R0*q*math.cos(a), c[1]+R0*q*math.sin(a), c[2]+R0*z), 12)
def topcurls(g, h, y0=-.3, zlow=.45, r0=.09, n=130, seed=8, side=True):
    """küp kafaya oturan kıvırcık saç"""
    rn = random.Random(seed); m = mat(h, .62, bump=.45)
    for i in range(n):
        u = (i+.5)/n; z = 1-u*1.25; a = i*2.39996; q = math.sqrt(max(0, 1-z*z)); x, y = q*math.cos(a), q*math.sin(a); k = 1/max(abs(x)/.4, abs(y)/.385, abs(z)/.36, .001); k = k*.86+.14*.4/max(q, .5); X, Y, Z = x*k, y*k+.015, .34+z*k
        if Y < -.2 and Z < .6: continue
        if Z < zlow and (Y < .02 or not side): continue
        r = r0*rn.uniform(.8, 1.25); ball(g.n+"_cu", r, m, g.head, (X, max(Y, y0-.04), Z), 14)
def lashes(g):
    m = mat("#1b1210", .5)
    for E, P, lid, Bq, x in g.eyes:
        for k in (0, 1): tube(g.n+"_la", [(x*(.085+.02*k), -.03, .07-.045*k), (x*(.125+.015*k), -.05, .1-.045*k), (x*(.15+.01*k), -.05, .125-.05*k)], .008, m, E)
def stache(g, h, w=.13):
    m = mat(h, .7, bump=.5)
    for x in (-1, 1): loft(g.n+"_ms", [(-.02, .03, .03), (.03, .05, .04), (w*.7, .042, .034, 0, .0), (w, .008, .008, 0, -.0)], m, g.head, (x*.012, -.385, .205), sub=1).rotation_euler = (0, x*R(104), 0)
def tie(g, h="#c8322b"):
    m = mat(h, .6); prism(g.n+"_ti", [(-.03, .0), (.03, 0), (.045, -.24), (0, -.3), (-.045, -.24)], .02, m, g.tor, (0, -.215, .47), (R(86), 0, 0), .005); box(g.n+"_tk", (.06, .035, .05), m, g.tor, (0, -.215, .5), .012)
    for x in (-1, 1): prism(g.n+"_co", [(0, 0), (x*.12, .05), (x*.11, -.05), (x*.02, -.07)][::x], .02, mat("#ffffff", .7), g.tor, (0, -.222, .53), (R(80), 0, 0), .005)
def skirt(g, h):
    loft(g.n+"_skr", [(-.3, .3, .27), (-.29, .315, .285), (-.12, .265, .23), (.02, .24, .2), (.03, .2, .17)], mat(h, .8, bump=.35), g.tor, p=3.5, n=40, sub=1)
def cast(k, name=None):
    n = name or k
    if k == 'kid': g = blok(n, style="none", hair="#2c1a12", skin="#d19a6c", pants="#33507f"); bald(g); topcurls(g, "#2c1a12", r0=.072, n=170); rm(g, "_poc"); glasses(g); g.root.scale = (.9,)*3
    if k == 'mom': g = blok(n, style="none", top="#f0b429", hair="#2c1a12", skin="#d19a6c", pants="#6b3f6e", shoe="#8c2f45"); bald(g); topcurls(g, "#2c1a12", zlow=-.12, r0=.088, n=260, seed=3); lashes(g); skirt(g, "#6b3f6e"); rm(g, "_str", "_poc"); g.root.scale = (1.06,)*3; [ball(n+"_nk", .022, mat("#f6efe2", .2, coat=1), g.tor, (.17*math.sin(a), .02-.2*math.cos(a), .585+.0*a), 12) for a in [R(-70+14*i) for i in range(11)]]
    if k == 'dad': g = blok(n, style="none", top="#4a86c5", hair="#2c1a12", skin="#c58c5f", pants="#4a4038", shoe="#3a2a20"); bald(g); topcurls(g, "#2c1a12", zlow=.58, r0=.066, n=170, seed=5); stache(g, "#2c1a12"); tie(g); rm(g, "_str", "_poc"); g.root.scale = (1.16,)*3
    if k == 'sis': g = blok(n, style="none", top="#e8618c", hair="#2c1a12", skin="#d19a6c", pants="#f3e3ea", shoe="#e8618c"); bald(g); topcurls(g, "#2c1a12", zlow=.56, r0=.066, n=150, seed=6); m = mat("#2c1a12", .62, bump=.45); [cluster(g, m, (x*.42, .05, .66), 26, .13, .075, 4) for x in (-1, 1)]; [ball(n+"_bw", (.06, .05, .05), mat("#ffd34d", .5), g.head, (x*.33, .0, .6), 14) for x in (-1, 1)]; lashes(g); skirt(g, "#e8618c"); rm(g, "_str", "_poc"); g.root.scale = (.74,)*3
    if k == 'gary': g = blok(n, style="none", top="#6a3fa0", hair="#b9b2a6", skin="#efb797", pants="#2a2536", shoe="#d8a53a"); bald(g); m = mat("#c9c2b4", .7, bump=.5); [cluster(g, m, (x*.39, .1, .3), 16, .09, .06, 2) for x in (-1, 1)]; stache(g, "#c9c2b4", .19); rm(g, "_str", "_poc"); gd = mat("#ffb52a", .22, metal=.8, coat=.5); [ball(n+"_ch", .026, gd, g.tor, (.2*math.sin(a), .0-.24*math.cos(a), .5-.17*max(0, math.cos(a))), 12) for a in [R(-80+11.5*i) for i in range(15)]]; loft(n+"_md", [(-.012, .06, .06), (.012, .06, .06)], gd, g.tor, (0, -.255, .28), axis='y'); g.root.scale = (1.1,)*3
    if k == 'mayor':
        g = blok(n, style="none", top="#2b2f45", hair="#e8e2d6", skin="#f0bfa0", pants="#20232f", shoe="#15161c"); bald(g); rm(g, "_str", "_poc"); H = g.head; bk = mat("#1c1e28", .45, bump=.2)
        loft(n+"_hb", [(.6, .5, .48), (.615, .53, .51), (.635, .53, .51), (.65, .4, .4)], bk, H, sub=1); loft(n+"_ht", [(.62, .33, .32), (.9, .32, .31), (1.1, .35, .34), (1.115, .3, .3)], bk, H, sub=1); loft(n+"_hr2", [(.65, .335, .325), (.74, .338, .328)], mat("#c8322b", .6), H, n=40)
        loft(n+"_sa", [(-.36, .055, .012), (.36, .055, .012)], mat("#c8322b", .5), g.tor, (0, -.225, .25), p=5).rotation_euler = (0, R(38), 0); mk = mat("#bfe6ef", .1, alpha=.45, coat=1); ball(n+"_om", (.17, .12, .13), mk, H, (0, -.37, .15)); tube(n+"_or", [(.165*math.cos(a), -.375, .15+.125*math.sin(a)) for a in [i*math.pi/7 for i in range(14)]], .018, mat("#38c1b8", .4), H, cyc=True); tube(n+"_oh", [(0, -.49, .1), (.05, -.5, -.1), (.2, -.36, -.25), (.33, -.1, -.35)], .025, mat("#38c1b8", .5), H); capsule(n+"_ot", .09, .09, .32, mat("#3fae5a", .3, coat=.6), g.tor, (.34, .02, .0)); capsule(n+"_ov", .035, .03, .06, mat("#c9ced4", .25, metal=1), g.tor, (.34, .02, .4)); g.root.scale = (1.1,)*3
    return g
PAL = ["#f2a65a", "#7fc8c2", "#e98a8a", "#f3d06b", "#8fb3e0", "#b79be0", "#9ccf86", "#f0c3a2"]
def floor_(par, w, d, h, col, i, door=False, lit=.5, rn=random):
    """tek kat: gövde + silme + çerçeveli pencereler"""
    F = empty("flr", par); y = -d/2; fr = mat("#fffaf0", .6); box("fw", (w, d, h), mat(col, .88, bump=.25), F, (0, 0, h/2), .015); box("fs", (w+.14, d+.14, .1), fr, F, (0, 0, h-.02), .02)
    for x in ((-w*.29, w*.29) if door else (-w*.29, 0, w*.29)):
        on = rn.random() < lit; gl = mat("#ffd98a", .3, emit=1.6) if on else mat("#5f8fb8", .08, coat=1); W = min(.78, w*.24)
        box("wf", (W+.16, .1, .98), fr, F, (x, y-.02, h*.52), .015); box("wg", (W, .06, .82), gl, F, (x, y-.06, h*.52), .004); box("wm", (.04, .05, .82), fr, F, (x, y-.09, h*.52), 0); box("wn", (W, .05, .04), fr, F, (x, y-.09, h*.52), 0); box("wl", (W+.3, .2, .07), fr, F, (x, y-.09, h*.52-.52), .012)
        if i % 2 == 0 and not door:
            for q in range(4): ball("flw", rn.uniform(.05, .075), mat(rn.choice(["#e8495f", "#ffce3a", "#f6f1ff", "#4f9a35"]), .8), F, (x-.27+.18*q, y-.17, h*.52-.43), 10)
    if door: box("df", (.86, .12, 1.62), fr, F, (0, y-.03, .81), .015); box("dr", (.68, .1, 1.5), mat("#a83a34", .5, coat=.3), F, (0, y-.08, .75), .02); ball("kn", .04, mat("#ffc94d", .2, metal=1), F, (.24, y-.16, .74), 12); box("st", (1.2, .5, .12), mat("#b8b0a4", .9), F, (0, y-.25, .06), .02); box("aw", (1.1, .5, .06), mat("#a83a34", .7), F, (0, y-.28, 1.78), .015)
    return F
def tower(loc, n, col, w=3.2, d=3.0, h=1.75, roof="#a8483a", rot=0, lit=.45, seed=0):
    """n katlı ev; T['F'] katlar, T['R'] çatı: grow() ile kat eklenir"""
    rn = random.Random(seed); T = empty("twr", None, loc, (0, 0, R(rot))); Fs = []
    for i in range(n): F = floor_(T, w, d, h, col, i, i == 0, lit, rn); F.location.z = i*h; Fs.append(F)
    Q = empty("rf", T, (0, 0, n*h)); m = mat(roof, .85, bump=.6)
    for s in (-1, 1): box("rs", (w*.63, d+.5, .14), m, Q, (s*w*.265, 0, w*.17), .03).rotation_euler = (0, s*R(33), 0)
    prism("gb", [(-w/2, 0), (w/2, 0), (0, w*.325)], d-.02, mat(col, .88, bump=.25), Q, (0, 0, 0), (R(90), 0, 0), .01); box("ch", (.36, .36, .9), mat("#9a5142", .9, bump=.5), Q, (w*.27, .3, w*.26), .02); loft("rw", [(-.03, .2, .2), (.03, .2, .2)], mat("#ffd98a", .3, emit=1.4), Q, (0, -d/2-.0, w*.13), axis='y')
    return dict(T=T, F=Fs, R=Q, h=h, n=n)
def grow(t, times, dur=9):
    """times: en üst katların belirme kareleri (alttan üste)"""
    k = len(times); base = t['n']-k; h = t['h']; f0, f1 = min(times)-1, max(times)+dur+6
    for f in range(f0, f1+1):
        z = base*h
        for i, s in enumerate(times):
            q = track([(s, 0), (s+dur, 1, 'b')], f); F = t['F'][base+i]; F.location.z = z; F.scale = (1+.12*math.sin(min(1, max(0, (f-s)/dur))*math.pi),)*2+(max(.001, q),); z += h*max(0, q); F.keyframe_insert("location", frame=f); F.keyframe_insert("scale", frame=f)
        t['R'].location.z = z; t['R'].keyframe_insert("location", frame=f)
    for i, s in enumerate(times): show(t['F'][base+i], s)
def street(end=8):
    obj("grd", [(-60, -30, -.01), (60, -30, -.01), (60, 90, -.01), (-60, 90, -.01)], [(0, 1, 2, 3)], mat("#5c9e3a", .95)); box("rd", (90, 4.2, .04), mat("#4b4e57", .92, bump=.6), None, (0, -1.2, .0), 0)
    for s in (-1, 1): box("sw", (90, 1.5, .14), mat("#cfc6b6", .9, bump=.4), None, (0, -1.2+s*2.85, .05), .02); box("kb", (90, .14, .18), mat("#efe8da", .8), None, (0, -1.2+s*2.12, .06), .02)
    for i in range(16): box("ln", (.9, .1, .01), mat("#f4e9c8", .8), None, (-15+2*i, -1.2, .027), 0)
    for x in (-7.6, 7.2):   # sokak lambası
        capsule("lp", .05, .04, 2.7, mat("#2c3b3a", .4, metal=.6), None, (x, .95, .1)); ball("lb", .17, mat("#ffe3a3", .3, emit=5), None, (x, .95, 2.95), 18); loft("lc", [(0, .2, .2), (.1, .03, .03)], mat("#2c3b3a", .4, metal=.6), None, (x, .95, 3.06))
    c = empty("mb", None, (2.2, 1.0, .12)); capsule("mp", .035, .035, .8, mat("#7a5333", .8), c); box("mx", (.24, .42, .24), mat("#3a6fc4", .45, coat=.4), c, (0, 0, .92), .05)
