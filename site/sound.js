// sound.js — the sound of a place, made by arithmetic: no recordings, no words, no worship.
// Loops and calls are computed once in small slices, then only played back, so walking stays cheap on a phone.
{
const TM = window.TM = window.TM || {};
const SR = 22050, PI = Math.PI, rnd = Math.random, U = (a, b) => a + (b - a) * rnd(), UI = (a, b) => Math.floor(U(a, b + 1)), any = a => a[rnd() * a.length | 0];
const cl = (v, a, b) => v < a ? a : v > b ? b : v, sm = u => { u = cl(u, 0, 1); return u * u * (3 - 2 * u); }, num = (v, d) => Number.isFinite(v) ? v : d;
const SIN = new Float32Array(4097); for (let i = 0; i < 4097; i++) SIN[i] = Math.sin(i / 2048 * PI); const sn = p => SIN[(p - Math.floor(p)) * 4096 | 0];
const span = (h, a, b, c, d) => h < a || h > d ? 0 : h < b ? sm((h - a) / (b - a)) : h <= c ? 1 : 1 - sm((h - c) / (d - c)); // hours, soft at both ends
const lpf = f => { const k = 1 - Math.exp(-2 * PI * f / SR); let s = 0; return x => s += (x - s) * k; };
const lp2 = f => { const a = lpf(f), b = lpf(f); return x => b(a(x)); };
const res = (f, q) => { const w = 2 * PI * f / SR, al = Math.sin(w) / (2 * q), a0 = 1 + al, b = al / a0, a1 = -2 * Math.cos(w) / a0, a2 = (1 - al) / a0; let x1 = 0, x2 = 0, y1 = 0, y2 = 0; return x => { const y = b * (x - x2) - a1 * y1 - a2 * y2; x2 = x1; x1 = x; y2 = y1; y1 = y; return y; }; };

// ---------- the pencils: whistle, throat, struck thing, puff of noise. Each adds into y, starting at t seconds, and begins and ends at zero ----------
const arc = u => Math.sin(PI * u), ad = (a, p) => u => u < a ? sm(u / a) : Math.pow(1 - (u - a) / (1 - a), p);
function tone(y, t, d, f, a, h) { const n = d * SR | 0, o = t * SR | 0, e = Math.min(n / 3, 90), H = h || [1], L = y.length; let p = rnd(); for (let i = 0; i < n; i++) { const u = i / n, F = f(u); p += F / SR; let s = 0; for (let k = 0; k < H.length; k++) if (F * (k + 1) < 9500) s += H[k] * sn(p * (k + 1)); const x = o + i; if (x >= L && !y.round) break; y[x % L] += s * a(u) * Math.min(1, i / e, (n - i) / e); } }
function throat(y, t, d, f, a, form, rough, breath) { // harmonics shaped by a throat; rough shakes pitch and loudness
  const n = d * SR | 0, o = t * SR | 0, e = Math.min(n / 3, 130), L = y.length, W = new Float32Array(16), N = form.map(q => res(q[0], q[1])), j = lpf(38), jj = lpf(55); let p = 0, K = 0;
  for (let i = 0; i < n; i++) { const u = i / n, F = f(u) * (1 + rough * 1.6 * j(rnd() * 2 - 1)); if (!(i & 63)) { K = Math.min(16, 8500 / F | 0); for (let k = 0; k < K; k++) { let g = .02; for (const q of form) { const x = ((k + 1) * F - q[0]) / (q[0] / q[1]); g += q[2] / (1 + 4 * x * x); } W[k] = g / Math.sqrt(k + 1); } }
    p += F / SR; let s = 0; for (let k = 0; k < K; k++) s += W[k] * sn(p * (k + 1)); if (breath) { const w = rnd() * 2 - 1; for (let k = 0; k < N.length; k++) s += N[k](w) * form[k][2] * breath * 2.5; }
    if (o + i >= L && !y.round) break; y[(o + i) % L] += s * a(u) * cl(1 + rough * 6 * jj(rnd() * 2 - 1), .2, 1.8) * Math.min(1, i / e, (n - i) / e); } }
function hit(y, t, amp, M) { const L = y.length, o = t * SR | 0; for (const [f, a, d] of M) { if (f > 8500) continue; const n = d * 6 * SR | 0, k = Math.exp(-1 / (d * SR)), w = f / SR; let g = a * amp, p = 0; for (let i = 0; i < n; i++) { p += w; if (o + i >= L && !y.round) break; y[(o + i) % L] += sn(p) * g * (i < 44 ? sm(i / 44) : 1); g *= k; } } }
function puff(y, t, d, lo, hi, amp, a, p) { const n = d * SR | 0, o = t * SR | 0, L = y.length, h = lpf(lo), l = lp2(hi), E = ad(a, p || 2); for (let i = 0; i < n; i++) { const x = l(rnd() * 2 - 1); if (o + i >= L && !y.round) break; y[(o + i) % L] += (x - h(x)) * amp * E(i / n); } }
// a little street or valley around the sound; round = the buffer is a loop
function* room(y, wet, round) {
  const D = [.0313, .0371, .0437, .0539].map(d => ({ b: new Float32Array(d * SR | 0), i: 0, s: 0 })), A = [.0071, .0023].map(d => ({ b: new Float32Array(d * SR | 0), i: 0 })), n = y.length, z = new Float32Array(n);
  for (let r = round ? 0 : 1; r < 2; r++) for (let i = 0; i < n; i++) { if (!(i & 2047)) yield; let s = 0; for (const c of D) { const v = c.b[c.i]; c.s += (v - c.s) * .42; c.b[c.i] = y[i] + c.s * .8; if (++c.i >= c.b.length) c.i = 0; s += v; } s *= .25; for (const c of A) { const v = c.b[c.i], w = s + v * .55; c.b[c.i] = w; s = v - w * .55; if (++c.i >= c.b.length) c.i = 0; } z[i] = s; }
  for (let i = 0; i < n; i++) y[i] = y[i] * (1 - wet * .4) + z[i] * wet;
}

// ---------- calls and knocks: [seconds, echo, recipe] ----------
const SHOT = {
  sparrow: [1.1, .25, function* (y) { let t = .01; const f = U(2700, 3500); for (let i = UI(1, 4); i--;) { const g = f * U(.93, 1.08), d = U(.06, .11), k = U(.18, .34), w = U(26, 44); tone(y, t, d, u => g * (1 + k * arc(u) + .04 * sn(u * d * w)), ad(.25, 1.2), [1, .13]); t += d + U(.07, .2); yield; } }],
  thrush: [2.7, .45, function* (y) { let t = .01, f = U(1700, 2300); for (let i = UI(4, 6); i--;) { const d = U(.12, .34), b = U(-.13, .13), v = rnd() < .4 ? .025 : .004, a = U(.6, 1), g = f; tone(y, t, d, u => g * (1 + b * sm(u) + v * sn(u * d * 24)), u => a * Math.pow(arc(u), .6), [1, .06, .02]); t += d + U(.02, .09); f = cl(f * U(.78, 1.27), 1500, 2700); yield; } for (let i = UI(0, 5); i--;) { const g = U(3300, 4600), d = U(.03, .07); tone(y, t, d, u => g * (1 - .2 * u), u => .2 * arc(u)); t += d + .015; } }],
  tit: [1.8, .35, function* (y) { const a = U(3500, 3900), b = a * U(.76, .83), p = U(.13, .17); for (let i = 0, n = UI(3, 5); i < n; i++) { tone(y, .01 + i * p * 2, .09, u => a * (1 - .03 * u), arc); tone(y, .01 + i * p * 2 + p, .1, u => b * (1 - .02 * u), u => .85 * arc(u), [1, .05]); yield; } }],
  chiff: [2.5, .35, function* (y) { let t = .01; for (let i = UI(5, 8); i--;) { const g = any([3150, 3500, 3800]) * U(.98, 1.02), a = U(.7, 1); tone(y, t, .1, u => g * (1.16 - .2 * sm(u * 1.6)), u => a * ad(.2, 1.4)(u), [1, .05]); t += U(.23, .29); yield; } }],
  lark: [4.6, .3, function* (y) { let t = .02; while (t < 3.9) { const f = U(2300, 4300), d = U(.045, .09), b = U(-.25, .3), k = UI(3, 8); for (let i = 0; i < k && t < 4; i++) { const e = .8 * arc(t / 4.1) + .2; tone(y, t, d, u => f * (1 + b * u), u => e * arc(u)); t += d + .022; } t += .03; yield; } }],
  dove: [2.9, .35, function* (y) { const s = rnd() * 3 | 0, f = U(470, 580), H = [1, .1, .035]; if (s < 1) { let t = .02; for (const d of [.24, .5, .27]) { tone(y, t, d, u => f * (1 + .05 * arc(u)), u => Math.pow(arc(u), .8), H); t += d + .11; yield; } } else if (s < 2) { let t = .02; const m = [1, 1.13, 1.22, 1.12, 1.02, .97]; for (let i = 0; i < 6; i++) { const g = f * 1.08 * m[i], d = U(.1, .16); tone(y, t, d, u => g * (1 + .07 * arc(u)), arc, H); t += d + U(.06, .1); yield; } } else for (let i = 0; i < 2; i++) { tone(y, .02 + i * 1.25, .95, u => f * .95, u => arc(u) * (.6 + .4 * sn(u * 13)), H); yield; } }],
  hoopoe: [2.6, .4, function* (y) { const f = U(490, 560); for (let j = 0; j < 2; j++) for (let i = 0; i < 3; i++) { tone(y, .02 + j * 1.25 + i * .2, .13, u => f * (1.04 - .07 * u), arc, [1, .08]); yield; } }],
  cuckoo: [4.2, .6, function* (y) { const f = U(640, 700); for (let i = 0, n = UI(2, 3); i < n; i++) { tone(y, .02 + i * 1.3, .17, u => f * (1 - .02 * u), arc, [1, .06]); tone(y, .33 + i * 1.3, .26, u => f * .81, u => .9 * arc(u), [1, .06]); yield; } }],
  crow: [2.6, .5, function* (y) { let t = .02; const f = U(400, 480); for (let i = UI(2, 4); i--;) { const d = U(.24, .36); throat(y, t, d, u => f * (1 + .1 * arc(u) - .12 * u), ad(.18, .8), [[1050, 3, 1], [1650, 4, .6], [2600, 5, .15]], .4, .25); t += d + U(.2, .36); yield; } }],
  kite: [2.2, .6, function* (y) { const f = U(2300, 2700); tone(y, .02, 1.6, u => f * (1.05 - .22 * u) * (1 + .035 * sn(u * 15)), u => ad(.12, 1.1)(u) * (.75 + .25 * sn(u * 15)), [1, .06]); yield; }],
  barbet: [4.6, .4, function* (y) { const f = U(690, 820), p = U(.4, .47); for (let i = 0, n = UI(6, 10); i < n; i++) { const a = Math.min(1, .4 + i * .15); tone(y, .02 + i * p, .1, () => f, u => a * ad(.12, 1.8)(u), [1, .12]); yield; } }],
  piper: [3, .7, function* (y) { let t = .02, f = U(1100, 1900); for (let i = UI(2, 3); i--;) { const d = U(.35, .75), g = f, h = cl(f * U(.7, 1.6), 950, 2600); tone(y, t, d, u => g + (h - g) * sm(u * 1.2), u => Math.pow(arc(u), .7), [1, .07, .02]); t += d + U(.04, .16); f = cl(h * U(.75, 1.3), 1000, 2400); yield; } }],
  parrot: [1.9, .55, function* (y) { let t = .02; const f = U(850, 1150); for (let i = UI(2, 4); i--;) { const d = U(.14, .3), g = f * U(.9, 1.1); throat(y, t, d, u => g * (1 + .22 * arc(u) - .1 * u), ad(.2, 1), [[1900, 3, 1], [2900, 4, .35]], .5, .18); t += d + U(.06, .2); yield; } }],
  magpie: [3.2, .5, function* (y) { let t = .02, f = U(750, 1100); for (let i = UI(5, 8); i-- && t < 2.4;) { const d = U(.14, .36), g = f, h = cl(f * U(.72, 1.4), 650, 1550), r = U(1.25, 1.5); tone(y, t, d, u => g + (h - g) * sm(u), arc, [1, .16, .06]); tone(y, t + .02, d, u => (g + (h - g) * sm(u)) * r, u => .35 * arc(u)); t += d * U(.85, 1.15); f = h; yield; } }],
  gull: [3, .5, function* (y) { let t = .02; const f = U(780, 980); for (let i = 0, n = UI(2, 5); i < n; i++) { const d = i ? U(.24, .34) : U(.4, .6), g = f * (1 - i * .025); throat(y, t, d, u => g * (.86 + .34 * arc(Math.pow(u, .6)) - .08 * u), ad(.16, .9), [[1500, 2.4, 1], [2500, 4, .3]], .09, .06); t += d + U(.09, .16); yield; } }],
  swift: [2, .5, function* (y) { for (let i = UI(2, 4); i--;) { const f = U(4100, 5000), d = U(.5, 1), t = U(.02, .8), r = U(24, 32); tone(y, t, d, u => f * (1 + .07 * arc(u) + .012 * sn(u * d * r)), u => arc(u) * (.7 + .3 * sn(u * d * r))); yield; } }],
  owl: [4.8, .7, function* (y) { const f = U(660, 760), H = [1, .05, .03]; tone(y, .02, .65, u => f * (.96 + .06 * arc(u)), arc, H); yield; tone(y, 2.1, .13, () => f * .97, u => .5 * arc(u), H); tone(y, 2.45, 1.5, u => f * (1.02 - .05 * u) * (1 + .008 * sn(u * 13)), u => Math.pow(arc(Math.pow(u, .7)), .8) * (.72 + .28 * sn(u * 13) * (1 - u)), H); yield; }],
  scops: [.9, .6, function* (y) { const f = U(1240, 1340); tone(y, .02, .24, u => f * (1.02 - .03 * u), arc, [1, .04]); yield; }],
  dog: [2.9, .75, function* (y) { let t = .02; const f = U(300, 430); for (let i = UI(2, 5); i-- && t < 2;) { const d = U(.13, .2), a = U(.7, 1); throat(y, t, d, u => f * (.85 + .4 * arc(Math.pow(u, .7))), u => a * ad(.14, 1.3)(u), [[720, 2.5, 1], [1300, 3, .55], [2300, 4, .12]], .2, .3); t += d + (rnd() < .3 ? U(.45, .7) : U(.14, .3)); yield; } }],
  cock: [2.6, .65, function* (y) { const f = U(520, 620), F = [[1050, 2.4, 1], [2000, 4, .4], [2900, 5, .12]]; let t = .02; for (const [d, a, b, g] of [[.17, 1, 1.12, .6], [.12, 1.25, 1.3, .6], [.22, 1.35, 1.48, .85], [.95, 1.4, .95, 1]]) { throat(y, t, d, u => f * (a + (b - a) * u * u + (d > .5 ? .12 * arc(Math.min(1, u * 1.6)) : 0)), u => g * (d > .5 ? ad(.08, .7)(u) : arc(u)), F, .1, .1); t += d + .045; yield; } }],
  donkey: [4.4, .3, function* (y) { const f = U(620, 900), R = [1, 1.51, 2.17, 2.94, 3.9]; let t = .02; for (let i = UI(5, 8); i-- && t < 3.4;) { const a = i & 1 ? U(.7, 1) : U(.25, .5); hit(y, t, a, R.map((r, k) => [f * r * U(.997, 1.003), [1, .7, .45, .25, .12][k] * U(.7, 1.1), [.16, .12, .08, .05, .03][k]])); if (rnd() < .4) hit(y, t + U(.07, .13), a * .4, [[f * 1.51, .8, .1], [f, .5, .12]]); t += U(.38, .5); yield; } }],
  hoof: [4, .35, function* (y) { let t = .05; const n = UI(9, 12); for (let i = 0; i < n; i++) { const a = arc((i + 1) / (n + 1)) * U(.7, 1), f = U(330, 480); hit(y, t, a, [[f, 1, .014], [f * 2.3, .5, .008], [f * 4.1, .15, .004]]); puff(y, t, .05, 90, 700, a * .8, .1); t += i & 1 ? U(.3, .35) : U(.24, .28); yield; } }],
  cart: [6.4, .3, function* (y) { const l = lp2(210), h = lpf(45), b = lpf(9), n = 6 * SR; for (let i = 0; i < n; i++) { const x = l(rnd() * 2 - 1); y[i] += (x - h(x)) * (1.1 + 26 * b(rnd() * 2 - 1)) * Math.pow(arc(i / n), 1.5) * 1.6; if (!(i & 4095)) yield; } for (let t = .4; t < 5.4; t += U(.07, .4)) { const a = arc(t / 6) * U(.03, .16), f = U(190, 420); hit(y, t, a, [[f, 1, .03], [f * 2.4, .45, .016], [f * 4.3, .12, .008]]); } yield; const f = U(260, 340); for (let i = 0; i < 3; i++) tone(y, 1.3 + i * 1.15, .3, u => f * (1 + .22 * u), u => .035 * arc(u), [1, .5, .4, .2]); }],
  knock: [2.6, .4, function* (y) { let t = .02; const f = U(290, 560), p = U(.2, .5); for (let i = UI(2, 5); i--;) { const a = U(.55, 1), g = f * U(.97, 1.03); hit(y, t, a, [[g, 1, .024], [g * 2.32, .5, .013], [g * 3.9, .22, .007]]); puff(y, t, .035, 300, 2200, a * .5, .06, 3); t += p * U(.85, 1.2); yield; } }],
  stone: [2.8, .4, function* (y) { let t = .02; const f = U(1200, 1900), p = U(.22, .4); for (let i = UI(4, 7); i--;) { const a = U(.5, 1), g = f * U(.95, 1.05); hit(y, t, a, [[g, .7, .008], [g * 1.7, .35, .005], [g * .43, .5, .011]]); puff(y, t, .03, 700, 3600, a * .5, .05, 3); t += p * U(.88, 1.15); yield; } }],
  smith: [4, .5, function* (y) { let t = .02; const f = U(1000, 1350), p = U(.44, .62); for (let i = UI(4, 6); i--;) { const a = U(.7, 1), M = [[f, 1, .12], [f * 1.93, .5, .08], [f * 2.71, .28, .05], [f * 3.46, .1, .03]]; hit(y, t, a, M); hit(y, t, a, [[f * .31, .6, .02]]); if (rnd() < .5) hit(y, t + U(.15, .19), a * .22, M); t += p * U(.94, 1.07); yield; } }],
  pot: [1.7, .35, function* (y) { let t = .02; for (let i = UI(1, 3); i--;) { const f = U(900, 1700), a = U(.45, 1); hit(y, t, a, [[f, 1, .034], [f * 1.62, .55, .022], [f * 2.41, .3, .013], [f * .4, .35, .018]]); t += U(.09, .4); yield; } }],
  saw: [3.6, .3, function* (y) { let t = .02; for (let i = UI(4, 6); i--;) { const d = U(.26, .32); puff(y, t, d, 700, 2400, U(.7, 1), .45, 1.1); puff(y, t + d + .05, d * .9, 500, 1700, .45, .5, 1.1); t += d * 2 + .1; yield; } }],
  bell: [7, .35, function* (y) { const f = 208; for (const m of [[.5, .5, 1.1], [1, 1, .95], [1.19, .55, .7], [1.5, .3, .5], [2, .6, .5], [2.52, .22, .3], [3.01, .16, .2], [4.1, .08, .12]]) { hit(y, .02, .6, [[f * m[0], m[1], m[2]]]); yield; } }],
};
const STEP = {
  earth: y => { puff(y, .004, .07, 70, U(260, 380), 2.2, .12); puff(y, U(.05, .08), .11, 500, U(1500, 2300), .5, .35); for (let i = 5; i--;) puff(y, U(.02, .15), .012, 900, 3200, U(.1, .35), .2); },
  stone: y => { const f = U(300, 420); puff(y, .004, .035, 90, 800, 1.6, .08); hit(y, .004, .22, [[f, 1, .012], [f * 2.7, .5, .006]]); puff(y, .006, .02, 900, 3400, .55, .15); puff(y, U(.07, .1), .06, 700, 2600, .32, .3); },
  wood: y => { const f = U(120, 160); hit(y, .004, .7, [[f, 1, .04], [f * 1.9, .6, .028], [f * 3.3, .3, .015], [f * 5.6, .12, .008]]); puff(y, .004, .03, 150, 1400, .8, .1); puff(y, U(.08, .11), .05, 200, 1100, .4, .3); },
  grass: y => { puff(y, .004, .07, 60, 280, 1.3, .15); puff(y, .01, U(.16, .22), 1200, 4200, .42, .35, 1.5); for (let i = 8; i--;) puff(y, U(.02, .2), .018, 1500, 4800, U(.08, .3), .3); },
  snow: y => { puff(y, .004, .09, 80, 420, 1, .2); puff(y, .01, .2, 700, 2600, .3, .4, 1.3); for (let i = 34; i--;) puff(y, Math.pow(rnd(), .8) * .2 + .01, .012, 800, U(2000, 4200), U(.15, .7), .25); },
};

// ---------- the steady layers: [seconds, left-right offset, recipe]. Every loop closes on itself without a seam ----------
function* seamless(y, fn, every) { const n = y.length, x = SR * .5 | 0; for (let i = 0; i < n + x; i++) { const v = fn(i % n, i); if (i < n) y[i] = v; else { const k = (i - n) / x; y[i - n] = y[i - n] * Math.sin(k * PI / 2) + v * Math.cos(k * PI / 2); } if (!(i & (every || 2047))) yield; } }
const slow = (n, step, a, b) => { const m = Math.max(2, Math.round(n / step)), P = Float32Array.from({ length: m }, () => U(a, b)); return i => { const p = i / n * m, k = p | 0, u = p - k; return P[k % m] + (P[(k + 1) % m] - P[k % m]) * sm(u); }; }; // slow wandering that closes with the loop
const VOW = [[660, 1150, 2450], [480, 1700, 2450], [350, 1950, 2600], [480, 900, 2350], [380, 850, 2250], [500, 1400, 2400], [560, 1300, 2400]];
const LOOP = {
  air: [9, 4.1, function* (y) { let a = 0, b = 0, c = 0, h = lpf(50); yield* seamless(y, () => { const w = rnd() * 2 - 1; a = .99765 * a + w * .099046; b = .963 * b + w * .2965164; c = .57 * c + w * 1.0526913; const v = a + b + c + w * .1848; return v - h(v); }); }],
  leaf: [11, 4.7, function* (y) { const n = y.length, e = new Float32Array(n), l = lp2(4300), h = lpf(1500), s = slow(n, SR * .7, .3, 1); for (let g = n / SR * 42 | 0; g--;) { const o = rnd() * n | 0, d = U(.02, .09) * SR | 0, a = Math.pow(rnd(), 2); for (let i = 0; i < d; i++) e[(o + i) % n] += a * SIN[i / d * 2048 | 0]; if (!(g & 63)) yield; } yield* seamless(y, i => { const x = l(rnd() * 2 - 1); return (x - h(x)) * (.25 + e[i]) * s(i); }); }],
  surf: [27, .45, function* (y) { const n = y.length, T = [0, 6.3, 14.9, 20.4].map(t => [t + U(-.8, .8), U(.55, 1)]), D = n / SR; const env = (t, r, f) => t < 0 ? 0 : t < r ? sm(t / r) : Math.exp(-(t - r) / f), l1 = lp2(230), l2 = lp2(1500), l3 = lpf(1300), l4 = lp2(4200), h = lpf(45); let c = 0, z = 0;
    yield* seamless(y, i => { if (!(i & 31)) { c = z = 0; for (const [t, a] of T) { const d = ((i / SR - t) % D + D) % D; c += a * env(d, 1.9, 1.5) + a * env(d - D, 1.9, 1.5); z += a * env(d - 1.5, 1.1, 2.3); } } const w = rnd() * 2 - 1, r = l1(w), m = l2(w) - r, x = l4(w), v = r * (1.6 + 2.6 * c) + m * (.22 + 1.1 * c) + (x - l3(x)) * (.05 + .42 * z); return v - h(v); }); }],
  river: [12, 5.3, function* (y) { const l = lp2(1300), h = lpf(330), s = slow(y.length, SR * .5, .6, 1); yield* seamless(y, i => { const x = l(rnd() * 2 - 1); return (x - h(x)) * s(i) * .55; }); for (let k = 620; k--;) { const f = U(360, 1250), a = .22 * Math.pow(rnd(), 2.2), d = U(.03, .09); tone(y, rnd() * 11.9, d, u => f * (1 + .22 * u), u => a * ad(.12, 1.8)(u)); if (!(k & 15)) yield; } }],
  murmur: [13, 6.1, function* (y) { // many throats at once, open vowels only, no words
    const S2 = SR / 2, n = y.length / 2 | 0, z = new Float32Array(n), cR = r => Math.exp(-PI * r / S2);
    for (let v = 0; v < 17; v++) { const hi = v % 2, f0 = hi ? U(165, 225) : U(92, 138), amp = U(.35, 1), sc = hi ? 1.14 : 1; let t = rnd() * 13, end = t + 12.4;
      while (t < end) { let S = UI(3, 11), P = f0 * U(.95, 1.1), g1 = 0, g2 = 0, ph = 0, st = [0, 0, 0, 0, 0, 0], F = any(VOW).slice(), last = 0; const o0 = t * S2 | 0; let o = 0;
        while (S--) { const V = any(VOW), d = U(.11, .25) * S2 | 0, a = amp * U(.55, 1), p1 = P * U(.88, 1.12), p0 = P; let c = [];
          for (let i = 0; i < d; i++) { const u = i / d; if (!(i & 31)) for (let k = 0; k < 3; k++) { F[k] += (V[k] * sc - F[k]) * .16; const r = cR([90, 120, 190][k]); c[k] = [2 * r * Math.cos(2 * PI * F[k] / S2), -r * r, (1 - r) * [1, -2.2, 1.5][k]]; }
            ph += (p0 + (p1 - p0) * u) * (1 + .012 * sn(o / 2100)) / S2; if (ph >= 1) ph -= 1; const q0 = ph < .46 ? sn(ph / 1.84) : ph < .62 ? sn(.25 + (ph - .46) / .64) : 0, g = q0 * q0, e1 = g - g1, x = e1 + (e1 - g2) * 5 + (rnd() - .5) * .05; g1 = g; g2 = e1; let s = 0;
            for (let k = 0; k < 3; k++) { const q = c[k][0] * st[k * 2] + c[k][1] * st[k * 2 + 1] + x * c[k][2]; st[k * 2 + 1] = st[k * 2]; st[k * 2] = q; s += q; }
            const e = a * (.12 + .88 * Math.pow(Math.sin(PI * u), .7)); last += (e - last) * .02; z[(o0 + o) % n] += s * last; o++; } P = p1 * .7 + f0 * .3; yield; }
        for (let i = 0; i < 500; i++) { last *= .985; const q = c0(st) * last; z[(o0 + o) % n] += q; o++; } t += o / S2 + U(.25, 1.9); } }
    const l = lp2(2100), h = lpf(240), h2 = lpf(160), N = y.length; for (let r = 0; r < 2; r++) for (let i = 0; i < N; i++) { const p = i / 2, k = p | 0, x = l(z[k % n] + (z[(k + 1) % n] - z[k % n]) * (p - k)); let w = x - h(x); w -= h2(w); if (r) y[i] = w; if (!(i & 4095)) yield; } yield* room(y, .5, true); }],
  fire: [12, 5.1, function* (y) { const l = lp2(240), h = lpf(60), b = lp2(3000), s = slow(y.length, SR * .11, .3, 1.2); yield* seamless(y, i => { const w = rnd() * 2 - 1, x = l(w); return (x - h(x)) * s(i) * .9 + b(w) * .012; }); for (let k = 95; k--;) { const t = rnd() * 11.8, a = .06 + .5 * Math.pow(rnd(), 5), f = U(800, 2600); puff(y, t, U(.006, .022), 600, U(2200, 5200), a * 1.6, .12, 2.5); hit(y, t, a * .3, [[f, 1, .003]]); if (!(k & 7)) yield; } }],
  cricket: [12, 4.9, function* (y) { for (let v = 0; v < 6; v++) { const f = U(3700, 4500), p = U(.44, .62), a = Math.pow(U(.35, 1), 2), q = UI(3, 4); let t = rnd(), on = UI(5, 14); while (t < 11.6) { for (let i = 0; i < q; i++) tone(y, t + i * .027, .02, () => f, u => a * arc(u) * (.7 + .1 * i)); t += p * U(.96, 1.05); if (!--on) { on = UI(5, 14); t += U(.4, 1.8); } yield; } } yield* room(y, .5, true); }],
  cicada: [14, 5.7, function* (y) { const n = y.length, z = new Float32Array(n); for (let v = 0; v < 4; v++) { const b = res(U(3900, 5200), 4), s = slow(n, SR * 2.2, -.35, 1), j = slow(n, SR * .05, .88, 1.12), r = U(38, 56); let p = 0; yield* seamless(z, i => { p += r * j(i) / SR; return b(rnd() * 2 - 1) * Math.max(0, s(i)) * (.72 + .28 * sn(p)); }); for (let i = 0; i < n; i++) y[i] += z[i]; yield; } yield* room(y, .4, true); }],
  frog: [13, 5.9, function* (y) { for (let v = 0; v < 6; v++) { const low = v < 4, f = low ? U(620, 1150) : U(1900, 2300), a = U(.3, 1) * (low ? 1 : .4), g = U(.32, .5); let t = rnd() * 2; while (t < 12.2) { for (let k = UI(2, 7); k-- && t < 12.5;) { if (low) for (let i = 0; i < 6; i++) { const e = a * (.4 + .6 * arc((i + 1) / 7)), q = f * (1 + i * .012); hit(y, t + i * .024, e, [[q, 1, .007], [q * 1.95, .35, .004]]); } else tone(y, t, .09, u => f * (1 + .06 * u), u => a * arc(u)); t += g * U(.9, 1.15); yield; } t += U(.6, 3.2); } } yield* room(y, .5, true); }],
};
const c0 = s => s[0] + s[2] + s[4];

// ---------- who lives where, and since when ----------
const set = s => new Set(s.split(' ')), AM = set('mexico maya mexN carib andes colomb brazil plata usE usM usP usSW usW arctic'), OC = set('nz polyW polyE papua'), EASTA = set('china japan korea taiwan vietnam xinj tibet ainu'), SOUTHA = set('india indiaN indoch archip philip'), AFR = set('wafr safr capeza swahili madag'), NEAR = set('egypt nubia levant mesop anatolia persia arabia'), ASSA = set('maghreb greece italy iberS iberN gaulS sahel ethiopia casia caucasus balkans indiaN xinj tibet china'), COLD0 = set('polar remote arctic iceland');
const since = (y, r) => { const am = AM.has(r), au = r === 'aus', oc = OC.has(r), at = (o, a, ea, sa, af) => am ? a : au ? 1800 : oc ? 1845 : EASTA.has(r) ? ea : SOUTHA.has(r) ? sa : AFR.has(r) ? af : o; // old world, Americas, east Asia, south Asia, Africa
  return { old: !am && !au && !oc, am, dog: y >= (au ? -1500 : oc && r !== 'papua' ? -900 : -9500), cock: y >= (oc && r !== 'nz' ? -900 : COLD0.has(r) ? 1700 : at(NEAR.has(r) ? -700 : -450, 1520, -1000, -1500, 500)), donkey: y >= (NEAR.has(r) ? -3600 : ASSA.has(r) ? -500 : r === 'mexico' || r === 'andes' || r === 'colomb' || r === 'usSW' || r === 'mexN' ? 1560 : r ? 1e9 : -500), cart: y >= at(-3000, 1560, -1200, -2500, 1800) && r !== 'arctic', metal: y >= at(-3000, 1530, -1800, -2500, -300), pot: y >= at(-6500, -1800, -9000, -5000, -4000), saw: y >= at(-2500, 1530, -1000, -2000, 1500), house: !am && !au && !oc || y > 1875 }; };

SHOT.anvil = SHOT.smith; // the same hammer, but beside you
// ---------- occasional sounds: [gain, nearest, farthest (0 at your feet, 1 far off), times a minute] ----------
const is = (c, s) => s.split(' ').includes(c.cl) ? 1 : 0;
const EV = {
  sparrow: [.1, .25, .8, c => c.k.house && is(c, 'med desert river temperate steppe asia savanna highland') * ((c.wild ? 2 : 8) * c.day + 13 * c.dawn) * (.5 + c.trees * .5)],
  thrush: [.1, .3, .9, c => is(c, 'med temperate cold highland asia') * (1.5 * c.day + 10 * c.dawn + 5 * c.dusk) * (.25 + c.trees)],
  tit: [.055, .3, .8, c => is(c, 'temperate cold asia med') * (1.4 * c.day + 5 * c.dawn) * (.15 + c.trees)],
  chiff: [.055, .35, .85, c => is(c, 'temperate med') * c.k.old * (1.2 * c.day + 4 * c.dawn) * (.1 + c.trees)],
  lark: [.05, .5, 1, c => is(c, 'steppe temperate med desert savanna') * (c.day + 2.5 * c.dawn) * (1.1 - c.trees) * (1 - c.crowd) * (c.wild ? 1.6 : .4)],
  dove: [.1, .3, .85, c => is(c, 'med desert river savanna asia tropic outback temperate') * (2 * c.day + 3 * c.dawn) * (is(c, 'desert') ? .6 : 1)],
  hoopoe: [.09, .5, 1, c => is(c, 'med desert river steppe savanna') * c.k.old * (.5 * c.day + c.dawn)],
  cuckoo: [.08, .7, 1, c => is(c, 'temperate asia') * c.k.old * (.3 * c.day + .7 * c.dawn) * c.trees],
  crow: [.09, .55, 1, c => (is(c, 'temperate cold steppe asia outback') * .6 + is(c, 'ice med highland') * .15) * c.day],
  kite: [.05, .7, 1, c => is(c, 'river desert savanna asia steppe highland') * .35 * c.day],
  barbet: [.08, .45, .95, c => is(c, 'tropic savanna asia') * c.k.old * 2 * c.day * (.2 + c.trees)],
  piper: [.1, .35, .95, c => is(c, 'tropic savanna') * (is(c, 'tropic') ? 1 : .35) * (11 * c.day + 12 * c.dawn + .8 * c.night) * (.25 + c.trees)],
  parrot: [.07, .5, 1, c => (is(c, 'tropic outback') + is(c, 'savanna') * .25) * (2.6 * c.day + 3 * c.dawn) * (.2 + c.trees)],
  magpie: [.1, .35, .9, c => is(c, 'outback') * (2 * c.day + 7 * c.dawn)],
  gull: [.1, .35, 1, c => c.sea * (c.water > .12 ? 1 : 0) * (5 * c.day + 4 * c.dawn) * Math.min(1, c.water * 1.4) * (is(c, 'tropic') ? .3 : 1)],
  swift: [.022, .6, 1, c => is(c, 'med temperate desert river asia') * c.k.old * (c.wild ? .2 : 1) * (span(c.h, 6, 7, 10, 12) + span(c.h, 16, 18, 19.5, 20.3)) * 2],
  owl: [.08, .6, 1, c => is(c, 'temperate cold med steppe asia highland outback') * .8 * c.night * (.1 + c.trees)],
  scops: [.05, .6, 1, c => is(c, 'med savanna tropic asia river') * c.k.old * .7 * c.night * (.2 + c.trees), [4, 8, 2.7]],
  dog: [.09, .7, 1, c => c.k.dog && !c.wild ? .2 * c.day + .5 * c.night + .9 * c.dawn : 0],
  cock: [.09, .55, 1, c => c.k.cock && !c.wild ? 3.2 * span(c.h, 3.6, 4.8, 6.6, 9) + .1 * c.day : 0],
  donkey: [.07, .35, .9, c => c.k.donkey && !c.wild ? c.work * (.3 + .6 * c.market) : 0],
  hoof: [.08, .35, .85, c => (c.k.donkey || c.k.cart) && !c.wild ? c.work * (.3 + .4 * c.market) : 0],
  cart: [.12, .35, .85, c => c.k.cart && !c.wild ? c.work * (.15 + .4 * c.market) : 0],
  knock: [.11, .3, .9, c => c.work * (7 * c.market + (c.wild ? 0 : .8))],
  stone: [.07, .4, .95, c => c.work * (c.k.metal ? 1.4 : 3) * c.market],
  smith: [.055, .6, 1, c => c.k.metal ? c.work * 2.2 * c.market : 0], anvil: [.12, .1, .6, c => c.k.metal ? c.work * 26 * c.smith * c.smith : 0],
  pot: [.07, .25, .8, c => c.k.pot ? c.work * 5 * c.market + (c.wild ? 0 : .3 * c.day) : 0],
  saw: [.06, .45, .9, c => c.k.saw ? c.work * 1.1 * c.market : 0],
};

TM.Sound = class {
  constructor() { this.on = false; this.t = { hour: 12, wind: .25, water: 0, crowd: 0, market: 0, fire: 0, trees: .3, climate: 'med', wild: false, era: 1000, region: '', sea: undefined, smith: 0 }; this.s = null; this.L = {}; this.B = {}; this.Q = []; this.busy = 0; this.foot = 0; this.g = { v: .4, to: .4, at: 0 }; this.kept = {}; this.later = []; }
  set(o) { if (o) for (const k in o) if (o[k] !== undefined && k in this.t) this.t[k] = o[k]; }

  // ---------- life: start inside a tap, stop, and sleep while the page is hidden ----------
  start() {
    if (this.on) return this.going || Promise.resolve(true); const C = window.AudioContext || window.webkitAudioContext; if (!C) return Promise.resolve(false);
    let p; try { if (!this.c) this.build(new C({ latencyHint: 'balanced' })); p = this.c.resume(); } catch (e) { return Promise.resolve(false); }
    const c = this.c, wait = ms => new Promise(r => setTimeout(r, ms)), ok = () => c.state === 'running'; this.on = true; clearTimeout(this.z);
    return this.going = Promise.race([Promise.resolve(p).then(() => ok() || wait(400).then(ok), () => false), wait(1500).then(ok)]).then(r => { this.going = null; if (!r) this.on = false; if (!this.on) return false; if (!document.hidden) this.wake(); return true; });
  }
  stop() { if (!this.on) return; this.on = false; this.sleep(.13, 1050); }
  wake() { clearTimeout(this.z); clearTimeout(this.k); this.out.gain.setTargetAtTime(1, this.c.currentTime, .45); this.last = this.woke = this.c.currentTime; this.tick(); this.pump(); }
  sleep(tau, ms) { clearTimeout(this.k); clearTimeout(this.pt); this.pt = 0; clearTimeout(this.z); this.out.gain.setTargetAtTime(0, this.c.currentTime, tau); this.z = setTimeout(() => { if (!this.on || document.hidden) try { const p = this.c.suspend(); p && p.catch && p.catch(() => {}); } catch (e) { } }, ms); }
  build(c) {
    try { if (navigator.audioSession) navigator.audioSession.type = 'ambient'; } catch (e) { } // mixes with their own music, obeys the silent switch
    const g = this.bus = c.createGain(), k = this.lim = c.createDynamicsCompressor(), w = c.createWaveShaper(), o = this.out = c.createGain(), N = 2049, V = new Float32Array(N);
    k.threshold.value = -14; k.knee.value = 8; k.ratio.value = 10; k.attack.value = .004; k.release.value = .22;
    for (let i = 0; i < N; i++) { const x = (i / (N - 1) * 2 - 1) * TRIM, a = Math.abs(x); V[i] = Math.sign(x) * (a < .42 ? a : .42 + .24 * Math.tanh((a - .42) / .24)); } w.curve = V; // hard ceiling: nothing leaves above -4 dBFS
    o.gain.value = 0; g.gain.value = 1; g.connect(k); k.connect(w); w.connect(o); o.connect(c.destination); this.c = c;
    document.addEventListener('visibilitychange', () => { if (!this.on || this.going) return; if (document.hidden) this.sleep(.03, 200); else { this.nudge(); this.wake(); } });
    document.addEventListener('pointerdown', () => { if (this.on && !this.going && !document.hidden) this.nudge(); }, { passive: true }); // a phone call can leave audio asleep
  }
  nudge() { if (this.c.state !== 'running') try { const p = this.c.resume(); p && p.catch && p.catch(() => {}); } catch (e) { } }

  // ---------- the workshop: buffers are computed in slices of about 3 ms, 6 just after the start ----------
  ask(key, sec, make, fin) { if (this.B[key] === undefined) { this.B[key] = null; const y = new Float32Array(sec * SR | 0); y.round = !!LOOP[key]; this.Q.push({ key, y, make, fin }); if (!this.pt && this.on) this.pt = setTimeout(() => this.pump(), 20); } return this.B[key]; }
  pump() { this.pt = 0; const now = () => performance.now(), t0 = now(), new_ = this.c.currentTime < this.woke + 7, lim = new_ ? 6 : 3; while (this.Q.length && now() - t0 < lim) { const j = this.Q[0]; if (!j.it) j.it = j.make(j.y); const q = j.it.next(); if (q.done) { if (j.end) { this.Q.shift(); this.B[j.key] = q.value; } else { j.end = 1; j.it = j.fin(j.y); } } } if (this.Q.length && this.on) this.pt = setTimeout(() => this.pump(), new_ ? 16 : 30); }
  buf(ch) { const b = this.c.createBuffer(ch.length, ch[0].length, SR); ch.forEach((d, i) => b.getChannelData(i).set(d)); return b; }
  loop(n) { const [sec, off, make] = LOOP[n], self = this; return this.ask(n, sec, make, function* (y) { // even loudness, and the same loop shifted for the other ear
    const N = y.length, o = off * SR | 0, r = new Float32Array(N); let s = 0, m = 0, d = 0; for (let i = 0; i < N; i++) d += y[i]; d /= N; yield; for (let i = 0; i < N; i++) { const v = y[i] -= d; s += v * v; if (v > m) m = v; else if (-v > m) m = -v; } yield; const g = Math.min(.1 / Math.sqrt(s / N || 1), .9 / (m || 1)); for (let i = 0; i < N; i++) y[i] *= g; yield; r.set(y.subarray(o)); r.set(y.subarray(0, o), N - o); return self.buf([y, r]); }); }
  shot(n) { const [sec, wet, make] = SHOT[n], K = this.kept, self = this, have = K[n] = K[n] || [], max = n === 'bell' || n === 'cart' ? 2 : 5; const add = () => this.ask(n + have.length, sec + wet * .7, function* (y) { yield* make(y); yield* room(y, wet); }, function* (y) { const b = self.trimmed(y); have.push(b); return b; }); if (!have.length) { add(); return null; } if (have.length < max && rnd() < .5) add(); return any(have); }
  trimmed(y) { let m = 0, e = y.length; for (let i = 0; i < e; i++) { const v = Math.abs(y[i]); if (v > m) m = v; } while (e > 2000 && Math.abs(y[e - 1]) < m * .0015) e--; const f = Math.min(1100, e >> 2), z = y.slice(0, e), g = .9 / (m || 1); for (let i = 0; i < e; i++) z[i] *= g * Math.min(1, i / 20, (e - 1 - i) / f); return this.buf([z]); }

  // ---------- playing ----------
  P(p, v, tau) { const o = p.was; if (o !== undefined && Math.abs(v - o) < Math.abs(o) * .02 + 1e-5) return; p.was = v; p.setTargetAtTime(v, this.c.currentTime, tau || .5); }
  layer(n, src, v, type, f, q) { // one steady sound; built when first heard, taken down when long silent
    let l = this.L[n]; const c = this.c; if (!l) { if (v < .003) return; const b = this.loop(src); if (!b) return; l = this.L[n] = { g: c.createGain(), quiet: 0 }; l.g.gain.value = 0; l.s = c.createBufferSource(); l.s.buffer = b; l.s.loop = true; l.s.playbackRate.value = U(.97, 1.03); if (type) { l.f = c.createBiquadFilter(); l.f.type = type; l.f.Q.value = q; l.f.frequency.value = l.f.frequency.was = f; l.s.connect(l.f); l.f.connect(l.g); } else l.s.connect(l.g); l.g.connect(this.bus); l.s.start(0, rnd() * b.duration * .9); }
    if (v < .003) { v = 0; if (c.currentTime - (l.quiet = l.quiet || c.currentTime) > 5) { try { l.s.stop(); } catch (e) { } for (const x of [l.s, l.f, l.g]) x && x.disconnect(); delete this.L[n]; return; } } else l.quiet = 0;
    this.P(l.g.gain, v, .8); if (l.f && f) this.P(l.f.frequency, f, .7);
  }
  play(b, gain, when, rate, cut, pan) { const c = this.c, s = c.createBufferSource(), g = c.createGain(); let e = s; s.buffer = b; s.playbackRate.value = rate; g.gain.value = gain; const N = [s, g]; const add = x => { e.connect(x); e = x; N.push(x); }; if (cut) { const f = c.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = cut; f.Q.value = .5; add(f); } e.connect(g); e = g; if (c.createStereoPanner) { const p = c.createStereoPanner(); p.pan.value = pan; add(p); } e.connect(this.bus); this.busy++; s.onended = () => { this.busy--; for (const x of N) x.disconnect(); }; s.start(when); }
  far(n, d, gain, when, pan) { const b = this.shot(n); if (b) this.play(b, gain * (1 - .72 * d) * U(.75, 1.1), when, U(.95, 1.06), 7500 * Math.pow(1 - d, 1.4) + 1300, pan); return !!b; }
  step(kind, run) { if (!this.on || this.going || !this.out || this.c.state !== 'running') return; const t = this.c.currentTime; if (t - this.foot < .1) return; this.foot = t; const k = STEP[kind] ? kind : 'earth', n = 'step' + k, a = this.kept[n] = this.kept[n] || []; if (a.length < 6) { const y = new Float32Array(SR * .34 | 0); STEP[k](y); a.push(this.trimmed(y)); } this.side = -(this.side || 1); this.play(any(a), { earth: .1, stone: .1, wood: .11, grass: .075, snow: .1 }[k] * (run ? 1.45 : 1) * U(.8, 1.1), t, U(.92, 1.08) * (run ? 1.06 : 1), 0, this.side * .1); }
  bell() { if (!this.on || !this.out) return; if (!this.far('bell', .45, .2, this.c.currentTime + .02, .1)) setTimeout(() => this.on && this.far('bell', .45, .2, this.c.currentTime + .02, .1), 500); }

  // ---------- four or five times a second: listen to the place, and decide what is heard ----------
  tick() {
    clearTimeout(this.k); if (!this.on || document.hidden) return; this.k = setTimeout(() => this.tick(), 220);
    const c = this.c, now = c.currentTime, dt = cl(now - this.last, 0, .6), T = this.t, first = !this.s, s = this.s = this.s || {}; this.last = now;
    for (const k of ['wind', 'water', 'crowd', 'market', 'fire', 'trees']) { const v = cl(num(T[k], 0), 0, 1); s[k] = first ? v : s[k] + (v - s[k]) * (1 - Math.exp(-dt / .9)); }
    const h = ((num(T.hour, 12) % 24) + 24) % 24, w = s.wind, C = T.climate || 'med', y = num(T.era, 1000), G = this.g; if (this.ky !== y + T.region) { this.ky = y + T.region; this.k_ = since(y, T.region || ''); }
    const x = { ...s, h, cl: C, smith: cl(num(T.smith, 0), 0, 1), wild: !!T.wild, k: this.k_, day: span(h, 5.4, 7.2, 17.6, 19.4), dawn: span(h, 4.2, 5.3, 6.3, 7.8), dusk: span(h, 17.6, 18.6, 19.3, 20.2), night: h < 12 ? span(h, -1, 0, 3.8, 5) : span(h, 19.3, 21, 24, 25), work: span(h, 6.2, 8, 17, 19) };
    x.sea = T.sea === undefined ? (is(x, 'river savanna highland steppe') ? 0 : 1) : T.sea ? 1 : 0;
    if (now > G.at) { G.to = Math.pow(rnd(), 1.4); G.at = now + U(1.4, 5.5); } G.v += (G.to - G.v) * (1 - Math.exp(-dt / 1.3)); const gu = G.v, open = is(x, 'steppe desert ice') ? 1.35 : x.wild ? 1 : .8, W = (.17 + .83 * w) * (.4 + .85 * gu) * open;
    this.layer('low', 'air', .75 * W, 'lowpass', 210 + 260 * W, .4); this.layer('gust', 'air', .8 * W * (.25 + .75 * gu * (.3 + .7 * w)), 'bandpass', 380 + 560 * gu * (.4 + .6 * w), .8);
    this.layer('leaf', 'leaf', is(x, 'ice') ? 0 : .6 * s.trees * (.16 + .84 * w) * (.2 + 1.1 * gu));
    const near = s.water * s.water; this.layer('surf', 'surf', x.sea * (.05 * s.water + .6 * near) * (.7 + .3 * w), 'lowpass', 900 + 5200 * near, .4); this.layer('river', 'river', (1 - x.sea) * (.16 * s.water + .17 * near));
    this.layer('murmur', 'murmur', x.wild ? 0 : .55 * Math.pow(s.crowd, .85), 'lowpass', 750 + 1700 * s.crowd, .4);
    this.layer('fire', 'fire', .4 * Math.pow(s.fire, 1.5));
    const heat = is(x, 'med tropic savanna asia outback') + is(x, 'river highland') * .3, soft = 1 - .45 * s.crowd;
    this.layer('cicada', 'cicada', (.085 * heat * span(h, 10.2, 12.5, 17, 18.8) + (C === 'tropic' ? .19 : 0)) * (.25 + .75 * s.trees) * soft);
    this.layer('cricket', 'cricket', (is(x, 'ice') ? 0 : is(x, 'cold') ? .03 : is(x, 'desert') ? .05 : .09) * span(h < 12 ? h + 24 : h, 18.4, 20.5, 27.5, 29.4) * soft);
    this.layer('frog', 'frog', is(x, 'ice cold') ? 0 : (x.sea ? .2 : 1) * (is(x, 'tropic asia savanna river') ? 1.3 : 1) * (C === 'tropic' ? Math.max(.35, s.water) : s.water) * .4 * span(h < 12 ? h + 24 : h, 18.6, 20.5, 26.5, 29));
    for (const n in EV) { const [g, a, b, rate, rep] = EV[n], r = +rate(x) || 0; if (r > .7 && !(this.kept[n] || []).length && this.Q.length < 2) this.shot(n); if (r <= 0 || rnd() > 1 - Math.exp(-r * dt / 60)) continue; if (this.busy > 8) break; const d = U(a, b), p = U(-.85, .85), t = now + U(.02, .2), hear = this.far(n, d, g, t, p), L = this.later; if (rep) { if (!L.some(q => q[1] === n)) for (let i = hear ? 1 : 0, k = UI(rep[0], rep[1]); i < k; i++) L.push([t + 1 + i * rep[2], n, d, g, p]); } else if (!hear && L.length < 12) L.push([t + 1.5, n, d, g, p]); }
    for (let i = this.later.length; i--;) if (this.later[i][0] < now + .5) { const [t, n, d, g, p] = this.later.splice(i, 1)[0]; if (t > now - 1) this.far(n, d, g, Math.max(t, now + .02), p); }
  }
};
const TRIM = .7;
TM.Sound.parts = { SHOT, STEP, LOOP, room, SR }; // for tests
}
