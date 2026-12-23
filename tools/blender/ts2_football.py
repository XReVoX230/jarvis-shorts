# Ortak futbol parçaları: kale, seyirci, tribün. ts2_plus.py'den sonra exec et.
def merge_kids(g):
    """g'nin bütün çocuk mesh'lerini tek nesnede birleştir (hız)."""
    bpy.context.view_layer.update(); L = []; st = list(g.children)
    while st:
        o = st.pop(); st += list(o.children)
        if o.type == 'MESH': L.append(o)
    if len(L) < 2: return
    for o in L: m = o.matrix_world.copy(); o.parent = None; o.matrix_world = m
    bpy.context.view_layer.update()
    with bpy.context.temp_override(active_object=L[0], object=L[0], selected_objects=L, selected_editable_objects=L): bpy.ops.object.join()
    o = L[0]; m = o.matrix_world.copy(); o.parent = g; o.matrix_parent_inverse = g.matrix_world.inverted(); o.matrix_world = m
def goal(name, X, y, w=1.9, h=1.75):
    for i in range(13): S(f"{name}nv{i}", [(-w + i * w / 6, 0), (-w + i * w / 6, h)], 0.012, (0.86, 0.88, 0.9), (X, y + 0.35, 0))
    for i in range(7): S(f"{name}nh{i}", [(-w, i * h / 6), (w, i * h / 6)], 0.012, (0.86, 0.88, 0.9), (X, y + 0.35, 0))
    for k in (-1, 1): S(f"{name}p{k}", [(0, 0), (0, h)], 0.085, (0.99, 0.99, 0.99), (X + k * w, y, 0))
    S(f"{name}bar", [(-w - .04, h), (w + .04, h)], 0.085, (0.99, 0.99, 0.99), (X, y, 0))
def crowd(name, X, y, x0, x1, rows, z0, seed, dz=0.42, cols=None):
    r = random.Random(seed); cols = cols or [(0.36, 0.32, 0.3), (0.5, 0.42, 0.34), (0.25, 0.3, 0.4), (0.8, 0.2, 0.2), (0.2, 0.35, 0.75), (0.6, 0.58, 0.52)]
    for row in range(rows):
        g = EM(f"{name}{row}", (X, y + row * 0.25, z0 + row * dz))
        for k in range(int((x1 - x0) / 0.4)):
            x = x0 + k * 0.4 + r.uniform(-0.06, 0.06) + (0.2 if row % 2 else 0)
            C(f"{name}{row}_b{k}", 0.18, r.choice(cols), (x, 0, 0), 1, 0.8, 0.02, g); C(f"{name}{row}_h{k}", 0.115, r.choice(SKINS[:2]), (x, -0.01, 0.2), 1, 1, 0.02, g)
            if r.random() < 0.6: C(f"{name}{row}_c{k}", 0.12, (0.3, 0.27, 0.24), (x + 0.02, -0.02, 0.29), 1.15, 0.45, 0.015, g)
        merge_kids(g)
        _wave_mod(g, "location", 2, 0.08, 14 + row, row * 1.3); _wave_mod(g, "location", 0, 0.05, 29 + row, row)
def stand(pfx, X, empty=False, sky=(0.62, 0.74, 0.86)):
    R(pfx + "sky", 80, 34, sky, (X, 18, 9)); R(pfx + "st", 44, 6.4, (0.34, 0.3, 0.32), (X, 8.6, 2.6), 0.02)
    for k in range(8): R(f"{pfx}step{k}", 44, 0.07, (0.46, 0.41, 0.42), (X, 8.4 - k * 0.01, 0.75 + k * 0.42), 0)
    R(pfx + "rf", 44, 0.7, (0.24, 0.32, 0.34), (X, 7.6, 6.0), 0.03)
    for k in range(-6, 7): S(f"{pfx}pl{k}", [(0, 0), (0, 5.8)], 0.1, (0.24, 0.32, 0.34), (X + k * 3.4, 7.4, 0))
    R(pfx + "wall", 44, 0.8, (0.86, 0.82, 0.74), (X, 6.9, 0.4), 0.03)
    if not empty: crowd(pfx + "cr", X, 7.0, -14, 14, 7, 0.95, 3)
G1, G2_ = (0.36, 0.62, 0.34), (0.31, 0.55, 0.3)


def make_ball(name, loc, s=1.0, parent=None, onhand=False, rgb=(0.98, 0.98, 0.98), patch=(0.12, 0.12, 0.16)):
    """Beş köşeli yamalı futbol topu."""
    g = EM(name, loc, parent); g.scale = (s,) * 3; b = C(name + "_b", 0.17, rgb, (0, 0, 0), 1, 1, 0.025, g); reshade(b, rgb, 0.72)
    P5 = lambda r, a0=90: [(r * math.cos(math.radians(a0 + k * 72)), r * math.sin(math.radians(a0 + k * 72))) for k in range(5)]
    PL(name + "_p", P5(0.062), patch, (0, -0.012, 0), 0, g)
    for k in range(5):
        a = math.radians(90 + k * 72); ca, sa = math.cos(a), math.sin(a)
        S(f"{name}_l{k}", [(0.06 * ca, 0.06 * sa), (0.115 * ca, 0.115 * sa)], 0.012, patch, (0, -0.012, 0), g)
        PL(f"{name}_q{k}", [(0.112 * math.cos(a - .28), 0.112 * math.sin(a - .28)), (0.112 * math.cos(a + .28), 0.112 * math.sin(a + .28)), (0.166 * math.cos(a + .2), 0.166 * math.sin(a + .2)), (0.17 * ca, 0.17 * sa), (0.166 * math.cos(a - .2), 0.166 * math.sin(a - .2))], patch, (0, -0.011, 0), 0, g)
    return g

def palm(n, X, y, s=1.0, lean=0.4):
    g = EM(n, (X, y, 0)); g.scale = (s,) * 3; S(n + "_t", [(0, 0), (lean * .3, 1.6), (lean, 3.2)], 0.17, (0.62, 0.45, 0.28), (0, 0, 0), g); h = EM(n + "_h", (lean, -0.02, 3.2), g)
    for k in range(7): a = math.radians(-20 + k * 37); PL(f"{n}_l{k}", [(0, 0), (0.6 * math.cos(a), 0.6 * math.sin(a) + .18), (1.35 * math.cos(a), 1.2 * math.sin(a) - .12), (0.6 * math.cos(a), 0.6 * math.sin(a) - .1)], (0.2, 0.62 + .04 * (k % 2), 0.32), (0, -k * .004, 0), 0.03, h)
    _wave_mod(h, "rotation_euler", 1, 0.08, 34, X); return g
