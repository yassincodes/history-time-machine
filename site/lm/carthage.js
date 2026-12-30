// lm/carthage.js — the landmarks of Punic Carthage. Every size comes from carthage/doc/punic.md; what is a guess is written there in "imagined".
{
const TM = window.TM, { rng, clamp, lerp } = TM, PI = Math.PI, mx = TM.tint;
const STONE = '#d9c59a', LIME = '#efe6d2', RED = '#7a2142';

// the temple of Eshmun: sixty steps, then a rectangular open court with columns on the three other sides (fr Wikipedia, Temple d'Eshmoun)
TM.models.carthage_eshmun = {
  foot: m => [m.w || 46, (m.d || 50) + 24], h: m => (m.rise || 13.2) + 14,
  build(b, m) {
    const w = m.w || 46, d = m.d || 50, H = m.rise || 13.2, z0 = -12, c = LIME, ruin = m.state === 'ruin';
    b.at(0, 0, z0, 0, b => {
      b.part('P24 Platform'); b.taper('stone', 0, -6, 0, w + 3, d + 3, w, d, H + 6, STONE, { ao: .7, topMat: 'stone', topCol: '#d8c8a4' }); b.solid(0, -6, 0, w, H + 6, d);
      b.part('P25 Stairway of sixty steps'); b.stairs('stone', 0, 0, d / 2 + 24, 16, 24, H, '#e6dabd', { step: H / 60 }); // 60 steps
      for (const s of [-1, 1]) { b.box('stone', s * 8.8, 0, d / 2 + 12, 1.6, 1.2, 24, STONE); b.quad('stone', [s * 8.8 - .8, 1.2, d / 2 + 24], [s * 8.8 + .8, 1.2, d / 2 + 24], [s * 8.8 + .8, H + 1, d / 2], [s * 8.8 - .8, H + 1, d / 2], c); b.quad('stone', [s * (8.8 + .8 * s), 0, d / 2 + (s > 0 ? 24 : 0)], [s * (8.8 + .8 * s), 0, d / 2 + (s > 0 ? 0 : 24)], [s * (8.8 + .8 * s), s > 0 ? H + 1 : 1.2, d / 2 + (s > 0 ? 0 : 24)], [s * (8.8 + .8 * s), s > 0 ? 1.2 : H + 1, d / 2 + (s > 0 ? 24 : 0)], c); b.solid(s * 8.8, 0, d / 2 + 12, 1.6, H + 1, 24, [H + 1, 1.2]); }
      b.part('P24 Court with columns on the platform'); const col = 6.2, o = 4.2, hh = ruin ? .4 : 1;
      const side = (L, x, z, a) => b.at(x, H, z, a, b => { const n = Math.round(L / 3.2); for (let i = 0; i <= n; i++) { const f = ruin ? .15 + ((i * 37) % 10) / 14 : 1; b.column(lerp(-L / 2 + .6, L / 2 - .6, i / n), 0, 0, .42, col * f, c, ruin ? '' : 'ionic'); } if (!ruin) { b.box('stone', 0, col, 0, L, .8, 1, c, { bottom: 1 }); b.box('plaster', 0, col + .8, 0, L + .2, .35, 1.3, RED); b.box('plaster', 0, col, -o / 2 - .3, L, .5, o, '#d9c8a2', { bottom: 1 }); } });
      side(w - 6, 0, -d / 2 + o + 1, 0); side(d - 7, -w / 2 + o + 1, 0, PI / 2); side(d - 7, w / 2 - o - 1, 0, -PI / 2);
      for (const [x, z, W, D] of [[0, -d / 2 + .6, w, 1], [-w / 2 + .5, 0, 1, d], [w / 2 - .5, 0, 1, d], [-w / 4 - 4.5, d / 2 - .5, w / 2 - 9, 1], [w / 4 + 4.5, d / 2 - .5, w / 2 - 9, 1]]) b.box('stone', x, H, z, W, (z > d / 2 - 2 ? 1.1 : 7.2) * hh, D, '#e6d7b4', { solid: 1, ao: .8 });
      if (!ruin) { b.part('P24 Shrine and altar in the court'); // a small shrine at the back of the court and an altar in the middle: both imagined
        b.at(0, H, -d / 2 + 12, 0, b => { b.box('stone', 0, 0, 0, 9, .8, 8, c, { solid: 1 }); b.box('plaster', 0, .8, -.8, 7.6, 6, 5.8, '#f1e8d3', { solid: 1, ao: .8 }); b.decal('door2', 0, .8, 2.16, 2.4, 3.9, 0); for (const s of [-1, 1]) b.column(s * 3.1, .8, 3.1, .36, 6, c, 'ionic'); b.box('stone', 0, 6.8, .3, 8.4, .8, 7.4, c, { bottom: 1 }); b.taper('stone', 0, 7.6, .3, 8.2, 7.2, 9.4, 8.4, .8, c); b.box('plain', 0, 8.4, .3, 9.4, .25, 8.4, RED); });
        b.box('stone', 0, H, 4, 3.2, 1.3, 2.2, '#e2d2ab', { solid: 1 }); b.lamp(0, H + 1.4, 4, 'brazier'); }
    });
  } };

// the island of the war harbour: a ring of sheds around an open space, with a tower at the side of it (fr Wikipedia, Ports puniques)
TM.models.carthage_tower = {
  foot: () => [40, 40], h: () => 22, nopad: 1, open: 1,
  build(b, m) {
    b.cyl('stone', 0, .02, 0, 24, 24, .12, 40, '#cdbd98', { cap: 1 });
    b.at(-13, 0, 0, 0, b => { b.taper('stone', 0, -1, 0, 9, 9, 8, 8, 13, STONE, { ao: .75, solid: 1 }); for (let q = 0; q < 4; q++) { b.decal('archwin', 0, 5.6, 4.35, 1.3, 2, q); b.at(0, 0, 0, q * PI / 2, b => { for (const x of [-2.9, 0, 2.9]) b.column(x, 12, 3.3, .3, 3.8, LIME, 'ionic'); }); } b.decal('door2', 0, 0, 4.48, 1.7, 2.9, 0); b.box('plaster', 0, 15.8, 0, 8.4, .7, 8.4, LIME, { bottom: 1 }); b.box('plain', 0, 16.5, 0, 8.8, .3, 8.8, RED); b.cyl('plain', 0, 16.8, 0, .1, .06, 5, 6, '#6b4c33'); b.quad('cloth', [0, 20, 0], [2.8, 20, 0], [2.8, 21.5, 0], [0, 21.5, 0], RED); });
    b.box('stone', 6, .1, 2, 5, .5, 5, '#cbb98f', { solid: 1 });
  } };

// the tophet: an open field of carved stones inside a fence. Sandstone blocks in the early centuries, thinner limestone slabs with pointed tops later
TM.models.carthage_tophet = {
  foot: m => [m.w || 86, m.d || 70], h: () => 5,
  build(b, m) {
    const w = m.w || 86, d = m.d || 70, r = rng(31), y = m.year || -300, n = m.n || 700, late = clamp((y + 480) / 250, 0, .85), over = m.state === 'ruin';
    b.part('Wall round the field'); for (const [x, z, W, D] of [[0, -d / 2, w, .8], [-w / 2, 0, .8, d], [w / 2, 0, .8, d], [-w * .27, d / 2, w * .46, .8], [w * .27, d / 2, w * .46, .8]]) b.box('rubble', x, -1, z, W, over ? 1.6 : 2.6, D, '#cbb48a', { solid: 1, ao: .8 });
    const cols = Math.round(Math.sqrt(n * w / d)), rows = Math.ceil(n / cols), gx = (w - 5) / cols, gz = (d - 5) / rows;
    b.part('Standing stones'); for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { if (r() < .1) continue; const x = -w / 2 + 2.5 + (i + .5) * gx + (r() - .5) * gx * .55, z = -d / 2 + 2.5 + (j + .5) * gz + (r() - .5) * gz * .55; if (Math.abs(x) < 1.6) continue; const lie = over && r() < .5;
      b.at(x, 0, z, (r() - .5) * .5, b => { if (lie) { b.box('stone', 0, -.1, 0, .5, .3, 1.1, '#cdbf9f'); return; }
        if (r() < late) { const h = .8 + r() * .7, c = ['#e3dac4', '#d9ceb5', '#ebe3cf'][r() * 3 | 0]; b.box('plaster', 0, -.2, 0, .42, h, .16, c, { solid: 1, top: false }); const Y = h - .2; b.quad('plaster', [-.21, Y, .08], [.21, Y, .08], [0, Y + .3, .08], [0, Y + .3, .08], c); b.quad('plaster', [.21, Y, -.08], [-.21, Y, -.08], [0, Y + .3, -.08], [0, Y + .3, -.08], c); }
        else { const h = .7 + r() * .8, c = ['#c9a86c', '#bf9c62', '#d2b67e'][r() * 3 | 0]; b.box('stone', 0, -.2, 0, .8, .5, .66, c, { solid: 1 }); b.box('stone', 0, .3, -.1, .55, h * .7, .4, c); if (r() < .4) b.box('stone', 0, .3 + h * .7, -.1, .7, .12, .5, mx(c, 1.06)); } }); }
    b.part('Altar'); b.box('stone', 0, 0, -d * .4, 3, 1.3, 1.6, '#dccaa2', { solid: 1 });
  } };

// graves: shafts cut in the ground, closed with slabs, with small stones beside them. The rock-cut chambers below are not shown
TM.models.carthage_graves = {
  foot: m => [m.w || 60, m.d || 40], h: () => 3, nopad: 1, open: 1,
  build(b, m, W) {
    const w = m.w || 60, d = m.d || 40, r = rng(m.seed || 5), t = { ...b.t }, sx = m.gx || 5.2, sz = m.gz || 5.4;
    const at = (x, z) => { const X = t.x + x * t.c + z * t.s, Z = t.z - x * t.s + z * t.c; return W && W.height ? W.height(X, Z) - t.y : 0; };
    for (let z = -d / 2 + 2; z < d / 2 - 1; z += sz) for (let x = -w / 2 + 2; x < w / 2 - 1; x += sx) { if (r() < .16) continue; const X = x + (r() - .5) * 1.1, Z = z + (r() - .5) * 1.1, y = at(X, Z), a = (r() - .5) * .12, c = ['#cfbb90', '#c6b085', '#d8c79f'][r() * 3 | 0];
      b.at(X, y, Z, a, b => { b.box('stone', 0, -.4, 0, 1.75, .56, 1.05, c, { solid: 0 }); if (r() < .22) b.quad('plain', [-.66, .175, .32], [.66, .175, .32], [.66, .175, -.32], [-.66, .175, -.32], '#1d1712'); else b.box('stone', 0, .16, 0, 1.4, .16, .72, mx(c, 1.05)); if (r() < .45) { const h = .5 + r() * .6; b.box('stone', 0, -.2, -.85, .42, h + .2, .22, mx(c, 1.03), { solid: 1 }); } }); }
  } };

// workshops: kilns for pots, furnaces for iron, vats and shell heaps for purple. The working parts are documented, their arrangement is imagined
TM.models.carthage_work = {
  foot: m => [m.w || 30, m.d || 24], h: () => 6,
  build(b, m) {
    const w = m.w || 30, d = m.d || 24, r = rng(m.seed || 9), k = m.kind || 'kiln';
    b.quad('mud', [-w / 2, .05, d / 2], [w / 2, .05, d / 2], [w / 2, .05, -d / 2], [-w / 2, .05, -d / 2], k === 'iron' ? '#7d6a55' : k === 'purple' ? '#b79a8c' : '#b8926a');
    b.box('mud', 0, -1, -d / 2 + 3, w, 4.6, 5.4, '#dcc7a0', { solid: 1, ao: .75, topCol: '#bfa77e' }); for (let i = 0; i < Math.floor(w / 6); i++) b.decal('shop', (i + .5 - Math.floor(w / 6) / 2) * 6, 0, -d / 2 + 5.74, 2.6, 2.7, 0);
    for (const s of [-1, 1]) b.box('rubble', s * (w / 2 - .25), -1, 2.6, .5, 2.7, d - 5.4, '#c9b48a', { solid: 1 });
    if (k === 'purple') { for (let i = 0; i < 6; i++) { const x = -w / 2 + 4 + (i % 3) * 5, z = 1 + (i / 3 | 0) * 5; b.cyl('stone', x, 0, z, 1.7, 1.7, .9, 14, '#cbb88f', { solid: 1 }); b.cyl('plain', x, .8, z, 1.45, 1.45, .04, 14, ['#5a1638', '#7a2142', '#8d3a5e'][i % 3], { cap: 1 }); } b.cyl('rubble', w / 2 - 6, -.2, 4, 4, .4, 2.4, 12, '#d9cbb6', { solid: 1 }); for (let i = 0; i < 3; i++) { const x = -6 + i * 6; b.box('plank', x, 0, d / 2 - 3, .14, 2.6, .14, '#6f5438'); b.box('plank', x + 4, 0, d / 2 - 3, .14, 2.6, .14, '#6f5438'); b.quad('cloth', [x, .7, d / 2 - 3], [x + 4, .7, d / 2 - 3], [x + 4, 2.5, d / 2 - 3], [x, 2.5, d / 2 - 3], ['#7a2142', '#a0476b', '#5a1638'][i]); } }
    else if (k === 'wool') { for (let i = 0; i < 6; i++) { const x = -w / 2 + 4 + i * (w - 8) / 5; b.box('stone', x, 0, -1 + (i % 2) * 4.5, 2.6, .8, 2, '#d3c29a', { solid: 1 }); b.quad('plain', [x - 1.05, .82, .75 + (i % 2) * 4.5 - 1], [x + 1.05, .82, .75 + (i % 2) * 4.5 - 1], [x + 1.05, .82, -.75 + (i % 2) * 4.5 - 1], [x - 1.05, .82, -.75 + (i % 2) * 4.5 - 1], '#9fb2ae'); } }
    else { const n = m.n || (k === 'iron' ? 4 : 3); for (let i = 0; i < n; i++) { const x = (i + .5 - n / 2) * (w - 5) / n, z = 3 + (r() - .5) * 3; if (k === 'iron') { b.cyl('mud', x, 0, z, .95, .6, 1.9, 12, '#8d5f43', { solid: 1 }); b.cyl('plain', x, 1.85, z, .4, .4, .06, 10, '#2a1a12', { cap: 1 }); b.decal('dark', x, 0, z + .98, .5, .55, 0); b.cyl('rubble', x + 2, -.1, z + 1.2, 1, .15, .7, 8, '#4c4643'); } else { b.cyl('mud', x, 0, z, 2, 1.95, 1.5, 16, '#b9764c', { solid: 1 }); b.dome('mud', x, 1.5, z, 1.95, 1.7, 16, '#c48357'); b.cyl('plain', x, 3.1, z, .34, .34, .16, 8, '#2a1a12', { cap: 1 }); b.decal('dark', x, 0, z + 2.03, 1, 1, 0); for (let j = 0; j < 6; j++) TM.jar(b, x - 2.6 + (j % 3) * .55, 0, z + 2.8 + (j / 3 | 0) * .6, .9, r); } if (i < 2) b.smoke(x, k === 'iron' ? 2 : 3.3, z, .9); } }
  } };

// where the people at work stand, looking at their furnace, vat or tub
TM.models.carthage_work.workers = m => { const w = m.w || 30, k = m.kind || 'kiln', o = []; if (k === 'purple') for (let i = 0; i < 3; i++) o.push([-w / 2 + 4 + i * 5, 3.45, i % 2 ? 0 : Math.PI]); else if (k === 'wool') for (let i = 0; i < 6; i += 2) o.push([-w / 2 + 4 + i * (w - 8) / 5, .75, Math.PI]); else { const n = m.n || (k === 'iron' ? 4 : 3); for (let i = 0; i < n; i++) o.push([(i + .5 - n / 2) * (w - 5) / n - .3, k === 'iron' ? 6.1 : 7.6, Math.PI]); } return o; };

// steps where a street climbs: one low stone riser across it wherever the ground has risen by its height
TM.models.carthage_steps = { foot: () => [4, 4], h: () => 1, nopad: 1, open: 1, build(b, m, W) { const t = b.t; if (!W || !W.height) return; const H = (x, z) => W.height(x, z), rise = .17; for (let i = 0; i < m.pts.length - 1; i++) { const A = m.pts[i], B = m.pts[i + 1], L = Math.hypot(B[0] - A[0], B[1] - A[1]), ux = (B[0] - A[0]) / L, uz = (B[1] - A[1]) / L; let last = H(A[0], A[1]), at = -9; for (let s = .4; s < L; s += .2) { const x = A[0] + ux * s, z = A[1] + uz * s, y = H(x, z); if (Math.abs(y - last) < rise) continue; const g = Math.abs(H(x + ux, z + uz) - H(x - ux, z - uz)) / 2; last = y; if (g < .07 || s - at < .5) continue; at = s; const up = H(x + ux, z + uz) > y ? 1 : -1; b.at(x - t.x, 0, z - t.z, Math.atan2(ux, uz), b => { const lo = Math.min(H(x + uz * m.w / 2, z - ux * m.w / 2), H(x - uz * m.w / 2, z + ux * m.w / 2), y); b.box('stone', 0, lo - t.y - .3, 0, m.w, y - lo + .38, .34, '#cbb893', { solid: 0 }); }); } } } };

// a spring house: a vaulted passage of 20 m cut back into the slope (en Wikipedia, Fountain of a thousand amphorae)
TM.models.carthage_spring = { foot: () => [9, 24], h: () => 5, build(b, m) { b.box('rubble', 0, -2, -2, 7, 4.6, 20, '#bba57c', { solid: 1, topMat: 'mud', topCol: '#a8975f' }); b.box('stone', 0, -1, 8.3, 7.6, 4.9, .8, STONE); b.decal('dark', 0, 0, 8.74, 1.7, 2.5, 0); b.box('stone', 0, 0, 10.4, 3.4, .7, 1.8, '#cdbb92', { solid: 1 }); b.quad('plain', [-1.4, .66, 11], [1.4, .66, 11], [1.4, .66, 9.8], [-1.4, .66, 9.8], '#4f8b90'); } };

// the brick wall the Romans raised on the quay against the sea wall in 147 BC, with throwers' platform behind it
TM.models.carthage_siegewall = { foot: m => [m.w || 120, 14], h: m => (m.h || 13) + 3, build(b, m) { const w = m.w || 120, h = m.h || 13; const f = m.state === 'build' ? .55 : 1; b.taper('brick', 0, -3, 2, w, 6, w, 5, h * f + 3, '#a87e5f', { ao: .7, solid: 1, topMat: 'rubble' }); if (f === 1) b.merlons('brick', -w / 2, 4.2, w / 2, 4.2, h, '#a87e5f', 1); for (let i = 0; i < Math.floor(w / 14); i++) { const x = (i + .5 - Math.floor(w / 14) / 2) * 14; b.box('plank', x, 0, -3.6, 5, .3, 5, '#7a5b3d'); b.box('plank', x - 2, .3, -3.4, .3, h * f - 1, .3, '#6d4c31'); b.box('plank', x + 2, .3, -3.4, .3, h * f - 1, .3, '#6d4c31'); for (let y = 1; y < h * f - 1; y += .55) b.box('plank', x, y, -3.4, 4, .1, .1, '#7a5b3d'); } } };

// a long mole of heaped stone (the siege of 147 BC) or the earth quay before the harbours
TM.models.carthage_bank = { foot: m => [m.w, m.d], h: m => (m.h || 2) + 3, nopad: 1, open: 1, build(b, m) { const y = m.top || 1.5; b.taper('rubble', 0, -5, 0, m.w + 9, m.d + 9, m.w, m.d, 5 + y, m.col || '#b9a98a', { topMat: m.paved ? 'stone' : 'rubble' }); b.solid(0, -5, 0, m.w, 5 + y, m.d); } };
}
