# ts3_yuz.py: yeni karakter tasarımı (sade yüz + yeni saç). restyle(g, stil)
def h_shag(g, streak=None):
    """yana taranmış iri tutamlar, sade siluet"""
    cap(g, .24, .36); m = g.hm; H = g.head; n = g.n; m2 = hairmat(streak) if streak else m
    for i, (x, d, L, w) in enumerate(((.21, (-.7, -.36, -.42), .25, .115), (.08, (-.78, -.36, -.36), .26, .12), (-.05, (-.75, -.36, -.42), .24, .115), (-.17, (-.5, -.3, -.7), .2, .1), (.2, (.6, -.3, -.6), .17, .09))): lock(n+"_lk", (x, -.19, .57), d, L, w, m2 if i == 1 else m, H, (0, -.02, -.045))
    for s in (-1, 1):
        for y, L in ((-.13, .21), (.03, .25), (.18, .26)): lock(n+"_lk", (s*.26, y, .5), (s*.2, -.05, -.95), L, .11, m, H, (s*.06, 0, -.04), side=(0, 1, 0))
    for x, y, d, L in ((-.14, -.06, (-.75, -.25, .42), .27), (.12, -.08, (.7, -.3, .4), .26), (0, -.02, (-.25, -.4, .75), .25), (-.16, .12, (-.7, .3, .4), .27), (.16, .12, (.7, .3, .38), .27), (.02, .14, (.3, .35, .7), .24)): lock(n+"_lk", (x, y, .53), d, L, .14, m, H, (x*.3, 0, -.1))
    for x in (-.18, 0, .18): lock(n+"_lk", (x, .26, .38), (x*.5, .5, -.8), .28, .14, m, H, (0, .0, -.05))
def h_block(g):
    """oyuncak saç: az ve iri, yuvarlatılmış parçalar"""
    m = mat(g.hair, .45, coat=.25); H = g.head; n = g.n; rbox(n+"_cap", (.63, .56, .26), m, H, (0, .03, .46), .11, 6); rbox(n+"_capb", (.61, .22, .42), m, H, (0, .2, .33), .09, 5)
    for x, z, a, w, h in ((-.17, .505, 24, .3, .13), (.09, .5, 14, .34, .14)): rbox(n+"_lk", (w, .13, h), m, H, (x, -.25, z), .05, 5).rotation_euler = (R(-8), R(a), 0)
    for s in (-1, 1): rbox(n+"_lk", (.09, .24, .2), m, H, (s*.29, .02, .37), .04, 5)
    for x, y, z, a, w, h in ((-.1, .05, .6, -8, .42, .13), (.12, .02, .635, -14, .4, .15), (.27, .06, .6, -30, .2, .13)): rbox(n+"_lk", (w, .42, h), m, H, (x, y, z), .06, 5).rotation_euler = (R(6), R(a), 0)
def restyle(g, st, brow="#0a3a38"):
    H = g.head; n = g.n; bk = mat("#0d0b10", .25, coat=.6); hl = mat("#ffffff", .3, emit=1.2); wt = mat("#ffffff", .4)
    for q in list(g.mo.children): bpy.data.objects.remove(q)     # D biçimli gülen ağız
    sm = lambda w, h, z0=0: [(w*math.cos(math.pi+math.pi*k/16), z0+h*math.sin(math.pi+math.pi*k/16)) for k in range(17)]
    flat(n+"_mi", sm(.07, .075, .03), mat("#4b111b", .7), g.mo, (0, 0, 0), .01); flat(n+"_tn", sm(.036, .022, -.02), mat("#e7606a", .6), g.mo, (0, -.004, 0), .008); g.teeth = flat(n+"_te", [(-.058, .012), (.058, .012), (.064, .028), (-.064, .028)], mat("#ffffff", .4), g.mo, (0, -.005, 0), .008)
    for i, (E, P, l, B, x) in enumerate(list(g.eyes)):
        E.location.z = .245
        for o in list(E.children)+list(P.children):
            if o is not P: bpy.data.objects.remove(o)
        for o in list(B.children): bpy.data.objects.remove(o)
        if st in 'AB':       # koyu oval göz + tek ışık
            flat(n+"_ei", oval(.036, .062, p=2.1), bk, P, (0, 0, 0), .012); flat(n+"_eg", oval(.012, .016, p=2), hl, P, (.011, -.011, .028), .006)
            tube(n+"_br", [(-.05, 0, -.004), (0, -.004, .008), (.05, 0, -.004)], .0095, mat(brow, .6), B, (0, -.045, -.03))
        elif st == 'C':      # beyazı olan, yarım kapaklı havalı bakış
            flat(n+"_ew", oval(.056, .064, p=2.4), wt, E, (0, 0, 0), .01); flat(n+"_ei", oval(.032, .049, p=2.1), bk, P, (0, -.004, .002), .01); flat(n+"_eg", oval(.009, .012, p=2), hl, P, (.01, -.013, .018), .005); tube(n+"_ul", [(-.062, -.01, .047), (0, -.016, .07), (.062, -.01, .047)], .008, bk, E)
            tube(n+"_br", [(-.06, 0, -.004), (0, -.004, .006), (.06, 0, -.004)], .0125, mat(brow, .6), B, (0, -.045, -.045))
        else:                # nokta göz
            flat(n+"_ei", oval(.034, .04, p=2), bk, P, (0, 0, 0), .014); flat(n+"_eg", oval(.011, .011, p=2), hl, P, (.01, -.012, .014), .006); rbox(n+"_br", (.1, .02, .024), mat(brow, .6), B, (0, -.02, -.045), .009)
    for o in list(H.children):
        if o.name.split('.')[0] == n+"_ck" and st != 'D': o.scale = (.8, 1, .8); o.location.z -= .01
    if st == 'B':
        H.scale = (1.3,)*3; g.tor["chibi"] = 1
        for o in list(g.tor.children):
            if o is not H: o.scale = (o.scale[0]*.88, o.scale[1]*.94, o.scale[2]*.95)
    if st == 'D': H.scale = (1.14,)*3
    return g
