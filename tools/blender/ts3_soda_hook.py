# 3D giriş v2: ilk karede olay var. A iniş | B büyüteç | C para yığını | D1 motor | D2 uçağa asılı
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py"): exec(open(B+q, encoding="utf-8").read())
END = 193; A, Bq, C, D1, D2 = 0, 32, 64, 104, 126
sc = reset(END); random.seed(4); lights(); yard(END)
gd = mat("#ffae0d", .25, metal=.55, coat=.6, emit=.18)
# --- uçak ---
J = jet(); P0 = V((.55, 3.2, 1.02))
def jpose(f):
    if f < Bq: z = track([(0, 2.3), (9, 1.0, 'l'), (12, .8), (18, 1.12), (24, 1.02)], f); return V((.55, 3.2, z)), (R(track([(0, -9), (9, -5, 'l'), (13, 7), (20, -2), (26, 0)], f)), R(track([(0, 7), (10, 0), (31, 0)], f)), R(34))
    if f < D2: s = .012*math.sin(f*2.3); return P0+V((s, 0, .012*math.sin(f*3.1))), (0, 0, R(34))
    t = f-D2; return V((.35+.004*t, 3.6-.01*t, 1.9+.021*t+.0002*t*t)), (R(-7+2*math.sin(f*.2)), R(5*math.sin(f*.16)), R(38))
for f in range(0, END+1): J.location, J.rotation_euler = jpose(f); J.keyframe_insert("location", frame=f); J.keyframe_insert("rotation_euler", frame=f)
# fiyat etiketi (uçağın burnunda sallanır)
tg = empty("tag", J, (0, -3.2, -.1)); tg.scale = (1.25,)*3; tube("tgs", [(0, 0, 0), (.02, 0, -.12), (0, 0, -.26)], .008, mat("#d8c9a8", .8), tg); prism("tgp", [(-.42, -.17), (.42, -.17), (.42, .13), (.1, .13), (0, .2), (-.1, .13), (-.42, .13)], .025, mat("#fff3d6", .8), tg, (0, 0, -.45), (R(90), 0, 0)); text3("tgt", "$33,000,000", .115, mat("#c8261b", .6), tg, (0, -.016, -.465), ext=.02, bev=.004)
keyt(tg, "rotation_euler", [(0, (0, 0, R(-34))), (END, (0, 0, R(-34)))], 0, 1)
for f in range(0, END+1): tg.rotation_euler = (0, R(16*math.sin(f*.3)*math.exp(-(f if f < Bq else f-D1 if f >= D1 else 0)/40)), R(-34)); tg.keyframe_insert("rotation_euler", frame=f)
# --- karakter ---
g = Guy("A", grip=(1, 1)); K = 'c'
wheel = {}
for f in range(D2, END+1): l, r_ = jpose(f); wheel[f] = l+Euler(r_).to_matrix() @ V((0, -2.0, -.8))
sw = lambda f: 13*math.sin((f-D2)*.21)
T = g.T
T['pos'] = [(0, (-1.0, .9, 0)), (5, (-1.0, .9, 0)), (14, (-1.35, .2, .35)), (20, (-1.45, -.1, 0)), (Bq-1, (-1.45, -.1, 0)), (C, (0, -8, 0), K), (C+1, (0, -8, 0)), (C+8, (0, -8, .55)), (C+14, (0, -8, .42)), (D1-1, (0, -8, .42)), (D1, (-9, 0, 0), K), (D2-1, (-9, 0, 0))]+[(f, tuple(wheel[f]+V((0, 0, -1.56))), 'l') for f in range(D2, END+1)]
T['turn'] = [(0, 140), (6, 150), (16, 15), (Bq-1, 5), (C, 0, K), (D1-1, 0), (D2, -12, K), (END, -4)]
T['lean'] = [(0, (0, 0, 0)), (6, (-8, 0, 0)), (14, (-20, 14, 0)), (22, (6, 0, 0)), (Bq-1, (0, 0, 0)), (C, (0, 0, 0), K), (D1-1, (0, 0, 0))]+[(f, (0, sw(f), 0), 'l') for f in range(D2, END+1, 2)]
T['head'] = [(0, (14, 0, 0)), (6, (16, 0, 0)), (16, (-10, 10, 0)), (Bq-1, (2, 0, 25)), (C, (6, 0, 0), K), (C+20, (0, -9, 8)), (D1-1, (4, 8, -8)), (D2, (-14, 0, 0), K), (150, (-18, 6, -10)), (172, (-6, -5, 14)), (END, (-12, 0, 0))]
T['hl'] = [(0, (-.36, -.06, .7)), (5, (-.36, -.1, .7)), (13, (-.5, -.2, 1.5)), (24, (-.4, -.25, 1.0)), (Bq-1, (-.38, -.2, .9)), (C, (-.42, -.2, 1.2), K), (C+10, (-.5, -.15, 1.52)), (D1-1, (-.5, -.15, 1.5)), (D2, (-.1, -.02, 1.6), K), (END, (-.1, -.02, 1.6))]
T['hr'] = [(0, (.36, -.06, .7)), (5, (.36, -.1, .7)), (13, (.5, -.15, 1.5)), (24, (.42, -.25, 1.05)), (Bq-1, (.4, -.2, .9)), (C, (.42, -.2, 1.2), K), (C+10, (.5, -.15, 1.52)), (D1-1, (.5, -.15, 1.5)), (D2, (.1, -.02, 1.6), K), (END, (.1, -.02, 1.6))]
ft = lambda s: [(0, (s*.13, 0, .075)), (Bq, (s*.13, 0, .075)), (D2-1, (s*.13, 0, .075))]+[(f, (s*.13-math.sin(R(sw(f)))*.5, .28*math.sin((f-D2)*.42+(1.6 if s > 0 else -1.5)), .1+.1*math.cos((f-D2)*.42+(1.6 if s > 0 else -1.5))), 'l') for f in range(D2, END+1, 2)]
T['fl'] = ft(-1); T['fr'] = ft(1)
T['eye'] = [(0, 1.15), (C, 1.05, K), (C+9, 1.22), (D1-1, 1.18), (D2, 1.2, K), (END, 1.2)]; T['brow'] = [(0, (1, -10)), (C, (.9, -8), K), (D2, (1.1, -14), K), (END, (1.1, -14))]
T['gaze'] = [(0, (0, .6)), (18, (0, 0)), (Bq-1, (.6, .3)), (C, (0, 0), K), (C+14, (-.6, -.2)), (C+24, (.6, -.2)), (D1-1, (0, 0)), (D2, (0, -.7), K), (152, (0, -.8)), (158, (0, 0)), (END, (0, -.3))]
T['mouth'] = [(0, (.9, 1.3)), (Bq-1, (.8, .8)), (C, (1.2, .8), K), (C+10, (1.45, 1.3)), (D1-1, (1.45, 1.15)), (D2, (1.2, 1.5), K), (150, (1.3, 1.1)), (165, (1.2, 1.6)), (END, (1.25, 1.2))]
g.blinks = [28, C+17, 157]; g.bake(0, END)
show(g.root, 0, Bq-1)
for x in [g.root]+list(g.root.children_recursive):   # B ve D1'de yok
    for f, h in ((Bq, True), (C, False), (D1, True), (D2, False)): x.hide_render = h; x.keyframe_insert("hide_render", frame=f); x.hide_viewport = h; x.keyframe_insert("hide_viewport", frame=f)
# --- uçuşan kutular ---
for i in range(34):
    c = can(None, (0, 0, 0), .85, i % 2 == 0); a = random.uniform(-2.9, .2); r0 = random.uniform(1.6, 3.4); x0 = .55+math.cos(a)*r0; y0 = 2.4+math.sin(a)*r0; sp = random.uniform(.12, .35); hz = random.uniform(.09, .19); t0 = 6+r0*1.2; v = random.uniform(.03, .075)
    for f in range(0, Bq): t = max(0, f-t0); c.location = (x0+math.cos(a)*v*t, y0+math.sin(a)*v*t, .17+max(0, hz*t-.005*t*t)); c.rotation_euler = (t*sp, t*sp*.6, i); c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_euler", frame=f)
    b2 = random.uniform(-3.4, 3.4); c2 = random.uniform(-1.5, 5); w = random.uniform(.05, .16)
    for f in range(D1, END+1): t = f-D1; c.location = (b2+.02*t*math.copysign(1, b2-.5), c2-.01*t, .14+max(0, w*t-.0022*t*t)); c.rotation_euler = (t*sp, t*sp*.6, i); c.keyframe_insert("location", frame=f); c.keyframe_insert("rotation_euler", frame=f)
    if abs(b2) < .7 and c2 < 1: c.scale = (.6,)*3
for s in (-1, 1):
    for y in (-.45, .75):   # motor alevi
        for r, L, h, e in ((.11, 1.0, "#ff6a00", 2.6), (.06, .7, "#ffd34d", 4)):
            fl = loft("flm", [(0, r, r), (-.12*L, r*1.15, r*1.15), (-.5*L, r*.7, r*.7), (-.85*L, .004, .004)], mat(h, .5, emit=e), J, (s*.66, y, -.6), n=16)
            for f in range(D1, END+1): q = track([(D1, .05), (D1+7, 1), (END, .9)], f); fl.scale = (1, 1, q*(1+.18*math.sin(f*2.1+y*3+s))); fl.keyframe_insert("scale", frame=f)
            show(fl, D1)
debris((.55, 3.0, 0), 9, 150, Bq-1, 2); debris((.55, 3.2, 0), D1, 170, D2+45, 5, v=1.2)
# --- B: ilan + büyüteç ---
Q = empty("ad", None, (30, -4, 1.5)); box("pg", (1.5, .02, 2.1), mat("#fdf0d2", .85, bump=.15), Q, (0, 0, 0), .004); box("bar", (1.5, .022, .5), mat("#12a7a0", .7), Q, (0, -.002, .72), .002); text3("t1", "FREE STUFF!", .185, mat("#fff8e8", .7), Q, (0, -.014, .72), ext=.01, bev=0)
for i, (n, q) in enumerate((("T-SHIRT", "75"), ("SHADES", "175"), ("JACKET", "1,450"))): text3("r", n, .1, mat("#2b2b33", .8), Q, (-.36, -.012, .3-.17*i), ext=.004, bev=0); text3("r2", q, .1, mat("#e2572c", .8), Q, (.42, -.012, .3-.17*i), ext=.004, bev=0)
text3("sm", "JET  7,000,000", .038, mat("#2b2b33", .8), Q, (.08, -.012, -.36), ext=.004, bev=0)
for i in range(5): box("ln", (1.1-.12*(i % 3), .004, .012), mat("#b9ab8c", .9), Q, (0, -.012, -.5-.055*i), 0)
mg = empty("mg", Q); tube("mr", [(.3*math.cos(a), 0, .3*math.sin(a)) for a in [i*math.pi/10 for i in range(20)]], .035, mat("#e0a63a", .22, metal=1), mg, cyc=True); capsule("mh", .04, .055, .5, mat("#3b2418", .35, coat=.6), mg, (0, 0, -.33)).rotation_euler = (R(180), 0, 0)
loft("ml", [(-.004, .285, .285), (.004, .285, .285)], mat("#fff6df", .25, coat=1), mg, axis='y', n=48); text3("mt", "JET", .17, mat("#c8261b", .6), mg, (0, -.012, .1), ext=.01, bev=.003); text3("mt2", "7,000,000", .098, mat("#2b2b33", .6), mg, (0, -.012, -.06), ext=.01, bev=.002)
loft("mgl", [(-.004, .29, .29), (.004, .29, .29)], mat("#dff4ff", .02, alpha=.03, coat=1), mg, (0, -.035, 0), axis='y', n=48)
keyt(mg, "location", [(Bq, (.75, -.16, .5)), (Bq+12, (.08, -.16, -.34), 'b'), (C, (.08, -.17, -.34))], Bq, C); keyt(mg, "rotation_euler", [(Bq, (0, R(-50), 0)), (Bq+12, (0, R(-24), 0), 'b'), (C, (0, R(-20), 0))], Bq, C)
# --- C: para yığını, içinden kafası çıkıyor ---
def heap(i, rn): a = rn.uniform(0, 6.28); q = math.sqrt(rn.random())*2.3; h = 1.12*math.exp(-(q/1.15)**2); return (q*math.cos(a), q*math.sin(a), h*rn.uniform(.9, 1)+.02, .5)
hp = coins(5200, gd, heap); hp.location = (0, -8, 0); mnd = loft("mnd", [(1.05*math.exp(-(q/1.15)**2)-.03, q, q) for q in [2.4-.12*i for i in range(20)]], mat("#b87400", .5, metal=.4), None, (0, -8, 0))
keyt(hp, "scale", [(C, (1, 1, .62)), (D1, (1, 1, 1.02))], C, D1); keyt(mnd, "scale", [(C, (1, 1, .62)), (D1, (1, 1, 1.02))], C, D1)
for i in range(90):
    q = coins(1, gd, lambda i, rn: (0, 0, 0, 0)); x = random.gauss(0, .8); y = -8+random.gauss(.25, .5); x += (.55 if x > 0 else -.55) if y < -7.8 else 0; t0 = C-22+random.random()*56; w = random.uniform(4, 10); fl = 1.05*math.exp(-((x*x+(y+8)**2)/1.3))
    for f in range(C-1, D1+1): d = f-t0; z = 4.4-.12*max(0, d); q.location = (x, y, z if z > fl else -1); q.rotation_euler = (f/w, f/w*.7, i); q.keyframe_insert("location", frame=f); q.keyframe_insert("rotation_euler", frame=f)
    show(q, C, D1-1)
# --- ışık + kamera ---
area((-2.2, -10.8, 3.2), (0, -8, 1.4), 80, 2.0, "#fff2df"); area((29.0, -6.4, 2.6), (30, -4, 1.3), 45, 1.4, "#fff4e2")
cam(0, Bq-1, [(0, (-1.55, -2.5, .45)), (31, (-1.4, -2.35, .55))], [(0, (.35, 2.4, 1.6)), (10, (.3, 2.4, 1.2)), (31, (.05, 2.4, 1.15))], 22, None, 4, [(0, .01), (8, .01), (10, .07), (22, .01), (31, 0)])
cam(Bq, C-1, [(Bq, (30.25, -6.6, 1.75)), (Bq+14, (30.08, -5.35, 1.2)), (C-1, (30.06, -5.2, 1.18))], [(Bq, (30.05, -4, 1.6)), (Bq+14, (30.07, -4, 1.14)), (C-1, (30.07, -4, 1.14))], 42, [(Bq, (30, -4.15, 1.15))], 2.8)
cam(C, D1-1, [(C, (.1, -10.7, 1.75)), (D1-1, (-.1, -11.6, 1.95))], [(C, (0, -8, 1.75)), (D1-1, (0, -8, 1.45))], 38, [(C, (0, -8.4, 1.6))], 3.5, [(C, .01), (D1, .004)])
cam(D1, D2-1, [(D1, (-1.3, .9, .42)), (D2-1, (-.9, 1.2, .38))], [(D1, (.45, 3.0, .75)), (D2-1, (.45, 3.0, .7))], 28, [(D1, (.0, 2.6, .5))], 3.5, [(D1, .006), (D2-1, .02)])
cam(D2, END, [(D2, (-.9, -3.2, 1.2)), (END, (-1.3, -3.6, 1.6))], [(f, tuple(wheel[f]+V((.25, 0, -.35)))) for f in range(D2, END+1)], 30, [(D2, tuple(wheel[D2])), (END, tuple(wheel[END]))], 5.6, [(D2, .012), (END, .004)])
cutfix((Bq, C, D1, D2))
