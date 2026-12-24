# TRUE STORIES 2D dikey — "Why He Dug Out of a Castle With One Hand" (Lorebyte). Uzun videonun 4. bölüm sahneleri dikey kamerayla yeniden çekilir.
# PASS=1/2 (driver_namespace["TN_PASS"]); SEG: (çıktı sırası, kare0, kare1, pass). Çıktı = parçalar sırayla birleşir (1193 kare).
import bpy, math, random, os
D = r"C:\Users\burak\Desktop\Claude\ts2"; END = 2430
os.makedirs(D + r"\tunnel", exist_ok=True); PASS = bpy.app.driver_namespace.get("TN_PASS", 1)
for f_ in ("ts2_story.py", "ts2_plus.py"): exec(open(D + "\\" + f_, encoding="utf-8").read(), globals())
stext_v = stext
exec(open(D + r"\ts2_long.py", encoding="utf-8").read(), globals())
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; cam.data.lens = 30
def stext(*a, **k): return None      # yatay yazılar kapalı; dikey yazılar aşağıda stext_v ile
src = open(D + r"\ts2_uk4.py", encoding="utf-8").read(); src = src[src.index("# ===== K: kale"):src.index("\nSHOTS = [")]
def rp(a, b):
    global src
    assert a in src, a
    src = src.replace(a, b)
rp('ex(g1, "shock", 1392); qmark("L_q", (X + 3.0, 2.0, 3.9), 1392, .4, f_off=1420); ex(g1, "neutral", 1424); g1.walk(1428, 1466, -.6, 0, 7)',
   'ex(g1, "shock", 1424); qmark("L_q", (X + 3.0, 2.0, 3.75), 1424, .5, f_off=1470); [g1.hop(f, .12) for f in range(1386, 1476, 13)]; g1.arm("R", "up", 1436); ex(g1, "angry", 1452)')
rp('show(wp, 1850); show(ch_, 1666, 1848)', 'show(wp, 9000); show(ch_, 1666, 1848)')
rp('1987, 2150, 1, 2)', '1987, 2020, 1, 2)')
rp('show(ts, 2104, 2146)', 'show(ts, 9000)')
rp('o1.walk(1932, 1984, 5.2, 0, 6)', 'o1.walk(1932, 2003, 6.6, 0, 6)')
# Generaller birbirinden farklı: renk, şapka, saç, bıyık, sakal, gözlük (K, L, M sahnelerinde aynı kişi aynı görünür)
OUTFITS["g1"] = dict(shirt=(.3, .42, .66), hat=None, hatc=None, belt=(.2, .16, .13)); OUTFITS["g2"] = dict(shirt=(.68, .3, .28), hat=None, hatc=None, belt=(.2, .16, .13)); OUTFITS["g3"] = dict(shirt=(.5, .38, .62), hat=None, hatc=None, belt=(.2, .16, .13)); OUTFITS["g4"] = dict(shirt=(.2, .52, .52), hat=None, hatc=None, belt=(.2, .16, .13)); OUTFITS["g5"] = dict(shirt=(.82, .62, .28), hat=None, hatc=None, belt=(.2, .16, .13))
def capr(t): return cap_o(t, (.5, .18, .18))
def beret(t): return hat_poly(t, "cap", [(-.3, 0), (.3, 0), (.44, .1), (.3, .22), (-.1, .26), (-.32, .14)], (.16, .3, .26), .17)
GENS = [("g1", None, (.95, .95, .96)), ("g2", capr, (.35, .22, .14)), ("g3", None, (.72, .36, .16)), ("g4", beret, (.2, .17, .18)), ("g5", None, (.62, .64, .7))]
_V2g, _mousg = V2, mous
def _gi(n): return (int(n[3]) - (1 if n[0] == "M" else 0)) if len(n) == 4 and n[0] in "KLM" and n[1:3] == "_g" and n[3].isdigit() else None
def V2(name, loc, outfit, kit=None, hat=None, skin=0, hair=0, **kw):
    i = _gi(name)
    if i is None: return _V2g(name, loc, outfit, kit, hat, skin=skin, hair=hair, **kw)
    o_, h_, c_ = GENS[i]; t = _V2g(name, loc, o_, kit, h_, skin=(0, 1, 0, 1, 0)[i], hair=c_, **kw)
    if i == 2: _bb(t, _poly(name + "_brd", [(-.27, .02), (.27, .02), (.2, -.2), (0, -.3), (-.2, -.2)], c_, .02), (0, -.028, H - .13))      # sakal
    if i in (0, 4):      # gözlük
        for sx in (-1, 1): _bb(t, _stroke(f"{name}_gl{sx}", [(.1 * math.cos(a * math.pi / 8), .1 * math.sin(a * math.pi / 8)) for a in range(17)], .016, (.15, .13, .16)), (sx * .115, -.06, H + .03))
    return t
def mous(t, f=None, rgb=MS):
    i = _gi(t.name)
    if i in (0, 3): return None                       # bıyıksız
    return _mousg(t, f, GENS[i][2] if i is not None else rgb)
exec(src, globals())
# N ek: yerli adam selam veriyor, bizimki anlamıyor
X = 780; vl = V2("N_v", (X + 1.15, .1, 0), "farm", None, slouch, skin=1, hair=2); show(vl.root, 1846, None, 1, 4); ex(vl, "happy", 1640, False); vl.arm("L", "wave2", 1850); [vl.hop(f, .12) for f in range(1850, 1884, 10)]
bu = EM("N_bu", (X + .85, -.4, 2.35)); C("N_bb", .55, (1, 1, 1), (0, 0, 0), 1.75, .72, .04, bu); T("N_bt", "BUONGIORNO!", (0, -.03, 0), .23, (.2, .45, .3), bu, False); show(bu, 1850); pulse(bu, .05, 9); qmark("N_q", (X - .75, -.5, 2.05), 1858, .5)
[n1.hop(f, .16) for f in range(1792, 1846, 9)]; [_wave_mod(bpy.data.objects[f'N_l{k}'], 'rotation_euler', 1, .12, 8, k) for k in range(2)]
# P ek: kahraman kapıya yürür
X = 900; p1.walk(2013, 2024, .9, 0, 4); [p1.hop(f, .2) for f in range(2026, 2094, 10)]; ex(p1, "shock", 2036); ex(p1, "happy", 2054); p1.arm("R", "up", 2054); ex(p1, "shock", 2150); p1.arm("R", "hips", 2140)
_wave_mod(mp, "rotation_euler", 1, .07, 13); confetti("P_cf", X + .4, 3.6, 3.4, 2052, 2096, 50, 7)
keys(dr, "location", [(q, (X + 2.0 + dx, 1.4, 0)) for k in range(4) for q, dx in ((2147 + k * 6, 0), (2149 + k * 6, .09), (2151 + k * 6, -.07))] + [(2172, (X + 2.0, 1.4, 0))]); p1.walk(2176, 2194, .55, 0, 4); [p1.hop(f, .1) for f in range(2200, 2240, 12)]; [io.hop(f, .12) for f in range(2204, 2240, 11)]; [io.hop(f, .08) for f in range(2176, 2180, 9)]

# ===== R: İtalya haritası, 1943 (X=960) =====
X = 960
R("R_bg", 40, 30, (.2, .5, .66), (X, 5, 5)); [_wave_mod(S(f"R_wv{k}", [(-.4 + j * .2, .06 * (j % 2)) for j in range(5)], .035, (.45, .7, .82), (X - 1.9 + (k * 1.37) % 3.8, 4.6, .2 + (k * .83) % 3.6)), "location", 0, .2, 21 + k, k) for k in range(16)]
im = EM("R_im", (X + .05, 3, 1.75)); im.scale = (2.3,) * 3; PL("R_i1", [(-.6, .5), (-.35, .62), (-.1, .6), (.05, .5), (-.02, .38), (.12, .12), (.38, -.12), (.62, -.3), (.55, -.38), (.4, -.28), (.42, -.52), (.3, -.6), (.27, -.36), (.05, -.12), (-.15, .08), (-.3, .28), (-.5, .3)], (.5, .76, .42), (0, 0, 0), .03, im); PL("R_i2", [(.05, -.62), (.27, -.56), (.22, -.74), (.05, -.68)], (.5, .76, .42), (0, 0, 0), .025, im); _wave_mod(im, "rotation_euler", 1, .035, 21)
ca = castle("R_ca", X - .45, 2.6, .2); ca.location[2] = 2.2; show(ca, 2368, None, .2); rg = S("R_rg", [(.75 * math.cos(a * math.pi / 12), .6 * math.sin(a * math.pi / 12)) for a in range(25)], .06, (.95, .2, .2), (X - .45, 2.5, 2.55)); show(rg, 2374); pulse(rg, .16, 11)
sr = old("R_h", (X + .75, 1.2, .1), 2340, "smug", None, scale=.8); sr.arm("L", "down", 2340); sr.arm("R", "up", 2352); [sr.hop(f, .14) for f in range(2352, 2428, 12)]
stext_v("R_t1", "TRUE STORY", 2351, 2378, .4, (1, 1, 1), y=.42); stext_v("R_t2", "ITALY 1943", 2380, 2428, .46, (1, .85, .2), y=.42)

# ===== Q: yeni takım elbise (X=1020) =====
OUTFITS["suit"] = dict(shirt=(.26, .34, .56), hat=None, hatc=None, belt=(.2, .16, .13)); X = 1020
def fedora(t, rgb=(.3, .36, .55)): return hat_poly(t, "cap", [(-.44, 0), (.44, 0), (.42, .05), (.24, .07), (.2, .3), (.05, .25), (-.05, .25), (-.2, .3), (-.24, .07), (-.42, .05)], rgb, .17)
R("Q_bg", 40, 30, (.72, .55, .42), (X, 5, 5)); rays("Q_ry", (X, 4.9, 1.7), 14, 16, (.8, .63, .48), 1, None, .03); floor("Q_fl", X - 12, X + 12, -9, 5, 12, 7, (.5, .3, .26), (.45, .27, .24))
q0 = old("Q_a", (X, 0, 0), 2230, "neutral", None); q0.arm("L", "down", 2230); q0.arm("R", "hips", 2230); show(q0.root, 1, 2254, 1, 2); q1 = old("Q_h", (X, 0, 0), 2230, "smug", fedora, "suit"); q1.arm("L", "down", 2230); q1.arm("R", "hips", 2230); show(q1.root, 2254, None, 1, 4)
puff("Q_pf", (X, -.3, .9), 2252); bang("Q_bn", (X, -.3, 1), 2253, 1.8); sparkles("Q_sp", (X, -.4, 1.2), .8, 14, 2256, 2285); q1.hop(2258, .2); q1.arm("R", "up", 2262); q1.hop(2270, .2)
tl = V2("Q_t", (X + .95, .25, 0), "farm", "coat", None, skin=1, hair=2); ex(tl, "happy", 2230, False); tl.arm("L", "point", 2242); [tl.hop(f, .1) for f in range(2242, 2286, 11)]
stext_v("Q_t1", "NEW SUIT!", 2258, 2284, .44, (.5, 1, .55), y=.42)

# ===== E: soru (X=1080) =====
X = 1080
R("E_bg", 40, 30, (.36, .2, .42), (X, 5, 5)); rays("E_ry", (X, 4.9, 1.7), 14, 16, (.45, .26, .52), 1, None, .03); floor("E_fl", X - 12, X + 12, -9, 5, 12, 7, (.44, .31, .21), (.4, .28, .19))
e1 = old("E_h", (X, .2, 0), 2286, "neutral", cap_o); e1.arm("L", "down", 2286); e1.arm("R", "hold", 2286); pe = EM("E_pk", (.05, -.05, .1), onhand("E_ph", e1, "R")); S("E_p1", [(0, -.35), (0, .4)], .035, (.6, .42, .26), (0, 0, 0), pe); PL("E_p2", [(-.36, .2), (-.12, .4), (.12, .44), (.42, .3), (.12, .36), (-.1, .32)], (.68, .7, .76), (0, -.01, 0), .025, pe)
e1.arm("R", "up", 2306); ex(e1, "smug", 2312); [e1.hop(f, .16) for f in range(2292, 2345, 11)]; turn(pe, [(2290 + k * 9, .35 * (-1) ** k) for k in range(7)])
stext_v("E_t1", "KEEP DIGGING?", 2306, 2346, .4, (1, .85, .2), y=.45); stext_v("E_t2", "FULL STORY\nON THE CHANNEL", 2312, 2346, .3, (1, 1, 1), y=.33)

V = stext_v
if PASS == 1:
    V("a1", "62 YEARS OLD", 1302, 1326, .4, (1, 1, 1), y=.44); V("a2", "1 EYE. 1 HAND.", 1332, 1372, .4, y=.44); V("a3", "SHHH!", 1420, 1450, .5, (1, .35, .28), y=.44)
    V("k1", "LOCKED IN", 1106, 1146, .44, (1, .35, .28), y=.42); V("k3", "HIGH WALLS", 1212, 1234, .42, y=.44); V("k4", "GUARDS", 1236, 1262, .46, (1, .4, .3), y=.44)
    for k in range(6): V(f"m{k}", f"{k + 1} OUT", 1526 + k * 7, 1533 + k * 7 if k < 5 else 1574, .5, (.5, 1, .55), y=.42)
    V("n1", "DISGUISE", 1666, 1698, .44, (.5, 1, .55), y=.44); V("p1", "CAUGHT!", 1990, 2008, .5, (1, .35, .28), y=.42); V("p2", "KNOCK KNOCK", 2150, 2176, .4, y=.42)
    SHOTS = [
        sh(1086, 1130, 600, (.2, -4.2, 1.6), (-.1, -3.4, 1.6), (0, 2.6, 1.45)), sh(1131, 1190, 600, (-.9, -2.6, 1.4), (.5, -2.2, 1.6), (-.3, 2.6, 1.4), (.2, 2.6, 1.45)), sh(1206, 1262, 600, (.7, -5.2, 1.4), (-.3, -7.4, 2.1), (0, 2.4, 1.6), (0, 2.4, 2.1)),
        sh(1298, 1350, 660, (-.7, -3.7, .95), (.1, -3.4, 1.1), (-1.0, .6, .98), (-.35, .6, 1.0)), sh(1351, 1414, 660, (.7, -3.9, 1.3), (1.0, -3.3, 1.0), (-.25, .6, 1.0), (1.0, .6, 1.0)), sh(1415, 1476, 660, (3.4, -3.8, 2.9), (2.2, -4.4, 2.6), (2.5, 2.0, 2.75), (2.3, 1.6, 2.35)),
        sh(1507, 1574, 720, (-1.6, -5.2, 1.1), (-.5, -4.6, 1.4), (-1.1, .2, 1.1), (-.7, .2, 1.1)), sh(1575, 1636, 720, (.9, -5.2, 1.2), (2.9, -5.4, 1.5), (.5, .2, 1.2), (2.9, .3, 1.35)),
        sh(1656, 1700, 780, (-.9, -4.6, 1.2), (.2, -3.9, 1.4), (-.1, 0, 1.3)), sh(1742, 1760, 780, (.2, -3.4, 1.4), (-.3, -3.0, 1.5), (-.45, 0, 1.4)), sh(1792, 1816, 780, (-1.6, -5.4, 1.0), (-.6, -3.7, 1.5), (-.65, 0, 1.3)), sh(1817, 1846, 780, (.5, -4.2, .8), (-.6, -5.8, 1.5), (-.6, 0, 1.0), (-.6, 0, 1.25)), sh(1847, 1881, 780, (.9, -5.2, 1.4), (.3, -4.8, 1.6), (.4, 0, 1.45)),
        sh(1985, 2008, 900, (-.6, -4.8, 1.2), (-1.1, -4.2, 1.4), (-1.3, .2, 1.3)), sh(2026, 2058, 900, (1.6, -5.4, 1.2), (.6, -3.9, 1.7), (.45, 0, 1.45)), sh(2059, 2093, 900, (-1.0, -4.0, 1.2), (.6, -5.4, 1.7), (.2, 0, 1.4), (.5, 0, 1.55)), sh(2146, 2170, 900, (.4, -4.6, 1.2), (1.7, -2.6, 1.5), (1.9, 1.2, 1.4)), sh(2171, 2193, 900, (2.6, -3.6, 1.2), (1.4, -4.4, 1.5), (1.9, 1.2, 1.3)), sh(2194, 2237, 900, (1.5, -4.6, 1.3), (.6, -4.2, 1.5), (.75, .3, 1.35)),
        sh(2242, 2284, 1020, (-.7, -4.4, 1.2), (.4, -3.9, 1.5), (.3, 0, 1.35)), sh(2287, 2344, 1080, (.8, -3.9, 1.1), (0, -4.6, 1.5), (0, .2, 1.35), (0, .2, 1.6)), sh(2350, 2427, 960, (-.7, -3.0, 1.5), (.3, -2.2, 1.9), (0, 3, 1.75), (0, 3, 1.95)),
    ]
else:
    V("l1", "START DIGGING", 1290, 1334, .38, y=.44)
    for k in range(7): V(f"l{k}m", f"MONTH {k + 1}", 1339 + k * 8, 1347 + k * 8 if k < 6 else 1401, .46, (1, .85, .2), y=.44)
    for k in range(8): V(f"o{k}", f"DAY {k + 1}", 1936 + k * 7, 1943 + k * 7 if k < 7 else 2003, .52, (.5, 1, .55), y=.42)
    SHOTS = [sh(1286, 1336, 660, (-1.0, -4.8, 1.2), (-2.1, -4.3, 1.2), (-1.9, .7, 1.0), (-2.4, .7, 1.0)), sh(1337, 1400, 660, (-1.6, -6.4, 1.6), (.5, -6.0, 1.9), (-1.0, 1, 1.5), (.2, 1, 1.7)), sh(1401, 1422, 660, (1.5, -2.6, 1.2), (1.2, -2.2, 1.2), (.85, .6, 1.05), (1.15, .6, 1.1)),
             sh(1932, 2002, 840, (-2.6, -5.0, 1.2), (3.0, -5.2, 1.5), (-2.5, .3, 1.35), (3.0, .3, 1.35))]
SEG = [(1, 1298, 1414), (1, 1415, 1476), (2, 1401, 1422), (1, 1086, 1190), (1, 1206, 1262), (2, 1286, 1336), (2, 1337, 1400), (1, 2350, 2427), (1, 1507, 1636), (1, 1656, 1700), (1, 1742, 1760), (1, 1792, 1846), (1, 1850, 1881), (2, 1932, 2002), (1, 1985, 2008), (1, 2026, 2093), (1, 2146, 2193), (1, 2194, 2237), (1, 2242, 2284), (1, 2287, 2344)]
finalize(SHOTS, D + rf"\tunnel\ts2_tunnel{PASS}.blend", shake=0.012)
ncull = cull(SHOTS); bpy.ops.wm.save_as_mainfile(filepath=D + rf"\tunnel\ts2_tunnel{PASS}.blend")
def render_segs(pct=20, taa=4, pre="low", only=None):      # aktif PASS'ın parçalarını sırayla render et
    todo = [(i, a, b) for i, (p, a, b) in enumerate(SEG) if p == PASS and (only is None or i in only)]; ns = bpy.app.driver_namespace; ns["segs_left"] = len(todo); ns["segs_err"] = ""
    def nxt():
        try:
            if bpy.app.is_job_running('RENDER'): return .7
            ns["segs_left"] = len(todo)
            if not todo: ns["segs_left"] = -1; return None
            i, a, b = todo.pop(0); s = bpy.context.scene; r = s.render; r.image_settings.media_type = 'VIDEO'; r.image_settings.file_format = 'FFMPEG'; r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'; r.use_file_extension = False
            r.resolution_percentage = pct; s.eevee.taa_render_samples = taa; s.frame_start = a; s.frame_end = b; r.filepath = D + rf"\tunnel\{pre}_{i:02d}.mp4"; bpy.ops.render.render('INVOKE_DEFAULT', animation=True); return 1.5
        except Exception as e: ns["segs_err"] = repr(e); return None
    bpy.app.timers.register(nxt, first_interval=.3)
result = {"cull": ncull, "objects": len(bpy.data.objects), "frames": sum(b - a + 1 for _, a, b in SEG)}
