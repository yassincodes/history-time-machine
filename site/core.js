// core.js — shared building blocks: random numbers, textures, the geometry builder.
// Every city, documented or imagined, is drawn with these.
window.TM = window.TM || {};
{
const TM = window.TM;
TM.rng = seed => { let a = (seed >>> 0) || 1; return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
TM.hash = s => { let h = 2166136261; s = String(s); for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
const clamp = TM.clamp = (v, a, b) => v < a ? a : v > b ? b : v;
const lerp = TM.lerp = (a, b, t) => a + (b - a) * t;
TM.smooth = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
// value noise, period-free
const h2 = (x, y) => { let n = Math.imul(x, 374761393) + Math.imul(y, 668265263) | 0; n = Math.imul(n ^ n >>> 13, 1274126177); return ((n ^ n >>> 16) >>> 0) / 4294967296; };
TM.noise = (x, y) => { const xi = Math.floor(x), yi = Math.floor(y); let u = x - xi, v = y - yi; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); return lerp(lerp(h2(xi, yi), h2(xi + 1, yi), u), lerp(h2(xi, yi + 1), h2(xi + 1, yi + 1), u), v); };
TM.fbm = (x, y, o = 4) => { let s = 0, a = .5, t = 0; for (let i = 0; i < o; i++) { s += a * TM.noise(x, y); t += a; a *= .5; x = x * 2.03 + 17; y = y * 2.03 + 9; } return s / t; };

// ---------- colours (sRGB hex to linear) ----------
const cc = {};
TM.lin = hex => cc[hex] || (cc[hex] = [1, 3, 5].map(i => { if (hex.length === 4) hex = '#' + [...hex.slice(1)].map(c => c + c).join(''); const v = parseInt(hex.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }));

// ---------- textures ----------
const cv = (w, h = w) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
TM.canvas = cv;
const TILE = { plaster: 5, mud: 4, stone: 2.6, rubble: 3, brick: 2, frame: 3, plank: 2, pave: 3, tile: 2.2, thatch: 2.6, leaf: 2 };

// Decal atlas: doors, windows, friezes. 8 x 4 cells of 256 px.
const DEC = ['door', 'door2', 'archdoor', 'curtain', 'shutter', 'lattice', 'archwin', 'glazed', 'sash', 'shoji', 'vent', 'shop', 'trapdoor', 'screen', 'lancet', 'rose', 'fret', 'glaze', 'meander', 'glyph', 'zellige', 'stripe', 'horseshoe', 'stall', 'dark', 'discs'];
TM.DEC = {}; DEC.forEach((n, i) => TM.DEC[n] = i);
const atlas = () => {
  const c = cv(2048, 1024), g = c.getContext('2d'), r = TM.rng(77);
  const cell = (n, f) => { const i = TM.DEC[n]; g.save(); g.translate(i % 8 * 256, (i >> 3) * 256); g.beginPath(); g.rect(0, 0, 256, 256); g.clip(); f(); g.restore(); };
  const R = (col, x, y, w, h) => { g.fillStyle = col; g.fillRect(x, y, w, h); };
  const shade = (x, y, w, h) => { const q = g.createLinearGradient(0, y, 0, y + h * .5); q.addColorStop(0, 'rgba(0,0,0,.6)'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x, y, w, h); };
  const planks = (x, y, w, h, n, base) => { for (let i = 0; i < n; i++) { R(base[i % base.length], x + i * w / n, y, w / n - 1.5, h); } for (let i = 0; i < 60; i++) R('rgba(0,0,0,.12)', x + r() * w, y + r() * h, 1, 12 + r() * 40); };
  const archPath = (x, y, w, h, pointed) => { g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, y + w * .5); if (pointed) { g.quadraticCurveTo(x, y + w * .12, x + w / 2, y); g.quadraticCurveTo(x + w, y + w * .12, x + w, y + w * .5); } else g.arc(x + w / 2, y + w / 2, w / 2, Math.PI, 0); g.lineTo(x + w, y + h); g.closePath(); };
  cell('door', () => { R('#3a2a1e', 0, 0, 256, 256); planks(22, 24, 212, 232, 5, ['#7c5533', '#6d4a2c', '#83603c']); R('#4a321f', 22, 70, 212, 16); R('#4a321f', 22, 190, 212, 16); shade(22, 24, 212, 120); g.fillStyle = '#c9b06a'; g.beginPath(); g.arc(205, 140, 8, 0, 7); g.fill(); });
  cell('door2', () => { R('#2c2018', 0, 0, 256, 256); planks(20, 22, 106, 234, 3, ['#8a5a30', '#7a4e2a']); planks(130, 22, 106, 234, 3, ['#7a4e2a', '#8a5a30']); g.fillStyle = '#d3ab55'; for (let y = 0; y < 6; y++) for (let x = 0; x < 6; x++) { g.beginPath(); g.arc(38 + x * 36, 48 + y * 38, 5, 0, 7); g.fill(); } shade(20, 22, 216, 120); });
  cell('archdoor', () => { archPath(4, 4, 248, 260); g.fillStyle = '#d8cdb8'; g.fill(); archPath(28, 28, 200, 240); g.save(); g.clip(); planks(28, 20, 200, 240, 6, ['#6b4a2c', '#5d3f25', '#75522f']); shade(28, 20, 200, 160); g.restore(); });
  cell('curtain', () => { R('#4d3a28', 0, 0, 256, 256); R('#120d0a', 22, 24, 212, 232); for (let i = 0; i < 7; i++) R(i % 2 ? '#a9583b' : '#bf6d48', 22 + i * 18, 24, 18, 226 - i * 3); shade(22, 24, 212, 120); });
  cell('shutter', () => { R('#4a3827', 0, 0, 256, 256); R('#15110e', 26, 26, 204, 204); planks(26, 26, 70, 204, 3, ['#7d6242', '#6e5538']); planks(160, 26, 70, 204, 3, ['#6e5538', '#7d6242']); shade(26, 26, 204, 130); });
  cell('lattice', () => { R('#5b4028', 0, 0, 256, 256); R('#1c140e', 20, 20, 216, 216); g.strokeStyle = '#8a6340'; g.lineWidth = 7; for (let i = -6; i < 14; i++) { g.beginPath(); g.moveTo(i * 28, 20); g.lineTo(i * 28 + 216, 236); g.moveTo(i * 28, 20); g.lineTo(i * 28 - 216, 236); g.stroke(); } g.strokeStyle = '#5b4028'; g.lineWidth = 20; g.strokeRect(10, 10, 236, 236); });
  cell('archwin', () => { archPath(10, 4, 236, 252); g.fillStyle = '#d9cfbd'; g.fill(); archPath(36, 30, 184, 226); g.fillStyle = '#17120f'; g.fill(); });
  cell('glazed', () => { R('#4b3827', 0, 0, 256, 256); R('#3d4a4d', 18, 18, 220, 220); g.strokeStyle = '#8c8f88'; g.lineWidth = 3; for (let i = -8; i < 16; i++) { g.beginPath(); g.moveTo(i * 24, 18); g.lineTo(i * 24 + 220, 238); g.moveTo(i * 24, 18); g.lineTo(i * 24 - 220, 238); g.stroke(); } R('#4b3827', 122, 0, 12, 256); R('#4b3827', 0, 0, 256, 18); R('#4b3827', 0, 238, 256, 18); R('#4b3827', 0, 0, 18, 256); R('#4b3827', 238, 0, 18, 256); });
  cell('sash', () => { R('#efe9dc', 0, 0, 256, 256); const q = g.createLinearGradient(0, 0, 200, 256); q.addColorStop(0, '#7f9aa5'); q.addColorStop(.5, '#36464e'); q.addColorStop(1, '#222d33'); g.fillStyle = q; g.fillRect(28, 28, 200, 206); for (const x of [92, 156]) R('#efe9dc', x, 28, 8, 206); for (const y of [76, 126, 178]) R('#efe9dc', 28, y, 200, y === 126 ? 13 : 7); });
  cell('shoji', () => { R('#3b2a1c', 0, 0, 256, 256); R('#efe7d3', 14, 14, 228, 170); R('#5a402a', 14, 190, 228, 54); g.fillStyle = '#4a3523'; for (let i = 1; i < 6; i++) g.fillRect(14 + i * 38 - 2, 14, i === 3 ? 10 : 4, 230); for (let i = 1; i < 5; i++) g.fillRect(14, 14 + i * 34, 228, 4); });
  cell('vent', () => { R('#8b7a61', 0, 0, 256, 256); R('#120e0b', 34, 34, 188, 188); for (let i = 0; i < 4; i++) R('#6a5238', 62 + i * 40, 34, 12, 188); shade(34, 34, 188, 90); });
  cell('shop', () => { R('#4a3625', 0, 0, 256, 256); R('#17110d', 14, 20, 228, 170); shade(14, 20, 228, 170); for (let i = 0; i < 9; i++) { const y = 92 + (i % 2) * 48; g.fillStyle = ['#b5683f', '#c98d53', '#8d5a3a', '#cdb383'][i % 4]; g.beginPath(); g.ellipse(36 + i * 23, y, 9, 14, 0, 0, 7); g.fill(); } R('#5e4630', 14, 106, 228, 6); planks(14, 176, 228, 80, 6, ['#7c5f40', '#6c5136']); });
  cell('trapdoor', () => { g.fillStyle = '#c9c2b4'; g.beginPath(); g.moveTo(26, 0); g.lineTo(230, 0); g.lineTo(256, 256); g.lineTo(0, 256); g.fill(); g.fillStyle = '#18130f'; g.beginPath(); g.moveTo(58, 34); g.lineTo(198, 34); g.lineTo(222, 256); g.lineTo(34, 256); g.fill(); });
  cell('screen', () => { R('#7e2a1d', 0, 0, 256, 256); R('#efe3c8', 16, 16, 224, 150); g.fillStyle = '#7e2a1d'; for (let i = 0; i < 9; i++) { g.fillRect(16 + i * 28 - 2, 16, 5, 150); if (i < 6) g.fillRect(16, 16 + i * 28, 224, 5); } R('#93382a', 16, 178, 224, 64); R('#7e2a1d', 122, 0, 12, 256); });
  cell('lancet', () => { archPath(8, 2, 240, 254, 1); g.fillStyle = '#d5cdbd'; g.fill(); archPath(36, 34, 184, 222, 1); g.save(); g.clip(); R('#26323c', 0, 0, 256, 256); const p = ['#7a2f3a', '#2f557f', '#b08a3e', '#3f6a4c']; for (let y = 0; y < 12; y++) for (let x = 0; x < 9; x++) if (r() < .55) R(p[r() * 4 | 0], 36 + x * 21, 34 + y * 19, 18, 16); R('#d5cdbd', 122, 34, 11, 222); g.restore(); });
  cell('rose', () => { g.fillStyle = '#d5cdbd'; g.beginPath(); g.arc(128, 128, 126, 0, 7); g.fill(); g.fillStyle = '#26323c'; g.beginPath(); g.arc(128, 128, 104, 0, 7); g.fill(); for (let i = 0; i < 12; i++) { g.save(); g.translate(128, 128); g.rotate(i * Math.PI / 6); g.fillStyle = i % 2 ? '#7a2f3a' : '#2f557f'; g.beginPath(); g.ellipse(0, -66, 16, 30, 0, 0, 7); g.fill(); g.restore(); } g.fillStyle = '#d5cdbd'; g.beginPath(); g.arc(128, 128, 22, 0, 7); g.fill(); });
  cell('fret', () => { R('#9c2f22', 0, 0, 256, 256); g.fillStyle = '#efe4cd'; for (let k = 0; k < 2; k++) { const x = k * 128; g.fillRect(x + 8, 200, 112, 24); g.fillRect(x + 8, 40, 24, 180); g.fillRect(x + 8, 40, 84, 22); g.fillRect(x + 70, 40, 22, 96); g.fillRect(x + 50, 114, 40, 22); for (let s = 0; s < 4; s++) g.fillRect(x + 96, 176 - s * 26, 10 + s * 6, 26); } });
  cell('glaze', () => { R('#1f57a4', 0, 0, 256, 256); for (let y = 0; y < 16; y++) for (let x = 0; x < 8; x++) R(`rgba(${r() < .5 ? '0,20,60' : '120,180,240'},${r() * .2})`, x * 32 + (y % 2) * 16, y * 16, 31, 15); for (const [x, y] of [[64, 128], [192, 128]]) { for (let i = 0; i < 12; i++) { g.save(); g.translate(x, y); g.rotate(i * Math.PI / 6); g.fillStyle = '#f3ead2'; g.beginPath(); g.ellipse(0, -28, 6, 16, 0, 0, 7); g.fill(); g.restore(); } g.fillStyle = '#dca83c'; g.beginPath(); g.arc(x, y, 11, 0, 7); g.fill(); } R('#dca83c', 0, 0, 256, 14); R('#dca83c', 0, 242, 256, 14); R('#f3ead2', 0, 20, 256, 6); R('#f3ead2', 0, 230, 256, 6); });
  cell('meander', () => { R('#e9dfca', 0, 0, 256, 256); g.strokeStyle = '#27517a'; g.lineWidth = 16; for (let k = 0; k < 2; k++) { const x = k * 128; g.beginPath(); g.moveTo(x, 210); g.lineTo(x + 108, 210); g.lineTo(x + 108, 60); g.lineTo(x + 30, 60); g.lineTo(x + 30, 160); g.lineTo(x + 70, 160); g.lineTo(x + 70, 110); g.stroke(); } R('#a5402c', 0, 0, 256, 18); R('#a5402c', 0, 238, 256, 18); });
  cell('glyph', () => { R('#e3d2a8', 0, 0, 256, 256); const p = ['#a5452c', '#2f6f8c', '#5c7c3c', '#3a2c1c']; for (let y = 0; y < 4; y++) for (let x = 0; x < 6; x++) { g.fillStyle = p[r() * 4 | 0]; const X = 14 + x * 40, Y = 12 + y * 62, k = r() * 5 | 0; if (k === 0) { g.beginPath(); g.arc(X + 14, Y + 20, 12, 0, 7); g.fill(); } else if (k === 1) g.fillRect(X, Y + 6, 26, 9), g.fillRect(X + 9, Y + 6, 8, 40); else if (k === 2) { g.beginPath(); g.moveTo(X, Y + 44); g.lineTo(X + 14, Y + 6); g.lineTo(X + 28, Y + 44); g.fill(); } else if (k === 3) { g.fillRect(X, Y + 12, 28, 6); g.fillRect(X, Y + 26, 28, 6); g.fillRect(X, Y + 40, 28, 6); } else { g.beginPath(); g.ellipse(X + 14, Y + 26, 14, 8, 0, 0, 7); g.fill(); } } });
  cell('zellige', () => { R('#f3efe4', 0, 0, 256, 256); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { g.save(); g.translate(32 + x * 64, 32 + y * 64); g.fillStyle = (x + y) % 2 ? '#1f7a72' : '#23548f'; for (let k = 0; k < 2; k++) { g.rotate(Math.PI / 4); g.fillRect(-20, -20, 40, 40); } g.fillStyle = '#e0b04a'; g.beginPath(); g.arc(0, 0, 8, 0, 7); g.fill(); g.restore(); } });
  cell('stripe', () => { for (let i = 0; i < 8; i++) R(i % 2 ? '#f1ece0' : '#2c6f9c', i * 32, 0, 32, 256); });
  cell('horseshoe', () => { g.fillStyle = '#e8dfcb'; g.fillRect(6, 6, 244, 250); g.save(); g.beginPath(); g.moveTo(52, 256); g.lineTo(52, 150); g.arc(128, 118, 84, Math.PI * .84, Math.PI * .16); g.lineTo(204, 256); g.clip(); planks(20, 20, 216, 240, 6, ['#2f6d74', '#28616a', '#357a80']); g.fillStyle = '#d8c07a'; for (let y = 0; y < 5; y++) for (let x = 0; x < 6; x++) { g.beginPath(); g.arc(62 + x * 27, 90 + y * 36, 4, 0, 7); g.fill(); } shade(20, 30, 216, 140); g.restore(); });
  cell('stall', () => { for (let i = 0; i < 8; i++) R(i % 2 ? '#e8dcc0' : '#b3452f', i * 32, 0, 32, 256); });
  cell('dark', () => R('#130f0c', 0, 0, 256, 256));
  cell('discs', () => { R('#a63a28', 0, 0, 256, 256); g.fillStyle = '#efe6d2'; for (let y = 0; y < 2; y++) for (let x = 0; x < 2; x++) { g.beginPath(); g.arc(64 + x * 128, 64 + y * 128, 42, 0, 7); g.fill(); } });
  return c;
};

// one painted texture a city may bring: TM.art.<id> = { size: 512, paint(g, size) }. Material key 'art:<id>', uv 0..1, white vertex colour keeps it as painted.
TM.art = {};
TM.atlas = atlas;

// ---------- geometry builder ----------
// Local axes: +x right, +y up, +z = the front of the building.
TM.slim = G => { for (const k in G.attributes) G.attributes[k].onUpload(drop); }; function drop() { this.array = null; }
class Builder {
  constructor(world) { this.ek = 7; this.w = world; this.g = {}; this.t = { x: 0, y: 0, z: 0, c: 1, s: 0, r: 0 }; }
  at(x, y, z, rot, fn) { const o = this.t, X = o.x + x * o.c + z * o.s, Z = o.z - x * o.s + z * o.c, r = o.r + (rot || 0); this.t = { x: X, y: o.y + y, z: Z, r, c: Math.cos(r), s: Math.sin(r) }; fn(this); this.t = o; }
  part() {} // names the part of a landmark that is drawn from here on: only carthage/tools/measure.js listens
  geo(m) { return this.g[m] || (this.g[m] = { p: [], n: [], u: [], c: [], i: [], e: m === 'decal' || m === 'farwin' ? [] : null }); }
  // corners a,b,c,d counter-clockwise seen from the front; uv in metres
  quad(m, a, b, c, d, col, uv, dark) {
    const g = this.geo(m), t = this.t, L = TM.lin(col), k = g.p.length / 3;
    let ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
    if (Math.abs(vx) + Math.abs(vy) + Math.abs(vz) < 1e-6) { vx = c[0] - a[0]; vy = c[1] - a[1]; vz = c[2] - a[2]; }
    if (Math.abs(ux) + Math.abs(uy) + Math.abs(uz) < 1e-6) { ux = c[0] - a[0]; uy = c[1] - a[1]; uz = c[2] - a[2]; }
    let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l;
    const NX = nx * t.c + nz * t.s, NZ = -nx * t.s + nz * t.c, P = [a, b, c, d];
    if (!uv) { const w = Math.hypot(ux, uy, uz), h = Math.hypot(vx, vy, vz); uv = [0, 0, w, 0, w, h, 0, h]; }
    for (let i = 0; i < 4; i++) { const q = P[i], f = dark && i < 2 ? dark : 1; g.p.push(t.x + q[0] * t.c + q[2] * t.s, t.y + q[1], t.z - q[0] * t.s + q[2] * t.c); g.n.push(NX, ny, NZ); g.u.push(uv[i * 2], uv[i * 2 + 1]); g.c.push(L[0] * f, L[1] * f, L[2] * f); }
    g.i.push(k, k + 1, k + 2, k, k + 2, k + 3); if (g.e) { this.ek = this.ek * 48271 % 2147483647; const e = .02 + this.ek / 2147483647; g.e.push(e, e, e, e); }
  }
  // a leaf card: a painted square at x,y,z facing any way, lit as if it were part of a round crown (normal nx,ny,nz)
  card(cell, x, y, z, w, h, yaw, tilt, col, nx, ny, nz) { const g = this.geo('card'), t = this.t, L = TM.lin(col), k = g.p.length / 3, c = Math.cos(yaw), s = Math.sin(yaw), ct = Math.cos(tilt), st = Math.sin(tilt), [u0, v0, u1, v1] = TM.UV[cell], l = Math.hypot(nx, ny, nz) || 1; for (const [a, b, u, v] of [[-.5, -.5, u0, v0], [.5, -.5, u1, v0], [.5, .5, u1, v1], [-.5, .5, u0, v1]]) { const X = a * w, Y = b * h * ct, Z = b * h * st, lx = x + X * c + Z * s, lz = z - X * s + Z * c; g.p.push(t.x + lx * t.c + lz * t.s, t.y + y + Y, t.z - lx * t.s + lz * t.c); g.n.push((nx * t.c + nz * t.s) / l, ny / l, (-nx * t.s + nz * t.c) / l); g.u.push(u, v); g.c.push(L[0], L[1], L[2]); } g.i.push(k, k + 1, k + 2, k, k + 2, k + 3); }
  // box standing on y, centred on x,z. o: {solid, top:false, bottom, ao, topCol, topMat}
  box(m, x, y, z, w, h, d, col, o) {
    o = o || {}; const a = w / 2, b = d / 2, Y = y + h, f = o.ao, X0 = x - a, X1 = x + a, Z0 = z - b, Z1 = z + b;
    this.quad(m, [X0, y, Z1], [X1, y, Z1], [X1, Y, Z1], [X0, Y, Z1], col, null, f);
    this.quad(m, [X1, y, Z0], [X0, y, Z0], [X0, Y, Z0], [X1, Y, Z0], col, null, f);
    this.quad(m, [X1, y, Z1], [X1, y, Z0], [X1, Y, Z0], [X1, Y, Z1], col, null, f);
    this.quad(m, [X0, y, Z0], [X0, y, Z1], [X0, Y, Z1], [X0, Y, Z0], col, null, f);
    if (o.top !== false) this.quad(o.topMat || m, [X0, Y, Z1], [X1, Y, Z1], [X1, Y, Z0], [X0, Y, Z0], o.topCol || col);
    if (o.bottom) this.quad(m, [X0, y, Z0], [X1, y, Z0], [X1, y, Z1], [X0, y, Z1], col);
    if (o.solid) this.solid(x, y, z, w, h, d);
  }
  // frustum with a rectangular plan (pyramid tiers, battered walls)
  taper(m, x, y, z, w0, d0, w1, d1, h, col, o) {
    o = o || {}; const a = w0 / 2, b = d0 / 2, A = w1 / 2, B = d1 / 2, Y = y + h;
    const q = [[x - a, y, z + b], [x + a, y, z + b], [x + a, y, z - b], [x - a, y, z - b]], T = [[x - A, Y, z + B], [x + A, Y, z + B], [x + A, Y, z - B], [x - A, Y, z - B]];
    for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; this.quad(m, q[i], q[j], T[j], T[i], col, null, o.ao); }
    if (o.top !== false && w1 > .01) this.quad(o.topMat || m, T[0], T[1], T[2], T[3], o.topCol || col);
    if (o.solid) this.solid(x, y, z, (w0 + w1) / 2, h, (d0 + d1) / 2);
  }
  cyl(m, x, y, z, r0, r1, h, n, col, o) {
    o = o || {}; const g = this.geo(m), t = this.t, L = TM.lin(col), a0 = o.a0 || 0, a1 = o.a1 === undefined ? Math.PI * 2 : o.a1, k = g.p.length / 3, sl = (r0 - r1) / (h || 1), nl = Math.hypot(1, sl), per = Math.max(r0, r1) * (a1 - a0);
    for (let i = 0; i <= n; i++) { const a = a0 + (a1 - a0) * i / n, S = Math.sin(a), C = Math.cos(a); for (const [r, yy, v] of [[r0, y, 0], [r1, y + h, 1]]) { const lx = x + S * r, lz = z + C * r, nx = S / nl, nz = C / nl; g.p.push(t.x + lx * t.c + lz * t.s, t.y + yy, t.z - lx * t.s + lz * t.c); g.n.push(nx * t.c + nz * t.s, sl / nl, -nx * t.s + nz * t.c); g.u.push(per * i / n, v * h * nl); const f = v ? 1 : o.ao || 1; g.c.push(L[0] * f, L[1] * f, L[2] * f); } }
    for (let i = 0; i < n; i++) { const b = k + i * 2; g.i.push(b, b + 2, b + 3, b, b + 3, b + 1); }
    if (o.cap && r1 > 0) { const c0 = g.p.length / 3; for (let i = 0; i <= n; i++) { const a = a0 + (a1 - a0) * i / n, lx = x + Math.sin(a) * r1, lz = z + Math.cos(a) * r1; g.p.push(t.x + lx * t.c + lz * t.s, t.y + y + h, t.z - lx * t.s + lz * t.c); g.n.push(0, 1, 0); g.u.push(lx, lz); g.c.push(L[0], L[1], L[2]); } g.p.push(t.x + x * t.c + z * t.s, t.y + y + h, t.z - x * t.s + z * t.c); g.n.push(0, 1, 0); g.u.push(x, z); g.c.push(L[0], L[1], L[2]); for (let i = 0; i < n; i++) g.i.push(c0 + n + 1, c0 + i, c0 + i + 1); }
    if (o.solid) this.w && this.w.addSolid({ x: t.x + x * t.c + z * t.s, z: t.z - x * t.s + z * t.c, r: Math.max(r0, r1 * .9), y0: t.y + y, y1: t.y + y + h });
  }
  // surface of revolution from a profile [[r,y],...]
  lathe(m, x, y, z, prof, n, col, o) { for (let i = 0; i < prof.length - 1; i++) { const [r0, y0] = prof[i], [r1, y1] = prof[i + 1]; if (Math.abs(y1 - y0) < 1e-4) continue; this.cyl(m, x, y + y0, z, r0, r1, y1 - y0, n, col, o); } }
  dome(m, x, y, z, r, h, n, col, bulb) { const p = [], K = 6; for (let i = 0; i <= K; i++) { const a = i / K * Math.PI / 2; p.push([r * Math.cos(a) * (bulb ? 1 + .22 * Math.sin(a * 2) : 1), h * Math.sin(a)]); } p[K][0] = .02; this.lathe(m, x, y, z, p, n, col); }
  gable(m, x, y, z, w, d, h, over, col, gm, gc) { // ridge along x
    const a = w / 2 + over, b = d / 2 + over, k = h / (d / 2), y0 = y - over * k, Y = y + h, t = .14;
    this.quad(m, [x - a, y0, z + b], [x + a, y0, z + b], [x + a, Y, z], [x - a, Y, z], col); this.quad(m, [x + a, y0, z - b], [x - a, y0, z - b], [x - a, Y, z], [x + a, Y, z], col);
    this.quad('plain', [x - a, y0 - t, z + b], [x + a, y0 - t, z + b], [x + a, y0, z + b], [x - a, y0, z + b], '#5d4a38'); this.quad('plain', [x + a, y0 - t, z - b], [x - a, y0 - t, z - b], [x - a, y0, z - b], [x + a, y0, z - b], '#5d4a38');
    this.quad('plain', [x + a, y0 - t, z + b], [x - a, y0 - t, z + b], [x - a, Y - t, z], [x + a, Y - t, z], '#4a3b2e'); this.quad('plain', [x - a, y0 - t, z - b], [x + a, y0 - t, z - b], [x + a, Y - t, z], [x - a, Y - t, z], '#4a3b2e');
    for (const s of [1, -1]) { const X = x + s * w / 2, F = [X, y, z + s * d / 2], G = [X, y, z - s * d / 2], H = [X, Y - .02, z]; this.quad(gm, F, G, H, H, gc, [0, 0, d, 0, d / 2, h, d / 2, h]); const A = x + s * a; this.quad('plain', [A, y0 - t, z + s * b], [A, Y - t, z], [A, Y, z], [A, y0, z + s * b], '#6d5842'); this.quad('plain', [A, Y - t, z], [A, y0 - t, z - s * b], [A, y0, z - s * b], [A, Y, z], '#6d5842'); }
  }
  hip(m, x, y, z, w, d, h, over, col) { // ridge along the longer side
    const a = w / 2 + over, b = d / 2 + over, r = Math.max(0, w - d) / 2, q = Math.max(0, d - w) / 2, Y = y + h, y0 = y - over * .35;
    const A = [x - a, y0, z + b], B = [x + a, y0, z + b], C = [x + a, y0, z - b], D = [x - a, y0, z - b], P = [x - r, Y, z + q], Q = [x + r, Y, z + q], R = [x + r, Y, z - q], S = [x - r, Y, z - q];
    const sl = Math.hypot(h, Math.min(a, b));
    this.quad(m, A, B, Q, P, col, [0, 0, 2 * a, 0, a + r, sl, a - r, sl]); this.quad(m, C, D, S, R, col, [0, 0, 2 * a, 0, a + r, sl, a - r, sl]); this.quad(m, B, C, R, Q, col, [0, 0, 2 * b, 0, b + q, sl, b - q, sl]); this.quad(m, D, A, P, S, col, [0, 0, 2 * b, 0, b + q, sl, b - q, sl]);
    this.quad('plain', D, C, B, A, '#4a3b2e');
  }
  curved(m, x, y, z, w, d, h, over, col, ridge) { // East Asian roof: concave slope, lifted corners
    const N = 4, ring = i => { const t = i / N, k = Math.pow(t, .72), a = lerp(w / 2 + over, Math.max(.1, (w - d) / 2 + d * .12), t), b = lerp(d / 2 + over, .06, t), Y = y - over * .22 + (h + over * .22) * (t * t * .55 + t * .45), up = (1 - k) * (1 - k) * over * .42; return { a, b, Y, up }; };
    for (let i = 0; i < N; i++) { const p = ring(i), q = ring(i + 1); const side = (ax, bz, ax2, bz2, f) => { // two halves so corners can lift
        const mid = f === 0 ? [x, p.Y, z + bz] : [x + ax, p.Y, z]; const mid2 = f === 0 ? [x, q.Y, z + bz2] : [x + ax2, q.Y, z]; const s = f === 0 ? Math.sign(bz) : Math.sign(ax);
        const L = f === 0 ? [x - s * p.a, p.Y + p.up, z + bz] : [x + ax, p.Y + p.up, z + s * p.b], R = f === 0 ? [x + s * p.a, p.Y + p.up, z + bz] : [x + ax, p.Y + p.up, z - s * p.b], L2 = f === 0 ? [x - s * q.a, q.Y + q.up, z + bz2] : [x + ax2, q.Y + q.up, z + s * q.b], R2 = f === 0 ? [x + s * q.a, q.Y + q.up, z + bz2] : [x + ax2, q.Y + q.up, z - s * q.b];
        const v0 = i * 1.1, v1 = v0 + 1.1, H = f === 0 ? p.a : p.b, H2 = f === 0 ? q.a : q.b; this.quad(m, L, mid, mid2, L2, col, [-H, v0, 0, v0, 0, v1, -H2, v1]); this.quad(m, mid, R, R2, mid2, col, [0, v0, H, v0, H2, v1, 0, v1]);
      }; side(0, p.b, 0, q.b, 0); side(0, -p.b, 0, -q.b, 0); side(p.a, 0, q.a, 0, 1); side(-p.a, 0, -q.a, 0, 1); }
    const e = ring(0); this.quad('plain', [x - e.a, e.Y - .05, z - e.b], [x + e.a, e.Y - .05, z - e.b], [x + e.a, e.Y - .05, z + e.b], [x - e.a, e.Y - .05, z + e.b], '#5b3024');
    const r = ring(N); this.box('plain', x, r.Y - .05, z, r.a * 2 + .3, .4, .34, ridge || '#4d5154'); for (const s of [1, -1]) this.box('plain', x + s * (r.a + .1), r.Y + .2, z, .3, .5, .4, ridge || '#4d5154');
  }
  // decal cell on a vertical plane: x,y = centre bottom, z = plane, side 0 front,1 right,2 back,3 left
  decal(name, x, y, z, w, h, side, col, rep) {
    const i = TM.DEC[name], e = .004, u0 = i % 8 / 8 + e, u1 = i % 8 / 8 + .125 - e, v1 = 1 - (i >> 3) / 4 - e, v0 = 1 - (i >> 3) / 4 - .25 + e, n = rep || 1;
    for (let k = 0; k < n; k++) { const a = x - w / 2 + w * k / n, b = a + w / n; let p; if (!side) p = [[a, y, z], [b, y, z], [b, y + h, z], [a, y + h, z]]; else if (side === 2) p = [[-a, y, z], [-b, y, z], [-b, y + h, z], [-a, y + h, z]]; else if (side === 1) p = [[z, y, -a], [z, y, -b], [z, y + h, -b], [z, y + h, -a]]; else p = [[z, y, a], [z, y, b], [z, y + h, b], [z, y + h, a]]; this.quad('decal', p[0], p[1], p[2], p[3], col || '#ffffff', [u0, v0, u1, v0, u1, v1, u0, v1]); }
  }
  // things that glow, burn or smoke; the engine decides what to do with them. kind: torch | lantern | lamp | gas | brazier
  lamp(x, y, z, kind) { const t = this.t; if (this.w && this.w.emit) this.w.emit('lamp', { x: t.x + x * t.c + z * t.s, y: t.y + y, z: t.z - x * t.s + z * t.c, kind: kind || 'torch' }); }
  smoke(x, y, z, size) { const t = this.t; if (this.w && this.w.emit) this.w.emit('smoke', { x: t.x + x * t.c + z * t.s, y: t.y + y, z: t.z - x * t.s + z * t.c, size: size || 1 }); }
  solid(x, y, z, w, h, d, slope) { const t = this.t; this.w && this.w.addSolid({ x: t.x + x * t.c + z * t.s, z: t.z - x * t.s + z * t.c, c: t.c, s: t.s, hx: w / 2, hz: d / 2, y0: t.y + y, y1: t.y + y + h, slope: slope ? [t.y + slope[0], t.y + slope[1]] : null }); }
  // stairs rising from front (+z) to back (-z). x centre, z = front edge, run = depth
  stairs(m, x, y, z, w, run, rise, col, o) { o = o || {}; const n = Math.max(2, Math.round(rise / (o.step || .3))), dz = run / n, dy = rise / n; for (let i = 0; i < n; i++) { const Z = z - i * dz, Y = y + i * dy; this.quad(m, [x - w / 2, Y, Z], [x + w / 2, Y, Z], [x + w / 2, Y + dy, Z], [x - w / 2, Y + dy, Z], col, null, .86); this.quad(m, [x - w / 2, Y + dy, Z], [x + w / 2, Y + dy, Z], [x + w / 2, Y + dy, Z - dz], [x - w / 2, Y + dy, Z - dz], col); }
    for (const s of [1, -1]) { const X = x + s * w / 2, A = [X, y, z], B = [X, y, z - run], C = [X, y + rise, z - run]; if (s > 0) this.quad(m, A, B, C, C, col); else this.quad(m, B, A, C, C, col); }
    this.solid(x, y, z - run / 2, w, rise, run, [y + rise, y]); }
  column(x, y, z, r, h, col, style) { const m = 'plain', n = 10; if (style === 'tuscan') { this.box(m, x, y, z, r * 2.5, r * .4, r * 2.5, col); this.cyl(m, x, y + r * .4, z, r, r * .84, h - r * 1.1, n, col, { ao: .85 }); this.box(m, x, y + h - r * .7, z, r * 2.5, r * .7, r * 2.5, col); }
    else if (style === 'ionic') { this.cyl(m, x, y, z, r * 1.3, r * 1.15, r * .6, n, col); this.cyl(m, x, y + r * .6, z, r, r * .84, h - r * 1.7, n, col, { ao: .85 }); this.box(m, x, y + h - r * 1.1, z, r * 2.9, r * .7, r * 1.9, col); for (const s of [1, -1]) this.box(m, x + s * r * 1.35, y + h - r * 1.6, z, r * .75, r * .9, r * 2, col); this.box(m, x, y + h - r * .4, z, r * 2.5, r * .4, r * 2.5, col); }
    else if (style === 'lotus') { this.cyl(m, x, y, z, r * 1.25, r * 1.25, r * .4, n, col); this.cyl(m, x, y + r * .4, z, r, r * .9, h - r * 2.6, n, col, { ao: .85 }); this.cyl(m, x, y + h - r * 2.2, z, r * .9, r * 1.6, r * 1.7, n, col); this.box(m, x, y + h - r * .5, z, r * 2, r * .5, r * 2, col); }
    else this.cyl(m, x, y, z, r, r * .9, h, 8, col, { ao: .85 });
    this.w && this.w.addSolid({ x: this.t.x + x * this.t.c + z * this.t.s, z: this.t.z - x * this.t.s + z * this.t.c, r: r * 1.1, y0: this.t.y + y, y1: this.t.y + y + h }); }
  merlons(m, x0, z0, x1, z1, y, col, size) { const s = size || .9, L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.floor(L / (s * 2))), a = Math.atan2(-(z1 - z0), x1 - x0); for (let i = 0; i < n; i++) { const t = (i + .5) / n; this.at(lerp(x0, x1, t), y, lerp(z0, z1, t), a, b => b.box(m, 0, 0, 0, s, s, .45, col)); } }
  meshes(mats, shadow) { // the arrays go to the graphics card and are then let go
    const out = []; for (const k in this.g) { const g = this.g[k]; if (!g.i.length) continue; const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(g.p, 3)); G.setAttribute('normal', new THREE.Float32BufferAttribute(g.n, 3)); if (g.e) G.setAttribute('e', new THREE.Float32BufferAttribute(g.e, 1)); G.setAttribute('uv', new THREE.Float32BufferAttribute(g.u, 2)); G.setAttribute('color', new THREE.Float32BufferAttribute(g.c, 3)); G.setIndex(g.i.length && g.p.length / 3 > 65535 ? new THREE.Uint32BufferAttribute(g.i, 1) : new THREE.Uint16BufferAttribute(g.i, 1)); G.computeBoundingSphere(); const m = new THREE.Mesh(G, k.startsWith('art:') ? TM.artMat(k, mats) : mats[k]); m.castShadow = !!shadow && k !== 'decal' && k !== 'farwin'; if (k === 'card') m.customDepthMaterial = mats.cardDepth; m.receiveShadow = true; m.matrixAutoUpdate = false; TM.slim(G); out.push(m); } this.g = {}; return out; }
}
TM.Builder = Builder;
}
