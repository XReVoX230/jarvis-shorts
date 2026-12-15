// Gerilim dizisi yönetmeni: setler, karakter, çekimler, olaylar ve 2D katman (telefon, başlık, seçim).
(() => {
'use strict';
const { V } = window.ENGINE;
const rnd = (s) => { let x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); };
const ease = (p) => { p = Math.max(0, Math.min(1, p)); return p * p * (3 - 2 * p); };
const noise = (t, k) => Math.sin(t * 1.7 + k) * 0.5 + Math.sin(t * 3.1 + k * 2.3) * 0.3 + Math.sin(t * 7.3 + k * 4.1) * 0.2;

// ---------------- karakter ----------------
const SKIN0 = [0.95, 0.74, 0.6], HOOD0 = [0.32, 0.38, 0.72], PANTS0 = [0.17, 0.18, 0.24], HAIR0 = [0.22, 0.13, 0.07];
function hero(o) {
  // o: { pos, rotY, pose, t, wide (göz açıklığı), gazeX, gazeY, headYaw, phone }
  const t = o.t, br = Math.sin(t * 2.2) * 0.012, wide = o.wide || 1;
  const K = o.kit || {}; const SKIN = K.skin || SKIN0, HOOD = K.top || HOOD0, PANTS = K.pants || PANTS0, HAIR = K.hair || HAIR0, BOOT = K.boots || [0.9, 0.9, 0.92];
  const walk = o.pose === 'walking' ? Math.sin(t * 6) : o.pose === 'run' ? Math.sin(t * 11) * 1.5 : 0;
  const kick = o.kick || 0; // 0..1: 0-0.5 geri çekme, 0.5-1 vuruş
  const kickA = kick > 0 ? (kick < 0.5 ? kick * 2 * 0.9 : (1 - (kick - 0.5) * 2) * 0.9 - (kick - 0.5) * 2 * 1.4) : 0;
  const up = o.pose === 'celebrate';
  const crouch = o.pose === 'hiding' ? 0.35 : o.pose === 'sitting' ? 0.42 : 0;
  const headYaw = (o.headYaw || 0) + Math.sin(t * 0.7) * 0.06;
  const eye = (x) => ({ p: [x, 0.03, 0.27], kids: [
    { g: 'ico', s: [0.12 * wide, 0.14 * wide, 0.06], c: [0.97, 0.97, 0.97] },
    { g: 'ico', p: [(o.gazeX || 0) * 0.025, (o.gazeY || 0) * 0.025, 0.03], s: [0.06, 0.07, 0.03], c: [0.05, 0.05, 0.08] } ] });
  const head = { p: [0, 1.48 - crouch + br, 0], r: [o.headPitch || 0, headYaw, 0], kids: [
    { g: 'ico', s: [0.62, 0.6, 0.58], c: SKIN },
    { g: 'ico', p: [0, 0.13, -0.04], s: [0.66, 0.42, 0.62], c: HAIR },
    eye(-0.11), eye(0.11),
    { g: 'box', p: [0, -0.13, 0.28], s: [0.08, 0.02, 0.02], c: [0.5, 0.25, 0.25] } ] };
  const phoneArm = o.phone ? -1.15 : 0;
  const arm = (x, a) => ({ p: [x, 1.18 - crouch, 0], r: [a, 0, x < 0 ? 0.08 : -0.08], kids: [{ g: 'box', p: [0, -0.24, 0], s: [0.13, 0.48, 0.14], c: HOOD },
    { g: 'ico', p: [0, -0.5, 0], s: [0.13, 0.13, 0.13], c: SKIN },
    ...(o.phone && x > 0 ? [{ g: 'box', p: [0, -0.56, 0.06], s: [0.1, 0.17, 0.015], c: [0.05, 0.05, 0.06], e: [0.55, 0.65, 0.85] }] : [])] });
  const leg = (x, a) => ({ p: [x, 0.62 - crouch * 0.4, 0], r: [a, 0, 0], kids: [{ g: 'box', p: [0, -0.15, 0], s: [0.17, 0.3, 0.18], c: PANTS }, { g: 'box', p: [0, -0.42, 0], s: [0.15, 0.3, 0.16], c: K.socks || PANTS }, { g: 'box', p: [0, -0.6, 0.05], s: [0.18, 0.08, 0.26], c: BOOT }] });
  const kids = [
    { g: 'box', p: [0, 0.93 - crouch + br, 0], s: [0.5, 0.6, 0.3], c: HOOD },
    head, arm(-0.32, up ? -2.9 + Math.sin(t * 8) * 0.2 : o.gesture === 2 ? -1.0 + Math.sin(t * 2.6 + 1) * 0.35 : walk * 0.5), arm(0.32, up ? -2.9 - Math.sin(t * 8) * 0.2 : o.gesture ? -1.35 + Math.sin(t * 3.2) * 0.35 : o.phone ? phoneArm : -walk * 0.5),
  ];
  if (K.number) kids.push({ g: 'box', p: [0, 0.98 - crouch + br, -0.16], s: [0.2, 0.22, 0.01], c: [1, 1, 1] });
  if (o.pose !== 'sitting' && o.pose !== 'hiding') kids.push(leg(-0.12, -walk * 0.6), leg(0.12, kick ? kickA : walk * 0.6));
  else kids.push({ g: 'box', p: [0, 0.45, 0.22], s: [0.4, 0.16, 0.5], c: PANTS });
  const jump = up ? Math.abs(Math.sin(t * 5)) * 0.25 : 0;
  return { p: [o.pos[0], o.pos[1] + jump, o.pos[2]], r: [0, o.rotY || 0, o.roll || 0], kids };
}
function figure(pos, rotY, t, glow = 1) {
  const D = [0.015, 0.015, 0.02];
  return { p: pos, r: [0, rotY, 0], kids: [
    { g: 'box', p: [0, 1.25, 0], s: [0.42, 1.3, 0.22], c: D, unlit: 1 },
    { g: 'ico', p: [0, 2.12, 0], s: [0.42, 0.5, 0.42], c: D, unlit: 1 },
    { g: 'box', p: [-0.3, 1.3, 0], r: [0, 0, 0.05], s: [0.1, 1.2, 0.1], c: D, unlit: 1 },
    { g: 'box', p: [0.3, 1.3, 0], r: [0, 0, -0.05], s: [0.1, 1.2, 0.1], c: D, unlit: 1 },
    { g: 'box', p: [-0.1, 0.35, 0], s: [0.12, 0.7, 0.12], c: D, unlit: 1 }, { g: 'box', p: [0.1, 0.35, 0], s: [0.12, 0.7, 0.12], c: D, unlit: 1 },
    { g: 'ico', p: [-0.09, 2.15, 0.2], s: [0.06, 0.035, 0.02], c: [0, 0, 0], e: [glow, glow * 0.95, glow * 0.8] },
    { g: 'ico', p: [0.09, 2.15, 0.2], s: [0.06, 0.035, 0.02], c: [0, 0, 0], e: [glow, glow * 0.95, glow * 0.8] } ] };
}

// ---------------- setler ----------------
const B = (p, s, c, e, extra = {}) => ({ g: 'box', p, s, c, e, ...extra });
const SETS = {
  bedroom: {
    env: { amb: [0.1, 0.1, 0.2], dirD: [0.4, -0.6, 0.9], dirC: [0.12, 0.16, 0.32], fog: [0.02, 0.02, 0.05], fogD: 0.05 },
    anchors: { char: [-1.35, 0, -1.2], head: [-1.35, 0.78, -1.85], door: [2.45, 1.0, 0.5], window: [0.6, 1.7, -2.95], end: [2.45, 1.0, 0.5], figure: [3.2, 0, 0.5], figureRot: -Math.PI / 2 },
    build(st) {
      const door = { p: [2.48, 0, 0.05], r: [0, -(st.doorOpen || 0) * 1.1, 0], kids: [B([0, 1.0, 0.45], [0.06, 2.0, 0.9], [0.32, 0.22, 0.16]), B([-0.06, 1.0, 0.8], [0.06, 0.08, 0.06], [0.7, 0.6, 0.3])] };
      return [
        B([0, -0.05, 0], [5, 0.1, 6], [0.22, 0.17, 0.2]), B([0, 2.85, 0], [5, 0.1, 6], [0.13, 0.12, 0.2]),
        B([-2.55, 1.4, 0], [0.1, 2.8, 6], [0.25, 0.24, 0.42]), B([2.55, 1.4, -1.7], [0.1, 2.8, 2.6], [0.25, 0.24, 0.42]), B([2.55, 1.4, 2.0], [0.1, 2.8, 2.0], [0.25, 0.24, 0.42]),
        B([2.55, 2.45, 0.5], [0.1, 0.8, 0.95], [0.25, 0.24, 0.42]),
        B([0, 1.4, -3.05], [5, 2.8, 0.1], [0.27, 0.25, 0.45]),
        // pencere + ay ışığı
        B([0.6, 1.7, -2.99], [1.3, 1.1, 0.05], [0.1, 0.1, 0.12]), B([0.6, 1.7, -2.97], [1.15, 0.95, 0.02], [0, 0, 0], [0.18, 0.24, 0.42]),
        B([0.6, 1.7, -2.95], [0.05, 0.95, 0.03], [0.1, 0.1, 0.12]), B([0.6, 1.7, -2.95], [1.15, 0.05, 0.03], [0.1, 0.1, 0.12]),
        // yatak
        B([-1.4, 0.22, -1.0], [1.3, 0.44, 2.2], [0.35, 0.24, 0.18]), B([-1.4, 0.5, -1.0], [1.2, 0.14, 2.1], [0.85, 0.85, 0.9]),
        B([-1.4, 0.62, -1.85], [0.8, 0.14, 0.4], [0.9, 0.9, 0.95]), B([-1.4, 1.0, -2.1], [1.3, 1.0, 0.08], [0.35, 0.24, 0.18]),
        // komodin + lamba
        B([-0.35, 0.3, -2.5], [0.5, 0.6, 0.45], [0.35, 0.24, 0.18]), { g: 'cyl', p: [-0.35, 0.72, -2.5], s: [0.08, 0.25, 0.08], c: [0.6, 0.6, 0.6] },
        { g: 'cone', p: [-0.35, 0.92, -2.5], s: [0.32, 0.22, 0.32], c: [0.9, 0.8, 0.6], e: st.lamp ? [0.9, 0.7, 0.35] : [0, 0, 0] },
        // halı, masa, poster
        B([0.6, 0.0, 0.2], [1.8, 0.02, 1.3], [0.45, 0.18, 0.25]), B([1.6, 0.4, -2.4], [1.4, 0.06, 0.7], [0.4, 0.3, 0.22]), B([1.6, 0.2, -2.4], [1.3, 0.4, 0.6], [0.3, 0.22, 0.16]),
        B([1.6, 0.55, -2.5], [0.5, 0.3, 0.03], [0.05, 0.05, 0.06], [0.05, 0.08, 0.12]), B([-2.49, 1.7, 0.6], [0.02, 0.7, 0.5], [0.7, 0.3, 0.3]),
        // kapı ve aralığından sızan ışık
        door, B([2.62, 1.0, 0.5], [0.02, 2.0, 0.9], [0, 0, 0], st.hallLight ? [0.95, 0.72, 0.42] : [0.02, 0.02, 0.03]),
      ];
    },
    lights(st, t) {
      const L = [{ p: [0.6, 1.7, -2.4], c: [0.25, 0.35, 0.6], r: 5 }];
      if (st.lamp) L.push({ p: [-0.35, 1.1, -2.3], c: [0.9 * st.flick, 0.65 * st.flick, 0.35 * st.flick], r: 4.5 });
      if (st.hallLight) L.push({ p: [2.9, 1.4, 0.5], c: [0.7, 0.5, 0.3].map((x) => x * (st.doorOpen || 0.15)), r: 5 });
      return L;
    },
    shots: {
      wide: { eye: [1.7, 1.8, 2.5], tgt: [-0.6, 0.9, -1.3], fov: 0.95 },
      door: { eye: [-0.6, 1.3, -0.6], tgt: [2.5, 1.1, 0.5], fov: 0.8 },
      window: { eye: [-0.4, 1.2, 0.2], tgt: [0.6, 1.65, -3], fov: 0.8 },
    },
  },
  hallway: {
    env: { amb: [0.08, 0.08, 0.12], dirD: [0, -1, 0], dirC: [0, 0, 0], fog: [0.01, 0.01, 0.02], fogD: 0.11 },
    anchors: { char: [0, 0, 0.5], head: [0, 1.48, 0.5], door: [1.05, 1.0, -4], window: [0, 1.4, -11.8], end: [0, 1.2, -8], figure: [0, 0, -7.2], figureRot: 0 },
    build(st) {
      const o = [B([0, -0.05, -5], [2.2, 0.1, 16], [0.26, 0.2, 0.16]), B([0, 2.65, -5], [2.2, 0.1, 16], [0.15, 0.14, 0.15]),
        B([-1.1, 1.3, -5], [0.1, 2.6, 16], [0.38, 0.34, 0.3]), B([1.1, 1.3, -5], [0.1, 2.6, 16], [0.38, 0.34, 0.3]), B([0, 1.3, -12.6], [2.2, 2.6, 0.1], [0.05, 0.05, 0.06])];
      for (let k = 0; k < 4; k++) {
        const z = -1.5 - k * 3, x = k % 2 ? -1.04 : 1.04;
        o.push(B([x, 1.0, z], [0.04, 2.0, 0.9], [0.3, 0.2, 0.14]), B([x * 0.99, 1.0, z + 0.35], [0.06, 0.06, 0.06], [0.7, 0.6, 0.3]));
        o.push(B([-x, 1.6, z + 1], [0.03, 0.5, 0.7], [0.2, 0.25, 0.3]));
        o.push({ g: 'cyl', p: [0, 2.55, -k * 4], s: [0.3, 0.06, 0.3], c: [0.9, 0.9, 0.8], e: [0.8 * st.flick, 0.75 * st.flick, 0.55 * st.flick] });
      }
      o.push(B([0, 1.05, -12.5], [0.95, 2.1, 0.05], [0, 0, 0], [0.005, 0.005, 0.01]));
      return o;
    },
    lights(st) { return [0, 1, 2].map((k) => ({ p: [0, 2.3, -k * 4], c: [0.85 * st.flick, 0.75 * st.flick, 0.55 * st.flick], r: 4.2 })); },
    shots: { wide: { eye: [0.6, 1.7, 3.2], tgt: [0, 1.1, -6], fov: 0.9 }, door: { eye: [-0.6, 1.4, -1.5], tgt: [1.05, 1.0, -4], fov: 0.8 }, window: { eye: [0, 1.5, 1.8], tgt: [0, 1.2, -11.5], fov: 0.6 } },
  },
  street_night: {
    env: { amb: [0.08, 0.09, 0.14], dirD: [0.3, -0.8, 0.4], dirC: [0.1, 0.12, 0.22], fog: [0.04, 0.045, 0.07], fogD: 0.06 },
    anchors: { char: [0, 0, 1], head: [0, 1.48, 1], door: [-4.2, 1.0, -5], window: [4.2, 2.2, -8], end: [0, 1.2, -14], figure: [1.6, 0, -9], figureRot: 0 },
    build(st) {
      const o = [B([0, -0.05, -10], [30, 0.1, 40], [0.12, 0.14, 0.12]), B([0, -0.02, -10], [4, 0.06, 40], [0.12, 0.12, 0.14]), B([0, 0, -10], [0.15, 0.07, 40], [0.6, 0.6, 0.5])];
      for (let k = 0; k < 4; k++) for (const sd of [-1, 1]) {
        const z = -2 - k * 6, x = sd * 5;
        o.push(B([x, 1.6, z], [3, 3.2, 4], [0.3 + rnd(k + sd) * 0.15, 0.25, 0.28]), { g: 'cone', p: [x, 3.8, z], s: [3.6, 1.3, 4.6], c: [0.3, 0.12, 0.12] });
        o.push(B([x - sd * 1.52, 2.1, z - 0.6], [0.04, 0.6, 0.6], [0, 0, 0], rnd(k * 3 + sd) > 0.4 ? [0.85, 0.65, 0.3] : [0.03, 0.03, 0.04]));
      }
      for (let k = 0; k < 8; k++) o.push({ g: 'cone', p: [(rnd(k) - 0.5) * 22, 2.2, -4 - k * 3.5], s: [1.6, 3.4, 1.6], c: [0.08, 0.2, 0.12] }, { g: 'cyl', p: [(rnd(k) - 0.5) * 22, 0.4, -4 - k * 3.5], s: [0.2, 0.8, 0.2], c: [0.25, 0.18, 0.12] });
      o.push({ g: 'cyl', p: [1.8, 1.6, -3], s: [0.1, 3.2, 0.1], c: [0.2, 0.2, 0.22] }, B([1.5, 3.2, -3], [0.7, 0.1, 0.2], [0.2, 0.2, 0.22], [0.9 * st.flick, 0.8 * st.flick, 0.5 * st.flick]));
      return o;
    },
    lights(st) { return [{ p: [1.4, 3.0, -3], c: [1.0 * st.flick, 0.85 * st.flick, 0.55 * st.flick], r: 7 }]; },
    shots: { wide: { eye: [1.2, 1.9, 5], tgt: [0, 1.0, -5], fov: 0.95 }, door: { eye: [0.5, 1.5, 0], tgt: [-4.2, 1.5, -5], fov: 0.8 }, window: { eye: [-0.5, 1.6, 0.5], tgt: [4.2, 2.2, -8], fov: 0.7 } },
  },
  forest_night: {
    env: { amb: [0.06, 0.08, 0.1], dirD: [0.2, -0.9, 0.3], dirC: [0.12, 0.16, 0.25], fog: [0.03, 0.045, 0.06], fogD: 0.09 },
    anchors: { char: [0, 0, 1], head: [0, 1.48, 1], door: [-2, 1.2, -4], window: [2.5, 1.5, -6], end: [0, 1.2, -12], figure: [2.2, 0, -7], figureRot: -0.3 },
    build() {
      const o = [B([0, -0.05, -8], [40, 0.1, 40], [0.1, 0.16, 0.1]), B([0, -0.01, -8], [1.6, 0.04, 40], [0.22, 0.18, 0.13])];
      for (let k = 0; k < 46; k++) {
        const x = (rnd(k * 2) - 0.5) * 24, z = 2 - rnd(k * 2 + 1) * 24; if (Math.abs(x) < 1.6) continue;
        const h = 3 + rnd(k) * 3;
        o.push({ g: 'cone', p: [x, h / 2 + 0.6, z], s: [1.4 + rnd(k + 9), h, 1.4 + rnd(k + 9)], c: [0.06, 0.16 + rnd(k) * 0.06, 0.1] }, { g: 'cyl', p: [x, 0.4, z], s: [0.22, 0.8, 0.22], c: [0.2, 0.14, 0.1] });
      }
      return o;
    },
    lights() { return []; },
    shots: { wide: { eye: [0.8, 1.8, 4.5], tgt: [0, 1.0, -5], fov: 0.95 }, door: { eye: [0.8, 1.5, 0.5], tgt: [-2, 1.2, -4], fov: 0.8 }, window: { eye: [-0.6, 1.5, 0.8], tgt: [2.5, 1.5, -6], fov: 0.75 } },
  },
};

// ---------------- 2D katman ----------------
function rr(x, ctx, a, b, w, h, r) { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + w, b, a + w, b + h, r); x.arcTo(a + w, b + h, a, b + h, r); x.arcTo(a, b + h, a, b, r); x.arcTo(a, b, a + w, b, r); x.closePath(); }
function wrapText(x, text, maxW) { const words = String(text).split(/\s+/), lines = []; let cur = '';
  for (const w of words) { const n = cur ? cur + ' ' + w : w; if (x.measureText(n).width > maxW && cur) { lines.push(cur); cur = w; } else cur = n; } if (cur) lines.push(cur); return lines; }

function overlay(x, W, H, st) {
  // vinyet
  const g = x.createRadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.75); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,0.7)');
  x.fillStyle = g; x.fillRect(0, 0, W, H);
  if (st.black > 0) { x.fillStyle = `rgba(0,0,0,${st.black})`; x.fillRect(0, 0, W, H); }
  if (st.title > 0) {
    x.globalAlpha = st.title; x.textAlign = 'center'; x.fillStyle = '#fff'; let fs = 120; x.font = `${fs}px Anton`; while (fs > 40 && x.measureText(st.series).width > W - 70) { fs -= 6; x.font = `${fs}px Anton`; } x.fillText(st.series, W / 2, H * 0.42);
    x.font = '40px Anton'; x.fillStyle = st.accent; x.fillText(st.sub || `EPISODE ${st.episode}`, W / 2, H * 0.42 + 64); x.globalAlpha = 1;
  }
  if (st.phone && st.phoneA > 0) {
    x.globalAlpha = st.phoneA;
    const pw = W * 0.62, ph = pw * 1.25, px = (W - pw) / 2, py = H * 0.2 + (1 - st.phoneA) * 40;
    x.fillStyle = '#0b0c10'; rr(x, 0, px, py, pw, ph, 38); x.fill(); x.strokeStyle = '#2a2d36'; x.lineWidth = 6; x.stroke();
    x.fillStyle = '#1b2233'; rr(x, 0, px + 18, py + 18, pw - 36, ph - 36, 26); x.fill();
    x.fillStyle = '#9aa7c7'; x.font = '30px Anton'; x.textAlign = 'center'; x.fillText(st.clock || '3:17', W / 2, py + 80);
    const bx = px + 34, bw = pw - 68; x.font = '34px Anton'; x.textAlign = 'left';
    const lines = wrapText(x, st.phone, bw - 40).slice(0, 5); const bh = 70 + lines.length * 42;
    x.fillStyle = 'rgba(255,255,255,0.92)'; rr(x, 0, bx, py + 130, bw, bh, 22); x.fill();
    x.fillStyle = '#c0392b'; x.font = '24px Anton'; x.fillText(st.phoneFrom || 'UNKNOWN', bx + 20, py + 168);
    x.fillStyle = '#111'; x.font = '34px Anton'; lines.forEach((l, i) => x.fillText(l, bx + 20, py + 210 + i * 42));
    x.globalAlpha = 1;
  }
  if (st.choice) {
    x.fillStyle = 'rgba(0,0,0,0.55)'; x.fillRect(0, 0, W, H);
    x.textAlign = 'center'; x.fillStyle = '#fff'; x.font = '52px Anton';
    wrapText(x, st.choice.q.toUpperCase(), W - 100).slice(0, 2).forEach((l, i) => x.fillText(l, W / 2, H * 0.2 + i * 60));
    ['A', 'B'].forEach((k, i) => {
      const y = H * 0.32 + i * 230, sel = Math.floor(st.t * 1.5) % 2 === i;
      x.fillStyle = sel ? st.accent : 'rgba(255,255,255,0.12)'; rr(x, 0, 60, y, W - 120, 190, 26); x.fill();
      x.fillStyle = sel ? '#000' : '#fff'; x.font = '70px Anton'; x.textAlign = 'left'; x.fillText(k, 95, y + 120);
      x.font = '40px Anton'; wrapText(x, st.choice[k.toLowerCase()].toUpperCase(), W - 300).slice(0, 3).forEach((l, j) => x.fillText(l, 180, y + 70 + j * 46));
    });
    x.textAlign = 'center'; x.fillStyle = '#ffe14d'; x.font = '46px Anton';
    if (Math.floor(st.t * 2) % 2 === 0) x.fillText('COMMENT A OR B', W / 2, H * 0.86);
  }
}

// ---------------- zaman çizelgesi ----------------
let SPEC, gc, oc, out, ox, octx;
window.setup = async (spec) => {
  SPEC = spec; const W = spec.w || 720, H = spec.h || 1280;
  const ss = spec.ss || 1; gc = document.getElementById('gl'); gc.width = Math.round(W * ss); gc.height = Math.round(H * ss); ENGINE.setSize(gc.width, gc.height); ENGINE.initGL(gc);
  out = document.getElementById('out'); out.width = W; out.height = H; octx = out.getContext('2d');
  oc = document.createElement('canvas'); oc.width = W; oc.height = H; ox = oc.getContext('2d');
  await document.fonts.load('40px Anton'); await document.fonts.ready;
  let t = 0; for (const b of spec.beats) { b.start = t; t += b.dur; } SPEC.total = t;
  return t;
};

window.renderFrame = (t) => {
  if (SPEC.mode === 'football') return window.renderFootball(t, { gc, oc, ox, out, octx, SPEC });
  if (SPEC.mode === 'story') return window.renderStory(t, { gc, oc, ox, out, octx, SPEC });
  const W = gc.width, H = gc.height, beats = SPEC.beats;
  let bi = 0; for (let i = 0; i < beats.length; i++) if (beats[i].start <= t + 1e-6) bi = i;
  const b = beats[bi], p = Math.min(1, (t - b.start) / b.dur), prev = beats[bi - 1];
  const set = SETS[b.set] || SETS.bedroom, A = set.anchors, ev = b.event || 'none';
  // olay durumu
  const st = { doorOpen: 0, lamp: b.set === 'bedroom' && ev !== 'lights_out', hallLight: false, flick: 1 };
  const seenDoor = beats.slice(0, bi + 1).some((x) => x.set === b.set && x.event === 'door_open');
  if (b.set === 'bedroom') { st.hallLight = seenDoor || ev === 'door_open'; st.doorOpen = ev === 'door_open' ? ease(p * 1.4) * 0.9 : seenDoor ? 0.9 : 0; if (ev === 'figure') { st.doorOpen = Math.max(st.doorOpen, 0.9); st.hallLight = true; } }
  if (ev === 'flicker' || ev === 'lights_out') st.flick = ev === 'lights_out' ? (p < 0.35 ? (rnd(Math.floor(t * 18)) > 0.5 ? 1 : 0.1) : 0.03) : (rnd(Math.floor(t * 14)) > 0.35 ? 1 : 0.15);
  // nesneler
  const objs = set.build(st);
  const pose = b.pose || (b.set === 'bedroom' ? 'in_bed' : 'standing');
  const shot = b.shot || 'wide';
  let charPos = A.char.slice(), rotY = 0, heroPose = pose;
  if (pose === 'in_bed') { charPos = [A.head[0], 0.36, A.head[2] + 0.35]; heroPose = 'sitting'; }
  if (pose === 'walking') charPos[2] -= p * 1.2;
  const lookKey = shot === 'door' ? 'door' : shot === 'window' ? 'window' : shot === 'pov' || shot === 'over_shoulder' ? (b.set === 'bedroom' ? 'door' : 'end') : null;
  const look = lookKey ? A[lookKey] : null;
  if (look && shot !== 'pov') rotY = Math.atan2(look[0] - charPos[0], look[2] - charPos[2]);
  const scared = ['figure', 'knock', 'lights_out', 'door_open'].includes(ev) && p > 0.3;
  const phone = !!b.phone_text || ev === 'phone_buzz';
  const ch = hero({ pos: charPos, rotY, pose: heroPose, t, wide: scared ? 1.35 : 1, gazeX: scared ? 0.8 : Math.sin(t * 0.9) * 0.6, gazeY: scared ? 0.2 : 0, headYaw: look ? 0 : Math.sin(t * 0.5) * 0.15, phone });
  if (shot !== 'pov') objs.push(ch);
  if (pose === 'in_bed') objs.push({ g: 'box', p: [A.head[0], 0.66, A.head[2] + 0.75], s: [1.22, 0.22, 1.5], c: [0.55, 0.3, 0.45] });
  const figOn = ev === 'figure' && p > 0.3 && p < 0.95;
  if (figOn) {
    let fp = A.figure.slice(), fr = A.figureRot;
    if (b.set === 'bedroom') {
      const atDoor = (shot === 'door' || shot === 'pov' || shot === 'over_shoulder' || shot === 'wide');
      if (atDoor) { fp = [2.25, 0, 0.5]; fr = -Math.PI / 2; }
      else { fp = [0.6, 0.55, -2.85]; fr = 0; }   // pencerenin önünde siluet
    } else if (shot === 'closeup' || shot === 'phone') { fp = V.add(charPos, [0.9, 0, -2.6]); fr = 0; } // arkasında belirir
    objs.push(figure(fp, fr, t, 0.6 + 0.4 * Math.sin(t * 9) ** 2));
  }
  // ışıklar
  const env = { ...set.env, lights: set.lights(st, t), spot: null };
  env.amb = env.amb.map((v) => v * (ev === 'lights_out' && p > 0.35 ? 0.35 : 1));
  const headW = [charPos[0], charPos[1] + 1.48 - (heroPose === 'hiding' ? 0.35 : heroPose === 'sitting' ? 0.42 : 0), charPos[2]];
  if (phone) env.lights.unshift({ p: V.add(headW, [0, -0.1, 0.45]), c: [0.45, 0.55, 0.85], r: 2.6 });
  if (b.set === 'forest_night' || b.set === 'street_night') env.spot = { p: V.add(headW, [0.2, -0.3, 0.2]), d: V.norm(V.sub(look || A.end, headW)), c: [1.1, 1.0, 0.8], a: 0.9 };
  // kamera
  let cam;
  if (shot === 'closeup' || shot === 'phone') {
    const f = shot === 'phone' ? [0.5, 0.15, 1.9] : [0.35, 0.1, 1.75];
    cam = { eye: V.add(headW, f), tgt: V.add(headW, [0, -0.1, 0]), fov: shot === 'phone' ? 0.8 : 0.65 };
  } else if (shot === 'pov') {
    cam = { eye: V.add(headW, [0, 0.05, 0]), tgt: b.set === 'bedroom' ? A.door : A.end, fov: 0.75 };
    cam.eye = V.add(cam.eye, V.mul(V.norm(V.sub(cam.tgt, cam.eye)), 0.45));
  } else if (shot === 'over_shoulder') {
    const tgt = b.set === 'bedroom' ? A.door : A.end; const dir = V.norm(V.sub(tgt, headW));
    cam = { eye: V.add(V.add(headW, V.mul(dir, -2.1)), [0.7, 0.3, 0]), tgt, fov: 0.8 };
  } else cam = { ...(set.shots[shot] || set.shots.wide) };
  // yavaş itme + el kamerası + olay sarsıntısı
  const push = (b.push ?? 0.05) * ease(p);
  cam.eye = V.lerp(cam.eye, cam.tgt, push);
  const sh = 0.009 + (ev === 'knock' && [0.2, 0.35, 0.5].some((k) => Math.abs(p - k) < 0.03) ? 0.06 : 0) + (figOn ? 0.01 : 0);
  cam.eye = V.add(cam.eye, [noise(t, 1) * sh, noise(t, 2) * sh, 0]); cam.tgt = V.add(cam.tgt, [noise(t, 3) * sh * 0.5, noise(t, 4) * sh * 0.5, 0]);
  if (shot !== 'pov') {
    const d = V.sub(cam.eye, headW), dist = Math.hypot(d[0], d[1], d[2]);
    if (dist < 0.9) cam.eye = V.add(headW, V.mul(V.norm(dist > 1e-3 ? d : [0, 0, 1]), 0.9));
    const body = [charPos[0], charPos[1] + 0.9, charPos[2]], db = V.sub(cam.eye, body), dbl = Math.hypot(db[0], db[1], db[2]);
    if (dbl < 0.8) cam.eye = V.add(body, V.mul(V.norm(db), 0.8));
  }
  ENGINE.frame(cam, env, objs, t);
  // 2D
  ox.clearRect(0, 0, W, H);
  const os = { accent: SPEC.accent || '#a26eff', series: SPEC.series, episode: SPEC.episode, sub: SPEC.subtitle || '', t,
    black: (prev && prev.set !== b.set) ? Math.max(0, 1 - (t - b.start) / 0.35) : (bi === 0 ? Math.max(0, 1 - t / 0.6) : 0),
    title: bi === 0 ? Math.max(0, Math.min(1, (1.9 - t) / 0.4)) * Math.min(1, t / 0.3) : 0,
    phone: b.phone_text, phoneFrom: b.phone_from, phoneA: b.phone_text ? ease((t - b.start) / 0.35) : 0, clock: SPEC.clock,
    choice: b.kind === 'choice' ? { q: b.question, a: b.a, b: b.b } : null };
  if (os.black === 0 && b.kind !== 'choice' && ev === 'lights_out' && p > 0.35) os.black = 0.25;
  overlay(ox, W, H, os);
  octx.drawImage(gc, 0, 0); octx.drawImage(oc, 0, 0);
  return out.toDataURL('image/jpeg', 0.9);
};
window.SETS = SETS;
window.H3 = { hero, figure, ease, noise, rnd, rr, wrapText, V };

})();
