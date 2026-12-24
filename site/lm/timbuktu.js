// Timbuktu: three earth mosques, caravan camp with salt, Tuareg tents, market arcade, merchant houses, garrison compounds, landing place.
{ const TM = window.TM, { rng, clamp, lerp } = TM, PI = Math.PI;
  const M1 = '#cda878', M2 = '#c29c6c', M3 = '#d6b485', WD = '#6b4a30', DK = '#2a1d13', ST = '#d8c096';

  // own painting: left half a studded wooden door, right half a carved wooden window grille
  TM.art.timbuktu = { size: 512, paint(g, S) {
    g.fillStyle = '#5b3a22'; g.fillRect(0, 0, S, S); const h = S / 2;
    for (let i = 0; i < 6; i++) { g.fillStyle = i % 2 ? '#6b4528' : '#75502f'; g.fillRect(i * h / 6 + 1, 0, h / 6 - 2, S); g.fillStyle = 'rgba(30,16,8,.25)'; for (let k = 0; k < 9; k++) g.fillRect(i * h / 6 + 5 + (k * 7) % 34, (k * 61) % S, 2, 70); }
    g.fillStyle = '#3a2415'; g.fillRect(h / 2 - 3, 0, 6, S); for (const y of [40, 200, 360, 480]) { g.fillStyle = '#4a2f1b'; g.fillRect(8, y - 13, h - 16, 26); }
    const stud = (x, y, r) => { const q = g.createRadialGradient(x - r * .3, y - r * .3, 1, x, y, r); q.addColorStop(0, '#e6e2d6'); q.addColorStop(.5, '#a19b8c'); q.addColorStop(1, '#4a463e'); g.fillStyle = q; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
    for (const y of [40, 200, 360, 480]) for (let i = 0; i < 6; i++) stud(22 + i * (h - 44) / 5, y, 12);
    for (const [cx, cy] of [[h * .27, 120], [h * .73, 120], [h * .27, 280], [h * .73, 280]]) { for (let a = 0; a < 6; a++) stud(cx + Math.cos(a * PI / 3) * 30, cy + Math.sin(a * PI / 3) * 30, 7); stud(cx, cy, 11); }
    g.strokeStyle = '#b9b3a4'; g.lineWidth = 7; for (const x of [h * .4, h * .6]) { g.beginPath(); g.arc(x, 250, 15, 0, 7); g.stroke(); }
    g.save(); g.translate(h, 0); g.fillStyle = '#7a5231'; g.fillRect(0, 0, h, S); g.fillStyle = '#1d130c'; g.fillRect(24, 24, h - 48, S - 48); g.beginPath(); g.rect(24, 24, h - 48, S - 48); g.clip();
    g.strokeStyle = '#8f6540'; g.lineWidth = 9; for (let i = -12; i < 24; i++) { g.beginPath(); g.moveTo(i * 38, 0); g.lineTo(i * 38 + S, S); g.stroke(); g.beginPath(); g.moveTo(i * 38, 0); g.lineTo(i * 38 - S, S); g.stroke(); }
    g.fillStyle = '#8a3f2c'; g.fillRect(0, S * .48, h, 18); g.fillStyle = '#2f6a55'; g.fillRect(0, S * .48 + 18, h, 9); g.restore(); } };
  const paint = (b, k, x, y, z, w, h) => { const u = k ? .5 : 0; b.quad('art:timbuktu', [x - w / 2, y, z], [x + w / 2, y, z], [x + w / 2, y + h, z], [x - w / 2, y + h, z], '#ffffff', [u + .004, .004, u + .496, .004, u + .496, .996, u + .004, .996]); };

  // ----- shared shapes -----
  const ring4 = (b, w, d, fn) => { for (let q = 0; q < 4; q++) b.at(0, 0, 0, q * PI / 2, b => fn(b, q % 2 ? d : w, (q % 2 ? w : d) / 2, q)); };
  // rounded earth pinnacle
  const pin = (b, x, y, z, r, h, c) => { b.lathe('mud', x, y, z, [[r, 0], [r * .86, h * .35], [r * .5, h * .78], [.03, h]], 7, c); };
  // rows of projecting beams on four battered faces; w0 -> w1 over height H, rows between ya and yb
  const beams = (b, w0, w1, H, ya, yb, rows, n, len, y0) => ring4(b, 1, 1, (b, L, z, q) => { for (let j = 0; j < rows; j++) { const y = lerp(ya, yb, rows > 1 ? j / (rows - 1) : 0), f = lerp(w0, w1, y / H) / 2, s = f * 1.5, m = n - (j > rows * .6 ? 1 : 0); for (let i = 0; i < m; i++) { const x = m > 1 ? ((i / (m - 1)) - .5) * s : 0; b.box('plank', x + ((i * 7 + j * 3 + q) % 3 - 1) * .06, y0 + y + ((i + j) % 2) * .07, f + len / 2 - .2, .13, .13, len, WD, { bottom: 1 }); } } });
  // earth wall along x, its outside towards +z. o.gate = [x, width, height]
  const wall = (b, L, h, t, c, o) => { o = o || {}; const G = o.gate, seg = G ? [[-L / 2, G[0] - G[1] / 2], [G[0] + G[1] / 2, L / 2]] : [[-L / 2, L / 2]];
    for (const [a, e] of seg) { const w = e - a, x = (a + e) / 2; if (w < .2) continue; b.taper('mud', x, -.6, 0, w, t + .5, w, t, h + .6, c, { ao: .75 }); b.solid(x, -.6, 0, w, h + .6, t + .4); b.taper('mud', x, 0, t / 2 + .3, w, .9, w, .5, .42, M2); }
    if (G) { b.box('mud', G[0], G[2], 0, G[1], h - G[2] + .35, t + .2, c, { bottom: 1 }); for (let i = -2; i < 3; i++) b.box('plank', G[0] + i * G[1] / 5, G[2] - .14, 0, .16, .15, t + .5, WD, { bottom: 1 }); for (const s of [1, -1]) { const x = G[0] + s * (G[1] / 2 + .55); b.taper('mud', x, 0, t / 2 + .15, 1.2, 1.1, .9, .7, h + .9, M3, { solid: 1 }); pin(b, x, h + .85, t / 2 + .15, .5, 1.5, M3); } }
    const n = Math.max(1, Math.round(L / (o.every || 4.2))); for (let i = 0; i <= n; i++) { const x = (i / n - .5) * L; if (G && Math.abs(x - G[0]) < G[1] / 2 + 1.5) continue; b.taper('mud', x, 0, t / 2 + .1, 1.15, 1, .75, .55, h + .1, M3); if (o.pins !== false) pin(b, x, h + .06, t / 2 - .02, .4, 1.05, M3); if (o.spout && i < n) { const X = x + L / n / 2; if (!G || Math.abs(X - G[0]) > G[1] / 2 + 1) b.box('plank', X, h - .75, t / 2 + .55, .2, .16, 1.3, WD, { bottom: 1 }); } } };
  const edge = (b, x0, z0, x1, z1, h, t, c, o) => { const L = Math.hypot(x1 - x0, z1 - z0); b.at((x0 + x1) / 2, 0, (z0 + z1) / 2, Math.atan2(-(z1 - z0), x1 - x0), b => wall(b, L, h, t, c, o)); };
  const corner = (b, x, z, h, c) => { b.taper('mud', x, -.6, z, 2.7, 2.7, 1.9, 1.9, h + 1.3, c, { solid: 1, ao: .75 }); pin(b, x, h + .68, z, .85, 1.7, c); };
  // covered hall: a solid earth mass with roof furrows and a low parapet
  const hall = (b, x, z, w, d, h, c, o) => { o = o || {}; b.taper('mud', x, -.6, z, w + .3, d + .3, w, d, h + .6, c, { ao: .75, topMat: 'mud', topCol: '#c8a678' }); b.solid(x, -.6, z, w, h + .6, d); if (o.rows) for (let i = 1; i < o.rows; i++) { const Z = z - d / 2 + d * i / o.rows; b.box('mud', x, h, Z, w - 1.6, .09, .34, '#b99566'); } for (let i = 0; i < (o.vents || 0); i++) b.cyl('mud', x + (i % 4 - 1.5) * w / 4.6, h, z + ((i / 4 | 0) - .5) * d / 2.3, .42, .3, .42, 7, M3, { cap: 1 }); };
  // porch of heavy square piers with darkness behind, on the face z of a hall (towards +z)
  const piers = (b, x, z, L, h, n, dep) => { const s = L / n; b.quad('plain', [x - L / 2, 0, z + .2], [x + L / 2, 0, z + .2], [x + L / 2, h, z + .2], [x - L / 2, h, z + .2], DK); b.box('mud', x, h, z + dep / 2, L + .6, 1.1, dep + .3, M1, { bottom: 1 }); for (let i = 0; i <= n; i++) b.taper('mud', x + (i - n / 2) * s, 0, z + dep - .45, 1.25, 1, 1, .85, h + .05, M3, { solid: 1 }); for (let i = 0; i < n; i++) { const X = x + (i - n / 2 + .5) * s, a = s / 2 - .5; for (const e of [1, -1]) b.quad('mud', ...(e > 0 ? [[X + a, h - .9, z + dep - .1], [X + a, h, z + dep - .1], [X + a - .9, h, z + dep - .1], [X + a - .9, h, z + dep - .1]] : [[X - a, h - .9, z + dep - .1], [X - a + .9, h, z + dep - .1], [X - a, h, z + dep - .1], [X - a, h, z + dep - .1]]), M1); b.box('plank', X, h + .35, z + dep + .5, .14, .14, 1, WD, { bottom: 1 }); } };
  const scaffold = (b, w, d, h) => ring4(b, w, d, (b, L, z) => { const n = Math.max(2, Math.round(L / 3)); for (let i = 0; i <= n; i++) b.box('plank', (i / n - .5) * L, 0, z, .13, h, .13, '#8a6a44', { top: false }); for (let y = 1.8; y < h; y += 2.1) b.box('plank', 0, y, z, L, .1, .7, '#a07c50', { bottom: 1 }); });
  // earth and straw balls drying beside a building site
  const bricks = (b, x, z) => { const r = rng(17); for (let i = 0; i < 16; i++) b.box('mud', x + (i % 4) * .75 + r() * .1, i > 11 ? .24 : 0, z + (i / 4 | 0) % 3 * .5, .6, .24, .38, i % 2 ? M2 : M1); b.cyl('mud', x - 2.4, -.1, z + .4, 1.5, .5, .75, 9, '#a9855a', { cap: 1 }); };
  // tall battered tower with beams, then a small upper stage and a cone
  const tower = (b, x, z, w0, w1, H, o) => { b.at(x, 0, z, 0, b => { const k = o.cut || 1, h = H * k, W1 = lerp(w0, w1, k), c = o.col || M1; b.taper('mud', 0, -.6, 0, w0 + .2, w0 + .2, W1, W1, h + .6, c, { ao: .75 }); b.solid(0, -.6, 0, (w0 + W1) / 2, h + .6, (w0 + W1) / 2);
      ring4(b, 1, 1, (b, L, f, q) => { for (const s of [1, -1]) for (let j = 0; j < 4; j++) { const y0 = h * j / 4, y1 = h * (j + 1) / 4, a = lerp(w0, W1, j / 4) / 2, e = lerp(w0, W1, (j + 1) / 4) / 2, r = .42; b.quad('mud', [s * a - r, y0, a + .16], [s * a + r, y0, a + .16], [s * e + r * .8, y1, e + .14], [s * e - r * .8, y1, e + .14], M3); } });
      if (k < 1) { b.at(0, 0, 0, .0, b => scaffold(b, w0 + 2.4, w0 + 2.4, h + 1.8)); return; }
      beams(b, w0, w1, H, o.ya || H * .3, H * .93, o.rows || 6, o.n || 4, o.len || 1.35, 0);
      b.box('mud', 0, H, 0, w1 + .35, .4, w1 + .35, M3); if (o.door !== false) { b.box('mud', 0, 0, w0 / 2 + .02, 2, 2.5, .5, M3); b.quad('plain', [-.55, 0, w0 / 2 + .3], [.55, 0, w0 / 2 + .3], [.5, 1.9, w0 / 2 + .3], [-.5, 1.9, w0 / 2 + .3], DK); }
      for (const sx of [1, -1]) for (const sz of [1, -1]) pin(b, sx * w1 * .42, H + .38, sz * w1 * .42, w1 * .12, w1 * .36, M3);
      if (o.stage) { const [w, hh] = o.stage; b.taper('mud', 0, H + .4, 0, w, w, w * .82, w * .82, hh, c); ring4(b, w, w, (b, L, f) => b.quad('plain', [-.32, H + .8, f + .02], [.32, H + .8, f + .02], [.3, H + 1.85, f - .06], [-.3, H + 1.85, f - .06], DK)); pin(b, 0, H + .4 + hh, 0, w * .4, w * .75, M3); b.cyl('plank', 0, H + hh + w * .7, 0, .06, .04, 1.2, 5, WD); b.lathe('plain', 0, H + hh + w * .7 + 1.1, 0, [[.05, 0], [.24, .3], [.05, .62]], 7, '#efe6d2'); } else pin(b, 0, H + .4, 0, w1 * .32, w1 * .7, M3); }); };
  const cone = (b, x, z, r, H, c) => { b.at(x, 0, z, 0, b => { b.lathe('mud', 0, -.6, 0, [[r, 0], [r * .93, H * .3], [r * .74, H * .6], [r * .45, H * .85], [r * .2, H * .96], [.03, H + .6]], 12, c || M3, { ao: .8 }); b.solid(0, -.6, 0, r * 1.7, H * .7, r * 1.7); for (let j = 0; j < 5; j++) { const y = H * (.24 + j * .13), R = r * (j < 1 ? .93 : j < 3 ? .8 : j < 4 ? .66 : .5); for (let i = 0; i < 8; i++) b.at(0, 0, 0, (i + (j % 2) * .5) * PI / 4, b => b.box('plank', 0, y, R + .3, .12, .12, 1.1, WD, { bottom: 1 })); } }); };

  // ----- Djinguereber: long hall towards the east, courts on the west, a stepped tower and a cone -----
  TM.models.timbuktu_djinguereber = { foot: m => [m.big ? 78 : 62, m.big ? 60 : 48], h: () => 19, build(b, m) {
    const W = m.big ? 78 : 62, D = m.big ? 60 : 48, bld = m.state === 'build', p = bld ? m.p : 1, h = bld && !m.ren ? Math.max(1.2, 5.2 * p) : 5.2, X = W / 2 - 1.2, Z = D / 2 - 1.2, hw = m.big ? 48 : 38, hx = X - hw / 2, x0 = X - hw, gz = m.big ? 9 : 6;
    const o = { spout: p > .8, pins: h > 5 };
    edge(b, -X, Z, X, Z, h, 1.1, M1, { ...o, gate: h > 3.4 ? [-X + (W - hw) / 2 - 1, 3, 2.9] : null }); edge(b, X, Z, X, -Z, h, 1.1, M1, o); edge(b, X, -Z, -X, -Z, h, 1.1, M1, o); edge(b, -X, -Z, -X, Z, h, 1.1, M1, { ...o, gate: h > 3.4 ? [-gz, 3, 2.9] : null });
    for (const [x, z] of [[X, Z], [X, -Z], [-X, Z], [-X, -Z]]) corner(b, x, z, h, M3);
    hall(b, hx, 0, hw - 1, D - 3.4, h - .5, M1, { rows: m.big ? 25 : 18, vents: h > 5 ? 8 : 0 });
    if (h > 4) { // the open court on the west, with a porch towards it
      const za = m.big ? -Z + 14.4 : -Z + 1.6, ze = Z * .66 - 4.8; b.at(x0 + .45, 0, 0, -PI / 2, b => piers(b, (za + ze) / 2, 0, ze - za - .6, 3, m.big ? 6 : 7, 2.6));
      const nw = -X + 1, cw = x0 - nw - 3; if (m.big) { hall(b, nw + cw / 2 - .6, -Z + 6.2, cw, 9, 4.2, M1, { rows: 5 }); piers(b, nw + cw / 2 - .6, -Z + 10.7, cw - 1.5, 2.9, 4, 2.4); }
      for (const z of [-Z * .62, -Z * .2, Z * .3, Z * .68]) b.at(X + .7, 0, z, PI / 2, b => { b.box('mud', 0, 0, .02, 2.2, 2.7, .5, M3); paint(b, 0, 0, 0, .3, 1.25, 2.15); });
      for (const x of [x0 + 7, x0 + 19, x0 + 31]) if (x < X - 5) b.at(x, 0, Z + .7, 0, b => { b.box('mud', 0, 0, .02, 2.3, 2.8, .5, M3); paint(b, 0, 0, 0, .3, 1.3, 2.2); }); }
    // the main minaret stands between the court and the hall
    if (!(bld && !m.ren && p < .3)) tower(b, x0 + .2, Z * .66, 7.6, 3.9, 12.4, { stage: [2.6, 2.7], rows: 6, n: 4, cut: bld && !m.ren ? clamp(p * .95, .2, .9) : 1, door: false });
    if (m.big && !(bld && p < .5)) tower(b, X - 6, -Z + 1.4, 4.6, 1.9, 8.6, { rows: 4, n: 3, door: false, len: 1.1 });
    if (!(bld && !m.ren)) cone(b, X + .3, 3, 2.5, 9.2, M3);
    if (bld) { b.at(m.ren ? X - 8 : 0, 0, m.ren ? 0 : 0, 0, b => ring4(b, m.ren ? 22 : W + 2, D + 2.4, (b, L, z, q) => { if (m.ren && q === 3) return; const n = Math.round(L / 4); for (let i = 0; i <= n; i++) b.box('plank', (i / n - .5) * L, 0, z, .13, h + 1.4, .13, '#8a6a44', { top: false }); for (const y of [2, 4]) if (y < h + .8) b.box('plank', 0, y, z, L, .1, .55, '#a07c50', { bottom: 1 }); })); bricks(b, -X + 8, Z - 6); } } };

  // ----- Sankore: square court and the pyramid minaret -----
  TM.models.timbuktu_sankore = { foot: m => [m.big ? 42 : 34, m.big ? 40 : 32], h: () => 17, build(b, m) {
    const W = m.big ? 42 : 34, D = m.big ? 40 : 32, bld = m.state === 'build', h = 4.8, X = W / 2 - 1.2, Z = D / 2 - 1.2, hw = m.big ? 15 : 12, nd = m.big ? 11 : 8, H = m.big ? 14 : 11, k = bld ? clamp(m.p * 1.1, .25, .9) : 1, tx = -X * .38;
    edge(b, -X, Z, X, Z, h, 1.05, M1, { spout: 1, gate: [X * .3 - 2, 2.8, 2.7] }); edge(b, X, Z, X, -Z, h, 1.05, M1, { spout: 1 }); edge(b, X, -Z, -X, -Z, h, 1.05, M1, { spout: 1 }); edge(b, -X, -Z, -X, Z, h, 1.05, M1, { spout: 1, gate: [Z * .35, 2.6, 2.7] });
    for (const [x, z] of [[X, Z], [X, -Z], [-X, Z], [-X, -Z]]) corner(b, x, z, h, M3);
    hall(b, X - hw / 2 - .3, 0, hw, D - 3.4, h - .5, M1, { rows: 10, vents: 4 }); b.at(X - hw - .3, 0, 0, -PI / 2, b => piers(b, 1, 0, D - nd - 8, 2.9, m.big ? 5 : 4, 2.3));
    const nw = W - hw - 4.6; hall(b, -X + nw / 2 + .4, -Z + nd / 2 + .3, nw, nd - 1, h - .7, M1, { rows: 6 }); piers(b, -X + nw / 2 - .4, -Z + nd - .2, nw - 3.4, 2.8, 4, 2.1);
    tower(b, tx, Z - 3.6, m.big ? 9.4 : 7.6, m.big ? 2.9 : 2.7, H, { rows: m.big ? 8 : 6, n: 4, ya: H * .2, len: 1.5, cut: k, door: false });
    b.at(X + .68, 0, -Z * .45, PI / 2, b => { b.box('mud', 0, 0, .02, 2.2, 2.7, .5, M3); paint(b, 0, 0, 0, .3, 1.25, 2.15); }); cone(b, X + .2, Z * .15, 1.5, 6.6, M3);
    b.at(X * .74, 0, Z + .66, 0, b => { b.box('mud', 0, 0, .02, 2.2, 2.7, .5, M3); paint(b, 0, 0, 0, .3, 1.25, 2.15); });
    if (bld) bricks(b, 1, Z - 5); } };

  // ----- Sidi Yahya: a lower square tower and ornate low doors -----
  TM.models.timbuktu_yahya = { foot: () => [36, 32], h: () => 13, build(b, m) {
    const W = 36, D = 32, bld = m.state === 'build', p = bld ? m.p : 1, h = bld ? Math.max(1.3, 4.8 * Math.min(1, p * 1.4)) : 4.8, X = W / 2 - 1.2, Z = D / 2 - 1.2, open = h > 3.3;
    edge(b, -X, Z, X, Z, h, 1.05, ST, { spout: open, pins: open, gate: open ? [-X * .5, 2.8, 2.5] : null }); edge(b, X, Z, X, -Z, h, 1.05, M1, { spout: open, pins: open }); edge(b, X, -Z, -X, -Z, h, 1.05, M1, { spout: open, pins: open }); edge(b, -X, -Z, -X, Z, h, 1.05, M1, { spout: open, pins: open });
    for (const [x, z] of [[X, Z], [X, -Z], [-X, Z], [-X, -Z]]) corner(b, x, z, h, M3); hall(b, 5.6, -1.4, 21.4, D - 6, h - .5, M1, { rows: 9, vents: open ? 4 : 0 }); b.solid(5.6, -.6, Z - 1, 21.4, h, 2.6); if (open) { b.at(-5.2, 0, -1, -PI / 2, b => piers(b, 0, 0, D - 9, 2.7, 5, 2.1)); }
    // tower on the south side, square and plain, with a crenellated top
    const k = bld ? clamp(p, .2, .85) : 1, H = 9.6 * k, tx = 1.5; b.at(tx, 0, Z - 1.2, 0, b => { b.taper('mud', 0, -.6, 0, 6.6, 6.6, lerp(6.6, 4.8, k), lerp(6.6, 4.8, k), H + .6, M3, { ao: .75 }); b.solid(0, -.6, 0, 6, H + .6, 6); if (k < 1) { scaffold(b, 8.4, 8.4, H + 1.6); return; }
      ring4(b, 5, 5, (b, L, f) => { b.box('mud', 0, H - 1.5, f - .1, 5.1, .28, .3, M1); for (let i = 0; i < 4; i++) { const x = (i - 1.5) * 1.35; b.box('mud', x, H, f - .3, .8, .55, .45, M3); b.box('mud', x, H + .55, f - .3, .4, .4, .45, M3); } b.quad('plain', [-.4, H - 3.6, f + .28], [.4, H - 3.6, f + .28], [.4, H - 2.2, f + .16], [-.4, H - 2.2, f + .16], DK); b.box('mud', 0, H - 3.85, f + .2, 1.4, .22, .4, M1); }); beams(b, 6.6, 4.8, 9.6, 3.8, 5.2, 2, 4, 1, 0); });
    if (open) for (const x of [9, 14]) b.at(x, 0, Z + .66, 0, b => { b.box('stone', 0, 0, .02, 2.5, 2.7, .55, ST); b.box('stone', 0, 2.7, .02, 1.5, .4, .55, ST); paint(b, 0, 0, 0, .34, 1.4, 2); for (const s of [1, -1]) b.box('plain', s * .92, .1, .3, .22, 2.3, .1, '#8a3f2c'); b.box('plain', 0, 2.12, .3, 2.05, .24, .1, '#8a3f2c'); });
    if (bld) bricks(b, -X + 5, Z - 5); } };

  // ----- town house of a merchant or scholar -----
  TM.models.timbuktu_house = { foot: () => [17, 18], h: () => 9, build(b, m) {
    const w = 15.6, d = 16.6, h = 7, mt = m.stone ? 'stone' : 'mud', c = m.stone ? ST : M3, t = 4.4; b.solid(0, -.6, 0, w, h + 1.2, d);
    b.taper('mud', 0, -.6, -d / 2 + t / 2, w, t, w - .2, t, h + .6, M1, { ao: .75 }); for (const s of [1, -1]) b.box('mud', s * (w / 2 - t / 2), -.6, 0, t, h - 2.7, d - 2 * t + .1, M1); b.box(mt, 0, -.6, d / 2 - t / 2, w, h + .6, t, c, { ao: .75, topMat: 'mud', topCol: M2 });
    const f = d / 2; ring4(b, w, d, (b, L, z, q) => { if (q % 2) return; b.box('mud', 0, h, z - .22, L, .75, .42, c); for (let i = 0; i < 6; i++) if (q === 0) b.box('mud', (i / 5 - .5) * (L - .8), h + .75, z - .22, .55, .4, .42, c); });
    for (const x of [-7.3, -3.1, 3.1, 7.3]) { b.box(mt, x, 0, f + .14, .85, h + .72, .5, c); pin(b, x, h + .7, f + .1, .32, .8, M3); } b.box(mt, 0, 3.35, f + .08, w, .24, .34, c); b.box(mt, 0, h - .5, f + .1, w, .22, .4, c);
    // the studded door in a stepped frame
    b.box(mt, 0, 0, f + .1, 3.2, 3.05, .4, c); paint(b, 0, 0, .12, f + .34, 1.65, 2.35); b.box('stone', 0, 0, f + .7, 3, .13, 1.1, '#b89d72'); b.box('plank', 0, 2.5, f + .32, 2.3, .2, .16, WD);
    for (const x of [-5.2, 0, 5.2]) { b.box('plank', x, 4.05, f + .1, 1.6, .14, .5, WD); paint(b, 1, x, 4.2, f + .06, 1.25, 1.75); b.box('plank', x, 5.95, f + .1, 1.6, .14, .4, WD); } for (const x of [-5.2, 5.2]) b.quad('plain', [x - .22, 1.9, f + .02], [x + .22, 1.9, f + .02], [x + .22, 2.4, f + .02], [x - .22, 2.4, f + .02], DK);
    for (let i = 0; i < 7; i++) b.box('plank', (i - 3) * 2.1 + .5, h - .85, f + .4, .13, .13, .8, WD, { bottom: 1 }); b.box('mud', 5, 0, f + .6, 3, .45, .7, M2, { solid: 1 }); b.lamp(1.9, 2.3, f + .5, 'lantern'); } };

  // ----- market arcade -----
  TM.models.timbuktu_arcade = { foot: () => [46, 9], h: () => 7, build(b, m) {
    hall(b, 0, -2.2, 45, 4, 4.3, M1, { rows: 2 }); piers(b, 0, -.15, 44, 3, 11, 3.2); for (let i = 0; i <= 11; i++) pin(b, (i - 5.5) * 4, 4.08, 2.6, .36, .95, M3);
    const r = rng(5), C = ['#2f4a7a', '#e4d3a8', '#b3452f', '#c9a23f', '#efe6d2']; for (let i = 0; i < 11; i += 2) { const x = (i - 5) * 4; b.quad('cloth', [x - 1.8, 2.15, 4.4], [x + 1.8, 2.15, 4.4], [x + 1.8, 2.95, 3.1], [x - 1.8, 2.95, 3.1], C[r() * 5 | 0]); for (const s of [1, -1]) b.box('plank', x + s * 1.75, 0, 4.35, .09, 2.15, .09, WD); }
    for (let i = 0; i < 11; i++) { const x = (i - 5) * 4; if (i % 3 === 0) for (let j = 0; j < 4; j++) b.box('plaster', x - .5, j * .13, 1.1, 1.15, .11, .5, '#ece7dc'); else if (i % 3 === 1) for (let j = 0; j < 3; j++) TM.jar(b, x - .7 + j * .65, 0, 1.1, .8, r); else for (let j = 0; j < 3; j++) { b.cyl('thatch', x - .7 + j * .7, 0, 1.1, .24, .3, .42, 8, '#b98d55'); b.cyl('plain', x - .7 + j * .7, .38, 1.1, .28, .06, .2, 8, ['#e8d9a8', '#8a5a34', '#c9803a'][j], { cap: 1 }); } } } };

  // ----- camels, salt and tents -----
  const ell = (b, m, x, y, z, rx, ry, rz, n, k, c) => { const P = (i, j) => { const a = i / n * PI * 2, t = (j / k - .5) * PI, C = Math.cos(t); return [x + Math.sin(a) * C * rx, y + Math.sin(t) * ry, z + Math.cos(a) * C * rz]; }; for (let j = 0; j < k; j++) for (let i = 0; i < n; i++) b.quad(m, P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1), c); };
  const tube = (b, m, p, q, r0, r1, c) => { const n = 6, P = (o, r, i) => { const a = i / n * PI * 2; return [o[0] + Math.cos(a) * r, o[1] + Math.sin(a) * r * .5, o[2] - Math.sin(a) * r * .9]; }; for (let i = 0; i < n; i++) b.quad(m, P(p, r0, i + 1), P(p, r0, i), P(q, r1, i), P(q, r1, i + 1), c); for (let i = 0; i < n; i++) b.quad(m, P(p, r0, i), P(p, r0, i + 1), P(q, r1, i + 1), P(q, r1, i), c); };
  const slab = (b, x, y, z, rot, c) => b.at(x, y, z, rot, b => b.box('plaster', 0, 0, 0, 1.15, .42, .1, c || '#ebe6da'));
  const camel = (b, x, z, rot, c, o) => b.at(x, 0, z, rot, b => { const s = o && o.up ? 1 : 0, y = s ? 1.45 : .52, F = 'plaster'; ell(b, F, 0, y, 0, .4, .45, .95, 8, 5, c); ell(b, F, 0, y + .42, -.05, .26, .36, .42, 7, 4, c); // facing +z
      const n0 = [0, y - .02, .78], n1 = [0, y + .12, 1.3], n2 = [0, y + .95, 1.52]; tube(b, F, n0, n1, .27, .2, c); tube(b, F, n1, n2, .19, .13, c); ell(b, F, 0, y + 1, 1.68, .13, .14, .3, 6, 4, c); for (const e of [1, -1]) { b.box(F, e * .09, y + 1.1, 1.5, .04, .1, .05, c); if (s) for (const q of [.6, -.6]) { b.box(F, e * .22, 0, q, .13, 1.2, .15, c); b.box(F, e * .22, 0, q + .03, .2, .07, .24, '#6b5138'); } else { b.box(F, e * .3, 0, .55, .17, .2, .75, c); b.box(F, e * .34, 0, -.5, .2, .24, .9, c); } }
      b.quad(F, [-.03, y + .15, -.96], [.03, y + .15, -.96], [.03, y + .1, -.93], [-.03, y + .1, -.93], c); if (o && o.load) { b.box('cloth', 0, y + .4, -.05, .75, .1, 1, '#8c3f34'); for (const e of [1, -1]) for (const q of [0, 1]) b.at(e * (.52 + q * .13), y - .3, -.05, PI / 2, b => b.box('plaster', 0, 0, 0, 1.15, .46, .1, q ? '#e4dece' : '#efeade')); } b.solid(0, 0, .2, .9, s ? 2.2 : 1.3, 2.4); });
  const tent = (b, x, z, rot, w, d, h, c) => b.at(x, 0, z, rot, b => { const N = 8, K = 5, P = (i, j) => { const u = i / N * 2 - 1, v = j / K * 2 - 1, e = Math.max(0, 1 - Math.abs(u) ** 1.7) * Math.max(0, 1 - Math.abs(v) ** 1.6); return [u * w / 2, .55 + (h - .55) * Math.pow(e, .8) + .16 * Math.cos(i * PI) * (1 - e), v * d / 2]; }; for (let i = 0; i < N; i++) for (let j = 0; j < K; j++) b.quad('cloth', P(i, j + 1), P(i + 1, j + 1), P(i + 1, j), P(i, j), (i + j) % 2 ? c : TM.mixc ? TM.mixc(c, .92) : c);
      for (let i = 0; i <= N; i += 2) for (const s of [1, -1]) { const p = P(i, s > 0 ? K : 0); b.box('plank', p[0], 0, p[2], .07, p[1] + .1, .07, WD); b.quad('plain', [p[0] - .015, p[1], p[2]], [p[0] + .015, p[1], p[2]], [p[0] + .015, 0, p[2] + s * 1], [p[0] - .015, 0, p[2] + s * 1], '#7d6545'); }
      for (let i = 0; i < N; i++) { const p = P(i, 0), q = P(i + 1, 0); b.quad('thatch', [q[0], 0, q[2] + .15], [p[0], 0, p[2] + .15], [p[0], p[1], p[2] + .1], [q[0], q[1], q[2] + .1], '#b39763'); b.quad('thatch', [p[0], 0, p[2] + .16], [q[0], 0, q[2] + .16], [q[0], q[1], q[2] + .11], [p[0], p[1], p[2] + .11], '#b39763'); } b.box('cloth', 0, .03, .3, w * .6, .04, d * .5, '#7a2f2a'); b.solid(0, 0, 0, w, h - .1, d); });
  const LC = ['#a8653d', '#96583a', '#b3754a', '#8a4c33'], CC = ['#c9a06a', '#b98a58', '#d8b98a', '#e2d0ae', '#a57747'];
  TM.models.timbuktu_caravan = { foot: () => [62, 42], open: 1, h: () => 6, build(b, m) {
    const r = rng(41), n = m.n || 14; for (let i = 0; i < n; i++) { const row = i % 2, x = -26 + (i >> 1) * 6.6 + r() * 1.4, z = row ? 8 + r() * 2 : -1 + r() * 2; camel(b, x, z, (row ? PI : 0) + (r() - .5) * .8, CC[r() * 5 | 0], { up: r() < .35, load: r() < .5 }); }
    if (m.salt !== 0) for (const [x, z] of [[-19, 16], [-11, 17.5], [-2, 16], [7, 17], [16, 16]]) { for (let j = 0; j < 5; j++) for (let i = 0; i < 2; i++) b.box('plaster', x + i * 1.25 - .6, j * .13, z, 1.15, .115, .46, (i + j) % 3 ? '#ebe6da' : '#dcd4c2'); b.solid(x, 0, z, 2.6, .65, .8); for (let j = 0; j < 4; j++) slab(b, x + 2.5, 0, z - .5 + j * .22, 0, j % 2 ? '#e2dccd' : '#f0ebe0'); b.solid(x + 2.5, 0, z, 1.2, .45, 1); b.quad('plain', [x + 1.96, .02, z + .5], [x + 3, .02, z + .5], [x + 3, .02, z - .7], [x + 1.96, .02, z - .7], '#c4a470'); }
    tent(b, -20, -13, .1, 8.5, 5.5, 2.1, LC[0]); tent(b, -4, -15, -.12, 7.5, 5, 2, LC[1]); tent(b, 12, -13.5, .16, 8.5, 5.4, 2.2, LC[2]); for (const [x, z] of [[-12, -9], [5, -9], [21, -8]]) { for (let i = 0; i < 4; i++) ell(b, 'cloth', x + (i % 2) * .9, .3, z + (i >> 1) * .7, .42, .3, .3, 6, 4, i % 2 ? '#a3744a' : '#c2a274'); b.solid(x + .45, 0, z + .35, 1.8, .6, 1.4); }
    b.at(24, 0, -1, 0, b => { for (let i = 0; i < 9; i++) b.at(0, 0, 0, i * .7, b => b.box('stone', 0, 0, .5, .3, .2, .24, '#8f877a')); b.lamp(0, .3, 0, 'brazier'); }); } };
  TM.models.timbuktu_tents = { foot: () => [40, 32], open: 1, h: () => 5, build(b, m) {
    tent(b, -11, -7, .3, 9.5, 6, 2.3, LC[0]); tent(b, 5, -10, -.1, 8.5, 5.5, 2.1, LC[3]); tent(b, 14, 2, -.9, 8, 5.2, 2.1, LC[2]); tent(b, -13, 8, 1, 7.5, 5, 2, LC[1]);
    camel(b, 2, 9, 1.9, CC[0], {}); camel(b, 5.5, 11, 2.2, CC[3], {}); camel(b, -3, 12, -.6, CC[1], { up: 1 }); const r = rng(8); for (let i = 0; i < 4; i++) TM.jar(b, -4 + i * .7, 0, -4 + (i % 2) * .5, .9, r); b.lamp(-1, .3, 0, 'brazier'); for (let i = 0; i < 9; i++) b.at(-1, 0, 0, i * .7, b => b.box('stone', 0, 0, .5, .3, .2, .24, '#8f877a')); } };

  TM.models.timbuktu_well = { foot: () => [7, 6], open: 1, h: () => 4, build(b) { TM.prop(b, { seed: 1, kind: 'well' }, {}); b.solid(0, -1, 0, 1.9, 2.2, 1.9); for (let i = 0; i < 10; i++) b.at(0, 0, 0, i * .628, b => b.box('stone', 0, -.2, 1.25, .75, .36, .4, i % 2 ? '#b8a27c' : '#a99270')); b.box('mud', 2.6, 0, .4, .8, .45, 2.4, M2, { solid: 1 }); b.quad('plain', [2.33, .46, 1.4], [2.87, .46, 1.4], [2.87, .46, -.6], [2.33, .46, -.6], '#4d6f6c'); } };

  // ----- walled compound for a garrison; fr = the French post -----
  TM.models.timbuktu_garrison = { foot: () => [52, 46], h: () => 11, build(b, m) {
    const X = 22, Z = 19, h = 5.6, c = m.fr ? '#d2b184' : M1, t = 1.4, bld = m.state === 'build'; const H = bld ? Math.max(1.4, h * m.p) : h;
    edge(b, -X, Z, X, Z, H, t, c, { every: 7, pins: false, gate: H > 4 ? [0, 3.4, 3.3] : null }); edge(b, X, Z, X, -Z, H, t, c, { every: 7, pins: false }); edge(b, X, -Z, -X, -Z, H, t, c, { every: 7, pins: false }); edge(b, -X, -Z, -X, Z, H, t, c, { every: 7, pins: false });
    if (H > 5) for (const [a, e] of [[[-X, Z], [X, Z]], [[X, Z], [X, -Z]], [[X, -Z], [-X, -Z]], [[-X, -Z], [-X, Z]]]) b.merlons('mud', a[0], a[1], e[0], e[1], H, M3, .8);
    for (const [x, z] of [[X, Z], [X, -Z], [-X, Z], [-X, -Z]]) { const q = H + (bld ? 0 : 2.2); if (m.fr) { b.cyl('mud', x, -.6, z, 3.4, 3.1, q + .6, 14, M3, { cap: 1, solid: 1, ao: .75 }); if (!bld) for (let i = 0; i < 9; i++) b.at(x, q, z, i * .7, b => b.box('mud', 0, 0, 2.85, .9, .7, .4, M3)); } else { b.taper('mud', x, -.6, z, 6.6, 6.6, 5.8, 5.8, q + .6, M3, { solid: 1, ao: .75 }); if (!bld) ring4(b.at ? b : b, 0, 0, () => 0); if (!bld) b.at(x, q, z, 0, b => ring4(b, 5.8, 5.8, (b, L, f) => { for (let i = 0; i < 4; i++) b.box('mud', (i - 1.5) * 1.55, 0, f - .25, .8, .8, .45, M3); })); } }
    if (!bld) { b.at(0, 0, 0, 0, b => { hall(b, 0, -Z + 7, 28, 9, 4.6, c, { rows: 3 }); if (m.fr) { piers(b, 0, -Z + 11.5, 27, 3.1, 7, 2.4); b.cyl('plank', 9, 0, 6, .09, .06, 9, 6, '#b7a27c'); b.solid(9, 0, 6, .3, 3, .3); for (let i = 0; i < 3; i++) b.quad('cloth', [9.1 + i * .7, 7.4, 6], [9.8 + i * .7, 7.4, 6], [9.8 + i * .7, 8.8, 6], [9.1 + i * .7, 8.8, 6], ['#2f4a86', '#f2efe6', '#b5392f'][i]); } else { b.decal('horseshoe', 0, 0, -Z + 11.62, 2, 2.9, 0); for (const x of [-9, -5, 5, 9]) b.decal('lattice', x, 1.7, -Z + 11.62, 1, 1.2, 0); b.merlons('mud', -14, -Z + 11.2, 14, -Z + 11.2, 4.6, M3, .6); } hall(b, -X + 5, 4, 6, 14, 3.6, c, { rows: 4 }); }); }
    for (const x of [-15, -8, 8, 15]) if (H > 4) b.quad('plain', [x - .1, 2.6, Z + t / 2 + .16], [x + .1, 2.6, Z + t / 2 + .16], [x + .1, 3.5, Z + t / 2 + .1], [x - .1, 3.5, Z + t / 2 + .1], DK); if (!bld) { b.lamp(2.9, 2.6, Z + 1.6, 'torch'); b.lamp(-2.9, 2.6, Z + 1.6, 'torch'); } } };

  // ----- landing place on the flood water: earth bank, sacks, jars, salt and river canoes -----
  TM.models.timbuktu_landing = { foot: () => [20, 12], open: 1, h: () => 5, build(b, m) {
    const r = rng(23); b.taper('mud', 0, -.7, -2, 18, 6.5, 17, 5.6, 1, M2, { solid: 1 }); for (let i = 0; i < 12; i++) ell(b, 'cloth', -6 + (i % 6) * 1, .55, -2.4 + (i / 6 | 0) * .8, .46, .3, .36, 6, 4, i % 3 ? '#cdb58a' : '#b99a68'); b.solid(-3.5, 0, -2, 6.4, .85, 1.7); for (let i = 0; i < 5; i++) TM.jar(b, 2 + i * .75, .3, -2.2 + (i % 2) * .5, 1, r); b.solid(3.5, 0, -2, 3.6, 1.1, 1.2);
    for (let j = 0; j < 4; j++) b.box('plaster', 7, .3 + j * .13, -2, 1.15, .115, .46, '#ebe6da'); for (const x of [-8.4, 8.4]) { b.cyl('plank', x, -.6, 1.5, .1, .08, 2.2, 6, WD); b.lamp(x, 1.6, 1.5, 'torch'); }
    for (const [x, z] of [[-3, 2.4]]) { b.quad('cloth', [x - 2, 2.1, z - 3], [x + 2, 2.1, z - 3], [x + 2, 2.4, z - 6], [x - 2, 2.4, z - 6], '#d9c79a'); for (const [e, q] of [[2, -3], [-2, -3], [2, -6], [-2, -6]]) b.box('plank', x + e, .2, z + q, .09, 2.1, .09, WD); } } };
}
