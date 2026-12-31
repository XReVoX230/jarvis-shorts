# ts3_ekip.py: parmaklı el, kelimeye göre ağız, ince pantolon, LOSE kartı, kağıt taç
def elpar(g, i, poz='tut', ten=None, eldiven=None):
    """i: 0 sol, 1 sağ. poz: tut / acik / yumruk. kutu eli avuç + 4 parmak + baş parmağa çevirir"""
    u_, l_, h_, x = g.ar[i]; n = g.n+"_cl"
    for o in list(h_.children):
        if o.name.split('.')[0] == g.n+"_hd" or (eldiven and o.name.split('.')[0] == n and o.dimensions.x < .2): bpy.data.objects.remove(o)
    m = mat(eldiven or ten or "#ffdcc6", .62, bump=.04); rbox(n, (.165, .098, .14), m, h_, (0, 0, -.015), .038, 5)
    a = {'tut': (38, 58), 'acik': (4, 8), 'yumruk': (82, 88)}[poz]
    for k in range(4):
        sp = (k-1.5)*(5 if poz == 'acik' else 1.5); L = (.058, .066, .064, .052)[k]; f1 = empty(n+"f", h_, ((k-1.5)*.0415, -.005, .05), (R(a[0]), R(sp), 0)); capsule(n, .0225, .0225, L, m, f1, (0, 0, .004)); f2 = empty(n+"f", f1, (0, 0, L+.004), (R(a[1]), 0, 0)); capsule(n, .0205, .0195, L*.8, m, f2, (0, 0, 0))
    t1 = empty(n+"f", h_, (-x/abs(x)*.078, -.02, -.02), (R(18), R(-x/abs(x)*(42 if poz != 'yumruk' else 10)), 0)); capsule(n, .026, .024, .058, m, t1, (0, 0, 0)); t2 = empty(n+"f", t1, (0, 0, .06), (R(20), R(x/abs(x)*24), 0)); capsule(n, .023, .021, .042, m, t2, (0, 0, 0))
def konus2(W, t0, son, dinlen="notr", vurgu=()):
    """W: [{'w','s','e'}] sn. sesli harfe göre ağız; m/b/p'de kapanır. t0: kare"""
    SES = dict(a="bagir", o="saskin", u="saskin", e="kon2", i="dis", y="dis", w="saskin"); K = []
    for q in W:
        s = [c for c in q['w'].lower() if c.isalpha()]; g_ = []
        if len(s) > 2 and s[-1] == 'e' and s[-2] not in 'aeiou': s = s[:-1]
        for c in s:
            v = SES.get(c) or ("notr" if c in "mbp" else "dis" if c in "sz" else "kon1" if c in "lrntdhkgcj" else "kon2")
            if v == "bagir" and q['w'].strip('.,!?') not in vurgu: v = "kon1"
            if not g_ or g_[-1] != v: g_.append(v)
        d = (q['e']-q['s'])*30; mx = max(1, int(d/2)); 
        if len(g_) > mx: ses = [v for v in g_ if v != "kon1"] or g_; g_ = ses[:mx]
        for k, v in enumerate(g_): K.append((round(t0+q['s']*30+d*k/len(g_))-1, v))
        K.append((round(t0+q['e']*30), "notr" if q['w'][-1] in ".,!?" else "kon2"))
    K.append((son, dinlen)); D = {}
    for f, v in K:
        if D and f-max(D) < 2 and max(D) != f: continue
        D[f] = v
    D.setdefault(son, dinlen); return [(F0, dinlen)]+sorted(D.items()) if min(D) > F0 else sorted(D.items())
def pantol(g, col="#241f3a", biye="#ffc04a"):
    m = cloth(col); n = g.n+"_cl"; b = mat(biye, .35, metal=.7, emit=.08)
    for u, l, f, x in g.lg:
        s = x/abs(x); rbox(n, (.008, .035, .3), b, u, (s*.128, 0, .16), .003); rbox(n, (.008, .035, .24), b, l, (s*.126, 0, .13), .003)
def kaybet(s=1, yazi="LOSE", loc=(0, 0, 0), rot=(0, 0, 0), par=None):
    c = empty("cd", par, loc, rot); c.scale = (s,)*3; rbox("k1", (.62, .035, .9), mat("#c9a24a", .3, metal=.8, coat=.5), c, (0, 0, 0), .05); rbox("k2", (.545, .02, .825), mat("#f6efe0", .7), c, (0, -.013, 0), .035); [rbox("k3", (.46, .004, .012), mat("#2b2350", .7), c, (0, -.0245, z), .002) for z in (-.33, .33)]
    text3("k4", yazi, .215, mat("#c8202f", .55, emit=.25), c, (0, -.026, -.005), ext=.008, bev=.002); rbox("k5", (.545, .02, .825), mat("#3b2478", .5, coat=.3), c, (0, .013, 0), .035); q = bolt("k6", .42, mat("#ffc04a", .35, metal=.5, emit=.2), c, (0, .03, 0)); rbox("k7", (.48, .004, .012), mat("#ffc04a", .4, metal=.6), c, (0, .0245, .34), .002); rbox("k7", (.48, .004, .012), mat("#ffc04a", .4, metal=.6), c, (0, .0245, -.34), .002); return c
def tac(par, r=.235, h=.17, col="#ffcf3f"):
    N = 60; vs = []; fs = []
    for i in range(N):
        a = 2*math.pi*i/N; k = abs((i/N*7) % 1-.5)*2; vs += [(r*math.cos(a), r*.95*math.sin(a), 0), (r*1.07*math.cos(a), r*1.02*math.sin(a), h*(.45+.55*k))]
    for i in range(N): j = (i+1) % N; fs.append((2*i, 2*j, 2*j+1, 2*i+1))
    o = obj("tac", vs, fs, mat(col, .75, bump=.2), par, smooth=False); q = o.modifiers.new("s", 'SOLIDIFY'); q.thickness = .008; return o
