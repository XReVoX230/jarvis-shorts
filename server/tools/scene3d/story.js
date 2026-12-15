// TRUE STORIES: gerçek olayları anlatan gündüz 3D sahneleri. SPEC.mode === 'story'.
// Her beat: set (town/city/farm/office/camp/harbor), action, creature, color, card, year.
(() => {
'use strict';
const { hero, ease, noise, rnd, rr, wrapText, V } = window.H3;
const B = (p, s, c, e, x = {}) => ({ g: 'box', p, s, c, e, ...x });
const SKINS = [[0.95, 0.74, 0.6], [0.78, 0.53, 0.33], [0.55, 0.33, 0.2], [0.88, 0.64, 0.45]];
const HAIRS = [[0.15, 0.1, 0.07], [0.35, 0.22, 0.1], [0.08, 0.07, 0.07], [0.6, 0.45, 0.25], [0.55, 0.55, 0.55]];
const SHIRTS = [[0.8, 0.3, 0.25], [0.25, 0.5, 0.75], [0.9, 0.75, 0.3], [0.35, 0.6, 0.35], [0.6, 0.35, 0.6], [0.85, 0.55, 0.3]];
const ROLE = {
  villager: (i) => ({ top: SHIRTS[i % 6], pants: [0.3, 0.25, 0.2], hair: HAIRS[i % 5], boots: [0.25, 0.15, 0.1] }),
  official: (i) => ({ top: [0.12, 0.12, 0.16], pants: [0.1, 0.1, 0.13], hair: HAIRS[(i + 2) % 5], boots: [0.05, 0.05, 0.05], hat: 'top' }),
  soldier: (i) => ({ top: [0.35, 0.4, 0.22], pants: [0.3, 0.33, 0.2], hair: HAIRS[i % 5], boots: [0.15, 0.12, 0.08], hat: 'helmet' }),
  scientist: (i) => ({ top: [0.95, 0.95, 0.95], pants: [0.25, 0.27, 0.35], hair: HAIRS[(i + 1) % 5], boots: [0.1, 0.1, 0.1], glasses: 1 }),
  worker: (i) => ({ top: [0.25, 0.35, 0.6], pants: [0.2, 0.25, 0.45], hair: HAIRS[i % 5], boots: [0.3, 0.2, 0.1], hat: 'cap' }),
};
function person(role, i, o) {
  const K = { ...(ROLE[role] || ROLE.villager)(i), skin: SKINS[i % 4] };
  const h = hero({ ...o, kit: K });
  h.kids.unshift({ g: 'cyl', p: [0, 0.03 - (o.pos[1] || 0), 0], s: [0.75, 0.01, 0.52], c: [0.16, 0.16, 0.13], unlit: 1, shadow: 1 });
  const head = h.kids[2];
  if (K.hat === 'top') head.kids.push({ g: 'cyl', p: [0, 0.45, -0.02], s: [0.58, 0.46, 0.58], c: [0.06, 0.06, 0.07] }, { g: 'cyl', p: [0, 0.22, -0.02], s: [0.9, 0.05, 0.9], c: [0.06, 0.06, 0.07] }, { g: 'cyl', p: [0, 0.27, -0.02], s: [0.6, 0.06, 0.6], c: [0.5, 0.1, 0.1] });
  if (K.hat === 'helmet') head.kids.push({ g: 'ico', p: [0, 0.2, -0.02], s: [0.7, 0.4, 0.7], c: [0.3, 0.35, 0.2] });
  if (K.hat === 'cap') head.kids.push({ g: 'ico', p: [0, 0.22, -0.02], s: [0.64, 0.3, 0.62], c: [0.85, 0.3, 0.2] }, B([0, 0.17, 0.3], [0.4, 0.04, 0.25], [0.85, 0.3, 0.2]));
  if (K.glasses) head.kids.push(B([0, 0.04, 0.31], [0.4, 0.05, 0.02], [0.1, 0.1, 0.1]));
  return h;
}

// ---------------- canlılar ----------------
function creature(kind, p, rotY, t, k = 0) {
  const ph = t * 7 + k * 1.7, bob = Math.abs(Math.sin(ph)) * 0.08;
  if (kind === 'bird') { // emu/devekuşu tarzı uzun bacaklı kuş
    const C = [0.42, 0.36, 0.3], L = [0.35, 0.3, 0.2];
    return { p: [p[0], p[1] + bob, p[2]], r: [0, rotY, 0], kids: [
      { g: 'ico', p: [0, 1.1, 0], s: [0.7, 0.6, 0.95], c: C }, { g: 'box', p: [0, 1.55, 0.35], r: [-0.3, 0, 0], s: [0.12, 0.7, 0.12], c: C },
      { g: 'ico', p: [0, 1.92, 0.5], s: [0.2, 0.2, 0.26], c: C }, { g: 'cone', p: [0, 1.9, 0.68], r: [Math.PI / 2, 0, 0], s: [0.07, 0.16, 0.07], c: [0.2, 0.2, 0.2] },
      { g: 'box', p: [-0.15, 0.45, 0], r: [Math.sin(ph) * 0.6, 0, 0], s: [0.07, 0.9, 0.07], c: L }, { g: 'box', p: [0.15, 0.45, 0], r: [-Math.sin(ph) * 0.6, 0, 0], s: [0.07, 0.9, 0.07], c: L }] };
  }
  if (kind === 'snake') { // kobra: ince uzun gövde, kalkık baş, açık boyun yelpazesi
    const O = [0.3, 0.33, 0.16], Bd = [0.62, 0.58, 0.3], kids = [];
    for (let s2 = 0; s2 < 14; s2++) { const zz = -s2 * 0.11, xx = Math.sin(ph * 0.5 - s2 * 0.6) * 0.12 * (s2 / 14 + 0.3);
      kids.push({ g: 'ico', p: [xx, 0.06, zz], s: [0.11 - s2 * 0.004, 0.08, 0.15], c: s2 % 3 === 0 ? Bd : O }); }
    const sway = Math.sin(ph * 0.4) * 0.08;
    kids.push({ g: 'ico', p: [sway * 0.3, 0.1, 0.04], s: [0.1, 0.1, 0.12], c: O }, { g: 'ico', p: [sway * 0.6, 0.2, 0.08], s: [0.09, 0.12, 0.09], c: Bd }, { g: 'ico', p: [sway * 0.85, 0.3, 0.11], s: [0.09, 0.12, 0.09], c: O },
      { g: 'ico', p: [sway, 0.4, 0.14], s: [0.26, 0.24, 0.05], c: O }, { g: 'ico', p: [sway, 0.4, 0.165], s: [0.1, 0.17, 0.02], c: Bd },
      { g: 'ico', p: [sway, 0.55, 0.2], s: [0.12, 0.08, 0.16], c: O },
      { g: 'ico', p: [sway - 0.04, 0.58, 0.27], s: [0.025, 0.025, 0.02], c: [0.05, 0.05, 0.05], e: [0.3, 0.25, 0] }, { g: 'ico', p: [sway + 0.04, 0.58, 0.27], s: [0.025, 0.025, 0.02], c: [0.05, 0.05, 0.05], e: [0.3, 0.25, 0] });
    return { p, r: [0, rotY, 0], s: [1.5, 1.5, 1.5], kids };
  }
  // small: fare/tavşan/küçük hayvan
  const C = kind === 'rabbit' ? [0.85, 0.82, 0.78] : [0.45, 0.42, 0.4];
  const kids = [{ g: 'ico', p: [0, 0.18, 0], s: [0.28, 0.22, 0.4], c: C }, { g: 'ico', p: [0, 0.26, 0.22], s: [0.18, 0.17, 0.2], c: C }];
  if (kind === 'rabbit') kids.push(B([-0.05, 0.45, 0.2], [0.05, 0.22, 0.04], C), B([0.05, 0.45, 0.2], [0.05, 0.22, 0.04], C));
  else kids.push({ g: 'box', p: [0, 0.15, -0.35], r: [0.3, 0, 0], s: [0.03, 0.03, 0.35], c: [0.75, 0.55, 0.55] });
  return { p: [p[0], p[1] + bob * 1.5, p[2]], r: [0, rotY, 0], kids };
}

// ---------------- setler ----------------
const SKY = { amb: [0.42, 0.45, 0.55], dirD: [0.45, -1, -0.35], dirC: [1.0, 0.92, 0.78], fog: [0.55, 0.72, 0.92], fogD: 0.0055, grain: 0.006, gamma: 1.75 };
function house(x, z, c, rot = 0, h = 2.6) {
  return { p: [x, 0, z], r: [0, rot, 0], kids: [B([0, h / 2, 0], [3, h, 3], c), { g: 'cone', p: [0, h + 0.7, 0], r: [0, Math.PI / 4, 0], s: [2.4, 1.4, 2.4], c: [0.55, 0.22, 0.15] },
    B([0, 0.7, 1.51], [0.7, 1.4, 0.04], [0.35, 0.22, 0.12]), B([-0.85, 1.5, 1.51], [0.55, 0.55, 0.04], [0.7, 0.85, 0.95], [0.1, 0.12, 0.15]), B([0.85, 1.5, 1.51], [0.55, 0.55, 0.04], [0.7, 0.85, 0.95], [0.1, 0.12, 0.15])] };
}
function tree(x, z, s = 1) { return { p: [x, 0, z], kids: [{ g: 'cyl', p: [0, 0.7 * s, 0], s: [0.25 * s, 1.4 * s, 0.25 * s], c: [0.4, 0.27, 0.15] }, { g: 'ico', p: [0, 1.9 * s, 0], s: [1.4 * s, 1.5 * s, 1.4 * s], c: [0.25, 0.55, 0.25] }] }; }
function building(x, z, w, h, c) {
  const kids = [B([0, h / 2, 0], [w, h, 3], c)];
  for (let y = 1.4; y < h - 0.5; y += 1.6) for (let k = -w / 2 + 0.8; k < w / 2 - 0.3; k += 1.3) kids.push(B([k, y, 1.51], [0.7, 0.9, 0.04], [0.55, 0.7, 0.85], [0.05, 0.07, 0.1]));
  return { p: [x, 0, z], kids };
}
function car(x, z, c, rot = 0) {
  return { p: [x, 0, z], r: [0, rot, 0], kids: [B([0, 0.55, 0], [1.6, 0.6, 3.2], c), B([0, 1.05, -0.2], [1.4, 0.5, 1.6], c), B([0, 1.05, -0.2], [1.42, 0.38, 1.3], [0.6, 0.75, 0.85]),
    ...[[-0.8, 1], [0.8, 1], [-0.8, -1], [0.8, -1]].map(([a, b]) => ({ g: 'cyl', p: [a, 0.32, b], r: [0, 0, Math.PI / 2], s: [0.6, 0.2, 0.6], c: [0.08, 0.08, 0.08] }))] };
}
const SETS = {
  town: (st) => { const o = [B([0, -0.05, 0], [80, 0.1, 80], [0.45, 0.62, 0.35]), B([0, 0, 0], [7, 0.03, 60], [0.62, 0.58, 0.5])];
    const cols = [[0.92, 0.88, 0.78], [0.85, 0.7, 0.55], [0.8, 0.82, 0.75], [0.9, 0.78, 0.65]];
    for (let k = 0; k < 6; k++) o.push(house(-6, 8 - k * 6, cols[k % 4], Math.PI / 2), house(6, 5 - k * 6, cols[(k + 2) % 4], -Math.PI / 2));
    for (let k = 0; k < 6; k++) o.push(tree(-11 + (k % 2) * 22, 12 - k * 7, 1.2));
    o.push({ g: 'cyl', p: [-2.6, 0.25, -14], s: [1.8, 0.5, 1.8], c: [0.62, 0.6, 0.56] }, { g: 'cyl', p: [-2.6, 0.45, -14], s: [1.5, 0.1, 1.5], c: [0.35, 0.6, 0.85], e: [0.05, 0.1, 0.15] }, { g: 'cyl', p: [-2.6, 0.9, -14], s: [0.25, 1.2, 0.25], c: [0.62, 0.6, 0.56] }); // kasaba çeşmesi
    return o; },
  city: (st) => { const o = [B([0, -0.05, 0], [90, 0.1, 90], [0.4, 0.42, 0.45]), B([0, 0, 0], [8, 0.02, 80], [0.22, 0.22, 0.24])];
    for (let k = 0; k < 8; k++) o.push(B([0, 0.01, 30 - k * 8], [0.25, 0.02, 3], [0.95, 0.95, 0.9]));
    const cols = [[0.75, 0.55, 0.45], [0.6, 0.65, 0.72], [0.85, 0.8, 0.7], [0.55, 0.5, 0.6]];
    for (let k = 0; k < 6; k++) o.push(building(-9, 14 - k * 7, 6, 6 + (k % 3) * 3, cols[k % 4]), building(9, 10 - k * 7, 6, 5 + ((k + 1) % 3) * 4, cols[(k + 2) % 4]));
    o.push(car(-2, 6 - (st.t * 3 % 30), [0.85, 0.2, 0.2]), car(2, -14 + (st.t * 2.5 % 30), [0.2, 0.4, 0.8], Math.PI));
    return o; },
  farm: (st) => { const o = [B([0, -0.05, 0], [90, 0.1, 90], [0.55, 0.7, 0.3])];
    for (let r = 0; r < 10; r++) o.push(B([-12, 0.15, 14 - r * 2.5], [14, 0.3, 0.7], [0.75, 0.65, 0.25]));
    for (let k = 0; k < 14; k++) o.push(B([-4.5 + k * 1.5, 0.5, 4], [0.12, 1, 0.12], [0.55, 0.4, 0.25]));
    o.push(B([5, 0.8, 4], [21, 0.08, 0.08], [0.55, 0.4, 0.25]), B([5, 0.4, 4], [21, 0.08, 0.08], [0.55, 0.4, 0.25]));
    o.push({ p: [8, 0, -8], kids: [B([0, 2, 0], [6, 4, 5], [0.7, 0.18, 0.15]), { g: 'cone', p: [0, 5, 0], r: [0, Math.PI / 4, 0], s: [4.6, 2, 4.6], c: [0.3, 0.3, 0.32] }, B([0, 1.2, 2.52], [2, 2.4, 0.04], [0.95, 0.95, 0.9])] });
    for (let k = 0; k < 5; k++) o.push(tree(-18 + k * 9, -20, 1.4));
    return o; },
  office: (st) => { const W = [0.85, 0.83, 0.78], o = [B([0, -0.05, 0], [14, 0.1, 14], [0.45, 0.35, 0.25]), B([0, 2, -6], [14, 4, 0.2], W), B([-7, 2, 0], [0.2, 4, 14], W), B([7, 2, 0], [0.2, 4, 14], W)];
    o.push(B([0, 2.3, -5.88], [4, 1.8, 0.04], [0.65, 0.82, 0.95], [0.3, 0.35, 0.4]), B([0, 0.75, -2.5], [3.2, 0.1, 1.4], [0.45, 0.3, 0.18]), B([-1.4, 0.37, -2.5], [0.1, 0.75, 1.2], [0.4, 0.28, 0.16]), B([1.4, 0.37, -2.5], [0.1, 0.75, 1.2], [0.4, 0.28, 0.16]));
    o.push(B([0.6, 0.86, -2.6], [0.6, 0.06, 0.45], [0.95, 0.95, 0.92]), B([-0.6, 0.9, -2.7], [0.5, 0.12, 0.4], [0.2, 0.2, 0.22]));
    o.push(B([-5.5, 1.2, -5.5], [2, 2.4, 0.8], [0.4, 0.3, 0.2]), { g: 'cyl', p: [0, 3.95, 0], s: [1.2, 0.1, 1.2], c: [1, 1, 0.9], e: [1, 1, 0.9] });
    return o; },
  camp: (st) => { const o = [B([0, -0.05, 0], [90, 0.1, 90], [0.78, 0.65, 0.42])];
    for (let k = 0; k < 4; k++) o.push({ g: 'cone', p: [-8 + k * 5, 1.1, -8 - (k % 2) * 3], r: [0, Math.PI / 4, 0], s: [3, 2.2, 3], c: [0.42, 0.45, 0.28] });
    for (let k = 0; k < 10; k++) o.push({ g: 'ico', p: [-20 + k * 4.5, 0.3, 10 + rnd(k) * 6], s: [1 + rnd(k + 3), 0.6, 1], c: [0.55, 0.5, 0.3] });
    o.push(B([4, 0.4, -4], [1.2, 0.8, 0.8], [0.45, 0.35, 0.2]), B([5.4, 0.4, -4.2], [1.2, 0.8, 0.8], [0.45, 0.35, 0.2]));
    return o; },
  harbor: (st) => { const o = [B([0, -0.6, -20], [120, 0.1, 60], [0.18, 0.42, 0.6], [0.02, 0.05, 0.08]), B([0, -0.05, 12], [90, 0.1, 24], [0.6, 0.55, 0.48])];
    o.push(B([0, -0.1, -2], [6, 0.3, 14], [0.5, 0.36, 0.22]));
    o.push({ p: [-9, -0.3, -14 + Math.sin(st.t) * 0.2], kids: [B([0, 0.6, 0], [3, 1.2, 9], [0.55, 0.2, 0.15]), B([0, 1.8, 1], [2, 1.2, 3], [0.92, 0.9, 0.85]), { g: 'cyl', p: [0, 4, -1], s: [0.15, 5, 0.15], c: [0.4, 0.3, 0.2] }] });
    for (let k = 0; k < 4; k++) o.push(building(-14 + k * 9, 20, 7, 5 + (k % 2) * 3, [[0.8, 0.6, 0.45], [0.7, 0.72, 0.75], [0.85, 0.78, 0.6], [0.65, 0.5, 0.45]][k]));
    for (let k = 0; k < 6; k++) o.push(B([5 + (k % 3) * 1.2, 0.45 + Math.floor(k / 3) * 0.9, 6], [1.1, 0.9, 1.1], [0.55, 0.4, 0.25]));
    return o; },
};

// nesne sahneye "pat" diye girer (hafif taşmalı büyüme)
function popS(p, delay = 0) { const q = Math.max(0, Math.min(1, (p - delay) / 0.12)); const k = q >= 1 ? 1 : 1 + 1.7 * Math.pow(q - 1, 3) + 0.7 * Math.pow(q - 1, 2); const v = Math.max(0.001, q <= 0 ? 0.001 : k); return [v, v, v]; }

// ---------------- aksiyonlar ----------------
const ROLE_OF = (b) => b.role || 'villager';
function act(b, p, t) {
  const A = b.action || 'talk', R = ROLE_OF(b), objs = [], st = {};
  let cam, focus = null, fdir = [0, 0, 1], cdist = 2.6;
  const crowdN = (n, cx, cz, spread, face, pose, role2) => { for (let k = 0; k < n; k++) {
    const x = cx + (rnd(k * 3.1) - 0.5) * spread, z = cz + (rnd(k * 5.7) - 0.5) * spread * 0.7;
    objs.push(person(k % 4 === 0 && role2 ? role2 : 'villager', k, { pos: [x, 0, z], rotY: face + (rnd(k) - 0.5) * 0.6, pose: typeof pose === 'function' ? pose(k) : pose, t: t + k * 0.37 })); } };
  if (A === 'talk') {
    objs.push(person(R, 1, { pos: [-0.9, 0, 0], rotY: Math.PI / 2 - 0.3, pose: 'standing', t, headYaw: Math.sin(t * 2) * 0.2, gesture: p < 0.5 ? 1 : 0 }),
      person(b.role2 || 'villager', 2, { pos: [0.9, 0, 0], rotY: -Math.PI / 2 + 0.3, pose: 'standing', t: t + 1, gazeX: -1, gesture: p >= 0.5 ? 2 : 0 }));
    focus = [p < 0.5 ? -0.9 : 0.9, 1.45, 0]; fdir = p < 0.5 ? [0.5, 0, 0.87] : [-0.5, 0, 0.87];
    const a = -0.3 + p * 0.5; cam = { eye: [Math.sin(a) * 2, 1.9, 5.4], tgt: [0, 1.2, 0], fov: 0.72 };
  } else if (A === 'announce') {
    objs.push(B([0, 0.4, -3], [3, 0.8, 2], [0.5, 0.35, 0.2]), person('official', 0, { pos: [0, 0.8, -3], rotY: 0, pose: 'standing', t, gesture: 1 }));
    focus = [0, 2.25, -3]; cdist = 3.4;
    objs.push({ p: [1.6, 0, -2.6], s: popS(p, 0.15), kids: [B([0, 1, 0], [0.1, 2, 0.1], [0.4, 0.3, 0.2]), B([0, 2.1, 0.06], [1.6, 0.9, 0.06], [0.95, 0.92, 0.8])] });
    crowdN(10, 0, 3, 7, Math.PI, 'standing');
    cam = { eye: [3 - p * 2, 2.6, 7 - p * 1.5], tgt: [0, 1.6, -2.5], fov: 0.75 };
  } else if (A === 'crowd') {
    st.wave = 1; crowdN(18, 0, 0, 10, 0, (k) => (k % 3 ? 'celebrate' : 'standing')); focus = [0, 1.4, 1];
    cam = { eye: [-2.5 + p * 5, 3.2, 9], tgt: [0, 1.2, 0], fov: 0.8 };
  } else if (A === 'dance') {
    for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2 + t * 0.6, r = 2.5 + (k % 2) * 1.4;
      const h = person('villager', k, { pos: [Math.cos(a) * r, Math.abs(Math.sin(t * 6 + k)) * 0.25, Math.sin(a) * r], rotY: -a + Math.sin(t * 5 + k), pose: k % 2 ? 'celebrate' : 'walking', t: t * 1.3 + k });
      h.r[2] = Math.sin(t * 6 + k) * 0.25; objs.push(h); }
    cam = { eye: [Math.sin(p * 1.5 - 0.75) * 3, 3.6, 7.5], tgt: [0, 1, 0], fov: 0.75 }; focus = [Math.cos(t * 0.6) * 2.5, 1.3, Math.sin(t * 0.6) * 2.5];
  } else if (A === 'run') {
    for (let k = 0; k < 7; k++) objs.push(person(k ? 'villager' : R, k, { pos: [(k % 3 - 1) * 1.6, 0, 6 - p * 14 - (k / 3) * 1.8], rotY: Math.PI, pose: 'run', t: t + k * 0.3 }));
    cam = { eye: [3, 2.2, 9 - p * 12], tgt: [0, 1, -2 - p * 12], fov: 0.8 }; focus = [0, 1.3, 6 - p * 14]; fdir = [0, 0, -1];
  } else if (A === 'chase' || A === 'flee' || A === 'animals') {
    // chase: hayvanlar önde kaçar, insanlar arkadan kovalar | flee: insanlar önde kaçar, hayvanlar arkadan gelir | animals: sürü
    const kind = b.creature || 'bird', n = A === 'animals' ? 9 : 6, move = A === 'animals' ? 4 : 12;
    const lead = -2 - p * move, back = 4.5 - p * move;  // önde koşanlar daha uzakta (-z), arkadakiler kameraya yakın
    const animZ = A === 'flee' ? back : lead, pplZ = A === 'flee' ? lead : back;
    for (let k = 0; k < n; k++) objs.push(creature(kind, [(rnd(k * 2) - 0.5) * 7, 0, animZ - rnd(k * 9) * (A === 'animals' ? 6 : 2.5)], Math.PI + (rnd(k) - 0.5) * 0.4, t, k));
    if (A !== 'animals') for (let k = 0; k < 3; k++) objs.push(person(R, k, { pos: [(k - 1) * 1.8, 0, pplZ - rnd(k + 5) * 1.5], rotY: Math.PI, pose: 'run', t: t + k, gesture: A === 'chase' && k === 1 ? 1 : 0 }));
    cam = A === 'animals' ? { eye: [5 - p * 3, 2.4, 9], tgt: [0, 0.8, 0], fov: 0.75 } : { eye: [4, 2.8, back + 8], tgt: [0, 0.9, (lead + back) / 2], fov: 0.8 };
    focus = A === 'animals' ? [0, 0.6, 2 - p * 4] : [0, 1.2, pplZ - rnd(6) * 1.5]; fdir = A === 'animals' ? [0, 0, 1] : [0.35, 0.25, -0.9]; cdist = A === 'animals' ? 2.6 : 4.2;
  } else if (A === 'money') {
    objs.push(person(R, 0, { pos: [0, 0, 0], rotY: 0, pose: p > 0.3 ? 'celebrate' : 'standing', t }));
    for (let k = 0; k < 30; k++) { const s = k * 3.3, f = (t * 0.6 + rnd(s)) % 1;
      objs.push({ g: 'cyl', p: [(rnd(s + 1) - 0.5) * 4, 4 - f * 4, (rnd(s + 2) - 0.5) * 3], r: [t * 4 + s, 0, 0.6], s: [0.3, 0.05, 0.3], c: [0.95, 0.78, 0.2], e: [0.3, 0.22, 0.02] }); }
    cam = { eye: [0, 1.8, 4.5 - p], tgt: [0, 1.4, 0], fov: 0.75 }; focus = [0, 1.5, 0];
  } else if (A === 'flood') {
    const C = b.color === 'brown' ? [0.32, 0.16, 0.06] : b.color === 'white' ? [0.92, 0.93, 0.96] : b.color === 'red' ? [0.6, 0.1, 0.08] : [0.2, 0.4, 0.65];
    const front = -22 + ease(p) * 24;  // dalga uzaktan kameraya doğru gelir
    objs.push({ g: 'box', p: [0, 1.4 + Math.sin(t * 3) * 0.1, front - 15], s: [26, 2.8 + p * 1.5, 30], c: C, e: V.mul(C, 0.15) });
    for (let k = 0; k < 13; k++) objs.push({ g: 'ico', p: [-12 + k * 2, 3 + Math.sin(t * 4 + k) * 0.35, front], s: [1.8, 1.4, 1.4], c: C });
    for (let k = 0; k < 5; k++) objs.push(person('villager', k, { pos: [(k - 2) * 1.5, 0, front + 4 + k * 0.6], rotY: 0, pose: 'run', t: t + k }));
    cam = { eye: [4, 3, front + 16], tgt: [0, 1.4, front + 2], fov: 0.8 }; focus = [0, 1.4, front + 5];
  } else if (A === 'breed') { // kafesler/kasalar içinde hayvanlar, biri besliyor
    const kind = b.creature || 'snake';
    for (let k = 0; k < 6; k++) { const x = -3.75 + (k % 3) * 2.5, z = -1.5 - Math.floor(k / 3) * 2.4;
      const cage = [B([0, 0.05, 0], [2, 0.1, 1.6], [0.5, 0.36, 0.2]), B([0, 0.6, -0.8], [2, 1.1, 0.06], [0.55, 0.4, 0.22]), B([-1, 0.6, 0], [0.06, 1.1, 1.6], [0.55, 0.4, 0.22]), B([1, 0.6, 0], [0.06, 1.1, 1.6], [0.55, 0.4, 0.22])];
      for (let q = -0.7; q <= 0.71; q += 0.35) cage.push(B([q, 0.6, 0.8], [0.04, 1.1, 0.04], [0.3, 0.3, 0.3]));
      objs.push({ p: [x, 0, z], s: popS(p, 0.05 + k * 0.07), kids: cage });
      for (let j = 0; j < 2; j++) objs.push(creature(kind, [x + (j - 0.5) * 0.7, 0.1, z + (rnd(k + j) - 0.5) * 0.6], rnd(k * 3 + j) * 6, t, k * 2 + j)); }
    objs.push(person(R, 0, { pos: [Math.sin(t * 0.8) * 3, 0, -6.4], rotY: 0, pose: 'walking', t }));
    cam = { eye: [3 - p * 2, 3.2, 6.5], tgt: [0, 0.6, -2], fov: 0.75 }; focus = [-1.25, 0.5, -1.5]; fdir = [0.2, 0.6, 0.78]; cdist = 4.6;
  } else if (A === 'release') { // kasalar açılır, hayvanlar sokağa yayılır, insanlar kaçar
    const kind = b.creature || 'snake';
    for (let k = 0; k < 4; k++) objs.push(B([-3 + k * 2, 0.45, -4], [1.4, 0.9, 1.2], [0.55, 0.4, 0.22]), B([-3 + k * 2, 0.95 + ease(p * 2) * 0.6, -4 - ease(p * 2) * 0.5], [1.4, 0.08, 1.2], [0.5, 0.36, 0.2], undefined, { r: [-ease(p * 2) * 1.2, 0, 0] }));
    for (let k = 0; k < 16; k++) { const a = rnd(k * 7) * Math.PI - Math.PI / 2, r = ease(Math.min(1, p * 1.3)) * (3 + rnd(k) * 6);
      objs.push(creature(kind, [-3 + (k % 4) * 2 + Math.sin(a) * r, 0, -4 + Math.cos(a) * r], a, t, k)); }
    for (let k = 0; k < 4; k++) objs.push(person('villager', k, { pos: [(k - 1.5) * 1.8, 0, 2 + p * 6], rotY: 0, pose: 'run', t: t + k }));
    cam = { eye: [2, 3.6, 11], tgt: [0, 0.5, -1], fov: 0.8 }; focus = [0, 0.4, -1 + p * 3]; fdir = [0.3, 0.5, 0.8]; cdist = 5;
  } else if (A === 'reward') { // yetkili para kesesi verir
    objs.push(person('official', 0, { pos: [-0.8, 0, 0], rotY: Math.PI / 2, pose: 'standing', t }), person('villager', 1, { pos: [0.8, 0, 0], rotY: -Math.PI / 2, pose: p > 0.5 ? 'celebrate' : 'standing', t }));
    const bag = V.lerp([-0.45, 1.0, 0.3], [0.45, 1.0 + (p > 0.5 ? 0.9 : 0), 0.3], ease(Math.min(1, p * 2)));
    objs.push({ g: 'ico', p: bag, s: [0.35, 0.4, 0.35], c: [0.75, 0.6, 0.3] }, { g: 'cyl', p: [bag[0], bag[1] + 0.22, bag[2]], s: [0.15, 0.1, 0.15], c: [0.6, 0.45, 0.2] });
    if (p > 0.5) for (let k = 0; k < 10; k++) { const s2 = k * 2.1, f = (t + rnd(s2)) % 1; objs.push({ g: 'cyl', p: [0.8 + (rnd(s2) - 0.5) * 1.5, 2.6 - f * 2.4, (rnd(s2 + 1) - 0.5)], r: [t * 4 + s2, 0, 0.5], s: [0.2, 0.04, 0.2], c: [0.95, 0.78, 0.2], e: [0.3, 0.22, 0.02] }); }
    cam = { eye: [0.4, 1.8, 5.6 - p * 0.6], tgt: [0, 1.15, 0], fov: 0.72 }; focus = [0.2, 1.3, 0];
  } else if (A === 'think') {
    objs.push(person(R, 0, { pos: [0, 0, 0], rotY: 0.2, pose: 'standing', t, headPitch: -0.15, gazeY: 1, gesture: 2 })); focus = [0, 1.5, 0];
    st.question = 1;
    cam = { eye: [0.8, 1.7, 3.6 - p * 0.8], tgt: [0, 1.5, 0], fov: 0.7 };
  } else { // wide: genel plan
    crowdN(6, 0, 2, 12, 0, 'walking');
    cam = { eye: [1.5 - p * 3, 8.5, 22 - p * 4], tgt: [0, 0.5, -4], fov: 0.8 };
  }
  return { st, objs, cam, focus, fdir, cdist };
}

window.renderStory = (t, ctx) => {
  const { gc, ox, octx, out, SPEC } = ctx;
  const W = ctx.oc.width, H = ctx.oc.height, beats = SPEC.beats;
  let bi = 0; for (let i = 0; i < beats.length; i++) if (beats[i].start <= t + 1e-6) bi = i;
  const b = beats[bi], p = Math.min(1, (t - b.start) / b.dur);
  const setName = SETS[b.set] ? b.set : 'town';
  const { st, objs, cam: cam0, focus, fdir, cdist } = act(b, p, t);
  // çekimler: uzun sahne 2 açıya bölünür (geniş -> yakın ya da tersi); ilk sahne havadan açılır
  const nShots = b.dur >= 3.2 ? 2 : 1, si = Math.min(nShots - 1, Math.floor(p * nShots)), q = p * nShots - si;
  const side = bi % 2 ? -1 : 1, closeFirst = bi % 3 === 1;
  let cam = cam0;
  const useClose = focus && nShots === 2 && (closeFirst ? si === 0 : si === 1);
  if (bi === 0 && si === 0 && setName !== 'office') cam = { eye: [9 - q * 7, 15 - q * 9, 26 - q * 12], tgt: [0, 0.5, -3 + q * 2], fov: 0.8 };
  else if (useClose) { const e = ease(q); const d = V.norm(fdir), pr = [-d[2], 0, d[0]], dist = cdist - 0.7 * e, off = side * (0.9 - 0.3 * e);
    cam = { eye: [focus[0] + d[0] * dist + pr[0] * off, focus[1] + 0.15 + 0.1 * e + d[1] * dist, focus[2] + d[2] * dist + pr[2] * off], tgt: [focus[0], focus[1] - 0.05, focus[2]], fov: 0.62 }; }
  if (setName === 'office' && cam.eye[2] > 6) { cam.eye = [cam.eye[0] * 0.4, Math.min(cam.eye[1], 2.6), 5.5]; }
  if (q < 0.18 && (bi > 0 || si > 0)) cam = { ...cam, fov: cam.fov * (1 + 0.12 * (1 - ease(q / 0.18))) };  // kesmede zoom vuruşu
  const scene = [...SETS[setName]({ t }), ...objs];
  cam.eye = V.add(cam.eye, [noise(t, 1) * 0.02, noise(t, 2) * 0.02, 0]);
  const env = setName === 'office' ? { amb: [0.42, 0.42, 0.45], dirD: [0.2, -1, -0.5], dirC: [0.6, 0.58, 0.52], fog: [0.6, 0.6, 0.6], fogD: 0.006, grain: 0.006, gamma: 1.75, lights: [{ p: [0, 3.6, 0], c: [0.7, 0.68, 0.6], r: 9 }] } : { ...SKY, lights: [] };
  ENGINE.frame(cam, env, scene, t);
  ox.clearRect(0, 0, W, H);
  const g = ox.createRadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.85); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(20,10,0,0.35)'); ox.fillStyle = g; ox.fillRect(0, 0, W, H);
  if (bi === 0 && t < 0.5) { ox.fillStyle = `rgba(0,0,0,${1 - t / 0.5})`; ox.fillRect(0, 0, W, H); }
  const acc = SPEC.accent || '#ffb02e';
  ox.font = '30px Anton'; ox.textAlign = 'left'; ox.fillStyle = acc; ox.fillText(SPEC.series || 'TRUE STORIES', 34, 64);
  if (b.year) { ox.font = '34px Anton'; ox.textAlign = 'right'; const tw = ox.measureText(b.year).width + 34; ox.fillStyle = 'rgba(10,8,4,0.7)'; rr(ox, 0, W - 34 - tw, 30, tw, 50, 14); ox.fill(); ox.fillStyle = '#fff'; ox.fillText(b.year, W - 51, 68); }
  if (st.question) { const k = ease(p * 3); ox.globalAlpha = k; ox.font = '150px Anton'; ox.textAlign = 'center'; ox.fillStyle = acc; ox.fillText('?', W * 0.68, H * 0.36 - Math.sin(t * 3) * 10); ox.globalAlpha = 1; }
  if (b.card && b.kind !== 'reveal') {
    const k = ease(Math.min(1, (t - b.start) / 0.35));
    ox.font = '78px Anton'; const tw = Math.min(W - 80, ox.measureText(b.card.toUpperCase()).width + 70);
    const x = (W - tw) / 2, y = 120 - (1 - k) * 60;
    ox.globalAlpha = k; ox.fillStyle = 'rgba(14,10,4,0.82)'; rr(ox, 0, x, y, tw, 112, 22); ox.fill();
    ox.strokeStyle = acc; ox.lineWidth = 5; ox.stroke(); ox.fillStyle = '#ffe14d'; ox.textAlign = 'center'; ox.fillText(b.card.toUpperCase(), W / 2, y + 86, W - 120); ox.globalAlpha = 1;
  }
  if (b.kind === 'reveal') { // cevap kartı (yatayda kutu daha yüksek, yazılar sığsın)
    const k = ease(Math.min(1, (t - b.start) / 0.5)), sc = 0.7 + 0.3 * k, land = W > H;
    const y0 = land ? H * 0.2 : H * 0.28, bh = land ? H * 0.6 : H * 0.4, o = land ? [75, 215, 360] : [80, 200, 340];
    ox.globalAlpha = k; ox.fillStyle = 'rgba(8,6,2,0.8)'; ox.fillRect(0, y0, W, bh);
    ox.textAlign = 'center'; ox.fillStyle = '#fff'; ox.font = '40px Anton'; ox.fillText("IT'S CALLED", W / 2, y0 + o[0]);
    ox.save(); ox.translate(W / 2, y0 + o[1]); ox.scale(sc, sc); ox.fillStyle = acc; ox.font = '84px Anton';
    const lines = wrapText(ox, b.card, W - 90).slice(0, 2); lines.forEach((l, i) => ox.fillText(l, 0, (i - (lines.length - 1) / 2) * 90)); ox.restore();
    ox.fillStyle = '#ffe14d'; ox.font = '42px Anton'; ox.fillText('DID YOU KNOW THIS?  YES / NO', W / 2, y0 + o[2], W - 60); ox.globalAlpha = 1;
  }
  if (b.kind === 'question') { // son kart: "Bu olayın adı ne?"
    const k = ease(p * 2.5); ox.globalAlpha = k; ox.fillStyle = 'rgba(8,6,2,0.78)'; ox.fillRect(0, H * 0.3, W, H * 0.34);
    ox.textAlign = 'center'; ox.fillStyle = acc; ox.font = '44px Anton'; ox.fillText('CAN YOU NAME THIS EVENT?', W / 2, H * 0.3 + 90);
    ox.fillStyle = '#fff'; ox.font = '92px Anton'; ox.fillText('? ? ?', W / 2, H * 0.3 + 205);
    ox.font = '40px Anton'; ox.fillStyle = '#ffe14d'; ox.fillText('THINK FAST...', W / 2, H * 0.3 + 280); ox.globalAlpha = 1;
  }
  octx.imageSmoothingEnabled = true; octx.imageSmoothingQuality = 'high'; octx.drawImage(gc, 0, 0, out.width, out.height); octx.drawImage(ctx.oc, 0, 0);
  return out.toDataURL('image/jpeg', 0.9);
};
window.STORY = { SETS: Object.keys(SETS), ACTIONS: ['talk', 'announce', 'crowd', 'dance', 'run', 'chase', 'flee', 'animals', 'breed', 'release', 'reward', 'money', 'flood', 'think', 'wide'], CREATURES: ['bird', 'snake', 'rat', 'rabbit'], ROLES: Object.keys(ROLE) };
})();
