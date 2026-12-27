B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py", "ts3_kasaba.py", "ts3_blok2.py"): exec(open(B+q, encoding="utf-8").read())
sc = reset(8); random.seed(4); lights(sun=(58, 0, -52), power=6, sky="#4aa3ff", warm="#ffcf9a", fill=.75); street()
t0 = tower((0, 3.6, 0), 1, "#f3d06b", seed=1); tower((-4.6, 3.9, 0), 3, "#7fc8c2", seed=2); tower((4.7, 3.9, 0), 26, "#b79be0", w=3.3, seed=3, roof="#d8a53a"); tower((-9.4, 3.8, 0), 2, "#e98a8a", seed=4); tower((9.6, 4, 0), 5, "#9ccf86", seed=5); tower((-7, 13, 0), 9, "#8fb3e0", seed=6); tower((1.5, 14, 0), 6, "#f2a65a", seed=7); tower((13, 14, 0), 15, "#f0c3a2", seed=8); tower((-15, 16, 0), 18, "#f3d06b", seed=9)
for i, (x, y, z, s) in enumerate([(-9, 40, 17, 2.6), (6, 42, 26, 3.2), (17, 40, 12, 2.4), (-2, 50, 32, 3), (5.6, 2.2, 17.5, .75), (3.2, 3, 26, .8)]): cloud((x, y, z), s, i)
grass(-2.6, -1.7, 1.9, 5, 5000, .1, 2); grass(1.7, 2.7, 1.9, 5, 5000, .1, 3)
P = dict(gary=(-2.45, .3), dad=(-1.4, .2), kid=(-.35, -.25), mom=(.5, .25), sis=(1.25, -.2), mayor=(2.2, .4)); G = {}
for i, (k, (x, y)) in enumerate(P.items()):
    g = cast(k); G[k] = g; s = 1 if x < 0 else -1
    g.set(pos=[(0, (x, y-1.3, .03))], turn=[(0, 10*s)], hl=[(0, (-.38, -.2, .8 if k != 'kid' else 1.25))], hr=[(0, (.4, -.2, .8 if k != 'gary' else 1.2))], head=[(0, (2, -3*s, 5*s))], eye=[(0, .88)], brow=[(0, (.3, -4) if k != 'gary' else (.1, 10))], mouth=[(0, (1.15, .7) if k in ('kid', 'sis') else (1, 0))], fl=[(0, (-.16, -.03, .075))], fr=[(0, (.17, .05, .075))]); g.bake(0, 1)
area((-3.5, -6.5, 3.4), (0, -1, 1.2), 260, 2.6, "#ffe6c4"); area((4, 1.6, 3.4), (0, -1, 1.3), 260, 1.4, "#ffb070")
cam(0, 3, [(0, (0, -8.6, 1.35))], [(0, (0, -1, 1.15))], 39, [(0, (0, -1.3, 1.2))], 3.2)
cam(4, 8, [(4, (-3.0, -8.6, .55))], [(4, (1.6, 3, 5.6))], 24, None)
