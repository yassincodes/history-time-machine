// guide.js — the travel guide card: who ruled, how many lived there, which state, what was going on.
// Region facts come from data/guide.json (one light file), city facts from guide/<id>.json, fetched only for the city visited.
{
const TM = window.TM, U = TM.guide = { ready: false, cities: {} }, NO = 'Unknown'; let R = null, base = '';
const inY = (o, y, f = 'from', t = 'to') => (o[f] === undefined || o[f] === null || y >= o[f]) && (o[t] === undefined || o[t] === null || y < o[t]);
U.load = (b = '') => { base = b; return U.p || (U.p = fetch(b + 'data/guide.json').then(r => { if (!r.ok) throw Error('guide'); return r.json(); }).then(j => { R = U.data = j; U.ready = true; return U; })); };
// city id for a place: a documented city, or a row that names its guide
const idOf = v => { if (!R) return null; const c = v.o && (v.o.doc || v.o.guide); if (c && R.cities.includes(c)) return c; const k = String(v.n).toLowerCase().replace(/[^a-z]/g, ''); if (R.cities.includes(k)) return k; const al = { constantinople: 'istanbul', machupicchu: 'machu_picchu', angkorthom: 'angkor' }[k]; if (al && R.cities.includes(al)) return al; for (const id of R.cities) { const g = U.cities[id]; if (g && Math.hypot(g.lat - v.la, g.lon - v.lo) < .15) return id; } return null; };
U.idOf = idOf;
// rulers of the states that ever held this place: one small file per region, fetched once and filled into the realms
const parts = {};
U.rulers = v => { if (!R || !R.split) return Promise.resolve(); const need = new Set(); for (const r of R.realms) if (r.k && !r.r && r.a.some(([cc, box]) => cc.includes(v.c) && inBox(box, v.la, v.lo))) need.add(r.k);
  return Promise.all([...need].map(k => parts[k] || (parts[k] = fetch(base + 'data/rulers_' + k + '.json').then(r => { if (!r.ok) throw Error('rulers'); return r.json(); }).then(j => { for (const i in j) R.realms[i].r = j[i]; }).catch(() => { delete parts[k]; })))); };
U.city = v => (U.p || Promise.resolve()).catch(() => { }).then(() => Promise.all([cityFile(v), U.rulers(v)])).then(a => a[0]);
const cityFile = v => { const id = idOf(v); if (!id) return Promise.resolve(null); if (U.cities[id]) return Promise.resolve(U.cities[id]); return fetch(base + 'guide/' + id + '.json').then(r => r.ok ? r.json() : null).then(j => { if (j) U.cities[id] = j; return j; }).catch(() => null); };
const S = a => a && { t: a[0], u: a[1] }, uniq = L => { const s = new Set(); return L.filter(x => x && x.t && !s.has(x.t + x.u) && s.add(x.t + x.u)); };
const inBox = (b, la, lo) => !b || (la >= Math.min(b[0], b[2]) && la <= Math.max(b[0], b[2]) && (b[1] <= b[3] ? lo >= b[1] && lo <= b[3] : lo >= b[1] || lo <= b[3]));
// states that held this point in this year: the smallest, best bounded claim first
const realmsAt = (v, y) => { if (!R) return []; const out = []; for (const r of R.realms) { if (!(y >= r.f && (r.t === null || r.t === undefined || y < r.t))) continue; let best = -9; for (const [cc, box, f, t] of r.a) if (cc.includes(v.c) && inBox(box, v.la, v.lo) && (f === null || f === undefined || y >= f) && (t === null || t === undefined || y < t)) best = Math.max(best, (box ? 3 + .6 / (1 + Math.abs((box[2] - box[0]) * (box[3] - box[1])) / 20) : 1) + 1 / (1 + cc.length) - (r.l ? .4 : 0) - (r.z ? 3 : 0) + (r.r || r.k ? .3 : 0)); if (best > -9) out.push([best - ((r.t === null || r.t === undefined ? 1900 : r.t) - r.f) / 1e4, r]); } return out.sort((a, b) => b[0] - a[0]).map(x => x[1]); };
U.realmsAt = realmsAt;
const round = n => n >= 1e5 ? Math.round(n / 1e4) * 1e4 : n >= 1e4 ? Math.round(n / 1e3) * 1e3 : Math.round(n / 100) * 100;
const popOf = (v, y, g) => { // only between two dated estimates, or close to one
  let P = g && (g.pop || []).map(p => ({ y: p.year, lo: p.lo, hi: p.hi, s: [S(g.src[p.s])], own: 1 })) || []; let gap = 150; const near = P.some(p => Math.abs(p.y - y) <= 150);
  if (!near && TM.hist && TM.hist.ready) { const i = TM.hist.index(v); if (i >= 0) P = TM.hist.rec(i).pop.map(p => ({ y: p.y, lo: p.lo, hi: p.hi, s: p.s.map(TM.hist.source) })); gap = 150; }
  P.sort((a, b) => a.y - b.y); let a = null, b = null; for (const p of P) { if (p.y <= y) a = p; else { b = p; break; } }
  if (a && b && b.y - a.y <= gap) { const t = (y - a.y) / (b.y - a.y), m = (p, q) => Math.exp(Math.log(Math.max(1, p)) * (1 - t) + Math.log(Math.max(1, q)) * t); return { lo: round(m(a.lo, b.lo)), hi: round(m(a.hi, b.hi)), year: a.y === y ? y : null, from: a.y, to: b.y, src: uniq(a.y === y ? a.s : [...a.s, ...b.s]) }; }
  const c = !a ? b : !b ? a : y - a.y <= b.y - y ? a : b; return c && Math.abs(c.y - y) <= 50 ? { lo: round(c.lo), hi: round(c.hi), year: c.y, from: c.y, to: c.y, src: uniq(c.s) } : null; };
const KEYS = [['lang', 'Language'], ['rel', 'Religion'], ['money', 'Money'], ['food', 'Food'], ['work', 'Work']];

// everything we can say; scope: city | state | people. Missing facts stay null and are shown as unknown.
TM.guideAt = (v, y) => {
  const id = idOf(v), g = id && U.cities[id] || null, RR = realmsAt(v, y), r = RR.find(x => !x.z) || null, ppl = RR.find(x => x.z) || null, q = k => R && R.src[k] && S(R.src[k]); const o = { place: v, year: y, own: !!g, name: TM.nameAt ? TM.nameAt(v, y) : null, state: null, ruler: null, local: null, pop: null, life: [], events: [] };
  const st = g && (g.states || []).find(s => inY(s, y)); if (st) o.state = { text: st.name, src: S(g.src[st.s]), scope: 'city' }; else if (r) o.state = { text: r.n, src: q(r.s), scope: 'state', loose: !!r.l }; else if (ppl) o.state = { text: ppl.n, src: q(ppl.s), scope: 'people', loose: true };
  const pick = L => { const c = (L || []).filter(s => inY(s, y)); if (c.length) return c[0]; return (L || []).find(s => s.from === y || s.to === y) || null; }; // a reign of less than a year still counts in its year
  const kr = g && pick(g.rulers); if (kr) o.ruler = { text: kr.name, title: kr.title || '', from: kr.from, to: kr.to, note: kr.note || '', src: S(g.src[kr.s]), scope: 'city' }; else if (r && (!st || same(st.name, r.n)) && r.r) { const k = r.r.find(a => y >= a[0] && y < a[1]) || r.r.find(a => y === a[0] || y === a[1]); if (k) o.ruler = { text: k[2], title: k[3] || '', from: k[0], to: k[1], src: q(r.q !== undefined && r.q !== null ? r.q : r.s), scope: 'state' }; }
  const lc = g && pick(g.local); if (lc) o.local = { text: lc.name, title: lc.title || '', from: lc.from, to: lc.to, src: S(g.src[lc.s]) };
  o.pop = popOf(v, y, g); const lg = g && (g.life || []).find(s => inY(s, y)) || {}, lr = r && (r.i || []).find(s => inY(s, y)) || ppl && (ppl.i || []).find(s => inY(s, y)) || {};
  for (const [k, t] of KEYS) { if (lg[k]) o.life.push({ k, label: t, text: lg[k], src: S(g.src[lg.s]), scope: 'city' }); else if (lr[k]) o.life.push({ k, label: t, text: lr[k], src: q(lr.s), scope: r && lr !== undefined && (r.i || []).includes(lr) ? 'state' : 'people', of: r && (r.i || []).includes(lr) ? r.n : ppl && ppl.n }); }
  const E = []; if (g) for (const e of g.events || []) E.push({ year: e.year, text: e.text, approx: !!e.approx, src: S(g.src[e.s]), scope: 'city', d: Math.abs(e.year - y) }); if (R) for (const [f, t, cc, text, s] of R.events) if (!cc || cc.includes(v.c)) { const d = y < f ? f - y : t !== null && t !== undefined && y <= t ? 0 : t ? y - t : y - f; if (d <= 60) E.push({ year: f, to: t, text, src: q(s), scope: 'state', d: d + 12 }); }
  const lim = y < -1500 ? 400 : y < 500 ? 150 : 80; o.events = E.filter(e => e.d <= lim).sort((a, b) => a.d - b.d).slice(0, 8).sort((a, b) => a.year - b.year); if (g && !o.events.length) { const e = E.sort((a, b) => a.d - b.d)[0]; if (e) o.events = [e]; }
  o.any = !!(o.state || o.ruler || o.pop || o.life.length || o.events.length); o.sources = uniq([o.name && o.name.source, o.state && o.state.src, o.ruler && o.ruler.src, o.local && o.local.src, ...(o.pop ? o.pop.src : []), ...o.life.map(l => l.src), ...o.events.map(e => e.src)]); return o; };
const same = (a, b) => { const n = s => TM.norm ? TM.norm(s) : s; return n(a).includes(n(b)) || n(b).includes(n(a)); };

// ---- words -----
const num = n => n.toLocaleString('en-US'), Y = y => TM.yearText(y), span = (a, b) => b === null || b === undefined ? 'from ' + Y(a) : a < 0 === b < 0 ? `${Math.abs(a)} to ${b < 0 ? Y(b) : Math.abs(b)}` : `${Y(a)} to ${Y(b)}`;
U.popText = p => !p ? NO : p.lo === p.hi ? `about ${num(p.lo)} people` : `between ${num(p.lo)} and ${num(p.hi)} people`;
const el = (t, x, c) => { const e = document.createElement(t); if (x !== undefined && x !== null) e.textContent = x; if (c) e.className = c; return e; };
const row = (k, v, sub) => { const d = el('div', null, 'g-row'); d.append(el('dt', k)); const x = el('dd', v || NO); if (!v) x.className = 'g-no'; if (sub) x.append(el('small', sub)); d.append(x); return d; };
// the card's inside, ready to hand to card(...). o.landmarks: [{name, go}] ; o.more: start unfolded
U.card = (v, y, o = {}) => {
  const G = TM.guideAt(v, y), box = el('div', null, 'guide'), nm = G.name, top = el('dl', null, 'g-top'), from = x => x && x.scope !== 'city' ? (x.scope === 'people' ? 'about the people of the region' : 'about the state, not this city') : '';
  top.append(row('State', G.state && G.state.text, G.state && (G.state.scope === 'people' ? 'No state known here in this year' : G.state.loose ? 'Borders are approximate' : '')));
  top.append(row('Ruler', G.ruler && [G.ruler.title, G.ruler.text].filter(Boolean).join(' '), G.ruler && span(G.ruler.from, G.ruler.to) + (G.ruler.note ? ', ' + G.ruler.note : '')));
  if (G.local) top.append(row('City governor', [G.local.title, G.local.text].filter(Boolean).join(' '), span(G.local.from, G.local.to)));
  top.append(row('Population', G.pop && U.popText(G.pop), G.pop && (G.pop.year === y ? 'Estimate' : G.pop.year !== null ? `Estimate for ${Y(G.pop.year)}` : 'Estimate')));
  box.append(top);
  const L = (o.landmarks || []).slice(0, 5); if (L.length) { box.append(el('h3', 'Don\'t miss')); const u = el('div', null, 'g-see'); for (const l of L) { const b = el('button', l.name); b.type = 'button'; b.onclick = l.go; u.append(b); } box.append(u); }
  const near = G.events.slice().sort((a, b) => a.d - b.d)[0]; const ev = e => { const li = el('li'); li.append(el('b', (e.approx ? 'about ' : '') + (e.to && e.to !== e.year ? span(e.year, e.to) : Y(e.year)) + ': '), e.text); if (e.scope !== 'city') li.append(el('small', ' in the region')); return li; };
  if (near) { box.append(el('h3', 'What is going on')); const u = el('ul'); u.append(ev(near)); box.append(u); }
  const more = el('div', null, 'g-more'), btn = el('button', o.more ? 'Less' : 'More and sources', 'g-btn'); btn.type = 'button'; btn.setAttribute('aria-expanded', !!o.more); more.hidden = !o.more; btn.onclick = () => { more.hidden = !more.hidden; btn.setAttribute('aria-expanded', !more.hidden); btn.textContent = more.hidden ? 'More and sources' : 'Less'; };
  const D = el('dl'); if (nm) D.append(row('Name then', nm.text, nm.modern ? 'Today\'s name. We have no dated name for this year' : [[...nm.la.split('/').slice(1).map(x => x.trim()), nm.native].filter(Boolean).join(', '), nm.approx ? 'Dates are approximate' : ''].filter(Boolean).join('. '))); for (const [k, t] of KEYS) { const l = G.life.find(l => l.k === k); D.append(row(t, l && l.text, l && from(l))); } more.append(el('h3', 'Life here'), D);
  const rest = G.events.filter(e => e !== near); if (rest.length) { const u = el('ul'); rest.forEach(e => u.append(ev(e))); more.append(el('h3', 'Around this year'), u); }
  const N = TM.hist && TM.hist.ready ? TM.hist.names(v) : []; if (N.length > 1) { const u = el('ul'); for (const n of N) { const li = el('li', n.text + ' '); li.append(el('small', `${n.ap ? 'about ' : ''}${n.t === null ? 'from ' + Y(n.f) : span(n.f, n.t)}`)); u.append(li); } more.append(el('h3', 'Names through time'), u); }
  if (G.sources.length) { const u = el('ul', null, 'g-src'); for (const s of G.sources) { const li = el('li'); if (s.u) { const a = el('a', s.t); a.href = s.u; a.target = '_blank'; a.rel = 'noopener'; a.dir = 'auto'; li.append(a); } else li.textContent = s.t; u.append(li); } more.append(el('h3', 'Sources'), u); } more.append(el('p', 'Old numbers are estimates and differ between sources. Where we have no source, we write Unknown.', 'sure')); box.append(btn, more); return box; };
U.css = `.guide dl{margin:0}.g-row{display:grid;grid-template-columns:96px 1fr;gap:10px;padding:6px 0;border-bottom:1px solid #0a2f2e1f}.g-row dt{color:#47625f}.g-row dd{margin:0;font-weight:600}.g-row small{display:block;font-weight:400;font-size:14px;color:#47625f}.g-row .g-no{font-weight:400;color:#6b807d}.g-see{display:flex;flex-wrap:wrap;gap:8px;margin:4px 0 8px}.g-see button{min-height:44px;padding:0 16px;border-radius:22px;background:var(--tile);color:#fff;font-weight:600}.g-btn{min-height:44px;padding:0;font-weight:600;text-decoration:underline;text-underline-offset:4px;color:#07605e}.g-top .g-row:last-child{border:0}.guide ul{margin:0;padding-inline-start:18px}.guide ul small{color:#47625f}.g-src a{overflow-wrap:anywhere}`;
}
