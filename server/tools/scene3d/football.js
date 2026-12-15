// 3D futbol canlandırmaları: stadyum, formalı oyuncular, şut/kurtarış/kafa/sevinç/çalım/kupa/tribün/kaleci golü + bilgi kartı.
(() => {
'use strict';
const { hero, ease, noise, rnd, rr, wrapText, V } = window.H3;
const B = (p, s, c, e, x = {}) => ({ g: 'box', p, s, c, e, ...x });
const GOALZ = -26, PEN = [0, 0, -15];
const KITS = {
  home: { top: [0.85, 0.12, 0.15], pants: [0.95, 0.95, 0.97], socks: [0.85, 0.12, 0.15], hair: [0.15, 0.1, 0.07], boots: [0.1, 0.1, 0.1], number: 1 },
  away: { top: [0.12, 0.3, 0.75], pants: [0.1, 0.12, 0.3], socks: [0.95, 0.95, 0.97], hair: [0.3, 0.2, 0.1], boots: [0.95, 0.85, 0.2], number: 1 },
  keeper: { top: [0.95, 0.75, 0.1], pants: [0.1, 0.1, 0.1], socks: [0.95, 0.75, 0.1], hair: [0.1, 0.08, 0.06], boots: [0.1, 0.1, 0.1] },
};
const SKINS = [[0.95, 0.74, 0.6], [0.78, 0.53, 0.33], [0.55, 0.33, 0.2], [0.88, 0.64, 0.45]];
// GOAT kapışması: Arjantin 10 (beyaz-açık mavi çizgili) ve Portekiz 7 (kırmızı-yeşil). Yüz/logo yok, forma + numara.
KITS.arg = { top: [0.97, 0.97, 0.98], pants: [0.08, 0.08, 0.1], socks: [0.97, 0.97, 0.98], hair: [0.3, 0.2, 0.12], boots: [0.95, 0.75, 0.2], num: '10', numC: [0.1, 0.15, 0.35], stripes: [0.45, 0.72, 0.95] };
KITS.por = { top: [0.72, 0.06, 0.1], pants: [0.08, 0.42, 0.2], socks: [0.72, 0.06, 0.1], hair: [0.1, 0.07, 0.05], boots: [0.95, 0.95, 0.95], num: '7', numC: [0.98, 0.85, 0.35] };
const kit = (k, i) => ({ ...KITS[k], skin: k === 'arg' ? SKINS[0] : k === 'por' ? SKINS[3] : SKINS[i % 4] });
// 7 segment rakam (sırtta). Arkadan bakan izleyici için x ters.
const SEG = { a: [0, 1, 1, 0.16], b: [0.5, 0.5, 0.16, 1], c: [0.5, -0.5, 0.16, 1], d: [0, -1, 1, 0.16], e: [-0.5, -0.5, 0.16, 1], f: [-0.5, 0.5, 0.16, 1], g: [0, 0, 1, 0.16] };
const DIG = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg' };
function digits(str, y, z, col) { const out = [], n = str.length, W = 0.13, H = 0.1, gap = 0.2;
  [...str].forEach((ch, i) => { const cx = -((i - (n - 1) / 2) * gap);
    for (const sg of DIG[ch] || '') { const [sx, sy, sw, sh] = SEG[sg]; out.push(B([cx - sx * W, y + sy * H, z], [sw * W * 0.95, sh * H * 0.95, 0.012], col)); } });
  return out; }
function heroF(o) { const h = hero(o), K = o.kit || {};
  if (K.num) { const y0 = h.kids[0].p[1];
    h.kids.push(...digits(K.num, y0 + 0.04, -0.158, K.numC));
    h.kids.push(...digits(K.num, y0 + 0.12, 0.158, K.numC).map((b) => ({ ...b, s: [b.s[0] * 0.45, b.s[1] * 0.45, b.s[2]], p: [-b.p[0] * 0.45, y0 + 0.16 + (b.p[1] - y0 - 0.12) * 0.45, 0.158] }))); }
  if (K.stripes) { const y0 = h.kids[0].p[1]; for (const x of [-0.17, 0, 0.17]) for (const z of [0.152, -0.152]) if (!(z < 0 && x === 0)) h.kids.push(B([x, y0, z], [0.07, 0.6, 0.01], K.stripes)); }
  return h; }

function stadium(st, t) {
  const o = [B([0, -0.05, -10], [60, 0.1, 80], [0.16, 0.45, 0.2])];
  for (let k = 0; k < 14; k++) o.push(B([0, -0.03, 30 - k * 5.5], [40, 0.02, 2.75], [0.18, 0.52, 0.22]));
  const W_ = [0.92, 0.95, 0.92], L = (p, s) => B(p, s, W_, [0.12, 0.12, 0.12]);
  o.push(L([0, 0, GOALZ], [36, 0.03, 0.12]), L([-18, 0, -5], [0.12, 0.03, 42]), L([18, 0, -5], [0.12, 0.03, 42]),
    L([0, 0, GOALZ + 16.5], [24, 0.03, 0.12]), L([-12, 0, GOALZ + 8.25], [0.12, 0.03, 16.5]), L([12, 0, GOALZ + 8.25], [0.12, 0.03, 16.5]),
    L([0, 0, GOALZ + 5.5], [11, 0.03, 0.12]), L([-5.5, 0, GOALZ + 2.75], [0.12, 0.03, 5.5]), L([5.5, 0, GOALZ + 2.75], [0.12, 0.03, 5.5]),
    L([0, 0.01, PEN[2]], [0.25, 0.03, 0.25]), L([0, 0, 15], [36, 0.03, 0.12]));
  // kale + file (topun çarptığı yerde file geriye esner)
  const P = [0.97, 0.97, 0.97], bulge = st.net || 0;
  o.push({ g: 'cyl', p: [-3.66, 1.22, GOALZ], s: [0.12, 2.44, 0.12], c: P }, { g: 'cyl', p: [3.66, 1.22, GOALZ], s: [0.12, 2.44, 0.12], c: P },
    B([0, 2.44, GOALZ], [7.5, 0.12, 0.12], P));
  for (let i = 0; i <= 12; i++) { const x = -3.6 + i * 0.6, d = bulge * Math.exp(-((x - (st.netX || 0)) ** 2) / 4);
    o.push(B([x, 1.2, GOALZ - 1.0 - d * 0.8], [0.02, 2.4, 0.02], [0.8, 0.8, 0.85])); }
  for (let j = 0; j <= 6; j++) o.push(B([0, j * 0.4, GOALZ - 1.0 - bulge * 0.5], [7.3, 0.02, 0.02], [0.8, 0.8, 0.85]));
  o.push(B([0, 2.4, GOALZ - 0.5], [7.3, 0.02, 1.0], [0.75, 0.75, 0.8]));
  // tribünler + taraftarlar
  const cheer = st.cheer || 0;
  const stand = (cx, cz, w, rot, rows) => { const kids = [];
    for (let r = 0; r < rows; r++) {
      kids.push(B([0, 0.8 + r * 0.9, -r * 1.2], [w, 0.9, 1.2], [0.22, 0.22, 0.28]));
      for (let k = 0; k < w / 0.9; k++) { const s = r * 97 + k * 13 + cx, col = rnd(s) > 0.5 ? [0.85, 0.15, 0.18] : rnd(s + 1) > 0.5 ? [0.95, 0.95, 0.95] : [0.15, 0.25, 0.6];
        const j = cheer * Math.max(0, Math.sin(t * 9 + s)) * 0.35;
        kids.push(B([-w / 2 + 0.45 + k * 0.9, 1.55 + r * 0.9 + j, -r * 1.2 + 0.2], [0.42, 0.55, 0.3], col)); } }
    return { p: [cx, 0, cz], r: [0, rot, 0], kids }; };
  o.push(stand(0, GOALZ - 6, 44, 0, 7), stand(-24, -5, 50, Math.PI / 2, 6), stand(24, -5, 50, -Math.PI / 2, 6));
  // ışık kuleleri
  for (const [x, z] of [[-22, GOALZ - 4], [22, GOALZ - 4], [-22, 20], [22, 20]]) o.push({ g: 'cyl', p: [x, 9, z], s: [0.4, 18, 0.4], c: [0.4, 0.4, 0.45] }, B([x, 18.5, z], [3, 1.5, 0.4], [1, 1, 1], [1.4, 1.4, 1.3]));
  // reklam panoları
  o.push(B([0, 0.45, GOALZ - 3], [40, 0.9, 0.1], [0.1, 0.1, 0.12], [0.05, 0.25, 0.12]));
  return o;
}
function ball(p, spin = 0) { return { p, r: [spin, spin * 0.7, 0], kids: [{ g: 'ico', s: [0.24, 0.24, 0.24], c: [0.97, 0.97, 0.97] }, { g: 'ico', p: [0, 0.06, 0.08], s: [0.08, 0.08, 0.08], c: [0.05, 0.05, 0.05] }, { g: 'ico', p: [-0.07, -0.05, 0.07], s: [0.07, 0.07, 0.07], c: [0.05, 0.05, 0.05] }] }; }
const arc = (a, b, h, q) => [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q + Math.sin(Math.PI * q) * h, a[2] + (b[2] - a[2]) * q];
function trophy(p) { const G = [0.95, 0.75, 0.2], E = [0.25, 0.18, 0.04];
  return { p, kids: [B([0, 0.5, 0], [1, 1, 1], [0.15, 0.15, 0.18]), { g: 'cyl', p: [0, 1.15, 0], s: [0.5, 0.3, 0.5], c: G, e: E }, { g: 'cyl', p: [0, 1.6, 0], s: [0.15, 0.7, 0.15], c: G, e: E },
    { g: 'cone', p: [0, 2.15, 0], r: [Math.PI, 0, 0], s: [0.9, 0.8, 0.9], c: G, e: E }, { g: 'ico', p: [0, 2.6, 0], s: [0.3, 0.3, 0.3], c: G, e: E }] }; }

// ---------------- aksiyonlar ----------------
function act(b, p, t) {
  const st = { net: 0, netX: 0, cheer: 0.15 }, objs = [], A = b.action || 'shot';
  const keeper = (x, dive = 0, pose = 'standing') => heroF({ pos: [x, dive ? 0.6 * Math.abs(dive) : 0, GOALZ + 0.8], rotY: 0, pose, t, kit: kit('keeper', 2), roll: dive * 1.2 });
  let cam, focus;
  if (A === 'shot' || A === 'save' || A === 'keeper_goal') {
    const isKeeperShooter = A === 'keeper_goal';
    const runP = ease(Math.min(1, p / 0.38)), kickP = p < 0.33 ? 0 : p < 0.45 ? (p - 0.33) / 0.12 : 0;
    const start = [1.6, 0, PEN[2] + 4], spot = [0, 0, PEN[2] + 0.45];
    const sp = V.lerp(start, spot, runP);
    objs.push(heroF({ pos: sp, rotY: Math.PI + 0.25, pose: p < 0.33 ? 'run' : p > 0.7 && A !== 'save' ? 'celebrate' : 'standing', t, kit: isKeeperShooter ? kit('keeper', 1) : kit(b.kit || 'home', 1), kick: kickP }));
    const tgt = A === 'save' ? [1.8, 1.4, GOALZ + 0.9] : [2.9, 1.9, GOALZ - 0.6];
    const bq = Math.max(0, Math.min(1, (p - 0.42) / 0.2));
    let bp = p < 0.42 ? [0, 0.12, PEN[2]] : arc([0, 0.12, PEN[2]], tgt, 0.8, ease(bq));
    const diveDir = A === 'save' ? 1 : -1, dq = ease(Math.max(0, Math.min(1, (p - 0.45) / 0.15)));
    objs.push(keeper(diveDir * dq * 1.6, -diveDir * dq * 1.0, p > 0.45 ? 'standing' : 'standing'));
    if (A === 'save' && p > 0.62) bp = V.lerp(tgt, [4.5, 0.15, GOALZ + 4], ease((p - 0.62) / 0.3));
    if (A !== 'save' && p > 0.62) { st.net = Math.max(0, 1 - (p - 0.62) / 0.25); st.netX = 2.9; st.cheer = 1; bp = [2.8, 0.2 + st.net * 0.5, GOALZ - 0.8]; }
    if (A === 'save' && p > 0.62) st.cheer = 0.6;
    objs.push(ball(bp, t * 12 * (p > 0.42 ? 1 : 0)));
    focus = p < 0.42 ? sp : bp;
    cam = p < 0.55 ? { eye: [0.9, 2.1, PEN[2] + 8.5 - p * 3], tgt: [0.3, 1.1, GOALZ], fov: 0.8 } : { eye: [-1.5, 2.4, GOALZ + 8], tgt: V.lerp([0.5, 1.2, GOALZ], bp, 0.5), fov: 0.7 };
    if (p > 0.72 && A !== 'save') cam = { eye: V.add(sp, [1.6, 1.7, -3.2]), tgt: V.add(sp, [0, 1.3, 0]), fov: 0.75 };
  } else if (A === 'header') {
    const cross = Math.max(0, Math.min(1, p / 0.45)), from = [12, 0.12, GOALZ + 10], head = [0, 2.3, GOALZ + 7];
    const jump = Math.max(0, Math.sin(Math.PI * Math.max(0, Math.min(1, (p - 0.3) / 0.25)))) * 0.9;
    objs.push(heroF({ pos: [0, jump, GOALZ + 7], rotY: Math.PI, pose: p > 0.7 ? 'celebrate' : 'standing', t, kit: kit(b.kit || 'home', 2) }));
    objs.push(heroF({ pos: [0.9, jump * 0.6, GOALZ + 7.4], rotY: Math.PI, pose: 'standing', t, kit: kit('away', 0) }));
    let bp = p < 0.45 ? arc(from, head, 3.5, ease(cross)) : arc(head, [-2.6, 2.0, GOALZ - 0.6], 0.3, ease(Math.min(1, (p - 0.45) / 0.18)));
    if (p > 0.63) { st.net = Math.max(0, 1 - (p - 0.63) / 0.25); st.netX = -2.6; st.cheer = 1; bp = [-2.5, 0.25, GOALZ - 0.8]; }
    objs.push(keeper(-0.5 * ease(Math.min(1, Math.max(0, (p - 0.45) / 0.15))), 0), ball(bp, t * 10));
    cam = { eye: [-1.8, 3.0, GOALZ + 15], tgt: [-0.5, 1.6, GOALZ + 4], fov: 0.75 };
  } else if (A === 'dribble') {
    const z = 4 - p * 14, x = Math.sin(p * 9) * 1.4;
    objs.push(heroF({ pos: [x, 0, z], rotY: Math.PI + Math.cos(p * 9) * 0.5, pose: 'run', t, kit: kit(b.kit || 'home', 3) }));
    for (let k = 0; k < 3; k++) { const dz = 1 - k * 4.5, lunge = Math.max(0, 1 - Math.abs(z - dz) / 2);
      objs.push(heroF({ pos: [(k % 2 ? 1 : -1) * (0.6 + lunge * 0.6), 0, dz], rotY: 0, pose: lunge > 0.3 ? 'hiding' : 'standing', t, kit: kit('away', k) })); }
    objs.push(ball([x + 0.35, 0.12, z - 0.6], t * 12), keeper(0));
    cam = { eye: [x * 0.5 + 3.5, 3.2, z + 7], tgt: [x, 0.8, z - 2], fov: 0.75 };
  } else if (A === 'celebrate') {
    const z = GOALZ + 12 - p * 6;
    objs.push(heroF({ pos: [0, 0, z], rotY: 0, pose: 'celebrate', t, kit: kit(b.kit || 'home', 1) }), heroF({ pos: [-1.6, 0, z - 1.5 + p], rotY: 0.3, pose: 'run', t, kit: kit('home', 0) }), heroF({ pos: [1.7, 0, z - 2 + p], rotY: -0.3, pose: 'run', t, kit: kit('home', 2) }));
    st.cheer = 1;
    cam = { eye: [0.6, 1.7, z + 4.2 - p * 0.8], tgt: [0, 1.4, z], fov: 0.7 };
    for (let k = 0; k < 40; k++) { const s = k * 7.3, fall = (t * 0.8 + rnd(s)) % 1;  // konfeti
      objs.push(B([(rnd(s + 1) - 0.5) * 8, 5 - fall * 5, z - 1 + (rnd(s + 2) - 0.5) * 6], [0.08, 0.08, 0.02], [rnd(s + 3), rnd(s + 4) * 0.8, 0.3], [0.3, 0.3, 0.2], { r: [t * 3 + s, t * 2, 0] })); }
  } else if (A === 'trophy') {
    objs.push(trophy([0, 0, GOALZ + 10]));
    const a = p * 1.2 - 0.6;
    cam = { eye: [Math.sin(a) * 4.5, 2.6, GOALZ + 10 + Math.cos(a) * 4.5], tgt: [0, 1.9, GOALZ + 10], fov: 0.7 };
    st.cheer = 0.8; st.spot = { p: [0, 7, GOALZ + 10], d: [0, -1, 0], c: [2.2, 2.0, 1.6], a: 0.93 };
  } else if (A === 'crowd') {
    st.cheer = 1;
    cam = { eye: [-10 + p * 20, 3, GOALZ + 6], tgt: [-6 + p * 12, 4, GOALZ - 8], fov: 0.8 };
    for (let k = 0; k < 6; k++) objs.push(B([-18 + k * 7, 3.5 + (k % 3), GOALZ - 7.5 - (k % 3)], [0.15, 0.15, 0.15], [1, 0.2, 0.1], [2.5 * (0.6 + 0.4 * Math.sin(t * 20 + k)), 0.5, 0.1]));
  } else if (A === 'duel') {
    const win = b.winner; // 'arg' | 'por' | undefined
    const turn = ease(Math.min(1, p / 0.25));
    objs.push(heroF({ pos: [-0.85, 0, 0], rotY: Math.PI * (1 - turn) + 0.15 * turn, pose: win === 'arg' && p > 0.55 ? 'celebrate' : 'standing', t, kit: kit('arg', 0) }),
      heroF({ pos: [0.85, 0, 0], rotY: Math.PI * (1 - turn) - 0.15 * turn, pose: win === 'por' && p > 0.55 ? 'celebrate' : 'standing', t: t + 0.7, kit: kit('por', 0) }));
    st.cheer = win ? 0.8 : 0.3;
    cam = p < 0.25 ? { eye: [0.3, 1.7, -6.2], tgt: [0, 1.1, 0], fov: 0.75 } : { eye: [Math.sin((p - 0.25) * 0.8 - 0.3) * 1.5, 1.7, 7.2 - p * 0.8], tgt: [0, 1.05, 0], fov: 0.75 };
  } else { // tunnel / genel plan
    cam = { eye: [12 - p * 4, 9, 22], tgt: [0, 0, -6], fov: 0.8 };
    for (let k = 0; k < 10; k++) objs.push(heroF({ pos: [(k % 5) * 3 - 6, 0, -4 - Math.floor(k / 5) * 6], rotY: Math.PI, pose: 'standing', t, kit: kit(k < 5 ? 'home' : 'away', k) }));
  }
  return { st, objs, cam };
}

window.renderFootball = (t, ctx) => {
  const { gc, ox, octx, out, SPEC } = ctx;
  const W = gc.width, H = gc.height, beats = SPEC.beats;
  let bi = 0; for (let i = 0; i < beats.length; i++) if (beats[i].start <= t + 1e-6) bi = i;
  const b = beats[bi], p = Math.min(1, (t - b.start) / b.dur);
  const { st, objs, cam } = act(b, p, t);
  const scene = [...stadium(st, t), ...objs];
  const sh = 0.01 + (st.net > 0.7 ? 0.04 : 0);
  cam.eye = V.add(cam.eye, [noise(t, 1) * sh, noise(t, 2) * sh, 0]);
  const env = { amb: [0.32, 0.34, 0.4], dirD: [0.3, -1, -0.4], dirC: [0.55, 0.55, 0.5], fog: [0.05, 0.07, 0.14], fogD: 0.012,
    lights: [{ p: [-15, 14, GOALZ], c: [0.6, 0.6, 0.55], r: 40 }, { p: [15, 14, GOALZ], c: [0.6, 0.6, 0.55], r: 40 }, { p: [0, 14, 10], c: [0.5, 0.5, 0.5], r: 40 }], spot: st.spot || null };
  ENGINE.frame(cam, env, scene, t);
  // 2D: bilgi kartı + kanal etiketi + başlangıç kararması
  ox.clearRect(0, 0, W, H);
  const g = ox.createRadialGradient(W / 2, H / 2, H * 0.3, W / 2, H / 2, H * 0.8); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.55)'); ox.fillStyle = g; ox.fillRect(0, 0, W, H);
  if (bi === 0 && t < 0.5) { ox.fillStyle = `rgba(0,0,0,${1 - t / 0.5})`; ox.fillRect(0, 0, W, H); }
  ox.font = '30px Anton'; ox.textAlign = 'left'; ox.fillStyle = SPEC.accent || '#28e678'; ox.fillText(SPEC.series || 'GOAL LORE', 34, 64);
  if (b.score) { // skor tabelası
    ox.font = '40px Anton'; const txt = `MESSI ${b.score[0]}  -  ${b.score[1]} RONALDO`; const tw = ox.measureText(txt).width + 60, x = (W - tw) / 2;
    ox.fillStyle = 'rgba(8,10,20,0.85)'; rr(ox, 0, x, 84, tw, 64, 16); ox.fill(); ox.textAlign = 'center';
    ox.fillStyle = '#9fd3ff'; ox.fillText('MESSI', x + 30 + ox.measureText('MESSI').width / 2, 130);
    ox.fillStyle = '#fff'; ox.fillText(`${b.score[0]}  -  ${b.score[1]}`, W / 2 + (ox.measureText('MESSI').width - ox.measureText('RONALDO').width) / 2, 130);
    ox.fillStyle = '#ff6b6b'; ox.fillText('RONALDO', x + tw - 30 - ox.measureText('RONALDO').width / 2, 130); }
  if (b.stat) { // kategori + iki değer
    const k = ease(Math.min(1, (t - b.start) / 0.4)), y = 168 - (1 - k) * 60;
    ox.globalAlpha = k; ox.fillStyle = 'rgba(8,10,20,0.85)'; rr(ox, 0, 40, y, W - 80, 250, 26); ox.fill();
    ox.textAlign = 'center'; ox.fillStyle = '#ffe14d'; ox.font = '50px Anton'; ox.fillText(String(b.stat.label).toUpperCase(), W / 2, y + 66, W - 120);
    const rev = Math.min(1, Math.max(0, (p - 0.35) / 0.25));
    const val = (v) => { const n = parseFloat(v); return isNaN(n) ? v : String(Math.round(n * rev)) + (String(v).replace(/[0-9.]/g, '') || ''); };
    ox.font = '96px Anton'; ox.fillStyle = '#9fd3ff'; ox.fillText(val(b.stat.a), W * 0.28, y + 190); ox.fillStyle = '#ff6b6b'; ox.fillText(val(b.stat.b), W * 0.72, y + 190);
    ox.font = '30px Anton'; ox.fillStyle = '#cfd8e6'; ox.fillText('MESSI 10', W * 0.28, y + 232); ox.fillText('RONALDO 7', W * 0.72, y + 232); ox.fillStyle = '#fff'; ox.font = '50px Anton'; ox.fillText('VS', W / 2, y + 175);
    ox.globalAlpha = 1; }
  if (b.kind === 'question') { const k = ease(p * 2.5); ox.globalAlpha = k; ox.fillStyle = 'rgba(8,10,20,0.82)'; ox.fillRect(0, 165, W, 230);
    ox.textAlign = 'center'; ox.fillStyle = '#ffe14d'; ox.font = '88px Anton'; ox.fillText("WHO'S THE GOAT?", W / 2, 275); ox.fillStyle = '#fff'; ox.font = '42px Anton'; ox.fillText('COMMENT 10 OR 7', W / 2, 345); ox.globalAlpha = 1; }
  if (b.card) {
    const k = ease(Math.min(1, (t - b.start) / 0.35));
    ox.font = '84px Anton'; const tw = Math.min(W - 80, ox.measureText(b.card.toUpperCase()).width + 70);
    const x = (W - tw) / 2, y = 130 - (1 - k) * 60;
    ox.globalAlpha = k; ox.fillStyle = 'rgba(8,10,20,0.82)'; rr(ox, 0, x, y, tw, 118, 22); ox.fill();
    ox.strokeStyle = SPEC.accent || '#28e678'; ox.lineWidth = 5; ox.stroke();
    ox.fillStyle = '#ffe14d'; ox.textAlign = 'center'; ox.fillText(b.card.toUpperCase(), W / 2, y + 92, W - 120); ox.globalAlpha = 1;
  }
  octx.drawImage(gc, 0, 0); octx.drawImage(ctx.oc, 0, 0);
  return out.toDataURL('image/jpeg', 0.9);
};
})();
