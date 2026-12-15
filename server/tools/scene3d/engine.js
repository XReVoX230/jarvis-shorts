// Bağımlılıksız küçük WebGL2 low-poly motoru: düz gölgeli üçgenler, nokta/yön/el feneri ışıkları, sis, gren.
// window.setup(spec) ve window.renderFrame(t) dışarıdan çağrılır (Playwright kare kare yakalar).
(() => {
'use strict';
const V = {
  sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], add: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]],
  mul: (a, s) => [a[0] * s, a[1] * s, a[2] * s], dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2],
  cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]],
  norm: (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; },
  lerp: (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t],
};
const M = {
  ident: () => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1],
  mul(a, b) { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + r] * b[c * 4 + k]; o[c * 4 + r] = s; } return o; },
  trans: (x, y, z) => [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, x, y, z, 1],
  scale: (x, y, z) => [x, 0, 0, 0, 0, y, 0, 0, 0, 0, z, 0, 0, 0, 0, 1],
  rx: (a) => { const c = Math.cos(a), s = Math.sin(a); return [1, 0, 0, 0, 0, c, s, 0, 0, -s, c, 0, 0, 0, 0, 1]; },
  ry: (a) => { const c = Math.cos(a), s = Math.sin(a); return [c, 0, -s, 0, 0, 1, 0, 0, s, 0, c, 0, 0, 0, 0, 1]; },
  rz: (a) => { const c = Math.cos(a), s = Math.sin(a); return [c, s, 0, 0, -s, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]; },
  persp(fov, asp, n, f) { const t = 1 / Math.tan(fov / 2); return [t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]; },
  look(eye, tgt, up) { const z = V.norm(V.sub(eye, tgt)), x = V.norm(V.cross(up, z)), y = V.cross(z, x);
    return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -V.dot(x, eye), -V.dot(y, eye), -V.dot(z, eye), 1]; },
};

// ---------------- geometri (yüz başına normal = low-poly görünüm) ----------------
function tri(out, a, b, c) { const n = V.norm(V.cross(V.sub(b, a), V.sub(c, a))); out.push(...a, ...n, ...b, ...n, ...c, ...n); }
function quad(out, a, b, c, d) { tri(out, a, b, c); tri(out, a, c, d); }
const GEO = {
  box() { const o = [], p = (x, y, z) => [x - 0.5, y - 0.5, z - 0.5];
    quad(o, p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)); quad(o, p(1, 0, 0), p(0, 0, 0), p(0, 1, 0), p(1, 1, 0));
    quad(o, p(0, 0, 0), p(0, 0, 1), p(0, 1, 1), p(0, 1, 0)); quad(o, p(1, 0, 1), p(1, 0, 0), p(1, 1, 0), p(1, 1, 1));
    quad(o, p(0, 1, 1), p(1, 1, 1), p(1, 1, 0), p(0, 1, 0)); quad(o, p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)); return o; },
  cyl(n = 7) { const o = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, b = (i + 1) / n * Math.PI * 2;
      const A = [Math.cos(a) * .5, -.5, Math.sin(a) * .5], B = [Math.cos(b) * .5, -.5, Math.sin(b) * .5];
      const A2 = [A[0], .5, A[2]], B2 = [B[0], .5, B[2]];
      quad(o, A, A2, B2, B); tri(o, [0, .5, 0], B2, A2); tri(o, [0, -.5, 0], A, B); } return o; },
  cone(n = 6) { const o = []; for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, b = (i + 1) / n * Math.PI * 2;
      const A = [Math.cos(a) * .5, -.5, Math.sin(a) * .5], B = [Math.cos(b) * .5, -.5, Math.sin(b) * .5];
      tri(o, [0, .5, 0], B, A); tri(o, [0, -.5, 0], A, B); } return o; },
  ico() { const t = (1 + Math.sqrt(5)) / 2; let v = [[-1, t, 0], [1, t, 0], [-1, -t, 0], [1, -t, 0], [0, -1, t], [0, 1, t], [0, -1, -t], [0, 1, -t], [t, 0, -1], [t, 0, 1], [-t, 0, -1], [-t, 0, 1]].map(V.norm);
    const f = [[0, 11, 5], [0, 5, 1], [0, 1, 7], [0, 7, 10], [0, 10, 11], [1, 5, 9], [5, 11, 4], [11, 10, 2], [10, 7, 6], [7, 1, 8], [3, 9, 4], [3, 4, 2], [3, 2, 6], [3, 6, 8], [3, 8, 9], [4, 9, 5], [2, 4, 11], [6, 2, 10], [8, 6, 7], [9, 8, 1]];
    const o = []; const mid = (a, b) => V.norm(V.mul(V.add(a, b), .5));
    for (const [a, b, c] of f) { const A = v[a], B = v[b], C = v[c], ab = mid(A, B), bc = mid(B, C), ca = mid(C, A);
      for (const [x, y, z] of [[A, ab, ca], [ab, B, bc], [ca, bc, C], [ab, bc, ca]]) tri(o, V.mul(x, .5), V.mul(y, .5), V.mul(z, .5)); }
    return o; },
  plane() { const o = []; quad(o, [-.5, 0, .5], [.5, 0, .5], [.5, 0, -.5], [-.5, 0, -.5]); return o; },
};

// ---------------- WebGL ----------------
let gl, prog, U = {}, meshes = {}, W = 720, H = 1280;
const VS = `#version 300 es
in vec3 aP; in vec3 aN; uniform mat4 uM, uVP; out vec3 vW; out vec3 vN;
void main(){ vec4 w = uM * vec4(aP,1.0); vW = w.xyz; vN = normalize(mat3(uM) * aN); gl_Position = uVP * w; }`;
const FS = `#version 300 es
precision highp float; in vec3 vW; in vec3 vN; out vec4 o;
uniform vec3 uCol, uEmis, uAmb, uDirD, uDirC, uFog, uEye; uniform float uFogD, uTime, uUnlit, uGrain, uGamma;
uniform int uNL; uniform vec3 uLP[6]; uniform vec3 uLC[6]; uniform float uLR[6];
uniform vec3 uSP, uSD, uSC; uniform float uSA;
float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898,78.233))) * 43758.5453); }
void main(){
  vec3 n = normalize(vN); if(!gl_FrontFacing) n = -n;
  vec3 c = uCol * uAmb;
  c += uCol * uDirC * max(dot(n, -normalize(uDirD)), 0.0);
  for(int i=0;i<6;i++){ if(i>=uNL) break; vec3 L = uLP[i]-vW; float d = length(L); float att = clamp(1.0 - d/uLR[i], 0.0, 1.0); att*=att;
    c += uCol * uLC[i] * max(dot(n, L/d), 0.0) * att; }
  if(uSA > 0.0){ vec3 L = uSP - vW; float d = length(L); vec3 l = L/d; float cone = smoothstep(uSA, uSA+0.08, dot(-l, normalize(uSD)));
    c += uCol * uSC * max(dot(n,l),0.0) * cone * clamp(1.0 - d/9.0, 0.0, 1.0); }
  if(uUnlit > 0.5) c = uCol;
  c += uEmis;
  float fd = length(vW - uEye); float f = 1.0 - exp(-pow(fd * uFogD, 2.0)); c = mix(c, uFog, clamp(f,0.0,1.0));
  c += (h(gl_FragCoord.xy + uTime*61.0) - 0.5) * uGrain;   // film greni
  o = vec4(pow(max(c, 0.0), vec3(1.0/uGamma)), 1.0);
}`;
function initGL(canvas) {
  gl = canvas.getContext('webgl2', { antialias: true, preserveDrawingBuffer: true });
  const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x)); return x; };
  prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  gl.useProgram(prog);
  for (const n of ['uM', 'uVP', 'uCol', 'uEmis', 'uAmb', 'uDirD', 'uDirC', 'uFog', 'uEye', 'uFogD', 'uTime', 'uUnlit', 'uNL', 'uLP', 'uLC', 'uLR', 'uSP', 'uSD', 'uSC', 'uSA', 'uGrain', 'uGamma']) U[n] = gl.getUniformLocation(prog, n);
  for (const [k, f] of Object.entries(GEO)) {
    const d = new Float32Array(f()); const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW);
    const pa = gl.getAttribLocation(prog, 'aP'), na = gl.getAttribLocation(prog, 'aN');
    gl.enableVertexAttribArray(pa); gl.vertexAttribPointer(pa, 3, gl.FLOAT, false, 24, 0);
    gl.enableVertexAttribArray(na); gl.vertexAttribPointer(na, 3, gl.FLOAT, false, 24, 12);
    meshes[k] = { vao, n: d.length / 6 };
  }
  gl.enable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE);
}

// ---------------- sahne çizimi ----------------
// nesne: { g:'box', p:[x,y,z], s:[x,y,z], r:[x,y,z], c:[r,g,b], e:[r,g,b], unlit }
function draw(list, parent = M.ident()) {
  for (const o of list) {
    if (!o || o.hide) continue;
    let m = M.mul(parent, M.trans(...(o.p || [0, 0, 0])));
    if (o.r) m = M.mul(m, M.mul(M.ry(o.r[1] || 0), M.mul(M.rx(o.r[0] || 0), M.rz(o.r[2] || 0))));
    if (o.kids) draw(o.kids, !o.g && o.s ? M.mul(m, M.scale(...o.s)) : m);
    if (!o.g) continue;
    const mm = M.mul(m, M.scale(...(o.s || [1, 1, 1])));
    gl.uniformMatrix4fv(U.uM, false, mm);
    gl.uniform3fv(U.uCol, o.c || [0.6, 0.6, 0.6]); gl.uniform3fv(U.uEmis, o.e || [0, 0, 0]); gl.uniform1f(U.uUnlit, o.unlit ? 1 : 0);
    const me = meshes[o.g]; gl.bindVertexArray(me.vao); gl.drawArrays(gl.TRIANGLES, 0, me.n);
  }
}

window.ENGINE = { V, M, initGL, draw, setSize: (w, h) => { W = w; H = h; },
  frame(cam, env, objs, t) {
    gl.viewport(0, 0, W, H); gl.clearColor(...env.fog, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    const vp = M.mul(M.persp(cam.fov || 0.9, W / H, 0.05, 80), M.look(cam.eye, cam.tgt, [0, 1, 0]));
    gl.uniformMatrix4fv(U.uVP, false, vp); gl.uniform3fv(U.uEye, cam.eye);
    gl.uniform3fv(U.uAmb, env.amb); gl.uniform3fv(U.uDirD, env.dirD); gl.uniform3fv(U.uDirC, env.dirC);
    gl.uniform3fv(U.uFog, env.fog); gl.uniform1f(U.uFogD, env.fogD); gl.uniform1f(U.uTime, t); gl.uniform1f(U.uGrain, env.grain ?? 0.045); gl.uniform1f(U.uGamma, env.gamma || 2.2);
    const L = env.lights.slice(0, 6); gl.uniform1i(U.uNL, L.length);
    if (L.length) { gl.uniform3fv(U.uLP, L.flatMap((l) => l.p)); gl.uniform3fv(U.uLC, L.flatMap((l) => l.c)); gl.uniform1fv(U.uLR, L.map((l) => l.r)); }
    const S = env.spot; gl.uniform1f(U.uSA, S ? S.a : 0); if (S) { gl.uniform3fv(U.uSP, S.p); gl.uniform3fv(U.uSD, S.d); gl.uniform3fv(U.uSC, S.c); }
    draw(objs);
  } };

})();
