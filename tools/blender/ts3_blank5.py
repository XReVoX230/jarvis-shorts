# Odd Powers 1: Boş Kart. Zamanlar blank/timing.json + words.json'dan.
import json
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py", "ts3_kasaba.py", "ts3_blok2.py", "ts3_sahne.py", "ts3_saha.py"): exec(open(B+q, encoding="utf-8").read())
TM = json.load(open(B+"blank4\\timing.json")); WD = json.load(open(B+"blank4\\words.json"))["words"]; END = int(TM["end"]*30)
def BT(i): return W(1, 'My', 1) if i == 1.5 else W(11, 'battery')+2 if i == 11.5 else int(TM["starts"][i]*30) if i < len(TM["starts"]) else END
def W(i, w, n=0): L = [x for x in WD[i] if x["w"].lower().strip(".,!?'") == w.lower()]; return int((TM["starts"][i]+L[n]["s"])*30)
def WS(i): return [int((TM["starts"][i]+x["s"])*30) for x in WD[i]]
ORD = dict(A=0, B=1, Q=1.5, C=2, D=3, E=5, F=6, G=7, H=8, I=9, J=10, K=11, T=11.5, L=12, M=13, N=14); KS = list(ORD)
SET = globals().get('SET', 'A'); F0 = BT(ORD[SET]) if SET != 'A' else 0; F1 = (BT(ORD[KS[KS.index(SET)+1]])-1) if SET != 'N' else END; SPAN = (F0, F1); SEG = globals().get('SEG', SPAN); sc = reset(END); random.seed(8); CHR = []
PU, PD, CY, YE, OR = "#5b27c9", "#2a1266", "#00c8ff", "#ffd32e", "#ff7a1f"; LIT = mat("#ffd98a", .3, emit=1.6)
def at(o, ch, ks, st=1): keyt(o, ch, ks, F0, F1, st)
def new(k, n=None): g = cast(k, n or k+SET); CHR.append(g); return g
def glow(m, ks):       # malzemenin parlaklığını canlandır
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs["Emission Strength"]
    for f, v in ks: b.default_value = v; b.keyframe_insert("default_value", frame=f)
def bolt(n, s, m, par=None, loc=(0, 0, 0), rot=0): return prism(n, [(-.06*s, .5*s), (.2*s, .5*s), (.07*s, .12*s), (.25*s, .12*s), (-.12*s, -.52*s), (-.02*s, -.06*s), (-.2*s, -.06*s)][::-1], .09*s, m, par, loc, (R(90), R(rot), 0), .012*s)
def face(g, bc="#0a4a45", nob=False, out=0):   # kirpik iç ucu yukarı (kızgın durmasın), kaş koyu ve kalın
    for E, P, _, B, x in g.eyes:
        for o in E.children:
            if "_ul" in o.name:
                q = o.data.splines[0].points[4 if x < 0 else 0]; q.co = (-x*.056, -.014, .074, 1); o.data.bevel_depth = .007
        for o in B.children:
            o.data.bevel_depth = .015; o.data.materials[0] = mat(bc, .7); o.location.y -= out
            if nob: o.hide_render = True
    return g
for q in ("ts3_yuz.py", "ts3_giyim.py"): exec(open(B+q, encoding="utf-8").read())
BK, TQ = "#1b2036", "#12c9b8"
def noblush(g): [setattr(o, 'hide_render', True) for o in g.head.children if o.name.split('.')[0] == g.n+"_ck"]; return g
def base(nm, top, sleeve, pants, hs=1.12):
    g = person(nm, .95, lambda q: h_shag(q, TQ), skin="#e9a878", top=top, sleeve=sleeve, pants=pants, shoe="#ffffff", hair=BK, eye="#5a3520"); restyle(g, 'C', "#141828"); g.head.scale = (hs,)*3; return noblush(g)
def hero(n, eye=False):       # A: bomber
    a = base(n+SET, YE, "#33407a", "#5b6078"); bolt(a.n+"_bo", .25, mat(PU, .5), a.tor, (0, -.165, .24)); hood(a); strings(a); bomber(a, "#33407a", "#1b2350"); cargo(a, "#5b6078"); sneak(a); eye and geye(a); return a
def hero2(n, eye=True):       # C: uzun mont, güçlü hâl
    c = base(n+SET, "#2a2c3c", "#5b3fae", "#3a3d52"); coat(c, "#5b3fae"); scarf(c, YE); cargo(c, "#3a3d52"); sneak(c, "#14151c", TQ, "#e8e8f0"); gloves(c); eye and geye(c); return c
def geye(g, f0=None):   # parlayan göz
    E, P, _, BR, x = g.eyes[1]
    for r, e in ((.05, 5), (.026, 9)): o = flat(g.n+"_gl", oval(r, r*1.3), mat(CY if e == 5 else "#ffffff", .3, emit=e), P, (0, -.016-.004*(e == 9), 0), .008); f0 and show(o, f0)
def bro(n):
    g = person(n+SET, 1.1, h_swept, skin="#e0a070", top="#23252f", sleeve="#8a231c", pants="#4a4f63", shoe="#e2452f", hair="#0b8f84", eye="#5a3520"); prism(g.n+"_fl", [(-.075, -.11), (.075, -.11), (.1, 0), (.04, .03), (.035, .14), (-.04, .06), (-.09, .02)], .03, mat(OR, .5, emit=.5), g.tor, (0, -.155, .33), (R(90), 0, 0), .008)
    restyle(g, 'A', "#063b36"); g.head.scale = (1.1,)*3; bomber(g, "#8a231c", "#2a1012", OR, False); cargo(g, "#4a4f63", OR); sneak(g, "#f4f4f8", OR); nob = SET not in "ABQC"
    if nob: [setattr(o, 'hide_render', True) for e in g.eyes for o in e[3].children]
    return noblush(g)
def mom(n):
    g = person(n+SET, 1.06, h_long, skin="#e9a878", top="#fff3e0", sleeve="#8a4fd0", pants="#e9a878", shoe="#5a2f8a", hair="#0b8f84", eye="#5a3520", girl=True); restyle(g, 'A', "#063b36"); g.head.scale = (1.1,)*3; openjk(g, "#8a4fd0", long=.56, col="#a56be8"); b_skirt(g, "#3b2a6a"); ball(g.n+"_nk", .03, mat("#28e0ff", .2, emit=1.5), g.tor, (0, -.17, .47), 12)
    for e in g.eyes: [setattr(o.location, 'y', o.location.y-.05) for o in e[3].children]
    return g
def fly(n):
    g = person(n+SET, .92, h_pig, skin="#8d5a3a", top="#ffffff", sleeve="#ff5f9f", pants="#4a5a8c", shoe="#ff6fae", hair="#3a1d14", eye="#3b2a20", girl=True); restyle(g, 'A', "#1d0f0a"); g.head.scale = (1.1,)*3; bomber(g, "#ff5f9f", "#c23372", "#ffffff", False, .56); sneak(g, "#ffffff", "#ff5f9f"); return g
def kids():
    L = [new(k) for k in ('x1', 'x2', 'x3', 'x4')]
    for g, c in zip(L, ("#e2452f", "#2f7fe0", "#3fae5a", "#ff9a2f")): restyle(g, 'A', "#160f0c"); g.head.scale = (1.08,)*3; sneak(g, "#f4f4f8", c); strings(g) if c in ("#2f7fe0", "#ff9a2f") else None; hood(g, "#2f7fe0" if c == "#2f7fe0" else "#e8842a") if c in ("#2f7fe0", "#ff9a2f") else None
    return L
def card(kind, s=1, par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    c = empty("cd", par, loc, rot); c.scale = (s,)*3; rbox("c1", (.62, .035, .9), mat("#ffc531" if kind != 'blank' else "#dfe6f2", .25, metal=.5, coat=.6), c, (0, 0, 0), .05); rbox("c2", (.54, .02, .82), mat("#fffdf6", .6, emit=.12), c, (0, -.016, 0), .04)
    if kind == 'fire': rbox("c3", (.46, .012, .5), mat("#ffb347", .6), c, (0, -.026, .06), .03); prism("c4", [(-.1, -.17), (.1, -.17), (.15, 0), (.07, .04), (.05, .2), (-.06, .08), (-.14, .02)], .02, mat("#e2452f", .5, emit=.5), c, (0, -.036, .06), (R(90), 0, 0), .006); text3("c5", "FIRE", .13, mat("#2b2350", .7), c, (0, -.03, -.3), ext=.01, bev=0)
    if kind == 'bolt': rbox("c3", (.46, .012, .5), mat("#b9a3ff", .6), c, (0, -.026, .06), .03); bolt("c4", .4, mat(PU, .5, emit=.3), c, (0, -.036, .06)); text3("c5", "ZAP", .13, mat("#2b2350", .7), c, (0, -.03, -.3), ext=.01, bev=0)
    if kind == 'fly': rbox("c3", (.46, .012, .5), mat("#8fe0ff", .6), c, (0, -.026, .06), .03); [flat("c4", oval(.13, .05), mat("#ffffff", .5, emit=.3), c, (x*.12, -.036, .08), .01) for x in (-1, 1)]; text3("c5", "FLY", .13, mat("#2b2350", .7), c, (0, -.03, -.3), ext=.01, bev=0)
    if kind == 'mom': c["_"] = 1; global MOMT; MOMT = text3("c5", "MOM", .2, mat("#2b2350", .7), c, (0, -.03, .02), ext=.01, bev=0)
    return c
def machine(loc=(0, 6, 0), s=1.0):
    """dev kart makinesi: 8 birim, ağız z=3.1"""
    M = empty("mc", None, loc); M.scale = (s,)*3; b = mat(PU, .35, coat=.6); d = mat(PD, .45, coat=.4); gd = mat("#ffc531", .25, metal=.75, coat=.5); wt = mat("#ffffff", .4)
    rbox("m0", (6.2, 3.6, .5), d, M, (0, 0, .25), .12); rbox("m1", (5.2, 3.0, 6.4), b, M, (0, 0, 3.6), .35, 6); rbox("m2", (4.3, .2, 2.1), d, M, (0, -1.5, 5.3), .2); [rbox("m3", (.3, 3.1, 6.2), gd, M, (x, 0, 3.6), .1) for x in (-2.55, 2.55)]
    text3("m4", "POWER", 1.0, mat(YE, .4, emit=1.4), M, (0, -1.66, 5.72), ext=.08); text3("m5", "CARDS", .8, mat("#ffffff", .4, emit=1.2), M, (0, -1.66, 4.82), ext=.08)
    rbox("m6", (3.5, .5, 1.5), gd, M, (0, -1.55, 3.0), .2, 6); rbox("m7", (3.0, .3, .95), mat("#0d0720", .8), M, (0, -1.72, 3.0), .14); rbox("m8", (2.8, .1, .1), mat(CY, .3, emit=5), M, (0, -1.9, 3.38), .03); rbox("m9", (3.1, 1.1, .14), gd, M, (0, -2.1, 2.42), .05)
    [ball("ey", (.42, .16, .5), wt, M, (x, -1.52, 7.05), 26) for x in ()]
    ball("dm", (1.9, 1.4, 1.5), mat("#8d5bff", .12, coat=1, emit=.25), M, (0, 0, 6.9), 40); bolt("db", 2.1, mat(YE, .3, emit=2.2), M, (0, -.9, 8.9))
    bs = [];
    for i in range(9):
        for x in (-2.2, 2.2): bs.append(ball("bl", .13, mat(("#ffd32e", "#ff6fae", "#28e0ff")[i % 3], .3, emit=3), M, (x, -1.62, 1.0+.72*i), 14))
    for i in range(3): rbox("bt", (.62, .2, .62), mat(("#e2452f", "#ffd32e", "#38c96a")[i], .3, coat=.6, emit=.4), M, (-1.1+1.1*i, -1.55, 1.35), .12)
    capsule("lv", .1, .1, 1.7, mat("#c9ced4", .25, metal=.9), M, (2.9, -.4, 3.4)); ball("lb", .32, mat("#e2452f", .3, coat=.7), M, (2.9, -.4, 5.3), 22); return M
def shake(M, loc, f0, f1, a=.05): at(M, "location", [(F0, loc), (max(F0+1, f0), loc)]+[(f, (loc[0]+a*math.sin(f*2.3), loc[1], loc[2]+a*abs(math.sin(f*3.1))), 'l') for f in range(max(F0+2, f0+1), f1)]+[(f1, loc)])
def sign(states, loc=(0, 2.5, 2.9), s=1.0):
    """POWERS sayacı: [(kare, 'sayı', renk)]"""
    c = empty("sg", None, loc); c.scale = (s,)*3; rbox("s1", (3.0, .3, 2.0), mat(PD, .85), c, (0, 0, 0), .14); rbox("s2", (3.22, .2, 2.22), mat("#ffc531", .3, metal=.6, coat=.4), c, (0, .08, 0), .17); text3("s3", "POWERS", .42, mat(YE, .5, emit=1.2), c, (0, -.18, .62), ext=.03, bev=0); [capsule("s4", .08, .08, 3.2, mat("#8d939c", .4, metal=.6), c, (x, .1, -4.0)) for x in (-1.1, 1.1)]
    for i, (f, t, h) in enumerate(states):
        o = text3("s5", t, 1.02, mat(h, .5, emit=1.25 if SET in "GJ" else 1.8), c, (0, -.18, -.26), ext=.03, bev=.004); show(o, f, states[i+1][0]-1 if i+1 < len(states) else None)
        if f > F0+2: keyt(o, "scale", [(f, (1.55,)*3), (f+7, (1, 1, 1), 'b')], f, f+8)
    return c
def flame(par, loc, s=1, sd=0):
    e = empty("fl", par, loc); rn = random.Random(sd+5)
    def tongue(x, y, r, h, c, em, bx=0): loft("f1", [(-.12*s, r*.45*s, r*.45*s), (0, r*s, r*s), (h*.3*s, r*.9*s, r*.9*s, bx*.2*s, 0), (h*.6*s, r*.55*s, r*.55*s, bx*.6*s, 0), (h*.85*s, r*.22*s, r*.22*s, bx*.5*s, 0), (h*s, .005, .005, bx*.2*s, 0)], mat(c, .6, emit=em), e, (x*s, y*s, 0), n=18, sub=1)
    tongue(0, .04, .17, .62, "#f03a00", .55, .06); tongue(-.12, .02, .1, .4, "#f03a00", .55, -.08); tongue(.13, .02, .1, .44, "#f03a00", .55, .1); tongue(0, -.1, .115, .4, "#ff8a00", .7, -.04); tongue(-.08, -.1, .06, .26, "#ff8a00", .7, -.05); tongue(.01, -.17, .065, .23, "#ffd94a", .9, .02)
    keyt(e, "scale", osc(F0, F1, lambda f: (1+.1*math.sin(f*1.3+sd), 1+.1*math.sin(f*1.7+sd), 1+.25*math.sin(f*1.05+sd))), F0, F1, 2); keyt(e, "rotation_euler", osc(F0, F1, lambda f: (0, .12*math.sin(f*.8+sd), 0)), F0, F1, 2); return e
def smoke(c, f0, n=8, life=34, col="#6b6f7c", r=.12, up=.022):
    rn = random.Random(int(c[0]*10)+n)
    for i in range(n):
        o = ball("sm", r*rn.uniform(.7, 1.3), mat(col, .95), None, (0, 0, 0), 14); a = rn.uniform(0, 6.28); s0 = f0+i*2; keyt(o, "location", [(s0, c), (s0+life, (c[0]+.35*math.cos(a), c[1]+.2*math.sin(a), c[2]+up*life+rn.uniform(0, .2)))], s0, s0+life, 2); keyt(o, "scale", [(s0, (.2,)*3), (s0+8, (1, 1, 1)), (s0+life, (.02,)*3)], s0, s0+life, 2); show(o, s0, s0+life)
def ground(col="#5c9e3a", rd="#4b4e57"):
    obj("grd", [(-90, -40, -.01), (90, -40, -.01), (90, 120, -.01), (-90, 120, -.01)], [(0, 1, 2, 3)], mat(col, .95))
def plaza(): ground(); loft("pz", [(0, 13, 13), (.03, 13, 13)], mat("#d8cdb8", .9, bump=.35), None, (0, 3, 0), n=72); [loft("pr", [(.03, r, r), (.04, r-.14, r-.14)], mat("#b9ab92", .9), None, (0, 3, 0), n=72) for r in (4.4, 8.2)]; [box("pt", (.03, 26, .004), mat("#b9ab92", .9), None, (x, 3, .034), 0) for x in (-3, -1.5, 0, 1.5, 3)]
def town(y=13, lit=.4, w=1): [tower((x, y+(i % 2)*2.5, 0), n, PAL[(i*3+1) % 8], seed=30+i, lit=lit) for i, (x, n) in enumerate([(-11, 4), (-7.2, 3), (-3.6, 5), (0, 3), (3.7, 4), (7.4, 3), (11, 5)])]
def sky(): [cloud((x, 60, z), s, i) for i, (x, z, s) in enumerate([(-16, 26, 3), (10, 31, 3.4), (26, 24, 3), (-2, 40, 2.6)])]
DAY = dict(sun=(50, 0, -22), power=5.4, sky="#3a9cff", warm="#ffe6c0", fill=.85); NIGHT = dict(sun=(48, 0, -30), power=3.0, sky="#1a2470", warm="#b9c8ff", fill=1.15)
def night():
    lights(**NIGHT); r = next(n for n in sc.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp; r.elements[0].color = hexc("#6a5fc8"); r.elements[1].color = hexc("#121c56"); r.elements[1].position = .4; rn = random.Random(2)
    for k in range(60): ball("str", rn.uniform(.08, .2), mat("#ffffff", 1, emit=3), None, (rn.uniform(-40, 40), 70, rn.uniform(8, 60)), 6)
exec(open(B+"ts3_film.py", encoding="utf-8").read())
def day():
    lights(sun=(50, 0, -36), power=4.0, sky="#2f86f0", warm="#ffdca8", fill=.62); film(.28, .5, 1.6); fog(.004, "#dfeaff", (-22, -12, 0), (22, 34, 14), end=60); area((4.5, 3.5, 5), (0, 0, 1.2), 260, 3, "#9fc4ff")
_night = night
def night(f=.014):
    NIGHT.update(power=2.1, fill=.95, sky="#141a58", warm="#9fb4ff"); _night(); film(.5, .55); fog(f, "#9fb0ff", (-16, -14, 0), (16, 40, 11), end=50)

hopz = lambda f, a=.2, p=.36, ph=0: a*abs(math.sin(f*p+ph))

# ---------- A: dev makine ----------
if SET == 'A':
    day(); plaza(); town(17); sky(); M = machine((0, 7.4, 0), 1.4); shake(M, (0, 7.4, 0), 0, F1, .035)
    h = hero('h'); act(h, 0, pos=(-.15, -.4, 0), turn=[(0, 168), (24, 168), (34, 12)], hl=[(0, (-.5, -.3, 1.4)), (24, (-.45, -.3, 1.3)), (34, (-.4, -.35, 1.1))], hr=[(0, (.5, -.3, 1.4)), (24, (.45, -.3, 1.3)), (36, (.42, -.3, 1.6), 'b')], head=[(0, (18, 0, 0)), (26, (10, 0, 0)), (36, (2, 0, 0))], eye=1.15, mouth=(1.3, .5), smile=1.8, brow=(1, -6))
    K = kids(); cs = ('fire', 'bolt', 'fly', 'bolt')
    for i, (k, x, y) in enumerate(zip(K, (-1.5, 1.25, -2.4, 2.35), (1.3, .9, 2.8, 2.6))):
        t0 = (2, 14, 30, 44)[i]; act(k, 0, pos=osc(0, F1, lambda f, x=x, y=y, i=i: (x, y, hopz(f, .28, .3, i))), turn=osc(0, F1, lambda f, i=i: 10*math.sin(f*.1+i)), hl=(-.4, -.3, 1.5), hr=(.4, -.3, 1.62), eye=1.2, mouth=(1.4, .8), smile=1.8, brow=(1.2, -6)); c = card(cs[i], .8); show(c, max(0, t0-2)); p1 = (x+.38, y-.35, 1.95); at(c, "location", [(0, (0, 4.4, 4.2))]+[(f, tuple(V((0, 4.4, 4.2)).lerp(V(p1), (f-t0)/16)+V((0, 0, 1.8*math.sin(math.pi*(f-t0)/16)))), 'l') for f in range(max(1, t0), t0+17)]+[(f, (p1[0], p1[1], p1[2]+hopz(f, .28, .3, i)), 'l') for f in range(t0+17, F1+1)]); at(c, "rotation_euler", [(max(0, t0), (6, 9, 4)), (t0+16, (0, 0, 0), 'l')])
    c = card('fire', 1.0); tc = W(0, "card"); show(c, tc-10); at(c, "location", [(tc-10, (0, 4.4, 4.2)), (tc+4, (.42, -2.6, 1.75), 'l'), (F1, (.5, -3.1, 1.9), 'l')]); at(c, "rotation_euler", [(tc-10, (7, 5, 9)), (tc+4, (0, R(-10), R(8)), 'l'), (F1, (0, R(10), R(-8)))])
    [burst((0, 4.1, 4.2), t, 14, (YE, CY, "#ff6fae"), .05, .09, .1, 26) for t in (2, tc-10)]
    cam(0, 33, [(0, (.7, -4.4, .5)), (33, (.4, -4.0, .75))], [(0, (0, 4, 4.4)), (33, (0, 4, 4.1))], 23, None, 4, [(0, .05), (8, .008)]); cam(34, F1, [(34, (-.6, -4.6, .8)), (F1, (0, -5.2, 1.4))], [(34, (0, 3, 3.1)), (F1, (0, 2, 2.6))], 24, None)
# ---------- B: 412 güç, abim ateş ----------
if SET == 'B':
    day(); plaza(); town(12); sky(); fb = W(1, "My", 1); sg = sign([(F0, "412", "#ffffff")], (0, 3.4, 2.7), 1.0); K = kids()
    f1 = fly('f'); act(f1, F0, pos=[(F0, (-3.2, 1.6, 2.6)), (fb, (2.6, .4, 3.0), 'l')], turn=60, lean=(-62, 0, 0), hl=(-.3, -.5, 1.7), hr=(.3, -.5, 1.7), fl=(-.12, .7, .5), fr=(.12, .8, .6), smile=1.8, mouth=(1.3, .6)); act(f1, fb, pos=(0, 90, 0))
    act(K[1], F0, pos=(-1.2, .6, 0), turn=16, hl=(-.4, -.1, 1.72), hr=(.4, -.1, 1.72), crouch=osc(F0, fb, lambda f: .05+.04*math.sin(f*.4)), brow=(.2, 12), mouth=(1.3, .3), smile=1.6); cr = empty("car", None, (-1.2, .6, 1.78)); rbox("k1", (1.7, .8, .4), mat("#e2452f", .3, coat=.7), cr, (0, 0, .25), .12); rbox("k2", (.95, .74, .36), mat("#9fd8ef", .1, coat=1), cr, (0, 0, .58), .12); [loft("k3", [(-.06, .19, .19), (.06, .19, .19)], mat("#1c1e24", .7), cr, (x, y, .08), axis='y') for x in (-.52, .52) for y in (-.38, .38)]; at(cr, "location", osc(F0, F1, lambda f: (-1.2, .6, 1.76-.04*math.sin(f*.4))))
    act(K[0], F0, pos=osc(F0, F1, lambda f: (1.25, .8, .5+.12*math.sin(f*.2))), turn=-14, hl=(-.5, -.2, 1.3), hr=(.5, -.2, 1.3), fl=(-.12, .1, .2), fr=(.12, -.1, .15), smile=1.7, mouth=(1.2, .3)); at(loft("au", [(-.02, .5, .5), (.02, .55, .55)], mat("#b48cff", .3, emit=1.6), None, (1.25, .8, .2), n=40), "location", osc(F0, F1, lambda f: (1.25, .8, .22+.12*math.sin(f*.2))))
    cam(F0, F1, [(F0, (.5, -4.3, 1.2)), (F1, (0, -4.7, 1.7))], [(F0, (0, 1.5, 2.3)), (F1, (0, 1.5, 2.2))], 26, None)
# ---------- Q: mutfakta ateş ----------
def kitchen():
    wl = mat("#2f8a86", .9, bump=.2); wh = mat("#f4ead6", .55, coat=.2); wd = mat("#a8683a", .6, bump=.3); st = mat("#c9ced4", .25, metal=.9); dk = mat("#23242c", .4, coat=.4); rd = mat("#d8432f", .35, coat=.6)
    box("kw", (9, .2, 5), wl, None, (0, 2.6, 2.5), 0); [box("kw", (.2, 9, 5), wl, None, (s*3.1, -1.5, 2.5), 0) for s in (-1, 1)]; box("kc", (9, 9, .2), mat("#e9dcc2", .9), None, (0, -1, 4.3), 0)
    [box("kt", (.8, .8, .04), mat("#f0e6d0" if (i+j) % 2 else "#3b8f8a", .35, coat=.5), None, (-2.8+.8*i, -4+.8*j, -.02), .004) for i in range(8) for j in range(9)]
    for x in (-2.35, -1.45, 1.4, 2.35): rbox("cb", (.88, .8, .92), wh, None, (x, 2.1, .46), .03); rbox("cd", (.74, .05, .72), mat("#e6d8bb", .6), None, (x, 1.68, .46), .03); ball("ck", .035, st, None, (x+.26, 1.62, .66), 12)
    box("ct", (6, .95, .09), wd, None, (0, 2.06, .97), .02); rbox("ov", (1.0, .86, .94), dk, None, (0, 2.06, .47), .04); rbox("og", (.72, .04, .44), mat("#ff9a3a", .3, emit=.8), None, (0, 1.61, .42), .03); [ball("ob", .045, rd, None, (-.33+.22*i, 1.6, .82), 12) for i in range(4)]
    for x in (-2.35, -1.45, 2.35): rbox("ub", (.86, .5, 1.0), wh, None, (x, 2.3, 2.75), .03); rbox("ud", (.72, .05, .84), mat("#e6d8bb", .6), None, (x, 2.03, 2.75), .03); ball("ck", .035, st, None, (x+.25, 1.98, 2.45), 12)
    rbox("wf", (1.7, .16, 1.35), wh, None, (.45, 2.5, 2.25), .03); box("wg", (1.5, .05, 1.15), mat("#5a4bd8", .4, emit=.9), None, (.45, 2.42, 2.25), 0); box("wg", (1.5, .04, .42), mat("#ff8a5a", .4, emit=1.1), None, (.45, 2.4, 1.89), 0); [box("wb", s_, wh, None, (.45, 2.38, 2.25), 0) for s_ in ((.06, .05, 1.2), (1.5, .05, .06))]
    rbox("fr", (.95, .85, 2.3), rd, None, (2.3, .95, 1.15), .12, 6); box("fl", (.96, .02, .03), dk, None, (2.3, .52, 1.55), 0); capsule("fh", .03, .03, .5, st, None, (1.93, .48, .8)); [box("fn", (.2, .015, .24), mat(c, .8, emit=.05), None, (2.3+x, .515, z), .003) for x, z, c in ((-.15, 1.85, "#ffe37a"), (.18, 1.95, "#ff9ac0"), (.12, 1.15, "#9fe0ff"))]
    rbox("ts", (.42, .28, .3), rd, None, (-1.55, 1.95, 1.17), .07); [box("tt", (.26, .04, .22), mat("#2a1a12", .95, bump=.6), None, (-1.55, 1.9+.1*i, 1.36), .02) for i in range(2)]; loft("pn", [(0, .2, .2), (.07, .26, .26), (.075, .24, .24), (.03, .19, .19)], dk, None, (.0, 2.0, 1.02)); capsule("ph", .025, .02, .35, dk, None, (.22, 1.9, 1.07)).rotation_euler = (0, R(80), 0); loft("jr", [(0, .1, .1), (.3, .1, .1), (.34, .07, .07)], mat("#ffd32e", .3, coat=.6), None, (-2.4, 1.95, 1.02)); [ball("ap", .08, mat("#7fc04a", .4, coat=.4), None, (1.35+.13*i, 1.9+.05*(i % 2), 1.1), 14) for i in range(3)]
    capsule("lc", .012, .012, 1.0, dk, None, (0, .7, 3.3)); loft("ls", [(0, .42, .42), (.05, .4, .4), (.3, .1, .1)], rd, None, (0, .7, 3.05), n=36); ball("lb", .11, mat("#ffdf9a", .3, emit=5), None, (0, .7, 3.06), 16); loft("sd", [(0, .16, .16), (.07, .18, .18)], wh, None, (-1.1, .2, 4.1), n=30)
if SET == 'Q':
    lights(sun=(60, 0, 150), power=.35, sky="#1a1c46", warm="#8fa8ff", fill=.5); kitchen(); fi = F0+7; film(.5, .5); fog(.018, "#ffe8d0", (-3, -5, 0), (3, 2.5, 4.2), end=14)
    lp = spot((0, .7, 3.0), (0, .3, 0), 210, 105, "#ffc887", .6, .12); energy(lp, [(F0, 420), (fi, 420), (fi+4, 150)]); area((.45, 2.1, 2.3), (0, 0, 1.4), 28, 1.2, "#7f7bff"); area((-1.6, -3.0, 2.4), (0, 0, 1.3), 55, 1.5, "#ffd9b0")
    b = bro('b'); kz = lambda f: .02*math.sin(f*.8); act(b, F0, pos=(0, 0, 0), crouch=[(F0, .02), (F0+5, .16), (fi+3, 0, 'b')], turn=[(F0, -16), (fi+4, 4, 'b')], lean=[(F0, (0, 0, 0)), (F0+5, (14, 0, 0)), (fi+4, (-7, 0, 0), 'b')], hl=[(F0, (-.36, -.3, 1.0)), (F0+5, (-.13, -.42, .82)), (fi+4, (-.62, -.38, 1.42), 'b')]+[(f, (-.62+kz(f), -.38, 1.42+kz(f+2))) for f in range(fi+6, F1+1, 2)], hr=[(F0, (.36, -.3, 1.0)), (F0+5, (.13, -.42, .82)), (fi+5, (.62, -.38, 1.42), 'b')]+[(f, (.62+kz(f+1), -.38, 1.42+kz(f))) for f in range(fi+7, F1+1, 2)], brow=[(F0, (.2, 12)), (fi+3, (1.0, 10), 'b')], eye=[(F0, .95), (fi+4, 1.25, 'b')], gaze=[(F0, (0, -.6)), (fi, (0, -.6)), (fi+4, (0, 0)), (fi+16, (.9, .2))], smile=[(F0, 1), (fi+4, 2)], mouth=[(F0, (1, .02)), (fi, (1, .02)), (fi+4, (1.5, .95), 'b')], head=[(F0, (-12, 0, 0)), (F0+5, (-16, 0, 0)), (fi+5, (7, 0, 0), 'b'), (F1, (4, 7, 0))])
    h = hero('h'); act(h, F0, pos=[(F0, (1.62, .1, 0)), (fi+2, (1.62, .1, 0)), (fi+12, (1.36, .1, 0), 'b')], turn=-26, lean=[(F0, (0, -4, 0)), (fi+12, (0, -14, 0))], hl=[(fi, (-.36, -.1, .7)), (fi+12, (-.3, -.35, 1.25), 'b')], hr=(.36, -.1, .7), eye=[(F0, 1), (fi+3, 1.45, 'b')], gaze=(-.7, .2), brow=(1.2, -14), smile=-1, mouth=[(fi, (.8, .1)), (fi+6, (.9, .8), 'b')])
    for s in (-1, 1):
        g_ = fire(None, (s*.68, -.48, 1.63), .4, 1.15, 3); show(g_, fi+1); at(g_, "scale", [(F0, (.1,)*3), (fi+1, (.1,)*3), (fi+5, (1.35, 1.35, 1.6), 'b'), (fi+11, (1, 1, 1))]+[(f, (1+.05*math.sin(f*1.1+s), 1, 1+.1*math.sin(f*.9+s))) for f in range(fi+13, F1+1, 2)])
        p = point((s*.66, -.62, 2.0), 0, "#ff7a22", .18); energy(p, [(F0, 0), (fi, 0), (fi+3, 90)]+[(f, 40+11*math.sin(f*1.7+s)+9*math.sin(f*2.9)) for f in range(fi+7, F1+1, 2)]); sparks((s*.66, -.5, 1.8), fi+2, F1, 34, r=.25, up=.055, seed=4+s)
    shower((0, -.3, 1.55), fi+1, 40, "#ffb040", .06, .011, 9, 22); dust((-1.8, -2, .4), (1.8, 1.2, 3), 30, "#ffd8a0")
    cam(F0, F1, [(F0, (.5, -3.5, .75)), (fi, (.42, -3.3, .8)), (F1, (-.18, -2.55, 1.0))], [(F0, (0, .3, 1.45)), (F1, (.05, .2, 1.72))], 25, [(F0, (0, -.3, 1.4))], 2.0, [(F0, .002), (fi, .002), (fi+2, .05), (fi+11, .004)])
# ---------- C: kaşlar gitti ----------
if SET == 'C':
    lights(sun=(60, 0, 150), power=.35, sky="#1a1c46", warm="#8fa8ff", fill=.5); kitchen(); film(.5, .5); fog(.03, "#cfd0d8", (-3, -5, 0), (3, 2.5, 4.2), end=14); spot((0, .7, 3.0), (0, .3, 0), 300, 105, "#ffc887", .6, .12); area((.45, 2.1, 2.3), (0, 0, 1.4), 28, 1.2, "#7f7bff")
    b = bro('b'); fp = F0+8; [show(o, F0, fp) for E, P, _, BR, x in b.eyes for o in BR.children]; so = mat("#3a3230", .95); [show(flat(b.n+"_so", oval(rx, rz), so, b.head, (x, -.256, z), .006), fp) for x, z, rx, rz in ((-.2, .1, .045, .03), (.205, .2, .04, .05), (.06, .05, .05, .022), (-.03, .2, .03, .02))]
    act(b, F0, pos=(0, 0, 0), hl=[(F0, (-.3, -.45, 1.5)), (fp, (-.3, -.45, 1.5)), (fp+8, (-.45, -.3, 1.0))], hr=[(F0, (.3, -.45, 1.5)), (fp, (.3, -.45, 1.5)), (fp+8, (.45, -.3, 1.0)), (fp+20, (.45, -.3, 1.0)), (fp+28, (.2, -.42, 1.72), 'b')], eye=[(F0, 1.1), (fp, 1.1), (fp+3, 1.45, 'b')], mouth=[(F0, (1.3, .4)), (fp, (1.3, .4)), (fp+4, (.7, .25))], smile=[(F0, 1.8), (fp, 1.8), (fp+4, -.5)], gaze=[(F0, (0, 0)), (fp+12, (0, 0)), (fp+18, (0, .9))])
    g_ = fire(None, (0, -.75, 1.35), .62, 1.5, 3); show(g_, F0, fp); shower((0, -.6, 1.7), fp-1, 40, "#ffb040", .07, .012, 10, 22); pf = point((0, -.9, 1.7), 0, "#ff7a22", .2); energy(pf, [(F0, 90), (fp-1, 150), (fp+2, 0)]); sparks((0, -.4, 1.5), fp, F1, 26, r=.4, up=.03, seed=12); smoke((-.12, -.5, 1.95), fp, 7, 30); smoke((.14, -.5, 1.95), fp+1, 7, 30, "#8a8f9c"); area((-1.6, -3.0, 2.6), (0, 0, 1.5), 85, 2, "#fff0dc")
    cam(F0, F1, [(F0, (.1, -2.3, 1.65)), (F1, (0, -1.75, 1.75))], [(F0, (0, 0, 1.6)), (F1, (0, 0, 1.68))], 27, None, 4, [(F0, .003), (fp-1, .003), (fp+1, .06), (fp+9, .003)])
# ---------- D: sıra bende, boş kart ----------
if SET == 'D':
    day(); plaza(); town(17); sky(); fm = BT(4); M = machine((0, 7.4, 0), 1.4); shake(M, (0, 7.4, 0), fm-40, fm-2, .09); h = hero('h'); K = kids()+[bro('b')]
    act(h, F0, pos=[(F0, (0, -.9, 0)), (F0+16, (0, -.4, 0))], turn=osc(F0, fm, lambda f: 4*math.sin(f*.2)), hl=osc(F0, fm-1, lambda f: (-.22, -.42, 1.0+.02*math.sin(f*.9))), hr=osc(F0, fm-1, lambda f: (.22, -.42, 1.0+.02*math.sin(f*.9+1))), eye=1.2, gaze=osc(F0, fm-1, lambda f: (.8*math.sin(f*.16), 0)), brow=(.9, -14), smile=-.5, mouth=(.8, .1)); act(h, fm, pos=(0, -.4, 0), hl=(-.28, -.5, .86), hr=(.28, -.5, .86), gaze=(0, -.8), head=(-10, 0, 0), eye=[(fm, 1.1), (fm+8, 1.4, 'b')], brow=(1.2, -16), smile=-.7, mouth=[(fm, (.8, .1)), (fm+9, (.8, .6), 'b')])
    for i, (k, x, y) in enumerate(zip(K, (-1.35, 1.3, -1.9, 1.95, -.75), (.5, .55, 1.9, 1.9, 1.7))): act(k, F0, pos=(x, y, 0), turn=-x*16, hl=(-.4, -.25, .9), hr=(.4, -.25, .9), gaze=(-x*.5, 0), eye=osc(F0, F1, lambda f, i=i: 1.05+.1*math.sin(f*.2+i)), mouth=(1, .15), smile=1.2, head=osc(F0, F1, lambda f, i=i: (0, 4*math.sin(f*.12+i), 0)))
    c = card('blank', .8); show(c, fm-14); at(c, "location", [(fm-14, (0, 4.2, 4.1)), (fm-1, (0, -.8, 1.9), 'l'), (fm, (0, -1.0, .84), 'c'), (F1, (0, -1.0, .86))]); at(c, "rotation_euler", [(fm-14, (7, 6, 3)), (fm-1, (.3, .2, 0), 'l'), (fm, (R(-26), 0, 0), 'c'), (F1, (R(-26), 0, 0))]); area((-1.8, -4, 3), (0, 0, 1.2), 150, 2, "#fff0dc")
    cam(F0, fm-1, [(F0, (.8, -5.2, 1.0)), (fm-1, (.2, -4.3, 1.3))], [(F0, (0, 2, 2.9)), (fm-1, (0, 2, 2.6))], 24, None, 4, [(F0, .003), (fm-40, .003), (fm-20, .02), (fm-2, .02)]); cam(fm, F1, [(fm, (.25, -3.3, 1.75)), (F1, (0, -2.7, 1.75))], [(fm, (0, -.5, 1.2)), (F1, (0, -.5, 1.2))], 27, None)
# ---------- E: herkes güldü, annem korktu ----------
if SET == 'E':
    day(); plaza(); town(12); sky(); fx = W(5, "Except"); h = hero('h'); K = kids()+[bro('b')]
    act(h, F0, pos=(0, -.7, 0), hl=(-.25, -.44, .84), hr=(.25, -.44, .84), gaze=(0, -.8), head=(-10, 0, 0), smile=-.9, mouth=(.8, .05), brow=(.4, -18)); act(h, fx, pos=(0, 90, 0)); c = card('blank', .72, None, (0, -1.2, .78), (R(-22), 0, 0)); show(c, F0, fx-1)
    for i, (k, x, y) in enumerate(zip(K, (-1.05, 1.05, -1.75, 1.75, .1), (.2, .25, 1.1, 1.1, 1.2))): act(k, F0, pos=osc(F0, fx, lambda f, x=x, y=y, i=i: (x, y, hopz(f, .1, .5, i))), turn=-x*14, hl=(-.2, -.4, 1.0), hr=[(F0, (.4, -.4, 1.1)), (F0+8, (.1-.3*x, -.72, 1.4), 'b')], lid=.75, head=osc(F0, fx, lambda f, i=i: (12+8*math.sin(f*.55+i), 0, 6*math.sin(f*.3+i))), mouth=osc(F0, fx, lambda f, i=i: (1.5, .9+.5*math.sin(f*.7+i))), smile=1.9); act(k, fx, pos=(0, 90, 0))
    m = mom('m'); act(m, F0, pos=(0, 90, 0)); act(m, fx, pos=(20, 0, 0), hl=[(fx, (-.42, -.2, .8)), (fx+10, (-.13, -.5, 1.33), 'b')], hr=[(fx, (.42, -.2, .8)), (fx+12, (.13, -.5, 1.36), 'b')], eye=[(fx, 1.05), (fx+10, 1.4, 'b')], brow=(-.5, -20), smile=-1, mouth=(.7, .5), head=osc(fx, F1, lambda f: (0, 1.2*math.sin(f*1.4), 0)), gaze=osc(fx, F1, lambda f: (.12*math.sin(f*1.1), -.1)))
    box("bw", (16, .2, 14), mat("#3a2a7a", .95), None, (20, 5, 5), 0); box("bf", (16, 12, .1), mat("#2a1f5a", .9), None, (20, 0, -.05), 0); area((18.6, -3.0, 2.4), (20, 0, 1.5), 90, 1.5, "#dfe6ff"); area((21.6, 1.6, 2.6), (20, 0, 1.5), 120, 1, "#ff9ad0")
    for i, k in enumerate(('x2', 'x3')): g = new(k, k+"z"); act(g, F0, pos=(0, 90, 0)); act(g, fx, pos=(20+(-1, 1)[i]*1.25, 1.3, 0), turn=0, lid=.75, mouth=osc(fx, F1, lambda f, i=i: (1.5, .8+.4*math.sin(f*.7+i))), smile=1.9, head=osc(fx, F1, lambda f, i=i: (12+6*math.sin(f*.5+i), 0, 0)), hl=(-.2, -.4, 1.0), hr=(.2, -.4, 1.0))
    cam(F0, fx-1, [(F0, (-.5, -3.6, 1.0)), (fx-1, (.1, -3.2, 1.35))], [(F0, (0, 0, 1.3)), (fx-1, (0, 0, 1.25))], 26, None); cam(fx, F1, [(fx, (20.1, -3.4, 1.5)), (F1, (20, -1.85, 1.62))], [(fx, (20, 0, 1.4)), (F1, (20, 0, 1.55))], 27, None)
# ---------- otobüs ----------
def bus(loc=(0, 0, 0)):
    b = empty("bus", None, loc); y = mat("#f0a92e", .35, coat=.6); k = mat("#22242e", .5); gl = mat("#ffe3a3", .3, emit=.9)
    for s in (-1, 1): rbox("b1", (.16, 6.4, 1.25), y, b, (s*1.2, 3.2, .98), .06); rbox("b2", (.14, 6.4, .3), y, b, (s*1.2, 3.2, 2.62), .06); [rbox("b3", (.14, .16, 1.0), y, b, (s*1.2, .1+1.25*i, 2.1), .03) for i in range(6)]
    rbox("b4", (2.56, 6.5, .2), y, b, (0, 3.2, 2.8), .09); rbox("b5", (2.4, 6.4, .14), k, b, (0, 3.2, .5), .03); rbox("b6", (2.5, .16, .95), y, b, (0, 0, .92), .06); [rbox("b7", (.3, .16, 1.3), y, b, (s*1.08, 0, 2.0), .04) for s in (-1, 1)]; rbox("b8", (2.5, .16, .34), y, b, (0, 0, 2.62), .05); rbox("b9", (2.5, .2, .16), k, b, (0, -.05, .5), .04); box("ba", (2.3, .05, 1.6), mat("#6a4a2a", .9, emit=.1), b, (0, 3.4, 1.9), 0)
    [rbox("bl", (.24, .08, .2), mat("#ff2a20", .3, emit=3), b, (s*.98, -.1, 1.15), .04) for s in (-1, 1)]; rbox("bp", (.7, .05, .22), mat("#f4f1ea", .6), b, (0, -.1, .72), .03); rbox("btp", (1.7, .05, .32), mat("#141026", .6), b, (0, -.1, 2.63), .03); text3("bt", "LAST BUS", .23, mat("#ffcf3f", .4, emit=1.6), b, (0, -.145, 2.63), ext=.01, bev=0); [loft("bw", [(-.14, .42, .42), (.14, .42, .42)], k, b, (s*1.05, yy, .42), axis='x', n=28) for s in (-1, 1) for yy in (.9, 5.2)]; return b
def road(y0=-30, y1=90): box("rd", (5.4, y1-y0, .04), mat("#3a3d4a", .92, bump=.6), None, (0, (y0+y1)/2, 0), 0); [box("ln", (.14, 1.4, .012), mat("#f4e9c8", .8, emit=.1), None, (0, y0+2.8*i, .03), 0) for i in range(int((y1-y0)/2.8))]; [box("kb", (.24, y1-y0, .16), mat("#8f8cb8", .8), None, (s*2.8, (y0+y1)/2, .05), 0) for s in (-1, 1)]
if SET == 'F':
    night(); ground("#2f5a3a"); road(); b = bus(); v = .07; by = lambda f: v*(f-F0); at(b, "location", osc(F0, F1, lambda f: (0, by(f), .02*abs(math.sin(f*.6)))))
    h = hero('h'); act(h, F0, pos=osc(F0, F1, lambda f: (0, .55+by(f), .52)), hl=(-.3, -.42, 1.06), hr=(.3, -.42, 1.06), gaze=(0, -.3), head=(-6, 0, 0), smile=-1, mouth=(.8, .05), brow=(.4, -20)); al = area((0, 1.0, 2.62), (0, .5, 1.4), 48, .8, "#ffd9a0"); al.parent = b; a2 = area((0, -.9, 2.2), (0, .5, 1.7), 20, .7, "#ffe7c4"); a2.parent = b
    for i in range(9):
        for s in (-1, 1): tree((s*(4.2+.5*(i % 2)), 1.5+3.6*i, 0), 1.25, "#2f7a4a", i*2+s)
    [(capsule("lp", .06, .05, 3.2, mat("#2c3b3a", .4, metal=.6), None, (s*3.2, y, 0)), ball("lb", .2, mat("#ffe3a3", .3, emit=6), None, (s*3.2, y, 3.35), 16)) for y, s in ((3, 1), (10, -1), (17, 1))]
    cam(F0, F1, [(F0, (.7, -4.6, 1.3)), (F1, (0, -3.6+by(F1), 1.7))], [(F0, (0, .5, 1.6)), (F1, (0, .5+by(F1), 1.85))], 26, None)
def street(off, base=2.6, lamp=7, spk=5, dim=()):
    """iki yanı evli gece sokağı; off(i) = i. sıranın sönme karesi ya da None (hep yanar), 0 = baştan sönük"""
    ground("#1f3a34"); road(-14, 34); rn = random.Random(5); rows = []
    ball("mn", 2.6, mat("#dfe6ff", 1, emit=2.2), None, (7, 60, 27), 30); [ball("str", rn.uniform(.06, .15), mat("#ffffff", 1, emit=5), None, (rn.uniform(-30, 30), 62, rn.uniform(10, 55)), 6) for _ in range(70)]; T0 = tower((0, 33, 0), 6, "#7f86c8", lit=.8, seed=77)
    for i in range(7):
        t = off(i); y = .5+4.4*i; tw = [tower((s*5.1, y, 0), 3+(i*2+(s > 0)) % 3, PAL[(i*2+(s > 0)) % 8], rot=s*-90, lit=.85, seed=10*i+s) for s in (-1, 1)]; lm = bpy.data.materials.new("row%d" % i); src = mat("#ffd98a", .3, emit=1.6)
        lm = src.copy(); bl = lm.node_tree.nodes; cc = next(n for n in bl if n.type == 'BSDF_PRINCIPLED').inputs['Base Color']; b_ = next(n for n in bl if n.type == 'BSDF_PRINCIPLED').inputs["Emission Strength"]
        for f, v in ([(F0, 0)] if t == 0 else [(F0, base)]+list(dim) if t is None else [(F0, base), (t-3, base), (t-2, .5), (t-1, 3.2), (t, .0)]): b_.default_value = v; b_.keyframe_insert("default_value", frame=f); cc.default_value = hexc('#ffd98a' if v > .1 else '#0c1230'); cc.keyframe_insert('default_value', frame=f)
        for w in tw+([T0] if i == 6 else []):
            for o in w['T'].children_recursive:
                if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith("m#ffd98a"): o.data.materials[0] = lm
        for s in (-1, 1):
            capsule("lp", .055, .045, 2.9, mat("#23303a", .4, metal=.6), None, (s*2.95, y+1.9, 0)); lb = src.copy(); q = next(n for n in lb.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs["Emission Strength"]; ball("lb", .17, lb, None, (s*2.95, y+1.9, 3.0), 16); p = point((s*2.8, y+1.8, 2.8), 0, "#ffb765", .15)
            for f, v in ([(F0, 0)] if t == 0 else [(F0, lamp)] if t is None else [(F0, lamp), (t-3, lamp), (t-2, 1), (t-1, 14), (t, 0)]): q.default_value = v; q.keyframe_insert("default_value", frame=f)
            energy(p, [(F0, 0)] if t == 0 else [(F0, 95)] if t is None else [(F0, 95), (t-3, 95), (t-2, 12), (t-1, 240), (t, 0)])
            if i < spk and t: shower((s*2.95, y+1.9, 3.0), t, 14, "#ffd070", .07, .03, 9, 22, i*3+s)
# ---------- G, J: gece tabela ----------
if SET == 'G':
    lights(sun=(62, 0, 160), power=.9, sky="#131a52", warm="#7f9bff", fill=.5); film(.6, .6); fog(.02, "#9fb4ff", (-9, -9, 0), (9, 32, 9), end=42)
    if 1:
        a, b = W(7, "300"), W(7, "97"); street(lambda i: {6: a+2, 5: b, 4: b+4}.get(i), dim=[(a-2, 2.6), (a-1, .6), (a, 3.4), (a+2, 2.2), (b-2, 2.2), (b-1, .4), (b, 3), (b+2, 1.5)]); shower((-1.4, 3.1, 3.7), a, 30, "#ffd070", .075, .022, 10, 24, 8); shower((1.4, 3.1, 3.7), b, 40, "#ff9a50", .08, .022, 10, 24, 9); zap((-1.5, 3.05, 1.9), (1.45, 3.05, 3.6), (a, b, b+4), "#ffd8a0", .012, 12, .28, 5, 9); spot((3, 1.4, 4.4), (1.9, 4.4, 3.2), 260, 45, "#ffd0a0", .6); n0 = [(F0, "412", "#ffffff")]; q = [(a-9, "390", "#ffffff"), (a-6, "361", "#ffffff"), (a-3, "328", "#ffffff"), (a, "300", YE), (b-12, "254", YE), (b-8, "198", YE), (b-4, "141", OR), (b, "97", OR)]; sign(n0+q, (0, 3.4, 2.75), 1.0); 0
        f = fly('f'); act(f, F0, pos=osc(F0, F1, lambda q: (1.9-.02*(q-F0), 4.4, 3.4+.0*q-max(0, q-a)*.035+.15*math.sin(q*(.3 if q < a else .9)))), turn=-50, lean=(-50, 0, 0), hl=osc(F0, F1, lambda q: (-.5, -.4, 1.4+.2*math.sin(q*.8))), hr=osc(F0, F1, lambda q: (.5, -.4, 1.4-.2*math.sin(q*.8))), fl=(-.12, .6, .4), fr=(.12, .7, .5), eye=1.3, mouth=(1, .8), smile=-.8)
        cam(F0, a+6, [(F0, (.3, -2.6, 1.5)), (a+6, (.2, -3.4, 1.6))], [(F0, (0, 3.4, 2.7)), (a+6, (0, 3.4, 2.7))], 28, None, 4, [(F0, .002), (a-1, .002), (a, .05), (a+8, .002)]); cam(a+7, F1, [(a+7, (-.5, -4.4, 1.2)), (F1, (0, -5.6, 1.8))], [(a+7, (0, 4, 2.9)), (F1, (0, 4, 3.0))], 28, None, 4, [(a+7, .002), (b-1, .002), (b, .06), (b+9, .002)])
if SET == 'J':
    z = W(10, "Zero"); c2 = z-3; lights(sun=(62, 0, 160), power=.9, sky="#131a52", warm="#7f9bff", fill=.42); film(.6, .6); fog(.022, "#9fb4ff", (-9, -9, 0), (9, 32, 9), end=42);
    street(lambda i: 0 if i > 4 else int(F0+3+(c2-F0-6)*(4-i)/4.5))
    sg = sign([(F0, "97", OR), (z-15, "61", OR), (z-11, "38", OR), (z-7, "12", "#ff4a3a"), (z-3, "1", "#ff4a3a"), (z, "0", "#ff1a10")], (0, 3.4, 2.75), 1.0); rd = area((0, 2.9, 2.6), (0, -2, .4), 0, 2.0, "#ff2214"); energy(rd, [(F0, 24), (z-1, 24), (z, 190), (z+3, 40), (z+5, 120), (F1, 85)]); shower((-1.4, 3.1, 3.7), z, 46, "#ff9a50", .085, .024, 11, 26, 8); shower((1.4, 3.1, 3.7), z+3, 36, "#ff9a50", .07, .024, 11, 24, 9); zap((-1.5, 3.05, 3.7), (1.45, 3.05, 1.8), (z, z+3, z+7), "#ffb0a0", .014, 12, .3, 4, 9); area((3.5, 9, 6), (0, 3, 2.6), 160, 2, "#6f8cff")
    cam(F0, c2-1, [(F0, (.5, -7.6, 4.3)), (c2-1, (.2, -6.3, 3.9))], [(F0, (0, 7, 2.4)), (c2-1, (0, 6, 2.5))], 25, None, 4, [(F0, .004), (c2-1, .02)]); cam(c2, F1, [(c2, (.95, -.9, .75)), (F1, (.55, -.2, .95))], [(c2, (0, 3.4, 2.55)), (F1, (0, 3.4, 2.7))], 23, None, 4, [(c2, .003), (z-1, .003), (z, .075), (z+11, .004)])
def phone(par=None): p = empty("ph", par); rbox("p1", (.2, .03, .36), mat("#1c1e24", .3, coat=.6), p, (0, 0, 0), .03); rbox("p2", (.17, .012, .31), mat("#8fe0ff", .4, emit=1.4), p, (0, -.02, 0), .02); return p
if SET == 'H':
    lights(sun=(60, 0, 150), power=.3, sky="#10143c", warm="#8fa8ff", fill=.4); kitchen(); film(.5, .5); fog(.02, "#aab4ff", (-3, -5, 0), (3, 2.5, 4.2), end=14); area((.45, 2.1, 2.3), (0, 0, 1.4), 60, 1.2, "#7f7bff"); spot((1.7, -1.4, 3.4), (0, 0, 1.3), 150, 60, "#ffb070", .7, .1)
    b = bro('b'); act(b, F0, pos=osc(F0, F1, lambda f: (0, 0, .02*abs(math.sin(f*.9)))), hr=osc(F0, F1, lambda f: (.5, -.5, 1.3+.02*math.sin(f*1.5))), hl=(-.38, -.24, 1.42), eye=1.45, mouth=say(WS(8), F1, 1.2, 1.2), smile=-1, head=osc(F0, F1, lambda f: (0, 5*math.sin(f*.8), 0)), gaze=(.8, -.4)); p = phone(); at(p, "location", osc(F0, F1, lambda f: (-.46, -.24, 1.62))); smoke((.56, -.56, 1.62), F0, 9, 24, "#aab0bf", .06, .02); area((-1.4, -2.8, 2.6), (0, 0, 1.4), 45, 1.6, "#ffe2c0"); area((-.6, -1.0, 1.7), (0, 0, 1.5), 16, .4, "#8fe0ff"); cam(F0, F1, [(F0, (.1, -2.5, 1.5)), (F1, (0, -2.0, 1.6))], [(F0, (0, 0, 1.5)), (F1, (0, 0, 1.55))], 27, None, 4, [(F0, .03), (F0+7, .004)])
if SET == 'I':
    night(); ground("#2f5a3a"); glow(LIT, [(F0, .45)]); T = tower((0, 2, 0), 4, "#8fb3e0", lit=.6, seed=3); town(16, .7); f = fly('f'); fr_ = W(9, "roof"); zt = 4*1.75+1.02; act(f, F0, pos=osc(F0, F1, lambda q: (.02*math.sin(q*1.4), 1.75, zt)), crouch=.26, fl=(-.32, .02, -.1), fr=(.32, .02, -.1), hl=osc(F0, F1, lambda q: (-.72, -.15, 1.2+.14*math.sin(q*.9))), hr=osc(F0, F1, lambda q: (.72, -.15, 1.2+.14*math.sin(q*.9+2))), eye=1.45, mouth=say(WS(9), F1, 1.2, 1.2), smile=-1, gaze=[(F0, (0, 0)), (fr_-10, (0, 0)), (fr_, (0, -1))], brow=(1.4, -16), lean=osc(F0, F1, lambda q: (0, 7*math.sin(q*.45), 0)))
    area((-2, -2.6, zt+2), (0, 1.7, zt+.8), 130, 1.5, "#ffe2c0"); area((2.4, 3.4, zt+2), (0, 1.7, zt+1), 120, 1, "#8fb4ff"); cam(F0, fr_-8, [(F0, (.2, -1.0, zt+1.0)), (fr_-8, (0, -.7, zt+1.05))], [(F0, (0, 1.7, zt+.85)), (fr_-8, (0, 1.7, zt+.85))], 27, None); cam(fr_-7, F1, [(fr_-7, (1.6, -4.5, zt+1.6)), (F1, (2.4, -6.6, zt+2.6))], [(fr_-7, (0, 1.8, zt-.3)), (F1, (0, 1.8, zt-1.4))], 27, None)
# ---------- K: şoför ----------
if SET == 'K':
    lights(sun=(58, 0, -38), power=.12, sky="#0b1240", fill=.45); film(.55, .55); fog(.03, "#cfe0ff", (-4, -4, 0), (4, 2.2, 3.4), end=12); yl = mat("#d9992a", .5); box("kw", (9, .1, 1.1), yl, None, (0, 2.2, .55), 0); box("ku", (9, .1, .7), yl, None, (0, 2.2, 3.0), 0); [rbox("kp", (.16, .14, 1.7), yl, None, (x, 2.18, 1.9), .03) for x in (-3, -1.5, 0, 1.5, 3)]; box("kg", (9, .02, 1.7), mat("#141a4a", .2, coat=1), None, (0, 2.32, 1.9), 0); box("kf", (9, 7, .1), mat("#4a4f63", .8), None, (0, 0, -.05), 0); box("cl", (9, 7, .1), mat("#7a5a2a", .8), None, (0, 0, 3.35), 0); [box("cls", (.16, 1.0, .05), mat("#ffe0a8", .3, emit=5), None, (x, .3, 3.27), 0) for x in (-1.6, 1.6)]; [(capsule("hs", .012, .012, .35, mat("#d9d4c8", .6), None, (x, .75, 2.75)), tube("hr", [(x+.1*math.cos(a), .75, 2.66+.1*math.sin(a)) for a in [i*math.pi/6 for i in range(12)]], .016, mat("#f4f1ea", .5), cyc=True)) for x in (-1.9, -.35, 1.15)]
    for i in range(16):
        rn = random.Random(i); x0 = rn.uniform(-5, 9); zz = rn.uniform(1.25, 2.5); o = ball("ks", (rn.uniform(.05, .16), .02, rn.uniform(.03, .07)), mat(rn.choice(["#ffb765", "#ffd98a", "#6fa8ff"]), 1, emit=5), None, (x0, 2.24, zz), 8); sp = rn.uniform(.05, .11)
        for f in (F0, F1): o.location = (x0-sp*(f-F0), 2.24, zz); o.keyframe_insert("location", frame=f)
    [(rbox("s1", (.9, .16, .95), mat("#3f7fc4", .8, bump=.3), None, (x, 1.7, 1.0), .07), rbox("s2", (.9, .6, .18), mat("#3f7fc4", .8, bump=.3), None, (x, 1.35, .55), .07)) for x in (-2.0, 1.9)]; [capsule("pl", .03, .03, 3.2, mat("#ffcf3f", .3, metal=.7), None, (x, .9, 0)) for x in (-1.35, 1.35)]
    d = person('dK', 1.16, h_slick, skin="#c98d62", top="#dfe8f5", pants="#2f3b55", shoe="#15161c", hair="#d9d4c8", eye="#3f6f9a"); b_stache(d, .15); rbox("dcp", (.6, .56, .16), mat("#2b3a6a", .6), d.head, (0, .02, .58), .06); rbox("dcv", (.44, .22, .04), mat("#15161c", .3, coat=.6), d.head, (0, -.32, .53), .02); b_tie(d, "#2b3a6a"); restyle(d, "A", "#8f8a80"); d.head.scale = (1.08,)*3; noblush(d); h = hero('h'); fk = W(11, "Kid"); fb = W(11, "battery"); ws = WS(11)
    act(d, F0, pos=(.52, .1, 0), turn=-20, hl=[(F0, (-.32, -.5, .98))], hr=[(F0, (.42, -.2, .8)), (fk, (.42, -.2, .8)), (fk+8, (.3, -.55, 1.3), 'b')], eye=[(F0, 1), (fk-2, 1), (fk+6, 1.3, 'b')], brow=[(F0, (.2, 6)), (fk, (1.2, -6))], gaze=[(F0, (-.3, -.8)), (fk-3, (-.3, -.8)), (fk+4, (-.7, -.2))], mouth=say(ws, F1, .9, 1.1), smile=[(F0, .6), (fb, .6), (fb+6, 1.6)], head=osc(F0, F1, lambda f: (0, 3*math.sin(f*.25), 0)))
    act(h, F0, pos=(-.55, .0, 0), turn=26, hl=(-.4, -.15, .7), hr=(.38, -.15, .72), gaze=(.7, .3), eye=[(F0, 1), (fb-4, 1), (fb+4, 1.45, 'b')], smile=[(F0, -.9), (fb, -.9), (fb+8, 1.2)], mouth=[(F0, (.8, .05)), (fb-2, (.8, .05)), (fb+5, (1, .8), 'b')], brow=[(F0, (.4, -18)), (fb, (1.4, -10), 'b')]); c = card('blank', .72, None, (0, 0, 0)); at(c, "location", osc(F0, F1, lambda f: (.05, -.52, 1.2+.01*math.sin(f*.3)))); at(c, "rotation_euler", [(F0, (0, 0, R(-10)))]); ce = mat(CY, .3, emit=0.01); show(rbox("gc", (.7, .02, .98), ce, c, (0, .012, 0), .06), fb-6); glow(ce, [(F0, 0), (fb-6, 0), (fb, 6), (F1, 3.5)])
    kl = spot((-.9, -1.7, 3.2), (.05, .1, 1.15), 150, 82, "#ffcf94", .7, .1); energy(kl, [(F0, 330), (fb-6, 330), (fb-3, 70), (fb-1, 260), (fb, 70), (F1, 80)]); spot((1.5, 1.2, 3.1), (.1, 0, 1.4), 120, 60, "#7fa8ff", .6, .1); area((-1.6, -3, 1.6), (0, 0, 1.1), 40, 1.8, "#c9b8e0"); sw = spot((4, -2.6, 2.2), (0, .3, 1.4), 0, 50, "#ffb060", .8, .1)
    for k_ in range(4):
        q = F0+6+26*k_
        for f, x, e_ in ((q, 3.4, 0), (q+5, 1.4, 150), (q+11, -1.2, 150), (q+16, -3.2, 0)):
            if f <= F1: sw.location = (x, -2.8, 2.2); sw.rotation_euler = (V((x*.25, .3, 1.4))-V(sw.location)).to_track_quat('-Z', 'Y').to_euler(); sw.keyframe_insert("location", frame=f); sw.keyframe_insert("rotation_euler", frame=f); sw.data.energy = e_*(1 if f < fb-6 else .25); sw.data.keyframe_insert("energy", frame=f)
    dust((-1.6, -.9, .4), (1.6, 1.2, 3), 36, "#ffe6c0"); sparks((.05, -.45, 1.0), fb-2, F1, 60, "#7fe8ff", .5, .035, .009, 10, 24, 6, .02); shower((.05, -.5, 1.25), fb, 40, "#bff4ff", .05, .01, 11, 24, 7); rn = random.Random(3); pc = (.05, -.56, 1.21)
    for i in range(12):
        a = rn.uniform(0, 6.28); zap((pc[0]+.24*math.cos(a), pc[1], pc[2]+.34*math.sin(a)), (pc[0]+.7*math.cos(a+rn.uniform(-.4, .4)), pc[1]-.05, pc[2]+.75*math.sin(a+rn.uniform(-.4, .4))), (fb-3+2*i,) if fb-3+2*i < F1-1 else (), "#7fe8ff", .008, 13, .1, i, 6)
    lg = area((.07, -.95, 1.35), (0, .2, 1.45), 0, .5, CY); lb2 = point((.07, -.72, 1.38), 0, "#5fdcff", .2); energy(lb2, [(F0, 0), (fb-6, 0), (fb-3, 14), (fb-2, 2), (fb, 60), (fb+4, 26), (F1, 22)]); [(setattr(lg.data, 'energy', e), lg.data.keyframe_insert("energy", frame=q)) for q, e in ((F0, 0), (fb-6, 0), (fb, 14), (F1, 9))]
    cam(F0, fk-1, [(F0, (.1, -3.2, 1.5)), (fk-1, (0, -2.9, 1.5))], [(F0, (0, 0, 1.4)), (fk-1, (0, 0, 1.4))], 27, None); cam(fk, fb-9, [(fk, (.1, -2.3, 1.6)), (fb-9, (.3, -1.95, 1.65))], [(fk, (.42, 0, 1.55)), (fb-9, (.42, 0, 1.58))], 27, None); cam(fb-8, F1, [(fb-8, (0, -2.7, 1.45)), (F1, (-.1, -1.8, 1.45))], [(fb-8, (0, 0, 1.4)), (F1, (-.05, 0, 1.42))], 27, None)
# ---------- T: dönüşüm ----------
def clip(g, above, ks, col=CY):
    """malzemeleri dünya z eşiğinde keser: üstü ya da altı görünür, sınır parlar"""
    C = {}
    for o in g.root.children_recursive:
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        for i, m in enumerate(o.data.materials):
            if m.name not in C:
                q = m.copy(); nt = q.node_tree; [setattr(n.inputs['Coat Weight'], 'default_value', 0) for n in nt.nodes if n.type == 'BSDF_PRINCIPLED']; L = nt.links.new; N = lambda t: nt.nodes.new("ShaderNode"+t); out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); src = out.inputs[0].links[0].from_socket
                ge = N("NewGeometry"); sp = N("SeparateXYZ"); L(ge.outputs["Position"], sp.inputs[0]); v = N("Value"); sb = N("Math"); sb.operation = 'SUBTRACT'; L(sp.outputs[2], sb.inputs[0]); L(v.outputs[0], sb.inputs[1])
                for f, z in ks: v.outputs[0].default_value = z; v.outputs[0].keyframe_insert("default_value", frame=f)
                gt = N("Math"); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0; L(sb.outputs[0], gt.inputs[0]); ab = N("Math"); ab.operation = 'ABSOLUTE'; L(sb.outputs[0], ab.inputs[0]); lt = N("Math"); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .045; L(ab.outputs[0], lt.inputs[0])
                em = N("Emission"); em.inputs[0].default_value = hexc(col); em.inputs[1].default_value = 7; m1 = N("MixShader"); L(lt.outputs[0], m1.inputs[0]); L(src, m1.inputs[1]); L(em.outputs[0], m1.inputs[2]); tr = N("BsdfTransparent"); m2 = N("MixShader"); L(gt.outputs[0], m2.inputs[0]); L((tr if above else m1).outputs[0], m2.inputs[1]); L((m1 if above else tr).outputs[0], m2.inputs[2]); L(m2.outputs[0], out.inputs[0]); C[m.name] = q; C[q.name] = q
            o.data.materials[i] = C[m.name]
def torus(r, th, m, loc=(0, 0, 0)): return tube("tor", [(r*math.cos(a), r*math.sin(a), 0) for a in [2*math.pi*i/28 for i in range(28)]], th, m, None, loc, cyc=True)
if SET == 'T':
    t0, t1 = F0+8, F0+20; lights(sun=(60, 0, 150), power=.1, sky="#0c0f3a", fill=.42); film(.55, .55); fog(.022, "#aebcff", (-6, -5, 0), (6, 5.8, 7), end=14); box("bf", (16, 14, .1), mat("#232a55", .3, coat=.5), None, (0, 0, -.05), 0); box("bw", (16, .2, 12), mat("#1c1a55", .95), None, (0, 6, 5), 0)
    ry = empty("ry", None, (0, 5.7, 1.5)); [prism("ry", [(.7*math.cos(a), .7*math.sin(a)), (9*math.cos(a-.045), 9*math.sin(a-.045)), (9*math.cos(a+.045), 9*math.sin(a+.045))], .02, mat("#5b3fe0" if i % 2 else "#1f7fe0", .9, emit=.55), ry, (0, 0, 0), (R(90), 0, 0), .001) for i, a in enumerate([2*math.pi*i/22 for i in range(22)])]; at(ry, "rotation_euler", [(F0, (0, 0, 0)), (F1, (0, .9, 0), 'l')])
    h = hero('h'); c = hero2('c'); c.root.scale = tuple(v*1.012 for v in c.root.scale); zz = [(F0, 0), (t0, .3), (t1-1, .42), (t1+4, 0)]
    K_ = dict(pos=[(F0, (0, 0, 0)), (t0, (0, 0, .3)), (t1-1, (0, 0, .42)), (t1+4, (0, 0, 0))], turn=[(F0, 8), (t0, 0), (t1, 0), (t1+5, -10)], crouch=[(F0, 0), (t1-1, 0), (t1+4, .13), (t1+9, .0, 'b')], lean=[(F0, (6, 0, 0)), (t0, (-9, 0, 0)), (t1-1, (-13, 0, 0)), (t1+4, (12, 0, 0)), (t1+9, (-4, 0, 0), 'b')], head=[(F0, (-14, 0, 0)), (t0, (12, 0, 0)), (t1-1, (17, 0, 0)), (t1+4, (-16, 0, 0)), (t1+9, (-7, 4, 6), 'b')],
        hl=[(F0, (-.14, -.42, 1.0)), (t0, (-.62, -.2, 1.15), 'b'), (t1-1, (-.72, -.12, 1.34)), (t1+4, (-.44, -.3, .8)), (t1+9, (-.36, -.12, .66))], hr=[(F0, (.14, -.42, 1.0)), (t0, (.62, -.2, 1.15), 'b'), (t1-1, (.72, -.12, 1.34)), (t1+4, (.44, -.3, .8)), (t1+9, (.43, -.5, 1.18), 'b')], fl=[(F0, (-.15, 0, .075)), (t0, (-.15, .08, .02)), (t1-1, (-.17, .12, .0)), (t1+4, (-.21, .05, .075))], fr=[(F0, (.15, 0, .075)), (t0, (.15, -.02, .05)), (t1-1, (.17, -.04, .04)), (t1+4, (.21, -.14, .075))],
        eye=[(F0, 1.35), (t0, 1.2), (t1+3, .9), (t1+9, .96)], lid=[(F0, 0), (t0, 0), (t0+4, 1), (t1+4, 1), (t1+7, .12)], brow=[(F0, (1, -14)), (t0, (.6, 8)), (t1+4, (-.2, 14)), (t1+9, (-.2, 10))], mouth=[(F0, (.9, .5)), (t0, (1, .9)), (t1-1, (1.1, 1.1)), (t1+4, (.8, .02))], smile=[(F0, -1), (t1+3, -1), (t1+4, 1.3, 'c')], gaze=[(F0, (0, -.9)), (t0, (0, .4)), (t1+4, (.1, .3))])
    act(h, F0, **K_); act(c, F0, **dict(K_, pos=[(f, (0, -.012, z-.004), *q) for f, (_, _, z), *q in K_['pos']])); sw = [(F0, -.3), (t0, -.05), (t1, 2.35), (F1, 3.2)]; swl = sw; clip(h, True, sw); clip(c, False, sw)
    cd = card('blank', .5); at(cd, "location", [(F0, (0, -.6, 1.08)), (t0-3, (0, -.58, 1.2)), (t0, (0, -.3, 1.25))]); at(cd, "scale", [(F0, (.5,)*3), (t0-3, (.55,)*3), (t0, (.02,)*3)]); at(cd, "rotation_euler", [(F0, (0, 0, 0)), (t0, (0, 0, 7), 'l')]); show(cd, F0, t0); cp_ = point((0, -.75, 1.15), 60, "#5fdcff", .15); energy(cp_, [(F0, 34), (t0-2, 90), (t0+2, 20), (t1, 60), (t1+3, 0)])
    rm = mat(CY, .3, emit=9); rg = torus(.6, .022, rm); at(rg, "location", [(f, (0, 0, z), 'l') for f, z in sw]); r2 = torus(.72, .009, rm); at(r2, "location", [(f, (0, 0, z), 'l') for f, z in sw]); at(r2, "rotation_euler", osc(F0, F1, lambda f: (.3*math.sin(f*.7), .3*math.cos(f*.7), 0))); [show(o, t0-1, t1) for o in (rg, r2)]
    for s in (-1, 1): pr = point((s*.75, -.5, 0), 0, "#4fd8ff", .15); pr.data.specular_factor = 0; pr.data.use_shadow = False; at(pr, "location", [(f, (s*.75, -.5, z), 'l') for f, z in sw]); energy(pr, [(F0, 0), (t0-1, 0), (t0+1, 55), (t1-1, 55), (t1+2, 0)])
    for i in range(5): o = torus(.5+.12*i, .006, mat("#a08bff", .3, emit=6)); at(o, "location", [(t0-4+2*i, (0, 0, .02)), (t0+10+2*i, (0, 0, 2.6))]); show(o, t0-4+2*i, min(t1+2, t0+10+2*i))
    rn = random.Random(4)
    for f in range(F0, t1+1):
        for q in range(2): a = rn.uniform(0, 6.28); z0 = rn.uniform(.1, 1.9); zap((1.25*math.cos(a), .9*math.sin(a), rn.uniform(0, 2.4)), (.22*math.cos(a), .16*math.sin(a), z0+.2), (f,), rn.choice(("#7fe8ff", "#b9a3ff")), .009, 12, .16, f*3+q, 7)
    sparks((0, 0, .1), F0, F1-4, 120, "#7fe8ff", 1.0, .085, .011, 9, 22, 6, .008); sk = torus(.4, .03, mat("#bff4ff", .3, emit=9), (0, 0, .05)); at(sk, "scale", [(t1+3, (.3,)*3), (t1+13, (13, 13, 3))]); show(sk, t1+3, t1+13); shower((0, 0, .25), t1+3, 70, "#9ff0ff", .13, .018, 11, 22, 9); pb = point((0, -1.1, .5), 0, "#8fe8ff", .3); pb.data.specular_factor = 0; energy(pb, [(F0, 0), (t1+2, 0), (t1+4, 120), (t1+9, 18), (F1, 12)])
    bg = bolt("bg", 5.6, mat(TQ, .4, emit=1.3), None, (.5, 5.5, 1.9), 8); show(bg, t1+3); at(bg, "scale", [(t1+3, (.05,)*3), (t1+9, (1, 1, 1), 'b')])
    kf = spot((-2.4, -2.6, 3.2), (0, 0, 1.2), 420, 50, "#ffd9b0", .6, .15); spot((2, 1.9, 2.7), (0, 0, 1.25), 700, 55, CY, .5, .1); spot((-2.2, 2.2, 2.2), (0, 0, 1.2), 480, 55, "#8f5bff", .5, .1); area((1.6, -3.2, .8), (0, 0, 1.1), 40, 1.6, "#c4ccff")
    cam(F0, F1, [(F0, (1.5, -3.0, 1.0)), (t0, (.9, -3.1, .7)), (t1, (-.7, -3.3, .5)), (t1+4, (.1, -2.9, .42)), (F1, (.3, -2.45, .5))], [(F0, (0, 0, 1.1)), (t0, (0, 0, 1.25)), (t1, (0, 0, 1.4)), (t1+4, (0, 0, 1.05)), (F1, (.03, 0, 1.1))], 28, None, 2.4, [(F0, .008), (t1, .03), (t1+3, .03), (t1+4, .08), (t1+11, .004)])
# ---------- L: koşu, kasaba yanıyor ----------
if SET == 'L':
    night(); ground("#2f5a3a"); road(-30, 70); fl_ = W(12, "whole"); LIT2 = mat("#ffd98b", .3, emit=1.6); lm = mat("#ffe3a3", .3, emit=6); h = hero2('h'); v = .125; hy = lambda f: 12-v*(f-F0)
    act(h, F0, turn=0, brow=(.8, 6), eye=1.2, smile=1.6, mouth=(1.2, .6), **run(F0, F1, lambda f: (0, hy(f), .04), per=15, amp=.5)); al = area((0, 0, 0), (0, 1, 0), 7, .5, CY); at(al, "location", osc(F0, F1, lambda f: (0, hy(f)-1.0, 1.7))); a3 = area((0, 0, 0), (0, 1, -.3), 130, 1.6, "#ffe2c0"); at(a3, "location", osc(F0, F1, lambda f: (-.9, hy(f)-2.6, 2.4)))
    for i in range(6):
        for s in (-1, 1): tower((s*5.6, 3+4.2*i, 0), 2+(i+(s > 0)) % 3, PAL[(i*3+s) % 8], seed=50+i*2+s, lit=.9, rot=-s*90)
    [(capsule("lp", .06, .05, 3.0, mat("#2c3b3a", .4, metal=.6), None, (s*3.1, y, 0)), ball("lb", .22, lm, None, (s*3.1, y, 3.15), 16)) for y in (4, 9, 14, 19) for s in (-1, 1)]; ig = F0+10; glow(LIT, [(F0, 0), (ig, 0), (ig+3, 2.6), (ig+6, .6), (ig+10, 3.2), (F1, 2.6)]); glow(lm, [(F0, 0), (ig, 0), (ig+4, 9), (F1, 7)])
    for i in range(40): o = ball("sp", random.uniform(.02, .05), mat("#9df0ff", .3, emit=6), None, (0, 0, 0), 8); t = F0+random.randint(0, F1-F0-14); x, z = random.uniform(-.5, .5), random.uniform(.2, 1.6); keyt(o, "location", [(t, (x, hy(t)+.3, z)), (t+16, (x*2.6, hy(t)+1.6, z+.5))], t, t+16, 2); show(o, t, t+16)
    f = fly('f'); act(f, F0, pos=(0, -300, 0)); act(f, fl_, pos=osc(fl_, F1, lambda q: (1.5-.03*(q-fl_), hy(q)+2.0, 2.6+.1*math.sin(q*.3))), turn=-20, lean=(-58, 0, 0), hl=(-.3, -.5, 1.7), hr=(.3, -.5, 1.7), fl=(-.12, .7, .5), fr=(.12, .8, .6), smile=1.9, mouth=(1.4, .8))
    cam(F0, fl_-1, [(F0, (.5, hy(F0)-4.0, .7)), (fl_-1, (.1, hy(fl_)-3.0, 1.0))], [(F0, (0, hy(F0), 1.5)), (fl_-1, (0, hy(fl_), 1.45))], 26, None, 4, [(F0, .012)]); cam(fl_, F1, [(fl_, (-.7, hy(fl_)-3.7, 1.0)), (F1, (0, hy(F1)-4.3, 1.8))], [(fl_, (0, hy(fl_)+1, 1.9)), (F1, (0, hy(F1)+2, 2.3))], 25, None, 4, [(fl_, .008)])
# ---------- M: 412... 413 ----------
if SET == 'M':
    night(); ground("#2f5a3a"); plz = mat("#6a6488", .9, bump=.35); loft("pz", [(0, 11, 11), (.03, 11, 11)], plz, None, (0, 2, 0), n=64); glow(LIT, [(F0, 2.8)]); town(11, .95); t13 = W(13, "413"); sign([(F0, "412", "#ffffff"), (t13, "413", CY)], (0, 2.9, 3.85), 1.15); h = hero2('h'); b = bro('b'); f = fly('f'); m = mom('m')
    act(h, F0, pos=osc(F0, F1, lambda q: (0, -.3, hopz(q, .4, .33) if q > t13 else 0)), hl=[(F0, (-.4, -.2, .8)), (t13, (-.4, -.2, .8)), (t13+7, (-.42, -.3, 1.7), 'b')], hr=[(F0, (.4, -.2, .8)), (t13, (.4, -.2, .8)), (t13+7, (.42, -.3, 1.7), 'b')], turn=[(F0, 160), (t13-8, 160), (t13, 0)], head=[(F0, (16, 0, 0)), (t13, (4, 0, 0))], eye=1.2, mouth=(1.5, .9), smile=1.9, brow=(1, -4))
    act(b, F0, pos=osc(F0, F1, lambda q: (-1.15, .6, hopz(q, .22, .33, 1))), turn=14, hl=(-.5, -.35, 1.35), hr=(.5, -.35, 1.35), smile=1.9, mouth=(1.4, .7)); [(fire(None, (-1.15+s*.58, .2, 1.7), .34, .95, 3), point((-1.15+s*.58, 0, 2), 9, '#ff7a22')) for s in (-1, 1)]; act(f, F0, pos=osc(F0, F1, lambda q: (1.95-.45*max(0, min(1, (q-F0)/(t13-F0)))+.1*math.sin(q*.12), 1.0, 1.35+.2*math.sin(q*.2))), turn=-16, hl=(-.6, -.2, 1.5), hr=(.6, -.2, 1.5), fl=(-.12, .2, .2), fr=(.12, .35, .3), smile=1.9, mouth=(1.4, .8)); confetti((0, .5, 0), 3, t13, F1, 80, 6, (YE, CY, "#ff6fae", "#ffffff")); burst((0, 1.6, 3.8), t13, 26, (YE, CY, "#ffffff"), .05, .06, .08, 30)
    act(m, F0, pos=(0, 90, 0)); area((-2, -4, 3), (0, 0, 1.3), 300, 2, "#ffe2c0"); spot((2.6, 2.2, 3), (0, 0, 1.2), 300, 60, CY, .6); area((0, -1.6, 1.8), (0, 0, 1.4), 6, .7, CY); cam(F0, F1, [(F0, (.5, -4.4, 1.0)), (t13, (.1, -4.2, 1.4)), (F1, (0, -4.9, 1.8))], [(F0, (0, 1.4, 2.65)), (F1, (0, 1.4, 2.6))], 25, None, 4, [(F0, .002), (t13-1, .002), (t13, .05), (t13+9, .003)])
# ---------- N: ikinci boş kart ----------
if SET == 'N':
    night(); ground("#2f5a3a"); loft("pz", [(0, 13, 13), (.03, 13, 13)], mat("#6a6488", .9, bump=.35), None, (0, 3, 0), n=64); town(17, .9); glow(LIT, [(F0, 2.2)]); fi = W(14, "It"); fw = W(14, "With"); fe = W(14, "name")+20; M = machine((0, 6.0, 0)); shake(M, (0, 6.0, 0), F0+4, fi+8, .1); h = hero2('h')
    act(h, F0, pos=(-.5, -.2, 0), turn=[(F0, 0), (F0+14, 0), (F0+24, 168)], eye=1.2, smile=[(F0, 1.8), (F0+14, 1.8), (F0+20, -.6)], mouth=(1.1, .4), hl=(-.4, -.2, .8), hr=(.4, -.2, .8), head=[(F0, (0, 0, 0)), (F0+26, (14, 0, 0))]); act(h, fw, pos=(0, 90, 0)); c = card('mom', 1.0); tm_ = next(int((TM['starts'][14]+x['s'])*30) for x in WD[14] if x['w'].lower().startswith('mom')); show(MOMT, tm_); at(MOMT, 'scale', [(F0, (.01,)*3), (tm_, (.01,)*3), (tm_+3, (1.7,)*3), (tm_+8, (1, 1, 1)), (END, (1, 1, 1))]); show(c, fi); at(c, "location", [(fi, (0, 4.3, 3.0)), (fi+16, (0, 3.75, 2.75)), (fw-1, (0, 3.75, 2.75)), (fw, (30, -1.0, 1.4), 'c'), (END, (30, -1.0, 1.44))]); at(c, "rotation_euler", [(fi, (R(-50), 0, 0)), (fw-1, (R(-50), 0, 0)), (fw, (R(-6), 0, R(6)), 'c'), (END, (R(-6), 0, R(-6)))]); cg = mat("#28e0ff", .3, emit=1.6); rbox("cg", (.68, .02, .96), cg, c, (0, .014, 0), .06)
    box("bw", (20, .2, 16), mat("#1a0f45", .95), None, (30, 6, 6), 0); box("bf", (20, 16, .1), mat("#2a1f5a", .8), None, (30, 0, -.05), 0); m = mom('m'); geye(m, fe+8); spot((32, 3.6, 2.8), (30, 1.6, 1.4), 520, 55, CY, .5); spot((28, 3.8, 2.4), (30, 1.6, 1.3), 420, 55, "#a05bff", .5); ry = empty('ry', None, (30, 5.7, 1.5)); [prism('ry', [(.6*math.cos(a), .6*math.sin(a)), (9*math.cos(a-.05), 9*math.sin(a-.05)), (9*math.cos(a+.05), 9*math.sin(a+.05))], .02, mat('#5b3fe0' if i % 2 else '#1f7fe0', .9, emit=.4), ry, (0, 0, 0), (R(90), 0, 0), .001) for i, a in enumerate([2*math.pi*i/22 for i in range(22)])]; at(ry, 'rotation_euler', [(F0, (0, 0, 0)), (F1, (0, 1.6, 0), 'l')]); at(ry, 'scale', [(fe+7, (.02,)*3), (fe+16, (1, 1, 1), 'b')]); show(ry, fe+7); dust((28.4, -.6, .3), (31.6, 2.4, 3), 40, "#bfe8ff", .008, 2); sparks((30, 1.6, .1), fe+6, END, 60, "#7fe8ff", .8, .05, .01, 9, 26, 31); act(m, F0, pos=(0, 90, 0)); act(m, fw, pos=(30, 1.6, 0), hl=(-.34, -.1, .7), hr=(.34, -.1, .7), eye=[(fw, 1.0), (fe+6, 1.0), (fe+10, 1.25, 'b')], lid=[(fw, 1), (fe+4, 1), (fe+8, 0)], smile=[(fw, .2), (fe+12, .2), (fe+20, 1.3)], mouth=(1, .02), brow=[(fw, (.2, 0)), (fe+10, (.5, 8))], head=[(fw, (-10, 0, 0)), (fe+2, (-10, 0, 0)), (fe+10, (0, 0, 0))]); [show(o, fw) for o in tree_(m.root)[:0]]
    lm_ = area((30, -.4, 1.5), (30, 1.6, 1.5), 0, .6, CY); [(setattr(lm_.data, 'energy', e), lm_.data.keyframe_insert("energy", frame=q)) for q, e in ((F0, 0), (fe+7, 0), (fe+9, 16), (END, 11))]; area((28.4, -2.4, 3), (30, 1, 1.4), 150, 1.5, "#ffe9d6"); spot((2.4, 2.4, 3), (-.4, -.2, 1.2), 260, 60, CY, .6); area((-2, -4, 3), (0, 0, 1.3), 260, 2, "#ffe2c0")
    cam(F0, fi-1, [(F0, (.5, -4.8, .8)), (fi-1, (.2, -4.2, 1.1))], [(F0, (0, 3, 3.0)), (fi-1, (0, 3, 2.9))], 25, None, 4, [(F0, .003), (F0+6, .025), (fi, .025)]); cam(fi, fw-1, [(fi, (.3, .2, 3.3)), (fw-1, (0, 1.0, 3.4))], [(fi, (0, 4.4, 2.9)), (fw-1, (0, 3.9, 2.85))], 27, None, 4, [(fi, .02), (fi+12, .003)]); cam(fw, fe-1, [(fw, (30.1, -3.1, 1.5)), (fe-1, (30, -2.6, 1.45))], [(fw, (30, -.8, 1.42)), (fe-1, (30, -.8, 1.42))], 28, None); show(c, fi, fe-1); cam(fe, END, [(fe, (30.1, -1.5, 1.6)), (END, (30, -.35, 1.62))], [(fe, (30, 1.6, 1.5)), (END, (30, 1.6, 1.6))], 27, None)
finish()
