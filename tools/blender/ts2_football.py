# Ortak futbol parçaları: kale, seyirci, tribün. ts2_plus.py'den sonra exec et.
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
        _wave_mod(g, "location", 2, 0.08, 14 + row, row * 1.3); _wave_mod(g, "location", 0, 0.05, 29 + row, row)
def stand(pfx, X, empty=False, sky=(0.62, 0.74, 0.86)):
    R(pfx + "sky", 80, 34, sky, (X, 18, 9)); R(pfx + "st", 44, 6.4, (0.34, 0.3, 0.32), (X, 8.6, 2.6), 0.02)
    for k in range(8): R(f"{pfx}step{k}", 44, 0.07, (0.46, 0.41, 0.42), (X, 8.4 - k * 0.01, 0.75 + k * 0.42), 0)
    R(pfx + "rf", 44, 0.7, (0.24, 0.32, 0.34), (X, 7.6, 6.0), 0.03)
    for k in range(-6, 7): S(f"{pfx}pl{k}", [(0, 0), (0, 5.8)], 0.1, (0.24, 0.32, 0.34), (X + k * 3.4, 7.4, 0))
    R(pfx + "wall", 44, 0.8, (0.86, 0.82, 0.74), (X, 6.9, 0.4), 0.03)
    if not empty: crowd(pfx + "cr", X, 7.0, -14, 14, 7, 0.95, 3)
G1, G2_ = (0.36, 0.62, 0.34), (0.31, 0.55, 0.3)

