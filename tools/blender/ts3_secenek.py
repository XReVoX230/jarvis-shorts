B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py"): exec(open(B+q, encoding="utf-8").read())
sc = reset(8); random.seed(4); lights(); yard(8)
GS = {}
for k in "ABCD":
    g = variant(k, "G"+k); GS[k] = g
    g.set(hl=[(0, (-.4, -.22, .84))], hr=[(0, (.46, -.22, 1.22))], head=[(0, (2, -5, 9))], lean=[(0, (0, 3, 6))], eye=[(0, .9)], brow=[(0, (.35, -5))], mouth=[(0, (1.15, .75))], gaze=[(0, (-.25, .05))], turn=[(0, 8)], fl=[(0, (-.16, -.03, .075))], fr=[(0, (.17, .05, .075))]); g.bake(0, 1)
area((-2.2, -2.8, 3.0), (0, 0, 1.4), 70, 2.2, "#fff2df")
cam(0, 8, [(0, (-.15, -4.3, 1.45))], [(0, (.02, 0, 1.13))], 50, [(0, (0, -.3, 1.5))], 2.4)
