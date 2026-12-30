# ts3_giyim.py: detaylı kıyafetler
def _t(g, s, m, loc, r=.02, rot=None, par=None): o = rbox(g.n+"_cl", s, m, par or g.tor, loc, r); (rot and setattr(o, 'rotation_euler', [R(a) for a in rot])); return o
def bomber(g, main="#1d2136", rib="#0f1220", trim="#12c9b8", patch=True, long=.6):
    m = cloth(main); rb = mat(rib, .9, bump=.5); z = mat("#d5dae2", .25, metal=.9); tr = mat(trim, .6, bump=.2)
    _t(g, (.6, .12, long), m, (0, .12, .63-long/2), .045)
    for s in (-1, 1):
        _t(g, (.09, .35, long), m, (s*.262, 0, .63-long/2), .035); _t(g, (.2, .075, long), m, (s*.205, -.155, .63-long/2), .03); _t(g, (.014, .02, long-.02), z, (s*.106, -.196, .63-long/2), .004)
        _t(g, (.2, .085, .075), rb, (s*.205, -.155, .65-long), .02); _t(g, (.1, .36, .075), rb, (s*.262, 0, .65-long), .02); _t(g, (.09, .016, .1), mat(rib, .9), (s*.215, -.196, .2), .01, (0, s*18, 0)); _t(g, (.095, .02, .018), tr, (s*.213, -.2, .25), .004, (0, s*18, 0))
    _t(g, (.6, .13, .075), rb, (0, .12, .65-long), .02)
    _t(g, (.44, .07, .1), rb, (0, .13, .655), .03); [_t(g, (.07, .26, .1), rb, (s*.19, .0, .65), .025, (0, s*8, 0)) for s in (-1, 1)]
    if patch: _t(g, (.09, .012, .09), tr, (.21, -.199, .45), .02)
    for u, l, h, x in g.ar:
        for q in (.1, .145): rbox(g.n+"_cl", (.213, .213, .022), tr, u, (0, 0, q), .006)
        rbox(g.n+"_cl", (.222, .222, .07), rb, h, (0, 0, -.085), .02)
def hood(g, col=None, up=False):
    m = cloth(col or YE); t = g.tor
    if not up:
        tube(g.n+"_cl", [(.19*math.sin(a), -.03-.16*math.cos(a), .64+.05*(1-math.cos(a))) for a in [2*math.pi*i/16 for i in range(16)]], .058, m, t, cyc=True); ball(g.n+"_cl", (.23, .13, .17), m, t, (0, .2, .57), 24); ball(g.n+"_cl", (.15, .05, .1), mat("#7a5a08", .9), t, (0, .17, .69), 18)
def strings(g, col="#ffffff", z=.42): [(capsule(g.n+"_cl", .011, .011, .17, mat(col, .6), g.tor, (x, -.168, z)), capsule(g.n+"_cl", .014, .014, .03, mat("#d5dae2", .3, metal=.8), g.tor, (x, -.17, z-.03))) for x in (-.055, .055)]
def cargo(g, col="#3a3f33", strap="#12c9b8"):
    m = cloth(col); d = mat(col, .9, bump=.4); bt = mat("#d5dae2", .3, metal=.8)
    _t(g, (.52, .3, .05), mat("#14151c", .5), (0, 0, .06), .012); _t(g, (.07, .02, .055), bt, (0, -.155, .06), .008)
    for u, l, f, x in g.lg:
        for s in (-1, 1): rbox(g.n+"_cl", (.045, .17, .18), m, u, (s*.125, 0, .24), .018); rbox(g.n+"_cl", (.052, .185, .055), d, u, (s*.127, 0, .165), .014); ball(g.n+"_cl", .012, bt, u, (s*.156, 0, .175), 8)
        rbox(g.n+"_cl", (.247, .262, .03), mat("#14151c", .7), l, (0, 0, .06), .008); rbox(g.n+"_cl", (.262, .275, .06), d, l, (0, 0, .235), .022); rbox(g.n+"_cl", (.25, .265, .022), mat(strap, .6), u, (0, 0, .07), .006)
def sneak(g, up="#f4f4f8", acc="#12c9b8", sole="#ffffff"):
    a = mat(up, .4, coat=.3); c = mat(acc, .45, coat=.3); so = mat(sole, .6); dk = mat("#14151c", .7)
    for u, l, f, x in g.lg:
        for o in list(f.children): bpy.data.objects.remove(o)
        n = g.n+"_cl"; rbox(n, (.275, .4, .06), so, f, (0, -.045, -.045), .026); rbox(n, (.279, .404, .016), c, f, (0, -.045, -.035), .007); rbox(n, (.245, .3, .1), a, f, (0, -.015, .03), .04); rbox(n, (.24, .13, .075), c, f, (0, -.165, .012), .036); rbox(n, (.235, .15, .12), a, f, (0, .06, .09), .035); rbox(n, (.12, .13, .04), dk, f, (0, -.06, .1), .015, 3).rotation_euler = (R(28), 0, 0)
        for i in range(3): rbox(n, (.135, .022, .016), so, f, (0, -.115+.038*i, .092+.018*i), .006)
        [rbox(n, (.01, .13, .03), c, f, (s*.123, .0, .04), .004).__setattr__('rotation_euler', (R(35), 0, 0)) for s in (-1, 1)]; rbox(n, (.1, .016, .07), c, f, (0, .138, .09), .006)
def coat(g, main="#241d52", trim="#12c9b8", L=1.0):
    bomber(g, main, main, trim, False, .62); m = cloth(main); tr = mat(trim, .5, emit=.25)
    for s in (-1, 1): _t(g, (.27, .05, L-.55), m, (s*.17, .165, -.17), .02, (10, 0, s*4)); _t(g, (.05, .3, L-.55), m, (s*.292, .03, -.17), .02, (0, -s*7, 0)); _t(g, (.02, .02, .62), tr, (s*.115, -.2, .33), .006); _t(g, (.13, .06, .2), m, (s*.17, -.15, .69), .025, (12, -s*22, 0)); _t(g, (.055, .31, .018), tr, (s*.318, .03, -.375), .005, (0, -s*7, 0))
def scarf(g, col="#e2452f"):
    m = cloth(col); tube(g.n+"_cl", [(.2*math.sin(a), -.01-.17*math.cos(a), .66+.02*math.sin(2*a)) for a in [2*math.pi*i/14 for i in range(14)]], .072, m, g.tor, cyc=True); prism(g.n+"_cl", [(0, 0), (.11, -.02), (.26, -.33), (.33, -.62), (.2, -.66), (.12, -.36)], .035, m, g.tor, (.08, .2, .68), (R(62), 0, R(12)), .012)
def phones(g, col="#14151c", acc="#12c9b8"):
    m = mat(col, .3, coat=.6); tube(g.n+"_cl", [(.23*math.cos(a), -.05+.2*math.sin(a), .67) for a in [math.pi*i/10 for i in range(11)]], .022, m, g.tor)
    for s in (-1, 1): loft(g.n+"_cl", [(-.03, .075, .075), (.03, .08, .08)], m, g.tor, (s*.2, -.1, .63), axis='y'); loft(g.n+"_cl", [(-.036, .045, .045), (-.03, .045, .045)], mat(acc, .3, emit=1.2), g.tor, (s*.2, -.1, .63), axis='y')
def gloves(g, col="#14151c"):
    for u, l, h, x in g.ar: rbox(g.n+"_cl", (.195, .195, .1), mat(col, .7, bump=.3), h, (0, 0, -.025), .03)
