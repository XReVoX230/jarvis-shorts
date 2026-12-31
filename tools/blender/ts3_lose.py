# The Losing Card. SET: Y = 5 sn konuşma denemesi
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
_s = open(B+"ts3_blank5.py", encoding="utf-8").read(); _S = globals().get('SET', 'Y'); SET = 'A'; exec(_s[:_s.index("# ---------- A: dev makine")])
for q_ in ("ts3_anime.py", "ts3_anime2.py", "ts3_anime3.py", "ts3_kadro.py", "ts3_ekip.py")+(("ts3_guc.py",) if globals().get("GUC") else ()): exec(open(B+q_, encoding="utf-8").read())
SET = _S; import json, os; W_ = json.load(open(B+"lose_words.json"))["words"]; HIZ = globals().get('HIZ', False)
_m2 = mont2
def kahraman(n="ka"):
    a = kisi(n, 'G', sac3(), olcek=1.0, pants="#241f3a"); mont2(a); pantol(a); sneak(a, "#ece6f7", "#2a2244", "#ffc04a"); gloves(a, "#ece6f7"); return a
def alan(F0_, F1_):
    """turnuva meydanı + kalabalık (yeni_deneme2 sahnesi)"""
    global SPAN, SEG, F0, F1
    F0, F1 = F0_, F1_; SPAN = SEG = (F0, F1); sc.frame_start, sc.frame_end = F0, F1; s = open(B+"ts3_deneme2.py", encoding="utf-8").read(); i = s.index("NIGHT.update"); j = s.index("# kahraman") if "# kahraman" in s else s.index("spot((0, 24, 12)"); exec(s[i:j], globals())
if SET == 'Y':
    alan(0, 149); a = kahraman(); T0, T1 = 3, 78
    spot((0, 24, 12), (0, 4, 0), 9000, 62, "#ffb35a", .7, .6)
    elpar(a, 1, 'tut', eldiven="#ece6f7"); elpar(a, 0, 'yumruk', eldiven="#ece6f7")
    act(a, 0, pos=(0, 0, 0), turn=[(0, -4), (58, -10), (77, -10), (78, 0, 'c')], hl=(-.36, -.1, .78), hr=[(0, (.5, -.36, 1.18)), (20, (.5, -.37, 1.2)), (56, (.5, -.36, 1.17)), (62, (.5, -.5, 1.2)), (77, (.5, -.5, 1.2)), (78, (.4, -.12, .76), 'c')],
        head=[(0, (6, 8, 8)), (10, (6, 8, 8)), (18, (-2, 2, 0)), (30, (2, 4, -3)), (44, (-3, 3, 2)), (57, (0, 6, 4)), (78, (0, 0, 0), 'c'), (100, (3, 4, 5)), (122, (0, 0, 0), 'c'), (130, (0, 0, 0)), (133, (7, 0, 0)), (138, (0, 3, 2)), (149, (0, 3, 2))],
        gaze=[(0, (.75, -.35)), (11, (.75, -.35)), (15, (.1, 0)), (50, (.1, 0)), (56, (.8, -.3)), (78, (0, 0), 'c'), (130, (0, 0)), (134, (0, .8)), (143, (0, .8)), (146, (0, 0))], brow=[(0, (-.1, 8)), (14, (.5, 2)), (40, (.2, 6)), (57, (-.1, -8)), (78, (.1, -6), 'c'), (122, (-.2, 2), 'c'), (134, (.6, -4)), (149, (-.1, 4))])
    agiz(a, [(f, v) for f, v in konus2(W_[0], T0, 76, "uzgun", ("card",)) if f < 78]+[(f, v) for f, v in konus2(W_[1], T1, 144, "notr") if f >= 78]); kirp(a, [12, 52, 96, 128, 142])
    K1 = kaybet(.47); kp = lambda f, dz=0: (.53, -.42+(-.14 if f >= 60 else 0), 1.41+dz)
    keyt(K1, "location", [(0, (.53, -.42, 1.40)), (20, (.53, -.43, 1.425)), (56, (.53, -.42, 1.39)), (62, (.5, -.58, 1.43)), (77, (.5, -.58, 1.43)), (78, (0, -300, 0), 'c')], 0, 149); keyt(K1, "rotation_euler", [(0, (R(-6), R(8), R(196))), (30, (R(-4), R(3), R(188))), (56, (R(-6), R(7), R(192))), (62, (R(-2), R(-4), R(364))), (77, (R(-2), R(3), R(360)))], 0, 149)
    cr = tac(a.head); keyt(cr, "location", [(0, (0, 0, 9)), (124, (.05, .02, 1.3), 'c'), (132, (.02, .03, .53), 'l'), (135, (.02, .03, .6)), (138, (.02, .03, .53))], 0, 149); keyt(cr, "rotation_euler", [(124, (0, R(-50), 0)), (132, (R(4), R(10), .3), 'l'), (138, (R(-6), R(15), .5))], 124, 149); show(cr, 124, 149)
    area((-1.7, -2.4, 2.3), (0, 0, 1.5), 78, 1.6, "#f4f0ff"); area((1.9, -1.6, 1.6), (0, 0, 1.4), 16, 1.5, "#8f9cff"); area((1.6, 1.3, 2.5), (0, 0, 1.5), 170, .8, "#8a7bff"); area((-1.8, 1.1, 2.2), (0, 0, 1.4), 90, .8, "#ff9a4a"); area((0, -7, 5.5), (0, 6, .5), 380, 6, "#ffb27a"); [point((s*5.6, y, 3.8), 260, "#ff9a45", .4) for s in (-1, 1) for y in (5, 13)]
    confetti((0, 4), 6, 78, 149, 80, 6, ("#ffc04a", "#7c4df0", "#ff6fae", "#ffffff"))
    cam(0, 77, [(0, (.2, -3.35, 1.54)), (55, (.22, -2.8, 1.55)), (62, (.46, -1.78, 1.48)), (77, (.48, -1.62, 1.46))], [(0, (.17, 0, 1.52)), (55, (.19, 0, 1.53)), (62, (.5, -.5, 1.43)), (77, (.5, -.5, 1.43))], 46, [(0, (0, -.25, 1.6)), (55, (0, -.25, 1.6)), (62, (.5, -.6, 1.43))], 2.2)
    cam(78, 121, [(78, (0, -2.8, 1.5)), (104, (0, -5.6, 2.5)), (121, (0, -6.1, 2.65))], [(78, (0, 0, 1.4)), (104, (0, 1.5, 1.5)), (121, (0, 1.5, 1.5))], 34, None)
    cam(122, 149, [(122, (0, -2.75, 1.64)), (149, (0, -2.45, 1.64))], [(122, (0, 0, 1.66)), (149, (0, 0, 1.68))], 46, [(122, (0, -.25, 1.6))], 2.2)
    finish()

if SET != "Y": exec(open(B+"ts3_lose2.py", encoding="utf-8").read()); exec(open(B+"ts3_lose3.py", encoding="utf-8").read())
