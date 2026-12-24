// Machu Picchu. All models share one frame: x east, z south, y above the main plaza (which lies Y0 metres above the river).
{ const TM = window.TM, { rng, clamp, lerp } = TM, PI = Math.PI, Y0 = 330;
  const C = { fine: '#d9d5c8', rough: '#dad6ca', dark: '#a8a392', rock: '#b9b6aa', rock2: '#a5a297', grass: ['#8fae52', '#9cae55', '#83a34c', '#a9ad58'], wild: ['#6d8c42', '#789348', '#64853d'], over: ['#56783a', '#5f8240', '#4d6f35'], earth: '#b3a27c', thatch: ['#dcc68a', '#cfb87c', '#e4d096'] };
  // painted stonework: upper half = great fitted polygonal blocks, lower half = fine small courses; each half covers 12 x 5 m
  TM.art.machupicchu = { size: 1024, paint(g, s) {
    const r = rng(41), H = s / 2; g.fillStyle = '#6f6b60'; g.fillRect(0, 0, s, s);
    const stone = (p, v) => { let x0 = 1e9, y0 = 1e9, x1 = 0, y1 = 0; for (const [x, y] of p) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } const q = g.createLinearGradient(x0, y0, x0 + (x1 - x0) * .25, y1), c = (k, w) => `rgb(${v * k | 0},${v * k * .985 | 0},${v * k * (w || .945) | 0})`; q.addColorStop(0, c(1.1)); q.addColorStop(.35, c(1)); q.addColorStop(1, c(.8, .92)); g.fillStyle = q; g.beginPath(); const n = p.length, m = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t)]; for (let i = 0; i < n; i++) { const a = p[(i + n - 1) % n], b = p[i], c2 = p[(i + 1) % n], A = m(b, a, .12), B = m(b, c2, .12); i ? g.lineTo(...A) : g.moveTo(...A); g.quadraticCurveTo(...b, ...B); } g.closePath(); g.fill(); };
    // polygonal: rows with wandering joints and notched corners
    const big = (top, h, rows, cols, gap, jog) => { const Y = [], X = []; for (let j = 0; j <= rows; j++) { Y.push([]); for (let i = 0; i <= cols * 4; i++) Y[j].push(top + h * j / rows + (j && j < rows ? (r() - .5) * h / rows * jog : 0)); }
      for (let j = 0; j < rows; j++) { X[j] = [0]; let x = 0; while (x < s) { x += s / cols * (.62 + r() * .8); if (s - x < s / cols * .4) x = s; X[j].push(Math.min(s, x)); } }
      const at = (j, x) => { const k = clamp(x / s * cols * 4, 0, cols * 4 - .001), i = k | 0; return lerp(Y[j][i], Y[j][i + 1], k - i); };
      for (let j = 0; j < rows; j++) for (let i = 0; i < X[j].length - 1; i++) { const a = X[j][i] + gap, b = X[j][i + 1] - gap, m = (a + b) / 2, l = (r() - .5) * jog * 14, v = 196 + r() * 44; stone([[a + l, at(j, a) + gap], [m, at(j, m) + gap], [b, at(j, b) + gap], [b - l * .6, (at(j, b) + at(j + 1, b)) / 2], [b, at(j + 1, b) - gap], [m, at(j + 1, m) - gap], [a, at(j + 1, a) - gap], [a - l * .5, (at(j, a) + at(j + 1, a)) / 2]], v); } };
    big(0, H, 4, 7, 1.6, .55); big(H, H, 15, 22, 1.1, .12);
    for (let i = 0; i < 5200; i++) { const v = r(); g.fillStyle = v < .5 ? `rgba(60,58,48,${.05 + r() * .12})` : `rgba(255,252,240,${.05 + r() * .14})`; const w = 1 + r() * 5; g.fillRect(r() * s, r() * s, w, w * (.4 + r())); }
    for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(${r() < .5 ? '90,100,70' : '150,120,70'},.06)`; g.beginPath(); g.ellipse(r() * s, r() * s, 10 + r() * 50, 8 + r() * 30, r() * 3, 0, 7); g.fill(); } } };
  const ART = 'art:machupicchu';
  // uv for a wall face: metres in, texture out
  const muv = (mat, k, L) => mat === 'big' ? [clamp((L[0] + k) / 12, .001, .999), clamp(.502 + L[1] / 10, .502, .998)] : mat === 'cut' ? [clamp((L[0] + k) / 12, .001, .999), clamp(.002 + L[1] / 10, .002, .498)] : [L[0], L[1]];
  const M = mat => mat === 'big' || mat === 'cut' ? ART : mat;
  const mix = (a, k) => '#' + [1, 3, 5].map(i => clamp(Math.round(parseInt(a.slice(i, i + 2), 16) * k), 0, 255).toString(16).padStart(2, '0')).join('');
  const glob = (b, m, fn) => b.at(-m.x, Y0 - m.y, -m.z, 0, fn);
  const G = (W, x, z) => W.height(x, z) - Y0;
  const st = m => { const B = m.state === 'build', p = B ? m.p : 1, ruin = m.state === 'ruin' || m.state === 'over', over = m.state === 'over', yr = m.year || 1500; return { B, p, ruin, over, wall: B ? clamp((p - .3) / .45, 0, 1) : 1, base: B ? clamp(p / .45, 0, 1) : 1, grow: over ? clamp((yr - 1560) / 160, .3, 1) : 0, stone: c => over ? mix(c, .8) : ruin ? mix(c, .9) : c, grass: i => { const a = over ? C.over : ruin ? C.wild : C.grass; return a[(i | 0) % a.length]; } }; };

  // ---------- walls ----------
  // wall along x, centred on z=0. ops: openings [{x,w,h,y,k}] that go right through (doors y=0, windows y>0), k = top width / bottom width
  const wall = (b, mat, w, h, t, col, ops, o) => {
    o = o || {}; const T = t / 2, m = M(mat), k = o.u === undefined ? w / 2 : o.u, v0 = o.v || 0, col2 = m === ART ? col : col;
    const face = (p, sg) => { const q = sg > 0 ? p : [p[1], p[0], p[3], p[2]], uv = []; for (const a of q) uv.push(...muv(mat, k, [a[0], a[1] + v0])); b.quad(m, ...q.map(a => [a[0], a[1], sg * T]), col2, uv, .88); };
    const both = p => { face(p, 1); face(p, -1); };
    let x0 = -w / 2; const P = (ops || []).slice().sort((a, c) => a.x - c.x);
    const pier = (a, c) => { if (c - a < .02) return; both([[a, 0], [c, 0], [c, h], [a, h]]); if (o.solid !== false) b.solid((a + c) / 2, -.5, 0, c - a, h + .5, t); };
    for (const q of P) { const l = q.x - q.w / 2, r = q.x + q.w / 2, y = q.y || 0, hh = Math.min(q.h, h - y - .02), d = q.w * (1 - (q.k || .8)) / 2, Y = y + hh; pier(x0, l); x0 = r;
      if (y > 0) { both([[l, 0], [r, 0], [r, y], [l, y]]); if (o.solid !== false) b.solid(q.x, -.5, 0, q.w, y + .5, t); } if (Y < h - .03) both([[l, Y], [r, Y], [r, h], [l, h]]);
      both([[l, y], [l + d, Y], [l, Y], [l, Y]]); both([[r, y], [r, Y], [r - d, Y], [r - d, Y]]);
      const c2 = mix(col, .82), U = (a, c, e, f) => b.quad(m === ART ? 'stone' : m, a, c, e, f, c2); U([l, y, T], [l, y, -T], [l + d, Y, -T], [l + d, Y, T]); U([r, y, -T], [r, y, T], [r - d, Y, T], [r - d, Y, -T]); if (Y < h - .03) U([l + d, Y, -T], [r - d, Y, -T], [r - d, Y, T], [l + d, Y, T]); if (y > 0) U([l, y, T], [r, y, T], [r, y, -T], [l, y, -T]); }
    pier(x0, w / 2); if (o.top !== false) b.quad(m === ART ? 'stone' : m, [-w / 2, h, T], [w / 2, h, T], [w / 2, h, -T], [-w / 2, h, -T], col);
    if (o.ends) for (const s of [1, -1]) { const X = s * w / 2; b.quad(m === ART ? 'stone' : m, [X, 0, s * T], [X, 0, -s * T], [X, h, -s * T], [X, h, s * T], col); } };
  // side wall with a steep gable, plane x = const; outer face looks along sg
  const gableWall = (b, mat, x, d, h, g, t, col, sg, o) => { const m = M(mat), D = d / 2, tri = (X, s) => { const f = p => { const q = s > 0 ? p : [p[1], p[0], p[3], p[2]], uv = []; for (const a of q) uv.push(...muv(mat, D, [s > 0 ? -a[0] : a[0], a[1]])); b.quad(m, ...q.map(a => [X, a[1], a[0]]), col, uv, .9); }; f([[D, 0], [-D, 0], [-D, h], [D, h]]); if (g > .05) f([[D, h], [-D, h], [0, h + g], [0, h + g]]); };
    tri(x + sg * t / 2, sg); tri(x - sg * t / 2, -sg); const a = x - t / 2, c = x + t / 2, mm = m === ART ? 'stone' : m; if (g > .05) { b.quad(mm, [a, h, D], [c, h, D], [c, h + g, 0], [a, h + g, 0], col); b.quad(mm, [c, h, -D], [a, h, -D], [a, h + g, 0], [c, h + g, 0], col); } else b.quad(mm, [a, h, D], [c, h, D], [c, h, -D], [a, h, -D], col); b.solid(x, -.5, 0, t, h + g * .6 + .5, d);
    if (o && o.pegs && g > 1) for (const e of [.3, .62]) for (const s of [1, -1]) b.box('stone', x + sg * (t / 2 + .13), h + g * e - .15, s * D * (1 - e) * .82, .26, .15, .15, mix(col, .95)); };
  const thatch = (b, w, d, h, g, over, col) => { // thick steep straw roof, ridge along x
    const a = w / 2 + over, k = g / (d / 2), O = Math.min(over, .34), B = d / 2 + O, y0 = h - O * k, Y = h + g + .1, t = .42;
    for (const s of [1, -1]) { const P = [[-s * a, y0 + t, s * B], [s * a, y0 + t, s * B], [s * (a - .25), Y + t, 0], [-s * (a - .25), Y + t, 0]]; b.quad('thatch', ...P, col); b.quad('thatch', [-s * a, y0, s * (B - .08)], [s * a, y0, s * (B - .08)], P[1], P[0], mix(col, .7)); b.quad('thatch', [s * a, y0, s * (B - .08)], [-s * a, y0, s * (B - .08)], [-s * a, Y - .06, 0], [s * a, Y - .06, 0], mix(col, .5)); }
    for (const s of [1, -1]) for (const q of [1, -1]) { const X = s * a, A = [X, y0, q * (B - .08)], E = [X, y0 + t, q * B], F = [s * (a - .25), Y + t, 0], D = [X, Y - .06, 0]; s * q > 0 ? b.quad('thatch', A, D, F, E, mix(col, .75)) : b.quad('thatch', D, A, E, F, mix(col, .75)); }
    b.box('thatch', 0, Y + t - .16, 0, w + over * 1.7, .3, .55, mix(col, .82)); for (let i = 0; i < 4; i++) b.box('plain', lerp(-w / 2, w / 2, (i + .5) / 4), Y + t + .1, 0, .1, .12, .75, '#6d5838'); };

  // ---------- plants ----------
  const blob = (b, x, y, z, R, h, c) => b.lathe('leaf', x, y, z, [[R * .72, 0], [R, h * .38], [R * .74, h * .78], [.03, h]], 6, c);
  const tree = (b, x, y, z, s, r, c) => { const h = (3.6 + r() * 3.2) * s, a = r() * 6.3; b.cyl('plank', x, y - .6, z, .26 * s, .15 * s, h + .8, 4, '#6d5a44'); blob(b, x, y + h - .6 * s, z, 1.9 * s, 2.9 * s, c[(r() * c.length) | 0]); blob(b, x + Math.sin(a) * 1.4 * s, y + h - 1.5 * s, z + Math.cos(a) * 1.4 * s, 1.35 * s, 2 * s, c[(r() * c.length) | 0]); b.solid(x, y - .5, z, .5, 3, .5); };
  const shrub = (b, x, y, z, s, r, c) => blob(b, x, y - .2, z, (.45 + r() * .5) * s, (.75 + r() * .8) * s, c[(r() * c.length) | 0]);
  const wild = (b, S, r, x0, x1, z0, z1, y, nt, ns) => { if (!S.ruin) return; const g = S.over ? S.grow : .35, n1 = Math.round(nt * (S.over ? g * .4 : 0)), n2 = Math.round(ns * (S.over ? .35 + g * .25 : .3)); for (let i = 0; i < n1; i++) tree(b, lerp(x0, x1, r()), y, lerp(z0, z1, r()), .55 + g * .7 * (.6 + r() * .6), r, C.over); for (let i = 0; i < n2; i++) shrub(b, lerp(x0, x1, r()), y, lerp(z0, z1, r()), .7 + g * .8, r, C.over); };

  // ---------- ground works ----------
  // platforms: [x0,x1,z0,z1,y,kind,[[x,z,x2,z2,yb,yb2],...exposed faces]]
  const plats = (b, m, S) => { for (const [x0, x1, z0, z1, y, kind, F] of m.pl || []) { const k = S.B ? S.base : 1, uv = [x0, -z1, x1, -z1, x1, -z0, x0, -z0], Y = y; if (k < .12) continue;
      const mat = kind === 'g' ? 'leaf' : kind === 'p' ? 'pave' : 'mud', col = kind === 'g' ? (S.B ? '#a89a70' : S.grass(Math.abs(x0 * 7 + z0 * 3))) : S.over ? C.over[1] : S.ruin ? '#8f9a62' : kind === 'p' ? '#cbc4b2' : C.earth; b.quad(S.ruin ? 'leaf' : mat, [x0, Y, z1], [x1, Y, z1], [x1, Y, z0], [x0, Y, z0], col, uv);
      let lo = 0; for (const [a, c, e, f, yb, yb2] of F) { lo = Math.max(lo, y - Math.min(yb, yb2)); const L = Math.hypot(e - a, f - c), ox = -(f - c) / L, oz = (e - a) / L, t1 = (y - yb) * .1, t2 = (y - yb2) * .1, rc = S.stone(mix(C.rough, .93 + ((a * 13 + c * 7) % 5 + 5) % 5 * .02)); b.quad('rubble', [a + ox * t1, yb, c + oz * t1], [e + ox * t2, yb2, f + oz * t2], [e, y, f], [a, y, c], rc, null, .8); b.quad('rubble', [a, y + .04, c], [e, y + .04, f], [e - ox * .5, y + .04, f - oz * .5], [a - ox * .5, y + .04, c - oz * .5], mix(rc, 1.05)); }
      b.solid((x0 + x1) / 2, y - 24, (z0 + z1) / 2, x1 - x0, 24, z1 - z0); } };
  // contour terraces: [y,[[x,z,depth],...]], the hill lies to the left of the line
  const terr = (b, m, S, W, T) => { const ys = T.map(t => t[0]), lo = Math.min(...ys), hi = Math.max(...ys); T.forEach(([y, P], ti) => { if (S.B && (y - lo) / (hi - lo + .1) > S.base * 1.05) return; const n = P.length, N = P.map((p, i) => { const a = P[Math.max(0, i - 1)], c = P[Math.min(n - 1, i + 1)], l = Math.hypot(c[0] - a[0], c[1] - a[1]) || 1; return [(c[1] - a[1]) / l, -(c[0] - a[0]) / l]; }), I = P.map((p, i) => [p[0] + N[i][0] * p[2], p[1] + N[i][1] * p[2]]), low = P.map((p, i) => clamp(G(W, p[0] - N[i][0] * .4, p[1] - N[i][1] * .4) - .5, y - 7, y - 2.75)), rc = S.stone(mix(C.rough, .92 + (ti % 4) * .025)), gc = S.B ? '#a89a70' : S.grass(ti);
      for (let i = 0; i < n - 1; i++) { const a = P[i], c = P[i + 1], q = I[i], e = I[i + 1], A = N[i], E = N[i + 1], h1 = (y - low[i]) * .09, h2 = (y - low[i + 1]) * .09, L = Math.hypot(c[0] - a[0], c[1] - a[1]), rt = Math.atan2(-(c[1] - a[1]), c[0] - a[0]);
        b.quad('rubble', [a[0] - A[0] * h1, low[i], a[1] - A[1] * h1], [c[0] - E[0] * h2, low[i + 1], c[1] - E[1] * h2], [c[0], y, c[1]], [a[0], y, a[1]], rc, null, .8);
        b.quad('leaf', [a[0], y, a[1]], [c[0], y, c[1]], [e[0], y, e[1]], [q[0], y, q[1]], gc, [a[0], -a[1], c[0], -c[1], e[0], -e[1], q[0], -q[1]]);
        b.quad('rubble', [a[0], y + .04, a[1]], [c[0], y + .04, c[1]], [c[0] + E[0] * .45, y + .04, c[1] + E[1] * .45], [a[0] + A[0] * .45, y + .04, a[1] + A[1] * .45], mix(rc, 1.06));
        if (G(W, (q[0] + e[0]) / 2, (q[1] + e[1]) / 2) < y - .1) b.quad('rubble', [e[0], y - 3, e[1]], [q[0], y - 3, q[1]], [q[0], y, q[1]], [e[0], y, e[1]], rc);
        const K = Math.max(1, Math.ceil(Math.abs(a[2] - c[2]) / 1.5)); for (let k = 0; k < K; k++) { const t = (k + .5) / K, D = Math.max(1.5, lerp(a[2], c[2], t)); b.at(lerp(a[0], c[0], t), 0, lerp(a[1], c[1], t), rt, b => b.solid(0, y - 14, -D / 2, L / K + .3, 14, D)); } }
      for (const [i, s] of [[0, 1], [n - 1, -1]]) { const a = P[i], q = I[i], yl = low[i]; s > 0 ? b.quad('rubble', [q[0], yl, q[1]], [a[0], yl, a[1]], [a[0], y, a[1]], [q[0], y, q[1]], rc) : b.quad('rubble', [a[0], yl, a[1]], [q[0], yl, q[1]], [q[0], y, q[1]], [a[0], y, a[1]], rc); } }); };
  // stairs against a wall: [x,z,rot,w,ytop,(ybase)], the foot looks for the ground that is there
  const stairs = (b, m, S, W, L) => { for (const [x, z, rot, w, y, yb, run] of L || []) { let B = yb; if (B === undefined || B === null) { const fx = x + Math.sin(rot) * 2.8, fz = z + Math.cos(rot) * 2.8, g = W.groundAt(fx, fz, Y0 + y - 2.1); B = g === null ? y - 2.7 : Math.max(g - Y0, y - 11); } const H = y - B; if (H < .2) continue; if (S.B && S.base < .5) continue; const R = run || Math.max(H * .95, .6); b.at(x, B, z, rot, b => b.stairs('stone', 0, 0, R, w, R, H, S.stone('#cfc9b9'), { step: .27 })); } };

  // a row of n trapezoid niches on a wall face (plane z), centred on x
  const niches = (b, x, y, z, w, h, n, c) => { for (let i = 0; i < n; i++) { const X = x + ((i + .5) / n - .5) * w, a = Math.min(.36, w / n * .33), t = a * .78; b.quad('mud', [X - a, y, z], [X + a, y, z], [X + t, y + h, z], [X - t, y + h, z], c || '#5f594c'); b.quad('mud', [X - a, y, z + .012], [X + a, y, z + .012], [X + a * .97, y + h * .16, z + .012], [X - a * .97, y + h * .16, z + .012], mix(c || '#5f594c', 1.75)); } };

  // ---------- houses ----------
  // o: w front, d depth, h wall, doors (1..3), fine, open (three walls only), win back windows, g gable height
  const house = (b, S, x, y, z, rot, o) => { const r = rng((x * 31 + z * 17 + 999) | 0), w = o.w, d = o.d, t = o.t || .72, k = S.wall, h = (o.h || 2.55) * (S.B ? clamp(k * 1.35, 0, 1) : 1), g = (o.g || d / 2 * 1.5) * (S.B ? clamp(k * 3 - 2, 0, 1) : 1), mat = o.fine ? 'cut' : 'rubble', col = S.stone(o.col || (o.fine ? '#f1ede1' : mix(C.rough, .96 + r() * .1)));
    if (S.B && S.base < .55) return; if (h < .25) { b.at(x, y, z, rot, b => { for (const s of [1, -1]) { b.box('rubble', 0, -.3, s * (d / 2 - t / 2), w, .55, t, col); b.box('rubble', s * (w / 2 - t / 2), -.3, 0, t, .55, d, col); } }); return; }
    b.at(x, y, z, rot, b => { const n = o.doors || 1, dw = o.dw || 1.25, ops = []; for (let i = 0; i < n; i++) ops.push({ x: ((i + .5) / n - .5) * (w - 1.6) + (n === 1 ? (o.off || 0) : 0), w: dw, h: 2.08, y: 0, k: .8 }); if (h < 2.2) for (const q of ops) q.h = h + 1;
      if (!o.open) b.at(0, 0, d / 2 - t / 2, 0, b => wall(b, mat, w, h, t, col, ops)); else { b.box(o.fine ? 'stone' : 'rubble', 0, -.4, d / 2 - t / 2, .8, h + .4, .8, col, { solid: 1 }); for (const s of [1, -1]) b.box('rubble', s * (w / 2 - .55), -.4, d / 2 - t / 2, 1.1, h + .4, t, col, { solid: 1 }); if (!S.ruin && (!S.B || S.p > .8)) b.box('plank', 0, h - .02, d / 2 - t / 2, w, .24, .3, '#7a6244'); }
      const bw = []; for (let i = 0; i < (o.win || 0); i++) bw.push({ x: ((i + .5) / o.win - .5) * w * .8, w: .75, h: .85, y: 1.15, k: .78 }); b.at(0, 0, -d / 2 + t / 2, 0, b => wall(b, mat, w, h, t, col, h > 2.1 ? bw : []));
      for (const s of [1, -1]) gableWall(b, mat, s * (w / 2 - t / 2), d, h, g, t, col, s, { pegs: 1 });
      if (h > 2 && !o.win) { const nn = Math.max(2, Math.round((w - 2) / 1.7)); niches(b, 0, 1.1, -(d / 2 - t) + .03, nn * 1.35, .72, nn); }
      if (!S.ruin && (!S.B || S.p > .62 + r() * .3)) thatch(b, w, d, h, g, .6, o.rc || C.thatch[r() * 3 | 0]);
      else if (S.B && S.p > .45 && r() < .5) for (const s of [1, -1]) { b.box('plank', s * w * .3, 0, d / 2 + 1, .12, h + 1.2, .12, '#7d6444'); b.box('plank', 0, h * .7, d / 2 + 1, w * .75, .1, .5, '#8a7050'); }
      if (S.ruin) { const q = r() < .6 ? 1 : 0; for (let i = 0; i < q; i++) shrub(b, (r() - .5) * (w - 2), 0, (r() - .5) * (d - 2), .9, r, C.over); if (S.over) { for (let i = 0; i < (r() < .55 ? 1 : 0); i++) { const u = (r() - .5) * w * .8; blob(b, u, h - .5 - r() * .6, (r() < .5 ? 1 : -1) * (d / 2 - .2), .7 + r() * .7, 1.1, C.over[r() * 3 | 0]); } } } }); };
  const houses = (b, S, L) => { for (const [x, y, z, rot, w, d, doors, o] of L) house(b, S, x, y, z, rot * PI / 2, { w, d, doors, ...o }); };
  // free-standing or yard wall between two points, with door gaps [distance, width]
  const yard = (b, S, x0, z0, x1, z1, y, h, t, gaps, o) => { if (S.B && S.wall < .3) return; o = o || {}; const L = Math.hypot(x1 - x0, z1 - z0); b.at((x0 + x1) / 2, y, (z0 + z1) / 2, Math.atan2(-(z1 - z0), x1 - x0), b => wall(b, o.mat || 'rubble', L, h, t, S.stone(o.col || C.rough), (gaps || []).map(([s, w, hh]) => ({ x: s - L / 2, w, h: hh || 9, y: 0, k: hh ? .82 : .94 })), { ends: 1 })); };
  // natural granite: an uneven lump
  const boulder = (b, x, y, z, w, h, d, seed, col, solid) => { const r = rng(seed), n = 8, R = [[1, 0], [1.04, .35], [.78, .75], [.3, 1]].map(([k, v]) => Array.from({ length: n }, (_, i) => { const a = i / n * 2 * PI, q = k * (.82 + r() * .36); return [x + Math.sin(a) * w / 2 * q, y + h * v * (.92 + r() * .16), z + Math.cos(a) * d / 2 * q]; })); for (let j = 0; j < 3; j++) for (let i = 0; i < n; i++) { const e = (i + 1) % n; b.quad('mud', R[j][i], R[j][e], R[j + 1][e], R[j + 1][i], mix(col || C.rock, .9 + r() * .2)); } for (let i = 1; i < n - 1; i += 2) b.quad('mud', R[3][0], R[3][i], R[3][i + 1], R[3][Math.min(n - 1, i + 2)], col || C.rock); if (solid !== 0) b.solid(x, y - .5, z, w * .86, h * .9 + .5, d * .86); };
  const llama = (b, x, y, z, rot, c) => b.at(x, y, z, rot, b => { b.box('leaf', 0, .72, 0, .46, .5, 1.1, c, { bottom: 1 }); b.box('leaf', 0, 1.05, .56, .2, .75, .22, c); b.box('plain', 0, 1.72, .68, .17, .2, .4, c); for (const s of [.06, -.06]) b.box('plain', s, 1.9, .56, .05, .2, .05, c); for (const s of [.15, -.15]) for (const q of [.42, -.42]) b.box('plain', s, 0, q, .11, .76, .11, mix(c, .8)); b.box('leaf', 0, .95, -.6, .12, .25, .16, c); b.solid(0, 0, 0, .6, 1.5, 1.4); });
  const live = (S, m) => !S.B && !S.ruin && (m.year || 1500) < 1532;
  const def = (n, o, build) => TM.models['machupicchu_' + n] = { foot: m => m.foot || [10, 10], h: m => m.lh || 8, ...o, build(b, m, W) { const S = st(m); glob(b, m, b => build(b, m, W, S)); } };

  // ========== the mountains round about (outside the walkable square) ==========
  def('range', { open: 1 }, (b, m, W, S) => {
    const H = W.half - 1, step = 40, n = Math.round(H * 2 / step), Q = [], T = [0, 45, 100, 170, 260, 370, 500, 660, 850, 1080, 1350], { fbm } = TM;
    for (let i = 0; i < n; i++) Q.push([-H + i * H * 2 / n, -H]); for (let i = 0; i < n; i++) Q.push([H, -H + i * H * 2 / n]); for (let i = 0; i < n; i++) Q.push([H - i * H * 2 / n, H]); for (let i = 0; i < n; i++) Q.push([-H, H - i * H * 2 / n]);
    const peak = (x, z, X, Z, R, h, p) => { const d = Math.hypot(x - X, z - Z) / R; return d < 1 ? h * Math.pow(1 - d, p || 1.1) : 0; };
    const far = (x, z) => { const e = Math.max(Math.abs(x), Math.abs(z)) - H, rg = 1 - Math.abs(fbm(x / 300 + 7, z / 300 + 3, 4) * 2 - 1); let h = 20 + 760 * TM.smooth(60, 800, e) * (.35 + rg * .85); if (z > H * .8 && Math.abs(x) < 700) h = Math.max(h * .6, 0); if (z < -H * .85 && Math.abs(x) < 520) h *= TM.smooth(120, 700, e);
      return Math.max(h, 20 + peak(x, z, -30, 1000, 620, 900, .95) + (z > 0 ? 40 * rg : 0), peak(x, z, 960, -330, 420, 610, .55), peak(x, z, -1150, 150, 620, 850)); };
    const V = T.map((t, k) => Q.map(([x, z]) => { const f = 1 + t / H, X = x * f, Z = z * f; return [X, (k ? lerp(W.height(clamp(x, -H, H), clamp(z, -H, H)), far(X, Z), TM.smooth(0, 200, t)) : W.height(x, z) - .4) - Y0, Z]; }));
    const cols = ['#5f7d42', '#6a8648', '#567339', '#74884f']; for (let k = 0; k < T.length - 1; k++) for (let i = 0; i < Q.length; i++) { const j = (i + 1) % Q.length, a = V[k][i], c = V[k][j], e = V[k + 1][j], f = V[k + 1][i], dy = Math.abs(e[1] + f[1] - a[1] - c[1]) / 2, run = T[k + 1] - T[k], q = TM.noise(a[0] / 90, a[2] / 90), rock = dy / run > 1.05 && q > .4; const col = rock ? '#7c8864' : cols[(q * 3.99) | 0], uv = [a, f, e, c].map(p => [(p[0] + p[1] * .7) / 9, (p[2] - p[1] * .7) / 9]).flat(); b.quad('leaf', a, f, e, c, mix(col, .9 + .25 * q), uv); }
    for (const [x, y, z, w, h, d, sd] of m.cr || []) boulder(b, x, y, z, w, h, d, sd, ['#9c9d8c', '#8b9279', '#7d8a66', '#93967f'][sd % 4], 0); const r = rng(4); for (let i = 0; i < 18; i++) { const x = -100 + (r() - .5) * 60, z = -478 + (r() - .5) * 90; tree(b, x, G(W, x, z) - .5, z, .8 + r() * .5, r, ['#4f7038', '#5a7c40']); }
    if (m.year >= 1450) { terr(b, m, S, W, m.t || []); for (const [x, y, z, rt, w, d] of m.hs || []) house(b, S, x, y, z, rt, { w, d, doors: 1 }); } });

  // ========== farming terraces ==========
  def('terraces', {}, (b, m, W, S) => { terr(b, m, S, W, m.t); stairs(b, m, S, W, m.s); houses(b, S, m.hs || []); const r = rng(8); if (S.ruin) for (const [y, P] of m.t) for (let i = 0; i < P.length - 1; i++) { const g = S.over ? S.grow : .3, L = Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]), a = P[i], c = P[i + 1], nx = (c[1] - a[1]) / L, nz = -(c[0] - a[0]) / L; for (let k = 0; k < L / 110 * g + r() - .72; k++) { const t = r(), d = 1 + r() * (Math.min(a[2], c[2]) - 1.5), x = lerp(a[0], c[0], t) + nx * d, z = lerp(a[1], c[1], t) + nz * d; shrub(b, x, y, z, 1 + g * .5, r, C.over); } }
    if (live(S, m)) for (const [x, y, z] of m.ll || []) llama(b, x, y, z, r() * 6, ['#d9cdb8', '#8a6a4a', '#efe9dc', '#5c4736'][r() * 4 | 0]); });

  // ========== guard house, ceremonial rock ==========
  def('guard', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s);
    house(b, S, 8, 48.6, 324.4, 0, { w: 9.4, d: 5.6, open: 1, win: 3, h: 2.7, g: 4.6 }); // open side to the south, windows over the town
    if (!S.B || S.p > .3) { // the carved rock with its steps
      boulder(b, -9, 48.4, 338, 5.2, 1.5, 3, 5, '#c9c6ba'); b.box('stone', -9, 49.6, 338, 3, .36, 1.5, '#d5d2c6'); b.box('stone', -9.6, 48.4, 340, 1.7, .5, 1.2, '#d0cdc0'); b.box('stone', -9.4, 48.4, 339.2, 1.9, .95, 1.2, '#d0cdc0'); }
    house(b, S, -14, 51.3, 362, 2 * PI, { w: 30, d: 7, doors: 8, h: 2.8, g: 5.2, dw: 1.3 });
    const r = rng(77); wild(b, S, r, -24, 36, 330, 346, 48.6, 6, 16); wild(b, S, r, -48, 20, 368, 375, 51.3, 5, 8); for (let i = 0; i < 9; i++) boulder(b, 24 + r() * 11, 48.3, 330 + r() * 16, 1 + r() * 1.4, .5 + r() * .6, 1 + r(), 60 + i, C.rock); if (live(S, m)) { llama(b, 20, 48.6, 341, .6, '#efe9dc'); llama(b, 23.5, 48.6, 338.5, 1.9, '#8a6a4a'); llama(b, 16, 48.6, 336, 4, '#d9cdb8'); } });

  // ========== town gate, wall and dry moat ==========
  def('gate', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); const k = S.B ? S.wall : 1; if (k < .08) return; const gx = -36, z = 206.6, y = 22.4, col = S.stone('#ece8db');
    // the wall steps down the slope eastwards beside the moat
    const seg = [[-68, -46, 24.2, 3.4], [-46, -39.4, 22.4, 5], [-32.6, -27, 22.4, 5], [-27, -8, 19.4, 4.2], [-8, 20, 14.6, 4], [20, 38, 8.4, 4], [38, 56, 3.4, 4], [56, 78, -2, 3.6], [78, 100, -8, 3.4]];
    for (const [a, c, yy, h] of seg) b.at((a + c) / 2, yy, 204.9, 0, b => { const H = h * k, lo = -4; b.taper('rubble', 0, lo, 0, c - a + .1, 1.9, c - a + .02, 1.1, H - lo, S.stone(mix(C.rough, .94)), { solid: 1, ao: .75 }); });
    b.at(gx, y, 204.9, 0, b => { wall(b, 'big', 6.8, 4.5 * k, 1.7, col, [{ x: 0, w: 2, h: 3 * Math.min(1, k * 1.6), y: 0, k: .78 }], { ends: 1 }); if (k > .9) { b.box('stone', 0, 2.98, .55, 3.3, .62, .75, '#d9d5c8', { bottom: 1 }); b.box('stone', 0, 3.7, -1, .32, .5, .4, '#cfcabb'); b.box('stone', 0, 4.48, 0, 7, .22, 1.8, S.stone('#d0cbbc')); } });
    const r = rng(9); wild(b, S, r, -66, -48, 196, 203, 24.2, 2, 4); });

  // ========== upper town: rows of houses west of the crest road, quarry ==========
  def('west', {}, (b, m, W, S) => { plats(b, m, S); terr(b, m, S, W, m.t); stairs(b, m, S, W, m.s); houses(b, S, m.hs); const r = rng(m.x * 7 | 0);
    for (let i = 0; i < 34; i++) { const x = lerp(-80, -36, r()), z = lerp(92, 122, r()); if (x > -50 && x < -41 || Math.abs(z - 104) < 2.4 && x > -50) continue; const s = 1 + r() * r() * 3.6; boulder(b, x, 15.2, z, s * 1.3, s * .8, s, 200 + i, r() < .5 ? '#c4c1b5' : C.rock2); }
    wild(b, S, r, -82, -32, 90, 125, 15.4, 9, 14); wild(b, S, r, -66, -48, 130, 202, 24.2, 5, 8); });

  // ========== Temple of the Sun and the cave below it ==========
  def('sun', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); const cx = 43.6, cz = 111, R = 5.15, y = 7, t = .85, k = S.B ? S.wall : 1, H = 3.5 * k, col = S.stone('#ffffff'); b.at(0, 0, 0, 0, b => {
      // the living rock: bulges out of the platform on the east, split by the cave
      boulder(b, 47, 1, 104.6, 9, 6.1, 8, 31, '#c2bfb3', 0); boulder(b, 46.6, 1, 117.4, 9, 6.2, 8.5, 34, '#bdb9ac', 0); b.solid(49.5, 0, 104.6, 3.6, 6.4, 7); b.solid(49.5, 0, 117, 3.6, 6.4, 7);
      boulder(b, 47.4, 4.3, 111, 8.4, 2.9, 11, 38, '#c4c1b5', 0);
      // cave: slanting roof slab, dark hollow, white stepped stone and fine walling at the mouth
      b.quad('mud', [51.9, 4.1, 113.8], [51.9, 4.9, 107.6], [48.9, 7.02, 107], [48.9, 7.02, 115], '#c6c3b7'); b.quad('mud', [49.72, 1.5, 114.4], [49.72, 1.5, 107], [49.45, 4.6, 107], [49.45, 4.3, 114.4], '#15120e'); b.quad('mud', [51.9, 4.1, 113.8], [49, 4, 113.8], [49, 4.9, 107.6], [51.9, 4.9, 107.6], '#3a362e');
      for (let i = 0; i < 4; i++) b.box('stone', 50.6 - i * .32, 1.6 + i * .52, 108.6, 1.7, .52, 1.9 - i * .28, '#e3e0d5', { solid: 1 }); b.at(50.8, 1.6, 112.9, PI / 2, b => wall(b, 'cut', 1.7, 2.7, .6, '#f4f1e8', [], { ends: 1 })); b.solid(49, 0, 111, 1.4, 6.5, 8); });
    if (k > .06) { let u = 0; const n = 15, L = 2 * R * Math.tan(PI / n / 2) + .1; // half round from north, through east, to south
      const wins = { 9: 1, 4: 1 }; for (let i = 0; i < n; i++) { const a = (i + .5) / n * PI, x = cx + Math.sin(a) * R, z = cz + Math.cos(a) * R; b.at(x, y, z, a, b => { wall(b, 'cut', L, H, t, col, wins[i] && k > .8 ? [{ x: 0, w: .72, h: .95, y: 1.25, k: .8 }] : [], { u: (u % 11) + L / 2, ends: 0 }); if (wins[i] && k > .9) for (const [e, f] of [[-.5, 1.1], [.5, 1.1], [-.46, 2.3], [.46, 2.3]]) b.cyl('stone', e, f, t / 2 - .02, .07, .07, .13, 5, '#d9d5c8', { cap: 1 }); }); u += L; }
      for (const s of [1, -1]) { const zz = cz + s * R; b.at(40.4, y, zz, s > 0 ? 0 : PI, b => wall(b, 'cut', 6.4, H, t, col, s < 0 && k > .8 ? [{ x: 1.2, w: .95, h: 1.45, y: .75, k: .82 }] : [], { u: 5 })); }
      b.at(37.4, y, cz, -PI / 2, b => { wall(b, 'cut', R * 2 + t, H * 1.02, t, col, [{ x: -1.2, w: 1.25, h: 2.15 * Math.min(1, k * 1.5), y: 0, k: .8 }], { u: 5.5, ends: 1 }); });
      boulder(b, 44, 6.9, 111.2, 4.3, 1.15, 3.2, 12, '#cfccc0'); b.box('stone', 44.3, 7.8, 111, 2.7, .28, 1.2, '#d8d5ca'); }
    // courtyard west of it, two-storey house at the south, walled street side
    house(b, S, 27, 7, 120.4, 0, { w: 9, d: 5.2, doors: 1, fine: 1, h: 4.6, g: 3.8, win: 0 }); house(b, S, 27, 7, 102.4, 0, { w: 8, d: 5.2, doors: 1, fine: 1, h: 2.8 });
    yard(b, S, 33.5, 98.6, 48.4, 98.6, 7, 1.1, .6, [], { mat: 'cut', col: '#f4f1e8' });
    const r = rng(31); wild(b, S, r, 22, 48, 99, 125, 7, 5, 12); wild(b, S, r, 53, 59, 99, 125, 1.6, 3, 5); });

  // ========== royal residence, the street of fountains and the rows south of it ==========
  def('royal', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); houses(b, S, m.hs);
    for (const q of m.yards || []) yard(b, S, ...q);
    if (!S.B || S.p > .55) for (const [x, y, z] of m.fo) { const c = S.stone('#ece8dc'); b.at(x, y, z, 0, b => { b.box('stone', 0, -.4, .55, 1.7, .62, .3, c); for (const s of [1, -1]) b.box('stone', s * .75, -.4, 0, .28, 1.75, 1.2, c); b.box('stone', 0, -.4, -.75, 1.8, 2.05, .35, c, { solid: 1 }); b.box('stone', 0, .95, -.5, .22, .14, .45, mix(c, .85), { bottom: 1 }); if (!S.ruin) { b.quad('glazed', [-.06, .02, -.27], [.06, .02, -.27], [.05, 1.02, -.27], [-.05, 1.02, -.27], '#cfe6ea'); } b.quad('glazed', [-.6, .04, .42], [.6, .04, .42], [.6, .04, -.58], [-.6, .04, -.58], S.ruin ? '#5d6b45' : '#5b8f98'); }); }
    const r = rng(19); wild(b, S, r, 22, 98, 144, 202, 6, 0, 0); for (const p of m.pl) wild(b, S, r, p[0] + 1, p[1] - 1, p[2] + 1, p[3] - 1, p[4], 2.4 * (p[1] - p[0]) * (p[3] - p[2]) / 1000 * 2, (p[1] - p[0]) * (p[3] - p[2]) / 200); });

  // ========== Sacred Plaza: main temple, priests' house ==========
  def('sacred', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); const k = S.B ? S.wall : 1, y = 13.6, col = S.stone('#ffffff'); const cx = -60, zb = 50.6; if (k > .05) { const H = 4.1 * k;
      // three great walls, open to the south
      b.at(cx, y, zb, 0, b => { wall(b, 'big', 11.6, H, 1.15, col, [], { ends: 1, u: 5.9 }); if (k > .9) { niches(b, 0, 2.35, .61, 8.8, .8, 7); b.box('stone', 0, -.2, 1.45, 4.4, 1.5, .95, S.stone('#dcd8cc'), { solid: 1 }); } });
      for (const s of [1, -1]) b.at(cx + s * 5.25, y, zb + 4.35, s * PI / 2, b => { wall(b, 'big', 7.6, H * .93, 1.1, col, [], { ends: 1, u: s > 0 ? 3.9 : 8 }); });
      if (k > .9) for (const s of [1, -1]) b.at(cx + s * 4.66, y, zb + 4.2, -s * PI / 2, b => niches(b, 0, 2.1, .03, 5.6, .8, 5));
      if (S.ruin) boulder(b, cx + 6.9, y - .1, zb + 2, 1.6, .7, 1.4, 4, '#cfcabb'); }
    // sacristy behind, priests' house on the south side with two doors to the square
    house(b, S, -73.6, 13.6, 53.4, 0, { w: 6.4, d: 5, fine: 1, doors: 1, h: 2.7 }); house(b, S, -61, 13.6, 81.5, PI, { w: 11.5, d: 6, doors: 2, h: 2.9 });
    if (k > .5) { b.box('stone', -57, 13.5, 68.4, 1.2, .5, .8, '#d5d1c4', { solid: 1 }); for (let i = 0; i < 5; i++) boulder(b, -76 + i * .3, 13.4, 60 + i * 4.4, 1.6, .7, 2, 90 + i); }
    const r = rng(51); wild(b, S, r, -76, -48, 60, 86, 13.6, 7, 14); });

  // ========== Temple of the Three Windows ==========
  def('windows', {}, (b, m, W, S) => { const k = S.B ? S.wall : 1; if (k < .05) return; const H = 3.6 * k, y = 13.6, col = S.stone('#ffffff'), x = -40.2, z = 67; // the great wall faces east, over the terraces
    b.at(x, y, z, PI / 2, b => { wall(b, 'big', 11, H, 1.05, col, k > .75 ? [-3, 0, 3].map(x => ({ x, w: 1.35, h: 1.6, y: 1.15, k: .82 })) : [], { ends: 1, u: 5.6 }); });
    for (const s of [1, -1]) b.at(x - 2.35, y, z + s * 5, s > 0 ? 0 : PI, b => { wall(b, 'big', 4, H, 1, col, [], { ends: 1, u: 3 }); });
    if (k > .9) { for (const s of [1, -1]) b.at(x - .56, y, z + s * 4.4, -PI / 2, b => niches(b, 0, 1.5, .02, 1.1, 1.05, 1)); b.box('stone', x - 4.1, y - .3, z, .62, 2.35, .7, S.stone('#e2ded2'), { solid: 1 }); }
    if (!S.ruin && (!S.B || S.p > .8)) { b.at(x - 2, y, z, PI / 2, b => { thatch(b, 11, 5.2, 3.6, 3.7, .55, C.thatch[1]); for (const s of [1, -1]) { b.box('plank', s * 5, 0, -2.4, .24, 3.6, .24, '#7a6244'); } b.box('plank', 0, 2.05, -2.05, .24, 1.6, .24, '#7a6244'); b.box('plank', 0, 3.4, -2.3, 11, .22, .24, '#7a6244'); }); for (const s of [1, -1]) b.at(x - 2, y, z + s * 5, 0, b => b.quad('rubble', [-2.6 * s, 3.6, s * .3], [2.6 * s, 3.6, s * .3], [0, 7.2, s * .3], [0, 7.2, s * .3], C.rough)); }
    const r = rng(3); wild(b, S, r, -47, -42, 62, 72, 13.6, 2, 3); });

  // ========== Intihuatana hill ==========
  def('inti', {}, (b, m, W, S) => { plats(b, m, S); terr(b, m, S, W, m.t); stairs(b, m, S, W, m.s); const y = m.top; if (S.B && S.base < .9) return; const c = S.stone('#d3d0c5'), c2 = S.stone('#c6c2b5');
    b.at(m.px, y, m.pz, .12, b => { // the carved stone: broad stepped base, slanting shelf, short leaning gnomon
      b.taper('mud', 0, -.3, 0, 3.7, 2.8, 3.4, 2.5, .62, c2, { solid: 1 }); b.taper('mud', .15, .32, -.1, 2.6, 1.9, 2.35, 1.6, .36, c, {}); b.taper('mud', .95, .3, .25, 1.1, 1.2, .9, 1, .62, c); b.taper('mud', -.95, .32, .5, .9, .8, .8, .7, .22, c); b.taper('mud', -.1, .66, -.15, 1.15, 1, .98, .84, .3, c); b.at(-.1, .94, -.15, -.25, b => { const q = (x0, x1, z0, z1, X0, X1, Z0, Z1, h) => { const A = [[x0, 0, z1], [x1, 0, z1], [x1, 0, z0], [x0, 0, z0]], T = [[X0, h, Z1], [X1, h + .06, Z1], [X1, h + .06, Z0], [X0, h, Z0]]; for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; b.quad('mud', A[i], A[j], T[j], T[i], c); } b.quad('mud', T[0], T[1], T[2], T[3], c); }; q(-.32, .32, -.27, .27, -.2, .25, -.2, .2, .95); }); b.solid(0, -.3, 0, 3, 1.9, 2.1); });
    // low walls round the summit, room at the south edge
    const H = 1.7 * (S.B ? S.wall : 1); if (H > .3) { yard(b, S, m.px - 6, m.pz - 6.5, m.px + 6, m.pz - 6.5, y, H, .7, [], { mat: 'cut', col: '#f1ede1' }); yard(b, S, m.px + 6, m.pz - 6.5, m.px + 6, m.pz + 1, y, H, .7, [], { mat: 'cut', col: '#f1ede1' }); } house(b, S, m.px - 4.4, y, m.pz + 9.6, PI / 2, { w: 6.6, d: 4.6, fine: 1, doors: 1, h: 2.5 });
    const r = rng(23); wild(b, S, r, m.px - 6, m.px + 6, m.pz + 3, m.pz + 12, y, 2, 5); if (S.ruin) for (const [yy, P] of m.t) for (let i = 0; i < P.length - 1; i++) if (r() < .4) shrub(b, lerp(P[i][0], P[i + 1][0], .5) , yy, lerp(P[i][1], P[i + 1][1], .5), 1 + S.grow, r, C.over); });

  // ========== the great lawns and the garden terraces above them ==========
  def('plaza', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); const r = rng(61); if (live(S, m)) for (const [x, y, z, a, c] of [[-5, 0, 18, 1, '#efe9dc'], [-2, 0, 21, 2.4, '#8a6a4a'], [4, 0, 12, 5, '#d9cdb8'], [6.5, 0, 15.5, .3, '#5c4736'], [-30, 3, -100, 2, '#efe9dc'], [-26, 3, -97, 1, '#b08a60']]) llama(b, x, y, z, a, c);
    if (!S.over && (!S.B || S.p > .6)) tree(b, -5, 1.5, -60.5, 1.25, rng(5), ['#5f8038', '#6d8a42']); for (const p of m.pl) wild(b, S, r, p[0] + 1, p[1] - 1, p[2] + 1, p[3] - 1, p[4], (p[1] - p[0]) * (p[3] - p[2]) / 210, (p[1] - p[0]) * (p[3] - p[2]) / 95); });

  // ========== Sacred Rock ==========
  def('rock', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); const y = 4.2, x = -30, z = -166; // broad face to the west, on a stone kerb
    b.box('rubble', x + .2, y - .3, z, 3.2, .85, 8.8, S.stone(C.rough), { solid: 1, topMat: 'mud', topCol: '#b3a27c' });
    const P = [[-3.6, 0], [-3.7, .9], [-3.1, 1.7], [-2.3, 2.1], [-1.5, 2.95], [-.8, 3.1], [-.1, 2.75], [.8, 2.9], [1.5, 2.35], [2.4, 2.1], [3.1, 1.3], [3.6, .7], [3.7, 0]], c = ['#a9a699', '#b3b0a4', '#a19e92', '#adaa9d']; const F = (i, s) => { const [u, v] = P[i], tk = .62 * (1 - v / 4.4) + .1; return [x + s * tk + (v * .06), y + .5 + v, z + u]; };
    for (let i = 0; i < P.length - 1; i++) { const l = [x, y + .5, z + P[i][0]], n = [x, y + .5, z + P[i + 1][0]]; for (const s of [-1, 1]) { const A = [x + s * .72, y + .5, z + P[i][0]], B = [x + s * .72, y + .5, z + P[i + 1][0]], a = F(i, s), e = F(i + 1, s); s < 0 ? b.quad('mud', A, B, e, a, S.stone(c[i % 4])) : b.quad('mud', B, A, a, e, S.stone(c[(i + 1) % 4])); } b.quad('mud', F(i, -1), F(i + 1, -1), F(i + 1, 1), F(i, 1), S.stone('#bbb8ac')); } b.solid(x, y, z, 1.4, 3, 7.2);
    house(b, S, x - 8.5, y, z - 11.5, 0, { w: 11.5, d: 5.4, open: 1, h: 2.7 }); house(b, S, x - 8.5, y, z + 11.5, PI, { w: 11.5, d: 5.4, open: 1, h: 2.7 }); houses(b, S, m.hs || []);
    const r = rng(71); wild(b, S, r, -86, -46, -190, -140, y, 12, 16); wild(b, S, r, -26, -13, -192, -138, y, 5, 8); });

  // ========== Temple of the Condor ==========
  def('condor', {}, (b, m, W, S) => { plats(b, m, S); stairs(b, m, S, W, m.s); houses(b, S, m.hs); const y = -4.4, x = 82, z = 72; b.at(x, y, z, 0, b => {
      // two leaning rocks = the spread wings
      const wing = s => { const p = (u, v, d) => [s * u, v, d], c = s > 0 ? '#b4b1a5' : '#bab7ab', q = (a, e, f, g, k) => s > 0 ? b.quad('mud', a, e, f, g, k) : b.quad('mud', e, a, g, f, k); const A = p(1.1, 0, 1.6), B = p(8.4, 0, .4), Bt = p(9.4, 5.6, -2.6), At = p(2, 3.2, -1.1), m1 = p(4.2, 0, 1.9), mt = p(5.4, 4.9, -1.9); const back = v => [v[0] + s * .3, v[1] - .2, v[2] - 2.6], bk = v => [v[0], -.3, -4.6]; q(A, m1, mt, At, c); q(m1, B, Bt, mt, mix(c, .94)); q(At, mt, back(mt), back(At), mix(c, 1.05)); q(mt, Bt, back(Bt), back(mt), mix(c, 1.05)); q(B, bk(B), back(Bt), Bt, mix(c, .82)); q(bk(A), A, At, back(At), mix(c, .8)); b.solid(s * 5.2, -.3, -1.6, 7.6, 4.4, 4.4); };
      wing(1); wing(-1); // masonry with niches rising on the wings
      if (!S.B || S.wall > .5) { for (const s of [1, -1]) b.at(s * 6.2, 4.2, -3.6, 0, b => { wall(b, 'rubble', 6.6, 2.7, .7, S.stone(C.rough), [-1.9, 0, 1.9].map(x => ({ x, w: .8, h: 1.2, y: .9, k: .8 })), { ends: 1 }); }); b.at(0, 0, -5.6, 0, b => wall(b, 'rubble', 19, 7.1, .8, S.stone(mix(C.rough, .95)), [], { ends: 1 })); }
      // the bird on the floor: body slab, white collar, hooked beak
      b.box('stone', 0, -.2, 3.2, 2.1, .32, 2.3, '#a9a698'); b.cyl('stone', 0, -.1, 4.45, .78, .74, .42, 12, '#efece2', { cap: 1 }); b.box('stone', 0, .3, 4.75, .55, .2, 1.05, '#a5a194'); b.taper('stone', 0, .3, 5.4, .42, .6, .2, .16, .3, '#98948a'); b.solid(0, -.3, 4.2, 1.3, .7, 2.4); });
    const r = rng(83); wild(b, S, r, 64, 100, 78, 94, y, 6, 10); wild(b, S, r, 62, 100, 100, 124, -7, 7, 10); });

  // ========== eastern town: walled compounds, workshops, and the terraces falling to the gorge ==========
  def('east', {}, (b, m, W, S) => { plats(b, m, S); terr(b, m, S, W, m.t); stairs(b, m, S, W, m.s); houses(b, S, m.hs); for (const q of m.yards) yard(b, S, ...q); if (!S.B || S.p > .7) for (const [x, y, z] of m.mo || []) { b.cyl('stone', x, y - .1, z, .62, .55, .32, 10, '#cfccc0', { cap: 1 }); b.cyl('glazed', x, y + .2, z, .42, .42, .035, 10, S.ruin ? '#4d5a40' : '#6d9aa5', { cap: 1 }); }
    const r = rng(97); for (const p of m.pl) wild(b, S, r, p[0] + 1, p[1] - 1, p[2] + 1, p[3] - 1, p[4], (p[1] - p[0]) * (p[3] - p[2]) / 600, (p[1] - p[0]) * (p[3] - p[2]) / 260); if (S.ruin) for (const [y, P] of m.t) for (let i = 0; i < P.length - 1; i++) if (r() < .2) shrub(b, lerp(P[i][0], P[i + 1][0], r()) - 1.5, y, lerp(P[i][1], P[i + 1][1], .5), 1.2 + S.grow, r, C.over); });
}
