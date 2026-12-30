# görünüm denemesi: anime yüz + turuncu gece + kalabalık
B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
_s = open(B+"ts3_blank5.py", encoding="utf-8").read(); _S = globals().get('SET', 'A'); SET = 'A'; exec(_s[:_s.index("# ---------- A: dev makine")]); [exec(open(B+q_, encoding="utf-8").read()) for q_ in ()]
for q_ in ("ts3_anime.py", "ts3_anime2.py", "ts3_anime3.py", "ts3_kadro.py"): exec(open(B+q_, encoding="utf-8").read())
HIZ = True; SET = _S; F0, F1 = 0, 149; SPAN = SEG = (F0, F1); sc.frame_start, sc.frame_end = 0, 149; C1 = 50
NIGHT.update(warm="#ffb98a"); night(.011); r = next(n for n in sc.world.node_tree.nodes if n.type == 'VALTORGB').color_ramp; r.elements[0].color = hexc("#d8602f"); r.elements[0].position = .0; r.elements[1].color = hexc("#150e38"); r.elements[1].position = .5; e_ = r.elements.new(.17); e_.color = hexc("#4a2060")
ground("#2a2338"); loft("pz", [(0, 26, 26), (.03, 26, 26)], mat("#5c4c66", .97, bump=.45), None, (0, 9, 0), n=90); rn = random.Random(3)
for i in range(6):
    for s in (-1, 1): tower((s*(8.6+.5*(i % 2)), 2+4.4*i, 0), 3+(i*2+(s > 0)) % 3, ("#8a4a5e", "#6b4a86", "#a0604a", "#54508c")[(i+(s > 0)*2) % 4], seed=70+i*2+s, lit=.85, rot=-s*90, roof="#4a2440")
[tower((-9+4.4*i, 30+(i % 2)*2, 0), 4+(i*3) % 3, ("#6b4a86", "#8a4a5e", "#54508c")[i % 3], seed=95+i, lit=.8, roof="#4a2440") for i in range(5)]
lan = mat("#ffb14a", .3, emit=7)
for j, y in enumerate((3.5, 9, 14.5, 20)):
    tube("wr", [(-7+1.4*i, y, 6.4-1.3*math.sin(math.pi*i/10)) for i in range(11)], .012, mat("#1a1420", .8)); [ball("ln", .13, lan, None, (-7+.93*i, y, 6.25-1.3*math.sin(math.pi*i/15)), 12) for i in range(16)]
# kalabalık şablonları
HF = (h_messy, h_swept, h_long, h_slick, h_pig); SK = ("#e9a878", "#8d5a3a", "#f0c09a", "#6b4028", "#c98a5e"); TP = ("#7a2f4e", "#2f4a8a", "#c26a2a", "#3a6a5a", "#6a3fa0", "#b0a090", "#a83a3a", "#33384e"); HR = ("#1d1410", "#5a3420", "#c4501f", "#22304a", "#d9a441", "#7a3fae"); ME = []; KD = ('fire', 'bolt', 'fly')
for i in range(0 if HIZ else 12):
    g = person("kl%d" % i, 1, HF[i % 5], skin=SK[(i*2) % 5], hair=HR[(i*5) % 6], top=TP[i % 8], sleeve=TP[(i+(i % 3 == 0)) % 8], pants=("#2b2f42", "#4a3a3a", "#3a4a6a")[i % 3], shoe="#e8e2d8", girl=i % 5 in (2, 4)); restyle(g, 'A', "#160f0c"); up = i % 3
    act(g, F0, pos=(0, 0, 0), hr=((.38, -.2, 1.72), (.42, -.3, 1.45), (.3, -.35, 1.2))[up], hl=((-.38, -.15, 1.7), (-.42, -.1, .7), (-.4, -.1, .75))[up], mouth=((1.4, 1), (1.2, .6), (1, .1))[up], smile=1.7, head=(((-8, 0, 6)), (-4, 0, -8), (0, 0, 4))[up]); c = card(KD[i % 3], .55, None, ((.38, -.28, 1.98), (.42, -.4, 1.7), (.3, -.45, 1.42))[up]) if i % 4 != 3 else None; ME.append(sablon(g, [c] if c else []))
N = 0
for row in range(0 if HIZ else 17):
    y = 2.6+1.15*row; w = min(6.6, 2.6+.5*row); k = int(2*w/.95)
    for q in range(k):
        x = -w+(q+.5)*2*w/k+rn.uniform(-.22, .22); 
        if row < 2 and abs(x) < .55: continue
        o = bpy.data.objects.new(uq("kk"), ME[(row*5+q*7) % 12]); sc.collection.objects.link(o); s = rn.uniform(.88, 1.1); o.scale = (s,)*3; ph = rn.uniform(0, 6.28); pr = rn.uniform(.24, .36); a = rn.choice((.03, .05, .22, .28)); yy = y+rn.uniform(-.25, .25); tz = R(rn.uniform(-16, 16)); N += 1
        keyt(o, "location", osc(F0, F1, lambda f: (x, yy, a*abs(math.sin(f*pr+ph))), 2), F0, F1, 2); keyt(o, "rotation_euler", osc(F0, F1, lambda f: (0, .06*math.sin(f*pr+ph), tz+.12*math.sin(f*pr*.5+ph)), 3), F0, F1, 3)
print("KALABALIK", N, flush=True)
# gökteki dev kart
K = card('blank', 9.5, None, (0, 27, 13.5)); rbox("kh", (.7, .02, .98), mat("#ffc24a", .3, emit=3.2), K, (0, .02, 0), .06); bolt("kb", .5, mat("#ff9a1f", .3, emit=2.6), K, (0, -.05, 0)); at(K, "rotation_euler", osc(F0, F1, lambda f: (R(-6), R(3)*math.sin(f*.05), R(8)*math.sin(f*.035)), 3)); at(K, "location", osc(F0, F1, lambda f: (0, 27, 13.3+.35*math.sin(f*.06)), 3))
ry = empty('ry', None, (0, 29, 13.5)); [prism('rp', [(3*math.cos(a), 3*math.sin(a)), (22*math.cos(a-.035), 22*math.sin(a-.035)), (22*math.cos(a+.035), 22*math.sin(a+.035))], .02, mat('#ff9a4a', .9, emit=.22, alpha=.16), ry, (0, 0, 0), (R(90), 0, 0), .001) for a in [2*math.pi*i/16 for i in range(16)]]; at(ry, 'rotation_euler', [(F0, (0, 0, 0)), (F1, (0, .35, 0), 'l')])
spot((0, 24, 12), (0, 4, 0), 9000, 62, "#ffb35a", .7, .6)
# kadro: 0-9 gümüş, 10-19 kız, 20-29 utangaç, 30-39 üçü birlikte
X_ = dict(a=0, b=30, c=60)
a = kisi("ka", 'B', sac2(), olcek=1.0); mont2(a); cargo(a, "#241f3a", "#ffc04a"); sneak(a, "#15111f", "#ffc04a", "#e8e2f4"); gloves(a, "#ece6f7")
b = kisi("kb", 'D', sac_bob(), ir="iris2_yesil", kas="#7a1f16", olcek=.93, pants="#3b2a6a", kiz=True, ust="#ffc629"); yagmurluk(b); sneak(b, "#e2452f", "#ffc629", "#fff3e0")
c = kisi("kc", 'A', sac_dagin(), ten="yuz_esmer", ir="iris2_guc", kas="#14141f", olcek=.98, pants="#33405e", ust="#2f6b57"); kapson(c); cargo(c, "#33405e", "#f0b64a"); sneak(c, "#f0ece2", "#2f6b57", "#ffffff")
for g, i, xs, tr, hl, hr, hd, gz, br, ag in ((a, 0, -.0, -8, (-.4, -.12, .75), (.4, -.12, .75), (0, 4, 0), (.2, 0), (-.15, 8), "yan"), (b, 1, 0, 8, (-.2, -.42, 1.25), (.42, -.12, .74), (-3, -5, 0), (-.1, -.1), (.5, -4), "dis"), (c, 2, 0, -4, (-.17, -.36, .92), (.17, -.36, .92), (10, 5, 14), (-.95, -.3), (.15, -12), "notr")):
    act(g, F0, pos=[(0, (0 if i == 0 else 200, 0, 0))]+[(10*k, (0 if k == i else 200, 0, 0), 'c') for k in (1, 2)]+[(30, ((0, -.86, .86)[i], (-.15, .1, .1)[i], 0), 'c')], turn=[(0, tr), (30, (0, 16, -14)[i], 'c')], hl=hl, hr=hr, head=hd, gaze=gz, brow=br); agiz(g, [(0, ag)])
area((-1.7, -2.4, 2.3), (0, 0, 1.5), 78, 1.6, "#f4f0ff"); area((1.9, -1.4, 1.6), (0, 0, 1.4), 14, 1.5, "#8f9cff"); area((1.6, 1.3, 2.5), (0, 0, 1.5), 170, .8, "#8a7bff"); area((-1.8, 1.1, 2.2), (0, 0, 1.4), 90, .8, "#ff9a4a"); area((0, -7, 5.5), (0, 6, .5), 380, 6, "#ffb27a"); [point((s*5.6, y, 3.8), 260, "#ff9a45", .4) for s in (-1, 1) for y in (5, 13)]
[area((x*1.2, -2.6, 2.2), (x, 0, 1.4), 45, 1.4, "#f4f0ff") for x in (-1, 1)]
cam(F0, 29, [(F0, (0, -1.75, 1.5))], [(F0, (0, 0, 1.45))], 35, None); cam(30, F1, [(30, (0, -4.0, 1.4))], [(30, (0, 0, 1.18))], 44, None)
finish()
