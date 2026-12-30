// city.js — documented cities that change with the years. A city file lists things with from/to years; cityAt() gives the city as it stood in one year.
{
const TM = window.TM;
// every city that has its own file: row name in places.js, first and last year of the file, and what is real in it ('doc' also the street plan, 'marks' landmarks and main lines)
TM.DOCS = {
  giza: ['Giza', -2700, 1900, 'marks'],
  babylon: ['Babylon', -1800, 200, 'marks'],
  athens: ['Athens', -700, 1900, 'marks'],
  rome: ['Rome', -500, 1900, 'marks'],
  baghdad: ['Baghdad', 762, 1900, 'marks'],
  kairouan: ['Kairouan', 670, 1900, 'marks'],
  cordoba: ['Cordoba', -150, 1900, 'marks'],
  cairo: ['Cairo', 641, 1900, 'marks'],
  istanbul: ['Constantinople', -650, 1900, 'marks'],
  beijing: ['Beijing', 938, 1900, 'marks'],
  angkor: ['Angkor', 800, 1900, 'marks'],
  agra: ['Agra', 1475, 1900, 'marks'],
  kyoto: ['Kyoto', 794, 1900, 'doc'],
  paris: ['Paris', -100, 1900, 'marks'],
  london: ['London', 47, 1900, 'marks'],
  venice: ['Venice', 700, 1900, 'marks'],
  tikal: ['Tikal', -400, 1900, 'marks'],
  machupicchu: ['Machu Picchu', 1400, 1900, 'marks'],
  carthage: ['Carthage', -814, -30, 'marks'],
  tenochtitlan: ['Tenochtitlan', 1487, 1521, 'doc'],
  carthage2: ['Carthage', -29, 900, 'marks'],
  carthage3: ['Carthage', 901, 2026, 'marks'],
  tunis: ['Tunis', 698, 1900, 'marks'],
  alexandria: ['Alexandria', -331, 1900, 'marks'],
  damascus: ['Damascus', -300, 1900, 'marks'],
  granada: ['Granada', 1013, 1900, 'marks'],
  petra: ['Petra', -7000, 2026, 'marks'],
  littlepetra: ['Little Petra', -7000, 2026, 'marks', 'petra'], // the fifth entry names the model file when it is not the city's own
  aaron: ['Mount Aaron', -7000, 2026, 'marks', 'petra'],
  wadimusa: ['Wadi Musa', -7000, 2026, 'marks', 'petra'],
  isfahan: ['Isfahan', 770, 1900, 'marks'],
  timbuktu: ['Timbuktu', 1100, 1900, 'marks'],
  newyork: ['New York', 1500, 1900, 'marks'],
  moscow: ['Moscow', 1147, 1900, 'marks'],
  teotihuacan: ['Teotihuacan', -150, 1900, 'marks'],
  delhi: ['Delhi', 1050, 1900, 'marks'],
};
const link = id => { const k = (TM.known || []).find(k => k.n === TM.DOCS[id][0]); if (k) { const D = k.o.docs = k.o.docs || []; if (!D.includes(id)) D.push(id); k.o.doc = D[0]; } };
for (const id in TM.DOCS) link(id);
// a city that comes in a folder of its own (tools/page.py): it joins the list like the others, or takes the place of the scene with the same id
TM.addDoc = (id, row) => { TM.DOCS[id] = row; link(id); };
// a place may have several files, each for its own years: point the row at the one for this year
TM.docOf = (v, y) => { const o = v && v.o; if (!o || !o.docs) return null; const id = o.docs.find(i => y >= TM.DOCS[i][1] && y <= TM.DOCS[i][2]); if (id) o.doc = id; return id || null; };
// the last year of a place: 1900, or later where a file goes on to today
TM.maxOf = v => Math.max(TM.MAX, ...((v && v.o && v.o.docs) || []).map(i => TM.DOCS[i][2]));
TM.isDoc = n => { const k = (TM.known || []).find(k => k.n === n); return !!(k && k.o.doc); };
TM.docs = {}; const wait = {};
// the city's own files, fetched when someone travels there
TM.loadCity = id => wait[id] || (wait[id] = Promise.all([fetch(`cities/${id}.json`).then(r => { if (!r.ok) throw Error(id); return r.json(); }), id === 'tenochtitlan' ? 0 : TM.script(`lm/${(TM.DOCS[id] || [])[4] || id}.js`)]).then(async ([d]) => { if (d.dem) d.dem.data = d.dem.b64 ? new Int16Array(Uint8Array.from(atob(d.dem.b64), c => c.charCodeAt(0)).buffer) : new Int16Array(await (await fetch('cities/' + d.dem.file)).arrayBuffer()); for (const f of d.lm || []) await TM.script(`lm/${f}.js`); return TM.docs[id] = d; }).catch(e => { delete wait[id]; throw e; }));
TM.script = u => new Promise((ok, no) => { const s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = () => no(Error(u)); document.head.append(s); });
const inY = (o, y) => (o.from === undefined || y >= o.from) && (o.to === undefined || y < o.to);
TM.cityAt = (doc, year) => {
  const { dem, ...rest } = doc, S = JSON.parse(JSON.stringify(rest)); if (dem) S.dem = dem; S.year = year; S.doc = 1; if (S.lat === undefined) { const k = (TM.known || []).find(k => (k.o.docs || []).includes(doc.id)); if (k) S.lat = k.la; } const e = (S.eras || []).find(e => inY(e, year)); if (e) { const { from, to, ...x } = e; Object.assign(S, x); }
  for (const k of ['hills', 'water', 'streets', 'plazas', 'districts', 'walls', 'landmarks', 'notes', 'boats', 'fields', 'treeRows', 'horizon', 'far']) if (Array.isArray(S[k])) S[k] = S[k].filter(o => inY(o, year));
  if (S.houses) S.houses = S.houses.filter(h => year >= h[5]);
  for (const w of S.walls || []) if (w.gates) w.gates = w.gates.filter(o => inY(o, year));
  S.landmarks = (S.landmarks || []).map(m => { const s = (m.states || []).find(s => inY(s, year)); if (!s) return { ...m, state: 'whole', p: 1, year }; const { from, to, ...x } = s; return { ...m, state: 'whole', ...x, p: s.state === 'build' ? TM.clamp((year - from) / Math.max(1, to - from), .05, .95) : 1, year }; }).filter(m => m.state !== 'gone');
  if (S.spawns) { const s = S.spawns.find(s => inY(s, year)); if (s) S.spawn = s; }
  return S;
};
TM.inYears = inY;
}
