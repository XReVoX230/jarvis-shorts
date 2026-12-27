B = r"C:\Users\burak\Desktop\Claude\ts2" + "\\"
for q in ("ts3_kit.py", "ts3_parts.py", "ts3_karakter.py"): exec(open(B+q, encoding="utf-8").read())
sc = reset(8); random.seed(4); lights(sun=(66, 0, 140), power=7, sky="#3a4f9a", warm="#ffb070", fill=.7); yard(8)
wn = bpy.context.scene.world.node_tree
for n in wn.nodes:
    if n.type == 'VALTORGB': n.color_ramp.elements[0].color = hexc("#ffc08a"); n.color_ramp.elements[1].color = hexc("#4a7fd0"); n.color_ramp.elements[1].position = .5
GS = {"5": blok("K5"), "6": blok("K6", skin="#c98a5e", hair="#2c1a12", pants="#3a3f55", style="curl")}
for g in GS.values(): g.set(hl=[(0, (-.42, -.22, .84))], hr=[(0, (.48, -.22, 1.24))], head=[(0, (2, -4, 7))], lean=[(0, (0, 3, 5))], eye=[(0, .88)], brow=[(0, (.3, -5))], mouth=[(0, (1.1, .7))], gaze=[(0, (-.2, .05))], turn=[(0, 6)], fl=[(0, (-.16, -.03, .075))], fr=[(0, (.17, .05, .075))]); g.bake(0, 1)
area((-2.0, -2.8, 2.2), (0, 0, 1.4), 170, 1.6, "#ffd9b0"); area((2.6, -1.0, 2.2), (0, 0, 1.4), 80, 1.0, "#6f8cff"); area((1.6, 2.2, 2.8), (0, 0, 1.5), 260, .8, "#ff8a3d")
cam(0, 8, [(0, (-.15, -4.1, 1.2))], [(0, (.02, 0, 1.13))], 50, [(0, (0, -.3, 1.5))], 2.0)
