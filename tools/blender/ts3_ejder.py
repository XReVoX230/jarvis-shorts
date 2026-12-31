# ts3_ejder.py: gerçekçi ejderha (tek tek pul, kemik, deri kanat) + hacimsel ateş/duman + kaya kopması
import numpy as np
from mathutils import Quaternion, Matrix as Mx
def _crom(P, n):
    P = np.asarray(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); m = len(P)-1; o = []
    for t in np.linspace(0, m-1e-6, n): i = int(t); f = t-i; a, b, c, d = Q[i:i+4]; o.append(.5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return np.array(o)
def _nr(v): return v/np.maximum(1e-9, np.linalg.norm(v, axis=-1, keepdims=True))
class Sup:
    """omurga boyunca süpürme yüzeyi. C: [x,y,z,rx,rz]"""
    def __init__(s, ctrl, n=120, ref=(1, 0, 0), p=2.0):
        A = _crom(ctrl, n); s.C = A[:, :3]; s.rx = np.maximum(.004, A[:, 3]); s.rz = np.maximum(.004, A[:, 4]); s.T = _nr(np.gradient(s.C, axis=0)); X = np.tile(np.array(ref, float), (n, 1)); s.S = _nr(X-(X*s.T).sum(1, keepdims=True)*s.T); s.N = np.cross(s.T, s.S); s.n = n; s.p = p; s.L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(s.C, axis=0), axis=1))])
    def at(s, l):
        i = np.interp(l, s.L, np.arange(s.n)); g = lambda a: np.stack([np.interp(i, np.arange(s.n), a[:, k]) for k in range(3)], -1) if a.ndim == 2 else np.interp(i, np.arange(s.n), a); return g(s.C), g(s.T), g(s.S), g(s.N), g(s.rx), g(s.rz), i/(s.n-1)
    def pt(s, l, a):
        C, T, S, N, rx, rz, u = s.at(l); c, q = np.cos(a), np.sin(a); e = 2/s.p; ce, se = np.sign(c)*np.abs(c)**e, np.sign(q)*np.abs(q)**e; P = C+S*(rx*ce)[..., None]+N*(rz*se)[..., None]; O = _nr(S*(c/rx)[..., None]+N*(q/rz)[..., None]); return P, O, T, _nr(np.cross(T, O)), u
class Ag:    # ağ biriktirici: köşe, yüz, renk, ağırlık
    def __init__(s): s.v = []; s.f = []; s.c = []; s.w = []; s.n = 0
    def ek(s, v, f, c, w): v = np.asarray(v, float); s.v.append(v); s.f += [tuple(int(q)+s.n for q in x) for x in f]; s.c.append(np.broadcast_to(np.asarray(c, float), (len(v), 3))); s.w.append(w if isinstance(w, dict) else dict(w)); s.wn = 0; s.n += len(v)
def _agyap(name, g, m, arm, smooth=True):
    V_ = np.vstack(g.v); me = bpy.data.meshes.new(uq(name)); me.from_pydata(V_.tolist(), [], g.f); me.update(); me.polygons.foreach_set("use_smooth", [smooth]*len(me.polygons)); me.materials.append(m); a = me.attributes.new("renk", 'FLOAT_COLOR', 'POINT'); C = np.ones((len(V_), 4)); C[:, :3] = np.vstack(g.c); a.data.foreach_set("color", C.ravel())
    o = bpy.data.objects.new(uq(name), me); sc.collection.objects.link(o); G = {}; b = 0
    for v, w in zip(g.v, g.w):
        for k, x in w.items():
            x = np.broadcast_to(np.asarray(x, float), (len(v),)); q = np.round(x*24).astype(int)
            for z in np.unique(q):
                if z > 0: G.setdefault(k, {}).setdefault(int(z), []).append(np.nonzero(q == z)[0]+b)
        b += len(v)
    for k, D in G.items():
        vg = o.vertex_groups.new(name=k)
        for z, L in D.items(): vg.add(np.concatenate(L).tolist(), z/24, 'REPLACE')
    o.parent = arm; x = o.modifiers.new("a", 'ARMATURE'); x.object = arm; return o
def _renk(h): c = hexc(h); return np.array(c[:3])
def _pmat(kind):
    m = bpy.data.materials.new("ej_"+kind); m.use_nodes = True; nt = m.node_tree; N = lambda t: nt.nodes.new("ShaderNode"+t); L = nt.links.new; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); at = N("Attribute"); at.attribute_name = "renk"; tc = N("TexCoord"); nz = N("TexNoise"); L(tc.outputs["Object"], nz.inputs["Vector"]); nz.inputs["Scale"].default_value = dict(pul=26, deri=40, boynuz=60, zar=7)[kind]; nz.inputs["Detail"].default_value = 5
    mr = N("MapRange"); L(nz.outputs[0], mr.inputs[0]); mr.inputs[1].default_value = .3; mr.inputs[2].default_value = .7; mr.inputs[3].default_value = .62; mr.inputs[4].default_value = 1.25; mx = N("VectorMath"); mx.operation = 'SCALE'; L(at.outputs["Color"], mx.inputs[0]); L(mr.outputs[0], mx.inputs["Scale"]); L(mx.outputs[0], b.inputs["Base Color"]); bp = N("Bump"); bp.inputs["Strength"].default_value = dict(pul=.35, deri=.8, boynuz=.6, zar=.7)[kind]; bp.inputs["Distance"].default_value = .02; L(nz.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = dict(pul=.34, deri=.6, boynuz=.4, zar=.55)[kind]; b.inputs["Coat Weight"].default_value = dict(pul=.35, deri=0, boynuz=.3, zar=.05)[kind]; b.inputs["Coat Roughness"].default_value = .25
    if kind == 'zar':
        t = N("BsdfTranslucent"); s2 = N("VectorMath"); s2.operation = 'MULTIPLY'; L(mx.outputs[0], s2.inputs[0]); s2.inputs[1].default_value = (3.2, 1.9, 1.0); L(s2.outputs[0], t.inputs[0]); L(bp.outputs[0], t.inputs["Normal"]); q = N("MixShader"); q.inputs[0].default_value = .5; L(b.outputs[0], q.inputs[1]); L(t.outputs[0], q.inputs[2]); o = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); L(q.outputs[0], o.inputs[0])
    return m
class Ejder:
    def __init__(s, sc_=1.0, seed=3, tasma=True):
        rn = np.random.default_rng(seed); s.k = empty("EJ"); s.k.scale = (sc_,)*3; KO, KI, AL, KR = _renk("#14060a"), _renk("#6a0c0c"), _renk("#b5651a"), _renk("#a3906c")
        om = [(.5, 5.7, .55, .012, .012), (.62, 4.9, -.05, .07, .07), (.45, 3.9, -.5, .13, .14), (.1, 2.9, -.55, .21, .23), (0, 2.0, -.2, .33, .36), (0, 1.15, .1, .53, .56), (0, .25, .14, .54, .62), (0, -.6, .3, .62, .74), (0, -1.12, .72, .5, .56), (0, -1.32, 1.22, .37, .4), (0, -1.27, 1.74, .3, .33), (0, -1.33, 2.22, .26, .29), (0, -1.62, 2.6, .25, .27), (0, -2.05, 2.74, .25, .26)]
        S = s.S = Sup(om, 170); tot = S.L[-1]
        # kemikler (omurga oranı u)
        BN = [("ku5", 0, .08), ("ku4", .08, .17), ("ku3", .17, .26), ("ku2", .26, .35), ("govde", .35, .62), ("b1", .62, .71), ("b2", .71, .79), ("b3", .79, .86), ("b4", .86, .93), ("bas", .93, 1.0)]; ad = bpy.data.armatures.new(uq("ea")); arm = s.arm = bpy.data.objects.new(uq("ea"), ad); sc.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); E = ad.edit_bones
        def kem(n, a, b, par=None):
            e = E.new(n); e.head = V(a); e.tail = V(b); d = (V(b)-V(a)).normalized(); e.align_roll(V((1, 0, 0)).cross(d) if abs(d.x) < .95 else V((0, 0, 1))); e.parent = E[par] if par else None
        P = lambda u: S.at(np.array([u*tot]))[0][0]
        kem("govde", P(.35), P(.62))
        for i, n in enumerate(("ku2", "ku3", "ku4", "ku5")): q = next(x for x in BN if x[0] == n); kem(n, P(q[2]), P(q[1]), ("govde", "ku2", "ku3", "ku4")[i])
        for i, n in enumerate(("b1", "b2", "b3", "b4", "bas")): q = next(x for x in BN if x[0] == n); kem(n, P(q[1]), P(q[2]), ("govde", "b1", "b2", "b3", "b4")[i])
        kem("cene", (0, -2.3, 2.52), (0, -3.5, 2.36), "bas"); KA = {}
        for t, x in (("L", -1), ("R", 1)):
            om_, di, bi = (x*.42, -.55, .72), (x*1.55, -.1, 1.75), (x*2.95, -.75, 2.75); uc = [(x*5.6, -.1, 2.9), (x*5.35, 1.35, 1.15), (x*4.2, 2.2, -.1), (x*2.75, 2.5, -.55)]; KA[t] = (x, om_, di, bi, uc); kem("k"+t, om_, di, "govde"); kem("o"+t, di, bi, "k"+t); [kem("f%d%s" % (i, t), bi, u_, "o"+t) for i, u_ in enumerate(uc)]
        bpy.ops.object.mode_set(mode='OBJECT'); arm.parent = s.k
        cn = np.array([(a+b)/2 for _, a, b in BN]); cn[-1] = .965; nm = [n for n, _, _ in BN]
        def wu(u): u = np.asarray(u, float); i = np.clip(np.interp(u, cn, np.arange(len(cn))), 0, len(cn)-1); return {n: np.clip(1-np.abs(i-j), 0, 1) for j, n in enumerate(nm)}
        PU, DE, BO, ZA = Ag(), Ag(), Ag(), Ag()
        def govdele(sp, w, nr, ns, renk, kalin=1.0, uc=True):
            l = np.linspace(0, sp.L[-1], nr); a = np.linspace(0, 2*np.pi, ns, endpoint=False); LL, AA = np.meshgrid(l, a, indexing='ij'); p, o, *_r = sp.pt(LL.ravel(), AA.ravel()); u = _r[-1]; f = [(i*ns+j, i*ns+(j+1) % ns, (i+1)*ns+(j+1) % ns, (i+1)*ns+j) for i in range(nr-1) for j in range(ns)]+[tuple(range(ns))[::-1], tuple(range((nr-1)*ns, nr*ns))]; DE.ek(p, f, renk(u, AA.ravel()) if callable(renk) else renk, w(u) if callable(w) else w)
        def pulla(sp, w, k, mn, mx, renk, l0=0, l1=None, karin=0, boy=1.9, kab=.24):
            """gerçek pul: her biri 7 köşe, sırtı kabarık"""
            l = l0; l1 = l1 or sp.L[-1]; r_ = 0; Vs, Cs, Us = [], [], []
            while l < l1:
                _, _, _, _, rx, rz, u = sp.at(np.array([l])); r = float((rx[0]+rz[0])/2); st = min(mx, max(mn, k*r)); n = max(6, int(2*math.pi*r/(st*1.08))); a = 2*np.pi*(np.arange(n)+.5*(r_ % 2))/n+rn.uniform(-.03, .03, n)
                if karin: d = np.abs((a+np.pi/2+np.pi) % (2*np.pi)-np.pi); a = a[d > karin]
                if len(a):
                    p, o, T, B_, u_ = sp.pt(np.full(len(a), l)+rn.uniform(-.08, .08, len(a))*st, a); B_ = _nr(np.cross(o, T)); sz = rn.uniform(.88, 1.14, len(a))[:, None]; L_ = st*boy*sz; W_ = st*.6*sz; H_ = st*kab*sz; bk = -T; pt = lambda x, y, z: p+bk*(L_*x)+B_*(W_*y)+o*(H_*z)
                    Vs.append(np.stack([pt(-.1, 0, .15), pt(.12, -.9, .0), pt(.55, -.85, .25), pt(1.0, 0, .75), pt(.55, .85, .25), pt(.12, .9, .0), pt(.42, 0, 1.15)], 1)); c = renk(u_, a)*rn.uniform(.6, 1.35, (len(a), 1)); C = np.repeat(c[:, None], 7, 1); C[:, 3] *= 1.55; C[:, 6] *= 1.25; C[:, 0] *= .45; Cs.append(C); Us.append(np.repeat(u_[:, None], 7, 1))
                l += st; r_ += 1
            v = np.concatenate(Vs).reshape(-1, 3); m = len(v)//7; f = [(7*i+a_, 7*i+b_, 7*i+6) for i in range(m) for a_, b_ in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0))]; u = np.concatenate(Us).ravel(); PU.ek(v, f, np.concatenate(Cs).reshape(-1, 3), w(u) if callable(w) else w); return m
        def rk(u, a): d = np.clip((np.sin(a)+1)/2, 0, 1)[..., None]; return KI*(1-d)*.95+KO*d*1.5+AL*np.clip(.32-d, 0, 1)*1.4+KI*.12
        n0 = 0; govdele(S, wu, 150, 36, lambda u, a: rk(u, a)*.4); n0 += pulla(S, wu, .16, .032, .098, rk, .12, None, .62)
        # karın levhaları
        l = 1.0
        while l < tot-.1:
            _, _, _, _, rx, rz, u = S.at(np.array([l])); st = .2*float(rz[0])+.028; a = np.linspace(-np.pi/2-.72, -np.pi/2+.72, 13); p, o, T, _b, u_ = S.pt(np.full(13, l), a); q = np.concatenate([p+T*st*.65+o*.005, p-T*st*.25+o*st*.32, p-T*st*.72+o*st*.1]); DE.ek(q, [(i+13*j, i+1+13*j, i+14+13*j, i+13+13*j) for j in range(2) for i in range(12)], np.concatenate([np.tile(AL*.35, (13, 1)), np.tile(AL*1.15, (13, 1)), np.tile(AL*.5, (13, 1))])*rn.uniform(.8, 1.15), wu(np.tile(u_, 3))); l += st
        # sırt dikenleri
        def egri(ag, ctrl, w, nr=14, ns=9, renk=KR, halka=0, ref=(1, 0, 0)):
            sp = Sup(ctrl, 40, ref); l = np.linspace(0, sp.L[-1], nr); a = np.linspace(0, 2*np.pi, ns, endpoint=False); LL, AA = np.meshgrid(l, a, indexing='ij'); p, o, *_r = sp.pt(LL.ravel(), AA.ravel()); u = _r[-1]
            if halka: p = p+o*(np.abs(np.sin(u*halka*np.pi))[:, None]**.5*.09*np.interp(LL.ravel(), sp.L, sp.rx)[:, None])
            c = np.asarray(renk)*(.22+.95*u[:, None]**.8) if np.ndim(renk) == 1 else renk; f = [(i*ns+j, i*ns+(j+1) % ns, (i+1)*ns+(j+1) % ns, (i+1)*ns+j) for i in range(nr-1) for j in range(ns)]+[tuple(range((nr-1)*ns, nr*ns))]; ag.ek(p, f, c, w(np.full(len(p), 0)+u) if callable(w) else w); return sp
        for i, u in enumerate(np.linspace(.1, .955, 46)):
            C, T, S_, N_, rx, rz, _u = S.at(np.array([u*tot])); h = .13+.24*math.exp(-((u-.8)/.13)**2)+.16*math.exp(-((u-.52)/.12)**2); b = C[0]+N_[0]*rz[0]*.9; T, N_ = T[0], N_[0]; W1 = wu(np.array([u])); egri(BO, [(*b, .022+h*.1, h*.34), (*(b+N_*h*.55-T*h*.3), .016+h*.05, h*.2), (*(b+N_*h*1.0-T*h*.95), .003, .006)], {k: float(x[0]) for k, x in W1.items() if x[0] > .02}, 7, 7, KR*.75)
        # kuyruk ucu
        for x in (-1, 1): egri(BO, [(.5, 5.6, .5, .05, .05), (.5+x*.28, 5.75, .62, .06, .03), (.5+x*.34, 6.3, .95, .004, .004)], {"ku5": 1}, 8, 8, KR*.7)
        # bacaklar
        for x in (-1, 1):
            for on, Pn in ((1, [(x*.34, -.62, .18, .34, .36), (x*.68, -.42, -.12, .25, .28), (x*.86, -.2, -.5, .15, .17), (x*.8, -.5, -.88, .115, .12), (x*.76, -.8, -1.12, .13, .1), (x*.76, -1.0, -1.17, .12, .06)]), (0, [(x*.28, 1.05, .1, .42, .46), (x*.66, .75, -.1, .36, .4), (x*.88, .42, -.45, .23, .25), (x*.8, .85, -.8, .12, .13), (x*.77, .75, -1.1, .13, .1), (x*.77, .5, -1.17, .13, .06)])):
                sp = Sup(Pn, 60); w = {"govde": 1}; govdele(sp, w, 40, 20, lambda u, a: rk(u, a)*.4); pulla(sp, w, .2, .03, .085, rk, .1); fx, fy = Pn[-1][0], Pn[-1][1]
                for t in (-1.3, -.45, .45, 1.3): dx, dy = math.sin(t*.55), -math.cos(t*.55); A = [(fx+dx*.04, fy+dy*.02, -1.12, .06, .06), (fx+dx*.18, fy+dy*.2, -1.07, .058, .06), (fx+dx*.27, fy+dy*.34, -1.15, .05, .045)]; q = Sup(A, 20); govdele(q, w, 12, 10, KO*.8); pulla(q, w, .5, .022, .03, rk); egri(BO, [(fx+dx*.25, fy+dy*.31, -1.12, .045, .05), (fx+dx*.36, fy+dy*.46, -1.07, .034, .04), (fx+dx*.43, fy+dy*.58, -1.2, .004, .004)], w, 9, 8, KR*.55)
        # kafa
        Hw = {"bas": 1}; kf = Sup([(0, -1.98, 2.72, .24, .25), (0, -2.22, 2.79, .3, .27), (0, -2.5, 2.8, .315, .24), (0, -2.76, 2.74, .25, .19), (0, -3.02, 2.67, .19, .15), (0, -3.28, 2.62, .17, .13), (0, -3.5, 2.585, .15, .115), (0, -3.63, 2.56, .08, .07), (0, -3.66, 2.55, .01, .01)], 90, p=2.5); kr_ = lambda u, a: rk(u, a)*(1.05-.35*u[..., None]); govdele(kf, Hw, 60, 28, lambda u, a: kr_(u, a)*.5); pulla(kf, Hw, .15, .026, .046, kr_, .05, kf.L[-1]-.07, .7, 1.8, .3)
        Jw = {"cene": 1}; cn_ = Sup([(0, -2.2, 2.55, .24, .07), (0, -2.5, 2.5, .24, .085), (0, -2.85, 2.455, .185, .07), (0, -3.2, 2.42, .15, .058), (0, -3.45, 2.4, .115, .05), (0, -3.56, 2.4, .01, .01)], 60, p=2.4); govdele(cn_, Jw, 40, 22, lambda u, a: rk(u, a)*.55); pulla(cn_, Jw, .24, .024, .038, rk, .05, cn_.L[-1]-.06); et = _renk("#6a1518"); govdele(Sup([(0, -2.35, 2.575, .16, .02), (0, -2.8, 2.545, .13, .035), (0, -3.2, 2.5, .07, .02), (0, -3.32, 2.5, .01, .01)], 30), Jw, 20, 14, et); govdele(Sup([(0, -2.3, 2.6, .2, .02), (0, -2.8, 2.6, .16, .02), (0, -3.4, 2.5, .1, .015)], 30), Hw, 20, 14, et*.6)
        for x in (-1, 1):
            for i in range(11): t = i/10; y = -3.55+.98*t; wx = np.interp(y, [-3.6, -3.5, -3.28, -3.02, -2.6], [.05, .115, .14, .16, .24]); h = (.15 if i in (1, 2) else .085)*(1-.45*t); zt = np.interp(y, [-3.6, -3.02, -2.6], [2.5, 2.57, 2.64]); egri(BO, [(x*wx, y, zt+.02, .022, .022), (x*(wx+.012), y-.006, zt-h*.55, .015, .015), (x*wx, y+.02, zt-h, .002, .002)], Hw, 6, 7, KR*1.15)
            for i in range(9): t = i/8; y = -3.47+.85*t; wx = np.interp(y, [-3.5, -3.2, -2.85, -2.5], [.075, .125, .155, .2]); h = (.14 if i == 1 else .075)*(1-.4*t); zt = np.interp(y, [-3.5, -2.5], [2.43, 2.55]); egri(BO, [(x*wx, y, zt-.01, .02, .02), (x*(wx+.014), y, zt+h*.55, .013, .013), (x*wx, y+.015, zt+h, .002, .002)], Jw, 6, 7, KR*1.15)
            egri(BO, [(x*.19, -2.32, 2.96, .1, .1), (x*.32, -2.02, 3.16, .092, .092), (x*.45, -1.62, 3.22, .076, .076), (x*.5, -1.22, 3.36, .055, .055), (x*.42, -.88, 3.68, .006, .006)], Hw, 40, 14, KR*.8, 15); egri(BO, [(x*.29, -2.26, 2.8, .06, .06), (x*.46, -2.0, 2.82, .05, .05), (x*.58, -1.7, 2.78, .035, .035), (x*.6, -1.42, 2.9, .004, .004)], Hw, 26, 11, KR*.7, 9)
            [egri(BO, [(x*(.29-.02*i), -2.32-.1*i, 2.62-.05*i, .038, .038), (x*(.42-.03*i), -2.2-.1*i, 2.54-.06*i, .025, .025), (x*(.5-.04*i), -2.02-.1*i, 2.5-.08*i, .003, .003)], Hw, 9, 8, KR*.7) for i in range(3)]
            [egri(BO, [(x*(.2-.03*i), -2.45-.18*i, 2.99-.045*i-(.02 if i else 0), .03, .03), (x*(.22-.03*i), -2.36-.18*i, 3.07-.045*i, .018, .018), (x*(.21-.03*i), -2.24-.18*i, 3.11-.045*i, .002, .002)], Hw, 7, 7, KR*.7) for i in range(4)]
            kas = Sup([(x*.1, -3.02, 2.82, .035, .03), (x*.2, -2.87, 2.86, .07, .05), (x*.295, -2.68, 2.915, .085, .05), (x*.33, -2.42, 2.92, .055, .045), (x*.3, -2.26, 2.84, .01, .01)], 30); govdele(kas, Hw, 20, 12, KO); pulla(kas, Hw, .5, .022, .03, lambda u, a: rk(u, a)*.8); govdele(Sup([(x*.075, -3.5, 2.69, .02, .01), (x*.1, -3.42, 2.71, .04, .03), (x*.09, -3.32, 2.71, .02, .01)], 12), Hw, 9, 10, KO*.6)
        # kanatlar
        for t, (x, om_, di, bi, uc) in KA.items():
            w1, w2 = "k"+t, "o"+t; A1 = Sup([(*om_, .24, .24), (*((V(om_)+V(di))/2+V((0, 0, .06))), .17, .18), (*di, .13, .13)], 40, (0, 1, 0)); A2 = Sup([(*di, .13, .13), (*((V(di)+V(bi))/2+V((0, 0, .08))), .115, .12), (*bi, .085, .085)], 40, (0, 1, 0))
            for A_, w_ in ((A1, w1), (A2, w2)): govdele(A_, {w_: 1}, 24, 16, KO*.8); pulla(A_, {w_: 1}, .34, .03, .055, rk)
            b_ = V(bi); egri(BO, [(*bi, .06, .06), (*(b_+V((x*.05, -.18, .26))), .045, .045), (*(b_+V((x*.02, -.1, .52))), .003, .003)], {w2: 1}, 12, 9, KR*.7, 4, (0, 1, 0)); FE = []
            for i, u_ in enumerate(uc):
                d = V(u_)-b_; mid = b_+d*.45+V((0, -.05, .22-.05*i)); F_ = Sup([(*bi, .062, .062), (*(b_+d*.2+V((0, 0, .1))), .05, .05), (*mid, .042, .042), (*(b_+d*.78+V((0, 0, .1))), .026, .026), (*u_, .006, .006)], 50, (0, 1, 0)); FE.append(F_); govdele(F_, {"f%d%s" % (i, t): 1}, 30, 9, KO*1.1)
            gov = Sup([(*di, .01, .01), (x*1.3, .8, 1.0, .01, .01), (x*.42, 1.75, .25, .01, .01)], 30, (0, 1, 0)); gv2 = Sup([(*om_, .01, .01), (x*.5, .1, .7, .01, .01), (x*.42, .8, .5, .01, .01)], 30, (0, 1, 0))
            def panel(A_, B_, wa, wb, sk=.17, bl=.16, nu=22, nv=16):
                uu, vv = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing='ij'); u = uu.ravel()*(1-sk*np.sin(np.pi*vv.ravel())**.8-.02*np.sin(vv.ravel()*23+x)**2); v = vv.ravel(); a = A_.at(u*A_.L[-1])[0]; b = B_.at(u*B_.L[-1])[0]; p = a*(1-v)[:, None]+b*v[:, None]; n = _nr(np.cross(a-A_.C[0], b-B_.C[0]+1e-6)); n = np.where(n[:, 2:3] < 0, -n, n); p = p-n*(bl*np.sin(np.pi*v)*np.sin(np.pi*np.clip(u, 0, 1)*.9))[:, None]*1.0; q = np.minimum(v, 1-v)*2; c = (_renk("#5a0c0c")*(.45+.75*q[:, None])+_renk("#8a2a10")*(u**2)[:, None]*.35); W_ = {}
                for k_, z in ((wa, 1-v), (wb, v)):
                    for n_, f_ in (k_ if isinstance(k_, list) else [(k_, 1)]): W_[n_] = W_.get(n_, 0)+z*(f_(u) if callable(f_) else f_)
                ZA.ek(p, [(i*nv+j, i*nv+j+1, (i+1)*nv+j+1, (i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)], c, W_)
            for i in range(3): panel(FE[i], FE[i+1], "f%d%s" % (i, t), "f%d%s" % (i+1, t))
            gw = [(w1, lambda u: np.clip(1-u*1.15, 0, 1)), ("govde", lambda u: np.clip(u*1.15, 0, 1))]; panel(FE[3], gov, "f3"+t, gw, .2, .2); panel(gov, gv2, gw, [(w1, lambda u: np.clip(1-u*1.6, 0, 1)), ("govde", lambda u: np.clip(u*1.6, 0, 1))], .1, .08)
            kn = Sup([(*di, .01, .01), (*bi, .01, .01)], 10, (0, 1, 0)); panel(kn, Sup([(*di, .01, .01), (*(V(di)+(V(gov.C[-1].tolist())-V(di))*.02), .01, .01)], 10, (0, 1, 0)), w2, w1, 0, 0, 4, 4)
        s.ob = [_agyap("ej_pul", PU, _pmat('pul'), arm, False), _agyap("ej_deri", DE, _pmat('deri'), arm), _agyap("ej_boynuz", BO, _pmat('boynuz'), arm), _agyap("ej_zar", ZA, _pmat('zar'), arm)]; print("PUL", len(np.vstack(PU.v))//7, flush=True)
        s.goz = []
        for x in (-1, 1):
            e = empty("ej_goz", None, (x*.255, -2.72, 2.845), (0, 0, R(x*62))); e.scale = (1.0,)*3; ball("ej_g", (.075, .045, .06), isik("#ffa312", 9), e, (0, 0, 0), 22); ball("ej_g", (.012, .035, .054), mat("#0a0404", .5), e, (0, -.018, 0), 14); s.bagla(e, "bas"); s.goz.append(e)
        if tasma:
            c = S.at(np.array([.825*tot])); e = empty("tsm", None, tuple(c[0][0])); e.rotation_euler = V(tuple(c[1][0])).to_track_quat('Z', 'Y').to_euler(); dm = mat("#6f7682", .32, metal=.95, bump=.5); r = float(c[4][0])+.05; loft("ts", [(-.1, r, r*1.07), (-.09, r+.035, r*1.07+.035), (.09, r+.035, r*1.07+.035), (.1, r, r*1.07)], dm, e, n=48); [tube("ts", [((r+.045)*math.cos(q), (r*1.07+.045)*math.sin(q), z) for q in [6.283*i/40 for i in range(40)]], .018, altin("#b98427"), e, cyc=True) for z in (-.085, .085)]; [ball("ts", .032, altin("#b98427"), e, ((r+.04)*math.cos(q), (r*1.07+.04)*math.sin(q), 0), 10) for q in [6.283*i/14 for i in range(14)]]
            f = V((0, -1, .05)); L_ = empty("kl", None, tuple(V(tuple(c[0][0]))+V((0, -r-.09, -.16)))); rbox("ts", (.24, .1, .28), altin("#d8a236"), L_, (0, 0, 0), .04); tube("ts", [(-.075, 0, .12), (-.075, 0, .25), (0, 0, .3), (.075, 0, .25), (.075, 0, .12)], .022, dm, L_); ball("ts", .032, mat("#080504", 1), L_, (0, -.05, .03), 12); rbox("ts", (.022, .02, .09), mat("#080504", 1), L_, (0, -.05, -.03), .004); s.bagla(e, "b3"); s.bagla(L_, "b3")
    def bagla(s, o, kem):
        """nesneyi dinlenme pozunda kemiğe bağla"""
        o.parent = s.arm; o.parent_type = 'BONE'; o.parent_bone = kem; b = s.arm.data.bones[kem]; o.matrix_parent_inverse = (b.matrix_local @ Mx.Translation((0, b.length, 0))).inverted()
    def don(s, kem, ks, f0=None, f1=None, st=1):
        """ks: [(kare,(x°,y°,z°))] ejder eksenlerinde; +x burun aşağı"""
        pb = s.arm.pose.bones[kem]; pb.rotation_mode = 'QUATERNION'; R0 = pb.bone.matrix_local.to_quaternion(); pr = None
        for f in range(F0 if f0 is None else f0, (F1 if f1 is None else f1)+1, st):
            a = track(ks, f) if isinstance(ks, list) else ks(f); q = R0.inverted() @ Euler([R(v) for v in a]).to_quaternion() @ R0
            if pr and q.dot(pr) < 0: q.negate()
            pr = q.copy(); pb.rotation_quaternion = q; pb.keyframe_insert("rotation_quaternion", frame=f)
    def kanat(s, ks, p=.33):
        """ks: [(kare,(genlik, kalkış°, katlama°))]"""
        A = lambda f: track(ks, f)
        for t, x in (("L", -1), ("R", 1)):
            s.don("k"+t, lambda f: (0, -x*(A(f)[1]+A(f)[0]*math.sin(f*p)), x*A(f)[2]*.5)); s.don("o"+t, lambda f: (0, -x*(-A(f)[1]*.35+A(f)[0]*.75*math.sin(f*p-.75)), -x*A(f)[2])); [s.don("f%d%s" % (i, t), lambda f, i=i: (0, -x*A(f)[0]*(.45+.1*i)*math.sin(f*p-1.35-.12*i), x*A(f)[2]*(.9-.28*i))) for i in range(4)]
    def kuyruk(s, g=9, p=.09): [s.don(n, lambda f, i=i: (3*math.sin(f*p*1.3-i), 0, g*math.sin(f*p-i*.8)), st=2) for i, n in enumerate(("ku2", "ku3", "ku4", "ku5"))]
def _hacim(tur, L=9, r0=.1, r1=1.6, hiz=.11, yog=1.0, sd=0, renk="#3a3036"):
    """hacim malzemesi. tur: alev (püskürme, +z ekseni) / duman (yükselen)"""
    m = bpy.data.materials.new("hac"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = lambda t: nt.nodes.new("ShaderNode"+t); K = nt.links.new
    def M(op, a, b=None, c=None, cl=False):
        n = N("Math"); n.operation = op; n.use_clamp = cl
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: K(v, n.inputs[i])
        return n.outputs[0]
    tc = N("TexCoord"); s = N("SeparateXYZ"); K(tc.outputs["Object"], s.inputs[0]); x, y, z = s.outputs; u = M('DIVIDE', z, L); R_ = M('ADD', r0, M('MULTIPLY', M('POWER', M('MAXIMUM', u, 0.0), .8), r1-r0)); r = M('DIVIDE', M('SQRT', M('ADD', M('MULTIPLY', x, x), M('MULTIPLY', y, y))), R_)
    mp = N("Mapping"); K(tc.outputs["Object"], mp.inputs[0]); sc_ = (1.15, 1.15, .55) if tur == 'alev' else (.42, .42, .3); mp.inputs["Scale"].default_value = sc_; d = mp.inputs["Location"].driver_add("default_value", 2).driver; d.type = 'SCRIPTED'; d.expression = "%.4f-frame*%.4f" % (sd*3.1, hiz); mp.inputs["Location"].default_value[0] = sd*1.7; nz = N("TexNoise"); K(mp.outputs[0], nz.inputs["Vector"]); nz.inputs["Scale"].default_value = 1.35; nz.inputs["Detail"].default_value = 5; nz.inputs["Roughness"].default_value = .62; nz.inputs["Distortion"].default_value = .5; n = M('SUBTRACT', nz.outputs[0], .5); v = N("Value"); v.outputs[0].default_value = 1; o = N("OutputMaterial"); p = N("VolumePrincipled"); K(p.outputs[0], o.inputs["Volume"])
    if tur == 'alev':
        D = M('ADD', M('SUBTRACT', 1.0, M('POWER', r, 1.35)), M('MULTIPLY', n, M('ADD', 1.2, M('MULTIPLY', u, 3.4)))); D = M('SUBTRACT', D, M('MULTIPLY', M('POWER', M('MAXIMUM', u, 0.0), 3.0), .75)); on = M('SUBTRACT', 1.0, M('DIVIDE', M('SUBTRACT', u, v.outputs[0]), .08), cl=True); D = M('MULTIPLY', M('MAXIMUM', D, 0.0), on)
        cr = N("ValToRGB"); K(M('MULTIPLY', D, M('SUBTRACT', 1.15, M('MULTIPLY', u, .55))), cr.inputs[0]); e = cr.color_ramp; e.elements[0].position = .0; e.elements[0].color = (.25, .008, .0, 1); e.elements[1].position = .28; e.elements[1].color = (1, .07, .003, 1); [setattr(e.elements.new(q), 'color', c) for q, c in ((.6, (1, .26, .02, 1)), (1.0, (1, .58, .12, 1)))]
        K(cr.outputs[0], p.inputs["Emission Color"]); K(M('MULTIPLY', M('POWER', D, 1.6), 2.5*yog), p.inputs["Emission Strength"]); K(M('MULTIPLY', D, .7*yog), p.inputs["Density"]); p.inputs["Color"].default_value = (.12, .05, .03, 1)
    else:
        D = M('ADD', M('SUBTRACT', .75, M('POWER', r, 1.6)), M('MULTIPLY', n, 3.1)); D = M('MULTIPLY', M('MAXIMUM', D, 0.0), M('MULTIPLY', M('MINIMUM', M('MULTIPLY', u, 9), 1.0), M('SUBTRACT', 1.0, M('POWER', M('MAXIMUM', u, 0.0), 2.2), cl=True))); D = M('MULTIPLY', D, v.outputs[0]); K(M('MULTIPLY', D, 1.1*yog), p.inputs["Density"]); p.inputs["Color"].default_value = hexc(renk); p.inputs["Emission Color"].default_value = (1, .16, .03, 1); K(M('MULTIPLY', M('MULTIPLY', D, M('SUBTRACT', 1.0, M('MULTIPLY', u, 2.6), cl=True)), .55*yog), p.inputs["Emission Strength"])
    p.inputs["Anisotropy"].default_value = .3; return m, v.outputs[0]
def hacim(tur, L=9, r0=.1, r1=1.6, par=None, loc=(0, 0, 0), rot=(0, 0, 0), ac=None, **q):
    """ac: [(kare, 0..1.2)] ilerleyen uç (alev) ya da yoğunluk (duman)"""
    m, v = _hacim(tur, L, r0, r1, **q); k = 1.55; o = loft("hc", [(-.02, r0*k, r0*k)]+[(L*t, (r0+(r1-r0)*t**.8)*k, (r0+(r1-r0)*t**.8)*k) for t in (.03, .1, .25, .45, .7, 1.0)], m, par, loc, n=24); o.rotation_euler = rot; o.visible_shadow = False
    for f, a in (ac or [(F0, 1.2 if tur == 'alev' else 1)]): v.default_value = a; v.keyframe_insert("default_value", frame=f)
    return o
def kaya_kop(c, f0, n=36, w=2.5, vy=-.1, sd=2, renk=("#6d6478", "#5c5468", "#8a7f92"), zem=0, boy=(.08, .34)):
    """taş kopması: balistik + sekme"""
    rn = random.Random(sd)
    for i in range(n):
        q = rn.uniform(*boy); o = rbox("ky", (q, q*rn.uniform(.6, 1.1), q*rn.uniform(.6, 1.1)), mat(rn.choice(renk), .95, bump=.6), None, (0, 0, 0), q*.14, 2); x, y, z = c[0]+rn.uniform(-w, w), c[1]+rn.uniform(-.4, .3), c[2]+rn.uniform(-.3, .3); vx, vv, vz = rn.uniform(-.05, .05), vy*rn.uniform(.3, 1.5), rn.uniform(.0, .16); t0 = f0+rn.randint(0, 9); s_ = [rn.uniform(-.25, .25) for _ in range(3)]; o.location = (x, y, z); a = [0, 0, 0]
        for f in range(t0, F1+1):
            o.location = (x, y, z); o.rotation_euler = a; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); x += vx; y += vv; z += vz; vz -= .0109; a = [p+r_ for p, r_ in zip(a, s_)]
            if z < zem+q*.4 and vz < 0: z = zem+q*.4; vz *= -.28; vx *= .55; vv *= .55; s_ = [r_*.45 for r_ in s_]
        show(o, t0, F1)
