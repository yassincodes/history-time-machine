// tikal.js — the great buildings of Tikal (Yax Mutal), Guatemala.
{
const TM = window.TM, { rng, clamp, lerp } = TM, PI = Math.PI, tint = TM.tint;

// ---------- painted reliefs: 4 columns x 2 rows (upper row in fresh paint, lower row as bare weathered stone) ----------
// columns: 0 seated ruler of a roof comb, 1 standing ruler of a stela, 2 mask of a god, 3 altar disc (upper half) and glyph rows (lower half)
TM.art.tikal = { size: 1024, paint(g, S) {
  const W = S / 4, H = S / 2;
  const P = [{ bg: '#a5402b', hi: '#efe2c2', lo: '#5e1f16', g: '#2f6f62', y: '#d59b3c', d: '#2a1512' }, { bg: '#9c9a8c', hi: '#c6c3b2', lo: '#66665a', g: '#82836f', y: '#b0ad9b', d: '#45463c' }];
  const rr = (x, y, w, h, r) => { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); };
  const block = (x, y, w, h, c, p, r = 6) => { rr(x + 2, y + 3, w, h, r); g.fillStyle = p.d; g.fill(); rr(x, y, w, h, r); g.fillStyle = c; g.fill(); g.lineWidth = 1.5; g.strokeStyle = p.d; g.stroke(); };
  const R = rng(41);
  const glyph = (x, y, s, p) => { block(x, y, s, s, p.hi, p, s * .28); g.fillStyle = p.lo; const k = R() * 4 | 0; if (k === 0) { g.beginPath(); g.arc(x + s * .5, y + s * .5, s * .2, 0, 7); g.fill(); } else if (k === 1) { g.fillRect(x + s * .2, y + s * .3, s * .6, s * .1); g.fillRect(x + s * .2, y + s * .58, s * .6, s * .1); } else if (k === 2) { g.beginPath(); g.arc(x + s * .32, y + s * .38, s * .09, 0, 7); g.arc(x + s * .66, y + s * .38, s * .09, 0, 7); g.fill(); g.fillRect(x + s * .28, y + s * .64, s * .44, s * .1); } else { g.beginPath(); g.moveTo(x + s * .2, y + s * .75); g.lineTo(x + s * .5, y + s * .22); g.lineTo(x + s * .8, y + s * .75); g.fill(); } };
  const plume = (cx, cy, a, L, w, c, p) => { g.save(); g.translate(cx, cy); g.rotate(a); g.beginPath(); g.moveTo(-w * .3, 0); g.quadraticCurveTo(-w, -L * .7, 0, -L); g.quadraticCurveTo(w, -L * .7, w * .3, 0); g.closePath(); g.fillStyle = c; g.fill(); g.lineWidth = 1.5; g.strokeStyle = p.d; g.stroke(); g.restore(); };
  P.forEach((p, row) => {
    const cell = (i, f) => { g.save(); g.translate(i * W, row * H); g.beginPath(); g.rect(0, 0, W, H); g.clip(); g.fillStyle = p.bg; g.fillRect(0, 0, W, H); f(); g.restore(); };
    cell(0, () => { const c = W / 2; // seated ruler with a great feather headdress, on a throne
      block(10, H - 58, W - 20, 50, p.hi, p); for (let i = 0; i < 6; i++) glyph(20 + i * 37, H - 50, 30, p);
      block(34, H - 112, W - 68, 46, p.y, p, 10); for (let i = -5; i <= 5; i++) plume(c, 190, i * .27, 176 - Math.abs(i) * 7, 17, i % 2 ? p.g : p.hi, p);
      block(c - 54, 128, 108, 54, p.y, p, 12); block(c - 38, 178, 76, 66, p.hi, p, 16); g.fillStyle = p.d; g.fillRect(c - 24, 202, 16, 7); g.fillRect(c + 8, 202, 16, 7); g.fillRect(c - 13, 228, 26, 6);
      block(c - 66, 190, 22, 40, p.g, p, 9); block(c + 44, 190, 22, 40, p.g, p, 9); block(c - 62, 248, 124, 106, p.hi, p, 18); block(c - 50, 256, 100, 24, p.g, p, 10); block(c - 88, 262, 30, 88, p.hi, p, 13); block(c + 58, 262, 30, 88, p.hi, p, 13); block(c - 84, 350, 168, 46, p.hi, p, 20); block(c - 24, 330, 48, 62, p.y, p, 8); });
    cell(1, () => { const c = W / 2; if (!row) p = { bg: '#ab5a44', hi: '#dcb994', lo: '#7a3a2b', g: '#7f8b70', y: '#cda06a', d: '#4a241b' }; g.fillStyle = p.bg; g.fillRect(0, 0, W, H); // standing ruler, glyphs down both edges
      g.strokeStyle = p.d; g.lineWidth = 5; g.strokeRect(6, 6, W - 12, H - 12); for (let i = 0; i < 13; i++) { glyph(14, 14 + i * 37.5, 30, p); if (i < 5 || i > 9) glyph(W - 44, 14 + i * 37.5, 30, p); }
      for (let i = -4; i <= 4; i++) plume(c, 128, i * .3, 112, 12, i % 2 ? p.g : p.hi, p); block(c - 38, 92, 76, 42, p.y, p, 8); block(c - 25, 132, 50, 48, p.hi, p, 12); g.fillStyle = p.d; g.fillRect(c + 2, 150, 13, 6); g.fillRect(c, 168, 16, 4);
      block(c - 42, 182, 84, 98, p.hi, p, 14); block(c - 38, 188, 76, 20, p.g, p, 8); block(c - 68, 222, 136, 20, p.y, p, 8); block(c - 40, 280, 80, 70, p.g, p, 5); for (let i = 0; i < 5; i++) { g.fillStyle = p.hi; g.fillRect(c - 34 + i * 15, 288, 7, 54); } block(c - 32, 350, 25, 92, p.hi, p, 7); block(c + 7, 350, 25, 92, p.hi, p, 7); block(c - 40, 432, 36, 26, p.y, p, 6); block(c + 4, 432, 36, 26, p.y, p, 6); block(26, 466, W - 52, 32, p.lo, p, 6); });
    p = P[row]; cell(2, () => { const c = W / 2; // mask: heavy brows, square eyes, long nose, fangs, ear flares
      g.fillStyle = p.lo; g.fillRect(0, 0, W, H); block(46, 40, W - 92, H - 80, p.hi, p, 26); for (const s of [-1, 1]) { const x = s < 0 ? 5 : W - 43; block(x, 120, 38, 240, p.bg, p, 12); block(x + 5, 195, 28, 90, p.g, p, 12); block(c + s * 40 - 30, 120, 60, 94, p.bg, p, 12); block(c + s * 40 - 19, 146, 38, 58, p.y, p, 10); g.fillStyle = p.d; g.beginPath(); g.arc(c + s * 34, 180, 13, 0, 7); g.fill(); block(c + s * 44 - 34, 88, 68, 28, p.g, p, 9); }
      block(c - 18, 150, 36, 150, p.bg, p, 14); block(c - 54, 324, 108, 100, p.lo, p, 18); for (const x of [-42, -14, 14]) block(c + x, 330, 27, x === -14 ? 62 : 44, p.hi, p, 6); block(c - 60, 46, 120, 34, p.y, p, 10); });
    cell(3, () => { const c = W / 2; g.fillStyle = p.hi; g.fillRect(0, 0, W, W); for (const [r, k] of [[126, p.lo], [120, p.bg], [84, p.d], [80, p.hi]]) { g.beginPath(); g.arc(c, c, r, 0, 7); g.fillStyle = k; g.fill(); } for (let i = 0; i < 12; i++) { const a = i * PI / 6; glyph(c + Math.sin(a) * 101 - 15, c + Math.cos(a) * 101 - 15, 30, p); }
      block(c - 46, c - 50, 92, 100, p.bg, p, 24); g.fillStyle = p.hi; for (const s of [-1, 1]) { g.beginPath(); g.arc(c + s * 20, c - 16, 11, 0, 7); g.fill(); } g.beginPath(); g.arc(c, c + 24, 14, 0, 7); g.fill();
      for (let y = 0; y < 6; y++) for (let x = 0; x < 6; x++) glyph(6 + x * 41.5, W + 6 + y * 41.5, 35, p); });
  });
  const d = g.getImageData(0, 0, S, S), q = d.data, r = rng(9); for (let i = 0; i < q.length; i += 4) { const n = 1 + (r() - .5) * .16; q[i] *= n; q[i + 1] *= n; q[i + 2] *= n; } g.putImageData(d, 0, 0);
} };
const ART = 'art:tikal';
// uv box of a cell: [u0,v0,u1,v1]; old = weathered row
const cellUV = (i, old, half) => { const e = .003, u = i / 4, v = old ? 0 : .5; return [u + e, v + e + (half === 'top' ? .25 : 0), u + .25 - e, v + .5 - e - (half === 'low' ? .25 : 0)]; };
const panel = (b, cell, old, x, y, z, w, h, lean, col, half) => { const [a, c, d, e] = cellUV(cell, old, half); b.quad(ART, [x - w / 2, y, z], [x + w / 2, y, z], [x + w / 2, y + h, z - (lean || 0)], [x - w / 2, y + h, z - (lean || 0)], col || '#ffffff', [a, c, d, c, d, e, a, e]); };

// ---------- colours by condition ----------
const paint = m => {
  const s = m.state, t = m.tone || 'red';
  if (s === 'ruin') return { old: 1, ruin: 1, mat: 'rubble', body: m.dry ? '#b2afa0' : '#8d9674', low: m.dry ? '#969484' : '#727c58', top: m.dry ? '#9a9a80' : '#6f7d4c', st: m.dry ? '#b9b6a6' : '#929a7a', wall: m.dry ? '#b4b1a2' : '#a4a48f', zone: '#98978a', trim: '#8c8b7c', veg: m.veg === undefined ? 1 : m.veg };
  if (s === 'changed') return { old: 0, fade: 1, mat: 'plaster', body: t === 'cream' ? '#c9bd9f' : '#a66f59', low: t === 'cream' ? '#a89b7d' : '#87594a', top: '#a9a27e', st: '#c4b999', wall: '#cbbfa2', zone: '#a4654f', trim: '#c4b899', art: '#cfc4b0', veg: .12 };
  return { old: 0, mat: 'plaster', body: t === 'cream' ? '#ebdfc2' : '#b94c34', low: t === 'cream' ? '#cdbd98' : '#9a3b28', top: t === 'cream' ? '#e2d5b6' : '#bb5a42', st: '#f3ead3', wall: '#efe4c8', zone: '#ad4029', trim: '#efe4c8', veg: 0 };
};

// ---------- vegetation on the ruins ----------
const GREEN = ['#3f5e34', '#4d6d39', '#37532f', '#5a7a41'];
const leaf = (b, x, y, z, R, h, c) => b.lathe('leaf', x, y, z, [[R * .4, 0], [R, h * .42], [R * .7, h * .78], [.03, h]], 6, c);
const shrub = (b, r, x, y, z, s) => leaf(b, x, y - .35, z, (.8 + r() * .8) * s, (1 + r()) * s, GREEN[r() * 4 | 0]);
const tree = (b, r, x, y, z, s) => { const h = (5 + r() * 5) * s; b.cyl('plank', x, y - .5, z, .3 * s, .17 * s, h + 1, 5, '#7a6c58'); const c = GREEN[r() * 4 | 0]; leaf(b, x + .5 * s, y + h - 1, z, 2.5 * s, 3.4 * s, c); leaf(b, x - 1.3 * s, y + h - 1.9, z - .8 * s, 2 * s, 2.6 * s, c); };

// tall kapok (ceiba) with buttress roots, standing above the canopy
const ceiba = (b, x, y, z, H, seed) => b.at(x, y, z, 0, b => { const r = rng(seed); b.cyl('plank', 0, -1, 0, 1.2, .7, H + 1, 8, '#a49a86', { solid: 1 }); for (let i = 0; i < 5; i++) b.at(0, 0, 0, i * PI / 2.5 + .3, b => { b.quad('plank', [-.16, -.5, 3], [.16, -.5, 3], [.12, 4.4, .9], [-.12, 4.4, .9], '#978c78'); b.quad('plank', [.16, -.5, 3], [.16, -.5, .5], [.12, 4.4, .5], [.12, 4.4, .9], '#8f8470'); b.quad('plank', [-.16, -.5, .5], [-.16, -.5, 3], [-.12, 4.4, .9], [-.12, 4.4, .5], '#8f8470'); }); for (let i = 0; i < 8; i++) { const a = i * 2.4, R = 1.5 + (i % 4) * 2.3; leaf(b, Math.sin(a) * R, H - 2 + (i % 3) * 1.3 - R * .22, Math.cos(a) * R, 3.8 + r() * 1.3, 3.4 + r(), GREEN[r() * 4 | 0]); } });

// ---------- plan outlines ----------
const outline = (w, d, c, round) => { const a = w / 2, e = d / 2; if (round) { const o = []; for (const [x, z, s] of [[a - c, e - c, 0], [a - c, -e + c, 1], [-a + c, -e + c, 2], [-a + c, e - c, 3]]) for (let i = 0; i <= 4; i++) { const t = s * PI / 2 + i * PI / 8; o.push([x + Math.sin(t) * c, z + Math.cos(t) * c]); } return o; }
  return [[-a + c, e], [a - c, e], [a - c, e - c], [a, e - c], [a, -e + c], [a - c, -e + c], [a - c, -e], [-a + c, -e], [-a + c, -e + c], [-a, -e + c], [-a, e - c], [-a + c, e - c]]; };
const skin = (b, m, A, y0, B, y1, col, ao) => { for (let i = 0, n = A.length; i < n; i++) { const j = (i + 1) % n; b.quad(m, [A[i][0], y0, A[i][1]], [A[j][0], y0, A[j][1]], [B[j][0], y1, B[j][1]], [B[i][0], y1, B[i][1]], col, null, ao); } };
const lid = (b, m, A, y, col) => { for (let i = 0, n = A.length; i < n; i++) { const p = A[i], q = A[(i + 1) % n]; b.quad(m, [0, y, 0], [p[0], y, p[1]], [q[0], y, q[1]], [q[0], y, q[1]], col, [0, 0, p[0], p[1], q[0], q[1], q[0], q[1]]); } };

// Stepped pyramid with recessed corners and the "apron" moulding of the Peten. Returns the top platform.
// o: w,d,H,n,tw,td (top platform), c corner notch, round, sw stair width, sides [0..3], upto (build)
const pyr = (b, o, C) => {
  const n = o.n, th = o.H / n, sx = (o.w - o.tw) / 2 / n, sz = (o.d - o.td) / 2 / n, N = o.upto === undefined ? n : o.upto, M = C.mat;
  for (let i = 0; i < N; i++) { const w = o.w - 2 * sx * i, d = o.d - 2 * sz * i, y = i * th, c = (o.c || Math.min(w, d) * .1) * (1 - i / n * .35), k = .62, e = .16, y0 = i ? y : y - 1.6;
    const A = outline(w - e * 2, d - e * 2, c, o.round), B = outline(w - e * 2 - sx * .5, d - e * 2 - sz * .5, c, o.round), D = outline(w - sx * .5, d - sz * .5, c, o.round), E = outline(w - sx * 2 * k, d - sz * 2 * k, c, o.round);
    skin(b, M, A, y0, B, y + th * .4, C.low, .8); skin(b, M, B, y + th * .4, D, y + th * .4, tint(C.low, .6)); skin(b, M, D, y + th * .4, E, y + th, C.body); lid(b, M, E, y + th, C.top);
    b.solid(0, y0, 0, w - sx * 2 * k, th + y - y0, d - sz * 2 * k); }
  const run = (q) => { const s = q % 2 ? sx : sz, dd = q % 2 ? o.w : o.d, zt = (q % 2 ? o.tw : o.td) / 2 + s * .38 + .5, P = o.H < 5 ? Math.max(s * 1.5, o.H * .8) : Math.max(s * 1.5, 2.2); return [dd / 2 + P, zt]; };
  if (o.sw) for (const q of o.sides || [0]) b.at(0, 0, 0, q * PI / 2, b => { const [zf, zt] = run(q), f = N / n; if (N < 1) return; if (f === 1) b.box(C.ruin ? 'rubble' : 'plaster', 0, o.H - 1, zt - .5, o.sw, 1, 1, C.st); b.stairs(C.ruin ? 'rubble' : 'plaster', 0, 0, zf, o.sw, (zf - zt) * f, o.H * f, C.st, { step: (o.step || .42) * (C.ruin ? 1.6 : 1) });
    // the walkable slope runs a hand's breadth past the top edge, so that even the steepest flight can be climbed
    if (f === 1) { const g = .16, up = o.H / (zf - zt) * g; b.solid(0, 0, (zf + zt - g) / 2, o.sw, o.H, zf - zt + g, [o.H + up, 0]); b.solid(0, o.H - 1, zt - g - .4, o.sw, 1, .8); } });
  return { y: N * th, zf: run(0)[0] };
};

// Temple on top: thick walls with real doorways, a sloping painted upper zone and the tall roof comb.
// o: w,d,h1,h2,doors,dw, comb:{w,d,h,n}, masks
const shrine = (b, o, C) => {
  const { w, d, h1, h2 } = o, M = C.ruin ? 'stone' : 'plaster', t = Math.min(1.1, d * .16), rd = Math.min(2.6, d * .32), nd = o.doors || 1, dw = o.dw || 2.2, dh = Math.min(h1 - .35, 2.9), zf = d / 2;
  b.box(M, 0, -.3, 0, w + 1.4, .8, d + 1.3, C.trim, { solid: 1 });
  b.at(0, .5, 0, 0, b => {
    b.box(M, 0, 0, -(rd + t) / 2, w, h1, d - rd - t, C.wall, { solid: 1, top: false, ao: .8 });
    const xs = []; for (let i = 0; i < nd; i++) xs.push((i - (nd - 1) / 2) * (w / nd) * .92); let x0 = -w / 2; for (const x of [...xs, w / 2 + dw / 2]) { const x1 = x - dw / 2; b.box(M, (x0 + x1) / 2, 0, zf - t / 2, x1 - x0, h1, t, C.wall, { solid: 1, top: false, ao: .8 }); x0 = x + dw / 2; }
    for (const x of xs) { b.box('plank', x, dh, zf - t / 2, dw, h1 - dh, t - .06, C.ruin ? '#7d705d' : '#6b4a33', { bottom: 1, top: false }); b.decal('dark', x, 0, zf - t - rd + .04, dw * .8, dh * .95, 0); }
    for (const s of [-1, 1]) b.box(M, s * (w / 2 - .45), 0, zf - t - rd / 2, .9, h1, rd, C.wall, { solid: 1, top: false });
    b.quad(M, [-w / 2, h1, zf - t - rd], [w / 2, h1, zf - t - rd], [w / 2, h1, zf], [-w / 2, h1, zf], tint(C.wall, .55));
    // medial moulding, sloping zone, cornice
    b.box(M, 0, h1, 0, w + .7, .38, d + .7, C.trim, { bottom: 1 }); const y = h1 + .38, hz = h2 - .75, L = Math.min(1.1, d * .12);
    const A = outline(w + .15, d + .15, .5), B = outline(w + .15 - L * 2, d + .15 - L * 2, .5); skin(b, M, A, y, B, y + hz, C.zone, .92);
    const nm = o.masks || 1; for (let i = 0; i < nm; i++) { const x = (i - (nm - 1) / 2) * w * .34, mw = Math.min(hz * 1.15, w * .3); panel(b, 2, C.old, x, y + .12, zf + .14, mw, hz - .2, L * (hz - .2) / hz, C.art); for (const s of nm > 1 ? [] : [-1, 1]) panel(b, 3, C.old, x + s * w * .32, y + .2, zf + .13, w * .24, hz - .4, L * (hz - .4) / hz, C.art, 'low'); }
    for (const q of [1, 2, 3]) b.at(0, 0, 0, q * PI / 2, b => { const W = q === 2 ? w : d, Z = (q === 2 ? d : w) / 2; panel(b, 3, C.old, 0, y + .25, Z + .13, W * .5, hz - .5, L * (hz - .5) / hz, C.art, 'low'); });
    b.box(M, 0, y + hz, 0, w + .5 - L * 2, .37, d + .5 - L * 2, C.trim, { bottom: 1, topCol: C.top }); b.solid(0, h1, 0, w, h2, d);
    const c = o.comb; if (!c) return; const n = c.n || 3, Y = y + hz + .37, zc = -d * .5 + c.d * .5 + L + .25;
    const part = n === 1 ? [1] : n === 2 ? [.62, .38] : [.56, .27, .17]; let yy = Y;
    for (let i = 0; i < n; i++) { const ch = c.h * part[i], cw = c.w * (1 - i * .09), cd = c.d * (1 - i * .2), cut = C.ruin && i === n - 1 ? .72 : 1; b.at(0, yy, zc, 0, b => {
      b.taper(M, 0, 0, 0, cw, cd, cw * .96, cd * .86, (ch - .3) * cut, C.zone, { topCol: C.top }); b.box(M, 0, (ch - .3) * cut, 0, cw * (C.ruin ? .97 : 1.03), .3, cd * 1.03, C.trim, { bottom: 1, topCol: C.top });
      const lean = cd * .07 * .9, slot = (x, w) => b.box(M, x, ch * .06, cd / 2 - cd * .03, w, (ch - .5) * cut * .88, .26, C.trim);
      if (i === 0) { const pw = Math.min(cw * .56, ch * .95), hh = ch - .45; panel(b, 0, C.old, 0, ch * .1, cd / 2 + .08 - lean * .1, pw, hh - ch * .1, lean * .9, C.art); for (const s of [-1, 1]) { slot(s * (pw / 2 + cw * .045), cw * .05); slot(s * cw * .465, cw * .05); if (n > 1) panel(b, 3, C.old, s * (pw / 2 + cw * .5 - cw * .015) / 2, ch * .3, cd / 2 + .08 - lean * .3, cw * .1, ch * .36, lean * .36, C.art, 'low'); } }
      else for (let k = -3; k <= 3; k++) slot(k * cw * .15, cw * .055);
      b.at(0, 0, 0, PI, b => { for (let k = -2; k <= 2; k++) slot(k * cw * .19, cw * .07); }); }); yy += ch; }
  });
};
const scaffold = (b, w, d, h) => { const c = '#8a6d49'; for (const s of [-1, 1]) for (const e of [-1, 0, 1]) { b.cyl('plank', s * w / 2, -.3, e * d / 2, .12, .1, h + 1.6, 5, c); b.cyl('plank', e * w / 3, -.3, -s * d / 2, .12, .1, h + 1.6, 5, c); } for (let y = 2.6; y < h + 1; y += 2.8) { for (const s of [-1, 1]) { b.box('plank', s * w / 2, y, 0, .8, .1, d, '#9b7c54', { bottom: 1 }); b.box('plank', 0, y, s * d / 2, w, .1, .8, '#9b7c54', { bottom: 1 }); } } };

// ---------- monuments ----------
const stela = (b, x, y, z, h, o, C) => { const w = .42 * h, t = .34; if (o && o.down) { b.at(x, y, z, o.rot || .4, b => b.box('stone', 0, -.12, 0, w, .42, h * .8, '#98978a', { solid: 1 })); return; }
  b.taper('stone', x, y - .3, z, w, t, w * .96, t * .9, h + .3, C.ruin ? '#9b9a8c' : o && o.plain ? '#e8dcc0' : '#c98a72', { solid: 1 }); if (!(o && o.plain)) for (const q of [0, 1]) b.at(x, y, z, q * PI, b => panel(b, 1, C.old, 0, .12, t / 2 + .035, w * .9, h * .93, .014, C.art)); };
const altar = (b, x, y, z, r, C, plain) => { b.cyl('stone', x, y - .2, z, r, r, .62, 12, C.ruin ? '#97968a' : '#cf9a80', { cap: 1, solid: 1 }); if (!plain) { const [a, c, d, e] = cellUV(3, C.old, 'top'); b.quad(ART, [x - r * .7, y + .45, z + r * .7], [x + r * .7, y + .45, z + r * .7], [x + r * .7, y + .45, z - r * .7], [x - r * .7, y + .45, z - r * .7], C.art || '#ffffff', [a, c, d, c, d, e, a, e]); } };

// ---------- the numbered temples ----------
const overgrow = (b, o, C, seed) => { if (!C.veg) return; const r = rng(seed), k = C.veg, n = o.n, sx = (o.w - o.tw) / 2 / n, sz = (o.d - o.td) / 2 / n, N = Math.round((k < 1 ? 26 : 34) * k);
  for (let i = 0; i < N; i++) { const t = Math.pow(r(), 1.3) * n | 0, y = (t + 1) * o.H / n, q = r() * 4 | 0, s = r() * 2 - 1, W = o.w / 2 - sx * (t + .8), D = o.d / 2 - sz * (t + .8); let x = q % 2 ? (q === 1 ? W : -W) : s * W, z = q % 2 ? s * D : q ? -D : D; if (q === 0 && Math.abs(x) < o.sw / 2 + 1 && k < .8) continue; r() < .4 * k ? tree(b, r, x, y, z, .55 + r() * .45) : shrub(b, r, x, y - .3, z, 1 + r() * .7 + k * .7); }
  if (k > .3) for (let i = 0; i < 9 * k; i++) { const u = r(), x = (r() - .5) * o.sw; shrub(b, r, x, o.H * u + .3, lerp(o.d / 2 + 1, o.td / 2, u), .8); } };
const T = {
  // sizes in metres: heights and (for II, IV) the plan are published figures; the others are estimated from the height
  t1: { w: 34, d: 30, H: 29.6, n: 9, tw: 14.2, td: 12, sw: 7.8, s: { w: 11.4, d: 8.8, h1: 3.3, h2: 3.1, dw: 2.2, comb: { w: 10, d: 3.8, h: 10.6, n: 3 } }, tone: 'red', at: 47 },
  t2: { w: 41, d: 37.6, H: 19.8, n: 3, tw: 21, td: 18, sw: 11, s: { w: 15.5, d: 11, h1: 3.2, h2: 3, dw: 2.6, comb: { w: 13, d: 4.2, h: 11.5, n: 3 } }, tone: 'cream', masks: 1, at: 38 },
  t3: { w: 54, d: 48, H: 36, n: 9, tw: 19, td: 16, sw: 11, s: { w: 14.5, d: 11.5, h1: 3.7, h2: 3.6, dw: 2.6, comb: { w: 13, d: 4.6, h: 11.2, n: 3 } }, tone: 'red', at: 55 },
  t4: { w: 80, d: 58, H: 38.4, n: 7, tw: 27, td: 20, sw: 14, plat: { w: 124, d: 86, h: 4.2 }, s: { w: 21, d: 14, h1: 4.6, h2: 4.8, dw: 3, masks: 3, comb: { w: 19, d: 5.4, h: 12.5, n: 3 } }, tone: 'red', at: 65 },
  t5: { w: 53, d: 41, H: 37, n: 7, tw: 20, td: 12, sw: 19.3, round: 1, c: 5, s: { w: 15.5, d: 7.6, h1: 3.7, h2: 3.8, dw: 1.8, masks: 3, comb: { w: 14, d: 4, h: 12, n: 3 } }, tone: 'cream', at: 57 },
};
const numbered = k => { const o = T[k], F = o.plat || o; TM.models['tikal_' + k] = {
  foot: () => [F.w + (o.plat ? 2 : 0), F.d + (o.plat ? 16 : 7)], h: m => m.state === 'build' ? 12 : o.at + 2,
  build(b, m) { const C = paint({ tone: o.tone, ...m }), shift = o.plat ? 0 : -2;
    b.at(0, 0, shift, 0, b => { let y = 0, zs = 0; if (o.plat) { const p = o.plat; pyr(b, { w: p.w, d: p.d, H: p.h, n: 1, tw: p.w - 4, td: p.d - 4, c: 5, sw: 34, step: .35 }, { ...C, body: C.ruin ? C.body : '#e9dcbc', low: C.ruin ? C.low : '#c4b48e', top: C.ruin ? C.top : '#e6dbc0' }); y = p.h; zs = -10; }
      b.at(0, y, zs, 0, b => { if (m.state === 'build') { const up = Math.max(1, Math.round(o.n * clamp(m.p * 1.15, 0, 1))), K = { ...C, mat: 'rubble', body: '#c4b391', low: '#ab9a78', top: '#cbbd9d', st: '#d3c5a5' }, f = up / o.n; pyr(b, { ...o, upto: up }, K); b.at(0, up * o.H / o.n, 0, 0, b => scaffold(b, lerp(o.w, o.tw, f) * .82, lerp(o.d, o.td, f) * .8, 3)); return; }
        pyr(b, o, C); b.at(0, o.H, -(o.td - o.s.d) / 2 + 1, 0, b => shrine(b, o.s, C));
        if (o.masks) for (const s of [-1, 1]) b.at(s * (o.sw / 2 + 3), o.H * 2 / 3 - .1, o.td / 2 + (o.d - o.td) / 6 - .3, 0, b => { b.box(C.mat, 0, 0, 0, 5, 4.6, 2, C.body, { solid: 1 }); panel(b, 2, C.old, 0, .1, 1.05, 4.6, 4.3, 0, C.art); });
        overgrow(b, o, C, k.charCodeAt(1) * 77); }); });
    if (k === 't1' || k === 't2' || k === 't3' || k === 't4') { const n = k === 't4' || k === 't3' ? 1 : 2; for (let i = 0; i < n && m.state !== 'build'; i++) { const x = (i - (n - 1) / 2) * 15 + (n === 1 ? 10 : 0), z = (F.d + (o.plat ? 16 : 7)) / 2 - .6, zz = k === 't4' ? z - 1.4 : z; stela(b, x, 0, zz - 1.6, 2.6, {}, C); altar(b, x, 0, zz - .1, .8, C); } } } }; };
for (const k in T) numbered(k);

// ---------- small temple used on platforms ----------
const small = (b, o, C) => { const p = { c: o.w * .09, ...o }; pyr(b, p, C); if (o.s) b.at(0, o.H, -(o.td - o.s.d) / 2 + .7, 0, b => shrine(b, o.s, C)); if (o.masks) for (const s of [-1, 1]) { const z = (o.d + o.td) / 4 + .5; b.at(s * (o.sw / 2 + o.w * .13), 0, z, 0, b => { b.box(C.mat, 0, 0, 0, o.w * .2, o.H * .72, o.d * .16, C.body, { solid: 1 }); panel(b, 2, C.old, 0, .1, o.d * .08 + .05, o.w * .19, o.H * .68, 0, C.art); }); } if (C.veg > .3) overgrow(b, { ...p, n: p.n }, { ...C, veg: C.veg * .24 }, o.w * 31 + o.H * 7 | 0); };
// long palace: vaulted rooms behind a row of doorways. st = storeys
const palace = (b, o, C) => { const M = C.ruin ? 'stone' : 'plaster'; if (!C.ruin && o.w % 4 < 2) C = { ...C, zone: tint(C.wall, .97), trim: C.zone }; let y = 0, w = o.w, d = o.d; for (let k = 0; k < (o.st || 1); k++) { const h1 = 2.7, h2 = 2.1, n = Math.max(1, Math.round(w / 5.2) | 1); if (C.ruin && k && k === o.st - 1 && !o.keep) { b.box('rubble', w * .2, y, 0, w * .35, 2.2, d * .8, C.wall); break; }
    b.box(M, 0, y - (k ? 0 : .5), 0, w, h1 + (k ? 0 : .5), d, C.wall, { solid: 1, top: false, ao: .8 }); b.box(M, 0, y + h1, 0, w + .5, .3, d + .5, C.trim, { bottom: 1 }); b.taper(M, 0, y + h1 + .3, 0, w + .1, d + .1, w - 1, d - 1, h2 - .55, C.zone, { top: false }); b.box(M, 0, y + h1 + h2 - .25, 0, w - .5, .25, d - .5, C.trim, { bottom: 1, topCol: C.top }); b.solid(0, y + h1, 0, w, h2, d);
    for (const q of o.back === false ? [0] : [0, 2]) b.at(0, y, 0, q * PI / 2, b => { for (let i = 0; i < n; i++) { const x = (i - (n - 1) / 2) * (w / n); b.decal('dark', x, 0, d / 2 + .03, 1.7, 2.15, 0); if (i % 2 === (n >> 1) % 2 && h2 > 2) panel(b, 3, C.old, x, h1 + .42, d / 2 + .02, 2.6, h2 - .8, .28, C.art, 'low'); } });
    y += h1 + h2; w -= 3.2; d -= 2.2; if (d < 3) break; }
  if (C.veg > .3) { const r = rng(o.w * 13 + o.d | 0); for (let i = 0; i < 2; i++) (r() < .6 ? tree : shrub)(b, r, (r() - .5) * o.w * .9, 4.6, (r() - .5) * o.d * .5, .6 + r() * .4); } };
// thatched house of poles on a low plaster platform
const hut = (b, x, z, rot, w, d, h) => b.at(x, 0, z, rot, b => { b.box('plaster', 0, -.5, 0, w + 1.6, .5 + h, d + 1.6, '#dccfae', { solid: 1 }); b.box('thatch', 0, h, 0, w, 2.3, d, '#b89a6a', { solid: 1, top: false }); b.decal('dark', 0, h, d / 2 + .03, 1.2, 1.9, 0); b.hip('thatch', 0, h + 2.2, 0, w, d, 3.2, .8, '#94804e'); });

// ---------- North Acropolis. stage 0: the first platform, 1: larger with masks, 2: the great platform, 3: with the frontal temples, 4: Temple 33 in its last form ----------
TM.models.tikal_north = { foot: () => [112, 130], h: m => (m.stage || 0) < 2 ? 11 : m.stage > 3 ? 36 : 28, build(b, m) {
  const C = paint({ tone: 'red', ...m }), S = m.stage === undefined ? 4 : m.stage, K = { ...C, tone: 0, body: C.ruin ? C.body : C.fade ? '#cabd9e' : '#ece0c2', low: C.ruin ? C.low : '#c9b995', top: C.ruin ? C.top : C.fade ? '#bdb394' : '#ece3cb' }, r = rng(5);
  if (S < 2) { const w = S ? 40 : 27.5, d = S ? 33 : 23, h = S ? 4.2 : 2.3; b.at(0, 0, -25, 0, b => { pyr(b, { w, d, H: h, n: 1, tw: w - 1.6, td: d - 1.6, c: 1.6, sw: 9 }, K); b.at(0, h, 0, 0, b => { const L = S ? [[0, -9, 0, 13, 9, 1], [-13, 2, PI / 2, 9, 7, 0], [13, 2, -PI / 2, 9, 7, 0]] : [[0, -5, 0, 8, 5.5, 0], [-8.5, 3, PI / 2, 6, 5, 0]]; for (const [x, z, q, a, e, masks] of L) b.at(x, 0, z, q, b => { if (S) small(b, { w: a, d: e, H: 1.9, n: 1, tw: a - 1.4, td: e - 1.2, sw: 3, masks }, C); b.at(0, S ? 1.9 : 0, -.3, 0, b => { b.box('plaster', 0, S ? 0 : -.2, 0, a * .72, 2.6, e * .6, C.zone, { solid: 1, top: false }); b.decal('dark', 0, 0, e * .3 + .03, 1.4, 2, 0); b.hip('thatch', 0, 2.5, 0, a * .72, e * .6, 2.7, .7, '#94804e'); }); }); }); }); return; }
  // the great platform and the terrace in front of it
  b.at(0, 0, -25, 0, b => pyr(b, { w: 100, d: 80, H: 9, n: 3, tw: 95.2, td: 75.2, c: 6 }, K));
  b.at(0, 0, 21, 0, b => pyr(b, { w: 110, d: 52, H: 3, n: 1, tw: 108.6, td: 50.6, c: 5 }, K)); b.stairs(C.ruin ? 'rubble' : 'plaster', 0, 0, 52.6, 74, 6.2, 3, C.st, { step: .33 });
  for (const s of [-1, 1]) b.stairs(C.ruin ? 'rubble' : 'plaster', s * 17.6, 3, 24, 8.4, 9.6, 6, C.st, { step: .35 });
  b.at(0, 9, 0, 0, b => { const sh = (w, d, c) => ({ w, d, h1: 2.7, h2: 2.4, dw: 1.7, comb: c ? { w: w * .8, d: d * .36, h: c, n: 1 } : null });
    b.at(0, 0, -51, 0, b => small(b, { w: 24, d: 20, H: 6.6, n: 3, tw: 14, td: 11, sw: 6, masks: 1, s: sh(10.5, 7.5, S > 2 ? 4.5 : 0) }, C));
    b.at(-35, 0, -30, PI / 2, b => small(b, { w: 18, d: 15, H: 4.4, n: 2, tw: 12, td: 9.5, sw: 5, s: sh(9.5, 6.5, S > 2 ? 3.2 : 0) }, C)); b.at(35, 0, -30, -PI / 2, b => small(b, { w: 18, d: 15, H: 4.4, n: 2, tw: 12, td: 9.5, sw: 5, s: sh(9.5, 6.5, S > 2 ? 3.2 : 0) }, C));
    if (S > 2) { b.at(0, 0, -14, 0, b => small(b, { w: 19, d: 16, H: 5, n: 2, tw: 12, td: 10, sw: 5.4, s: sh(9.8, 7, 4) }, C)); for (const s of [-1, 1]) { b.at(s * 27, 0, -54, 0, b => small(b, { w: 13, d: 12, H: 3.2, n: 2, tw: 9.4, td: 8, sw: 4, s: sh(7.8, 5.8, 0) }, C)); b.at(s * 33, 0, -5, 0, b => small(b, { w: 13, d: 12, H: 3.2, n: 2, tw: 9.4, td: 8, sw: 4, s: sh(7.8, 5.8, 0) }, C)); } } });
  if (S > 2) b.at(0, 3, 0, 0, b => { const big = S > 3; // frontal temples: 34 (west), 33 (centre), 32 (east)
    b.at(-36, 0, 27, 0, b => small(b, { w: 25, d: 24, H: 10.5, n: 3, tw: 14, td: 12, sw: 7, s: { w: 11, d: 8, h1: 2.9, h2: 2.7, dw: 2, comb: { w: 9, d: 3, h: 6, n: 2 } } }, C));
    b.at(0, 0, 28, 0, b => small(b, big ? { w: 26, d: 25, H: 17, n: 5, tw: 13, td: 11, sw: 7.4, s: { w: 10.4, d: 7.8, h1: 2.9, h2: 2.8, dw: 2, comb: { w: 8.8, d: 3, h: 9.2, n: 3 } } } : { w: 24, d: 22, H: 8, n: 3, tw: 14, td: 12, sw: 7, masks: 1, s: { w: 10.5, d: 8, h1: 2.9, h2: 2.6, dw: 2, comb: { w: 8, d: 3, h: 4, n: 1 } } }, C));
    if (big) b.at(36, 0, 27, 0, b => small(b, { w: 24, d: 24, H: 10, n: 4, tw: 13, td: 11.5, sw: 7, s: { w: 10.5, d: 7.8, h1: 2.9, h2: 2.7, dw: 2, comb: { w: 8.6, d: 3, h: 6, n: 2 } } }, { ...C, body: C.ruin ? C.body : tint(K.body, 1), low: K.low, top: K.top })); });
  // rows of stelae with their altars along the foot of the stairway
  const N = m.stelae !== undefined ? m.stelae : S > 3 ? 11 : 6; for (let i = 0; i < N; i++) { const x = (i - (N - 1) / 2) * 7.6 + (r() - .5), z = 57 + (i % 2) * 3.4, dn = C.ruin && r() < .4; stela(b, x, 0, z, 2 + r() * .9, { plain: i % 3 === 1 && S > 3, down: dn, rot: r() * 2 }, C); altar(b, x, 0, z + 1.9, .75, C, i % 3 === 1); }
  if (C.veg > .3) for (let i = 0; i < 14; i++) tree(b, r, (r() - .5) * 90, 9, -62 + r() * 72, .8 + r() * .5);
} };

// ---------- Central Acropolis: courts and palaces, with the small ball court of the Great Plaza in front. early:1 = the first palace only ----------
const ball = (b, L, w, C, z) => { for (const s of [-1, 1]) { b.at(s * (w / 2 + 3), 0, z || 0, 0, b => { b.box(C.mat, s * 1, -.5, 0, 4, 3.1, L, C.wall, { solid: 1 }); const q = [[-s * 3, 0, 0], [-s * 1, 2.6, 0]]; const a = [q[0][0], 0, L / 2], e = [q[0][0], 0, -L / 2], f = [q[1][0], 2.6, -L / 2], g = [q[1][0], 2.6, L / 2]; if (s > 0) b.quad(C.mat, e, a, g, f, C.zone); else b.quad(C.mat, a, e, f, g, C.zone); b.quad(C.mat, s > 0 ? a : [q[1][0], 0, L / 2], s > 0 ? [q[1][0], 0, L / 2] : a, g, g, C.zone); b.quad(C.mat, s > 0 ? [q[1][0], 0, -L / 2] : e, s > 0 ? e : [q[1][0], 0, -L / 2], f, f, C.zone); b.solid(-s * 2, -.5, 0, 2, 2, L); }); } };
TM.models.tikal_central = { foot: () => [190, 110], h: m => m.early ? 14 : 32, build(b, m) {
  const C = paint({ tone: 'cream', ...m }), K = { ...C }, e = m.early, H = 4.2;
  b.at(e ? -30 : 0, 0, -11, 0, b => { pyr(b, { w: e ? 110 : 186, d: 82, H, n: 1, tw: e ? 107.6 : 183.6, td: 79.6, c: 6 }, K); for (const x of e ? [0] : [-34, 19]) b.stairs(C.ruin ? 'rubble' : 'plaster', x, 0, 48.4, 10, 8.2, H, C.st, { step: .35 }); if (!e) b.at(0, 0, 0, PI, b => b.stairs(C.ruin ? 'rubble' : 'plaster', 76, 0, 47, 9, 7, H, C.st, { step: .35 })); });
  b.at(0, H, 0, 0, b => { const P = (x, z, q, w, d, st, o) => b.at(x, 0, z, q, b => palace(b, { w, d, st, ...o }, C));
    if (e) { P(-50, -16, -PI / 2, 34, 9, 1); P(-30, -40, 0, 40, 9, 1); P(4, -10, PI / 2, 30, 8, 1); return; }
    P(-62, 22, 0, 44, 8, 1); P(-8, 22, 0, 38, 8, 2); P(54, 22, 0, 50, 8, 1);
    P(-84, -6, PI / 2, 34, 8, 1); P(-48, -5, 0, 42, 10, 2, { keep: 1 }); P(-17, -8, PI / 2, 22, 8, 1); P(16, -5, 0, 36, 9, 2); P(44, -8, PI / 2, 24, 8, 1); P(68, -4, 0, 32, 9, 1); P(86, -28, PI / 2, 26, 8, 1);
    P(-56, -38, 0, 50, 12, 3, { keep: 1 }); P(20, -38, 0, 66, 16, 4, { keep: 1 }); });
  if (!e) b.at(13, 0, 44, 0, b => ball(b, 15, 6.5, C));
  if (C.veg > .3) { const r = rng(17); for (let i = 0; i < 22; i++) tree(b, r, (r() - .5) * 170, H, -46 + r() * 64, .8 + r() * .6); }
} };

// ---------- Mundo Perdido: the four-sided pyramid in the west, the long platform with its temples in the east (sun observatory) ----------
TM.models.tikal_mundo = { foot: () => [176, 134], h: m => (m.H || 30) + 5, build(b, m) {
  const C = paint({ tone: 'cream', ...m }), H = m.H || 30, w = m.w || 67, n = m.n || 8, tw = w * .34, r = rng(8);
  b.at(-46, 0, 0, 0, b => { const o = { w, d: w, H, n, tw, td: tw, c: w * .09, sw: w * .19, sides: [0, 1, 2, 3], step: .45 }; pyr(b, o, C); if (H > 12) for (const q of [1, 3]) b.at(0, 0, 0, q * PI / 2, b => { for (const s of [-1, 1]) for (const t of [1, 3, 5]) { const y = t * H / n, z = w / 2 - (w - tw) / 2 / n * (t + .1); b.at(s * w * .15, y, z, 0, b => { b.box(C.mat, 0, 0, -.3, w * .075, H / n * .92, 1.6, C.zone, { solid: 1 }); panel(b, 2, C.old, 0, .08, .55, w * .072, H / n * .84, 0, C.art); }); } }); overgrow(b, o, C, 91); }); if (C.veg > .3) { ceiba(b, 22, 0, 44, 27, 2); ceiba(b, 14, 0, -40, 24, 7); for (let i = 0; i < 10; i++) tree(b, r, 6 + r() * 38, 0, (r() - .5) * 110, 1 + r() * .5); }
  const L = m.plat === undefined ? 124 : m.plat; if (!L) return; b.at(66, 0, 0, -PI / 2, b => { pyr(b, { w: L, d: 22, H: 3, n: 1, tw: L - 1.6, td: 20.4, c: 2, sw: 12, step: .33 }, C); b.at(0, 3, -1, 0, b => { const k = m.early ? 0 : 1; for (const x of [-L * .37, 0, L * .37]) b.at(x, 0, 0, 0, b => { const f = x ? 1 : 1.25; if (k) small(b, { w: 15 * f, d: 13, H: 3.6 * f, n: 2, tw: 11 * f, td: 9, sw: 5, s: { w: 9 * f, d: 6.6, h1: 2.7, h2: 2.4, dw: 1.8, comb: { w: 7 * f, d: 2.4, h: 3.4 * f, n: 1 } } }, { ...C, body: C.ruin ? C.body : C.fade ? '#a66f59' : '#b04630', low: C.ruin ? C.low : '#8a3423' }); else { b.box('plaster', 0, -.2, 0, 9 * f, 2.8, 6, '#a5452f', { solid: 1, top: false }); b.decal('dark', 0, 0, 3.03, 1.5, 2, 0); b.hip('thatch', 0, 2.5, 0, 9 * f, 6, 3, .7, '#94804e'); } }); }); });
} };

// ---------- 5C-49: talud and tablero, the manner of Teotihuacan ----------
TM.models.tikal_talud = { foot: () => [38, 44], h: () => 25, build(b, m) { const C = paint({ tone: 'red', ...m }), n = 5, H = 15.4, th = H / n, M = C.mat, fr = C.ruin ? C.trim : C.fade ? '#c4b899' : '#efe4c8';
  b.at(0, 0, -3, 0, b => { for (let i = 0; i < n; i++) { const w = 37 - i * 4.4, d = 35 - i * 4.4, y = i * th; b.taper(M, 0, y - (i ? 0 : 1.5), 0, w, d, w - 1.8, d - 1.8, th * .42 + (i ? 0 : 1.5), C.body, { ao: .8 }); b.box(M, 0, y + th * .42, 0, w - 1.5, th * .58, d - 1.5, C.low); for (const k of [.42, .86]) b.box(M, 0, y + th * k, 0, w - .8, th * .14, d - .8, fr, { bottom: 1, topCol: C.top }); for (let q = 0; q < 4; q++) b.at(0, 0, 0, q * PI / 2, b => { const W = q % 2 ? d : w, Z = (q % 2 ? w : d) / 2 - .4; for (const s of [-1, 1]) b.box(M, s * (W / 2 - .85), y + th * .56, Z - .28, .85, th * .3, .54, fr); }); b.solid(0, y - 1.5, 0, w - 1, th + 1.5, d - 1); }
    const zf = 20.6, zt = 35 / 2 - 4.4 / 2 * 4 - .3; b.stairs(C.ruin ? 'rubble' : 'plaster', 0, 0, zf, 9, zf - zt, H, C.st, { step: .4 }); b.solid(0, 0, (zf + zt - .16) / 2, 9, H, zf - zt + .16, [H + .3, 0]); for (const s of [-1, 1]) { b.quad(M, [s * 5.2 - .7, 1, zf], [s * 5.2 + .7, 1, zf], [s * 5.2 + .7, H + 1, zt], [s * 5.2 - .7, H + 1, zt], fr); b.quad(M, [s * 5.2 - .7, 0, zf], [s * 5.2 + .7, 0, zf], [s * 5.2 + .7, 1, zf], [s * 5.2 - .7, 1, zf], fr); b.quad(M, [s * 5.2 + .7, 0, zf], [s * 5.2 + .7, 0, zt], [s * 5.2 + .7, H + 1, zt], [s * 5.2 + .7, 1, zf], fr); b.quad(M, [s * 5.2 - .7, 0, zt], [s * 5.2 - .7, 0, zf], [s * 5.2 - .7, 1, zf], [s * 5.2 - .7, H + 1, zt], fr); b.solid(s * 5.2, 0, (zf + zt) / 2, 1.4, H + 1, zf - zt, [H + 1, 1]); }
    b.at(0, H, -1.4, 0, b => shrine(b, { w: 12, d: 9, h1: 3, h2: 2.8, dw: 2, doors: 1 }, C)); overgrow(b, { w: 37, d: 35, H, n, tw: 15, td: 13, sw: 9 }, C, 49); }); } };

// ---------- Plaza of the Seven Temples: seven small temples in a row (east), palaces (south, west), three ball courts side by side (north) ----------
TM.models.tikal_seven = { foot: () => [84, 116], h: () => 20, build(b, m) { const C = paint({ tone: 'red', ...m });
  for (let i = -3; i <= 3; i++) { const f = i ? 1 : 1.45; b.at(33, 0, 6 + i * 11.6 + Math.sign(i) * 2.2, -PI / 2, b => small(b, { w: 10.4 * f, d: 11, H: 3.4 * f, n: 2, tw: 8 * f, td: 7.6, sw: 3.6, s: { w: 7 * f, d: 5.4, h1: 2.6, h2: 2.2, dw: 1.6, comb: { w: 5.6 * f, d: 2, h: 3 * f, n: 1 } } }, C)); }
  b.at(-36, 0, 8, PI / 2, b => palace(b, { w: 62, d: 9 }, C)); b.at(-4, 0, 53, PI, b => palace(b, { w: 46, d: 8 }, C));
  if (C.veg > .3) { const r = rng(29); for (let i = 0; i < 9; i++) tree(b, r, -22 + r() * 40, 0, -28 + r() * 70, 1 + r() * .6); }
  if (!m.nocourt) for (const x of [-15, 0, 15]) b.at(x - 3, 0, -48, 0, b => ball(b, 16, 5.6, C)); } };

// ---------- East Plaza: ball court and the market quadrangle. twin:1 = the first twin pyramids that stood here ----------
const radial = (b, w, H, C) => pyr(b, { w, d: w, H, n: 5, tw: w * .46, td: w * .46, c: w * .1, sw: w * .27, sides: [0, 1, 2, 3], step: .4 }, C);
TM.models.tikal_east = { foot: () => [92, 82], h: m => m.twin ? 14 : 10, build(b, m) { const C = paint({ tone: 'cream', ...m });
  if (m.twin) { for (const s of [-1, 1]) b.at(s * 32, 0, 0, 0, b => radial(b, 20, 8, C)); return; }
  b.at(-27, 0, 20, 0, b => ball(b, 22, 7, C)); b.at(14, 0, -4, 0, b => { const q = 58; for (let i = 0; i < 4; i++) b.at(0, 0, 0, i * PI / 2, b => { for (const s of [-1, 1]) b.at(s * q * .235, 0, q / 2 - 3.5, 0, b => { b.box(C.mat, 0, -.5, 0, q * .33, 1, 8.6, C.wall, { solid: 1 }); b.at(0, .5, 0, 0, b => palace(b, { w: q * .32, d: 6.4 }, C)); }); }); for (const s of [-1, 1]) b.at(0, 0, s * 8, s < 0 ? PI : 0, b => palace(b, { w: 26, d: 6 }, C)); }); } };

// ---------- twin-pyramid group: two flat four-stair pyramids, a row of stelae, the walled enclosure of the king's stela (north), a hall with nine doors (south) ----------
TM.models.tikal_twin = { foot: () => [122, 96], h: m => m.state === 'build' ? 10 : 17, build(b, m) { const C = paint({ tone: 'red', ...m }), bl = m.state === 'build', M = C.mat;
  b.box(M, 0, -1.2, 0, 122, 1.6, 96, C.ruin ? '#7d8560' : C.fade ? '#cfc5a8' : '#e8dec3', { solid: 1 }); b.at(0, .4, 0, 0, b => {
    for (const s of [-1, 1]) b.at(s * 41, 0, 2, 0, b => { if (bl && s > 0) { b.box('rubble', 0, 0, 0, 24, 3, 24, '#bfae8b', { solid: 1 }); b.at(0, 3, 0, 0, b => scaffold(b, 20, 20, 3)); } else radial(b, 27, 12, C); if (C.veg > .3) overgrow(b, { w: 27, d: 27, H: 12, n: 5, tw: 12, td: 12, sw: 7 }, { ...C, veg: C.veg * .5 }, 61 + s); });
    if (C.veg > .3) { const r = rng(23); ceiba(b, 6, 0, 14, 28, 5); for (let i = 0; i < 11; i++) tree(b, r, (r() - .5) * 46, 0, (r() - .35) * 50, 1 + r() * .6); }
    if (!bl) for (let i = -4; i <= 4; i++) { stela(b, 23.2, 0, 2 + i * 3.6, 2.3, { plain: 1 }, C); altar(b, 21.4, 0, 2 + i * 3.6, .7, C, 1); }
    b.at(0, 0, 40, PI, b => palace(b, { w: 40, d: 7, back: false }, C));
    // enclosure: roofless walls, one corbelled doorway to the south
    b.at(0, 0, -35, 0, b => { const w = 22, d = 17, h = 3.6; for (const s of [-1, 1]) { b.box(M, s * (w / 2 - .7), -.3, 0, 1.4, h, d, C.wall, { solid: 1 }); b.box(M, s * (w / 4 + .55), -.3, d / 2 - .8, w / 2 - 1.1 - 1.4, h, 1.6, C.wall, { solid: 1 }); b.quad(M, s < 0 ? [-1.1, 2.1, d / 2 + .01] : [0, 3.4, d / 2 + .01], s < 0 ? [0, 3.4, d / 2 + .01] : [1.1, 2.1, d / 2 + .01], s < 0 ? [0, 3.4, d / 2 + .01] : [1.1, 3.4, d / 2 + .01], s < 0 ? [-1.1, 3.4, d / 2 + .01] : [0, 3.4, d / 2 + .01], C.wall); } b.box(M, 0, -.3, -d / 2 + .7, w - 2.8, h, 1.4, C.wall, { solid: 1 }); b.box(M, 0, h - .3, d / 2 - .8, 4.4, .9, 1.8, C.zone, { bottom: 1 }); if (!bl) { stela(b, 0, 0, -2, 3, {}, C); altar(b, 0, 0, .4, .95, C); } }); }); } };
}
