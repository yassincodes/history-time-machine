// Measures every landmark as the 3D really draws it: node carthage/tools/measure.js
// Writes data/measured.json: for each landmark of each scene and each span of years, the ground height above the sea
// and the drawn size: across (along the front), deep (front to back), tall (from that ground to the highest point).
// Playwright must be reachable: NODE_PATH=/opt/node22/lib/node_modules
const http = require('http'), fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const S = path.join(__dirname, '../../site'), O = path.join(__dirname, '../data/measured.json');
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(S, decodeURIComponent(q.url.split('?')[0])); if (q.url === '/m') { r.setHeader('content-type', 'text/html'); const L = [...fs.readFileSync(S + '/index.html', 'utf8').matchAll(/<script src="([^"]+)"/g)].map(m => m[1]).filter(f => !/app|sound|talk|guide|earth|hist/.test(f)); return r.end('<!doctype html><meta charset=utf-8><canvas id=c></canvas>' + L.map(f => `<script src="${f}"></script>`).join('')); } fs.readFile(f, (e, d) => { r.statusCode = e ? 404 : 200; r.end(d); }); }).listen(0);
  const b = await chromium.launch(), out = {};
  await Promise.all(['carthage', 'carthage2', 'carthage3'].map(async id => {
    const p = await b.newPage(); p.on('pageerror', e => { console.log('ERR', e.message); process.exitCode = 1; }); await p.goto(`http://localhost:${srv.address().port}/m`);
    const S0 = JSON.parse(fs.readFileSync(`${S}/cities/${id}.json`)), Y = [...new Set(S0.landmarks.flatMap(m => [m.from ?? S0.years[0], ...(m.states || []).map(s => s.from)]))].filter(y => y >= S0.years[0] && y <= S0.years[1]).sort((a, b) => a - b);
    out[id] = {};
    for (const y of Y) {
      const R = await p.evaluate(async ([id, y]) => {
        const doc = await TM.loadCity(id); if (!window.view) { const r = new THREE.WebGLRenderer({ canvas: document.getElementById('c') }); window.view = new TM.View(r, { level: 0 }); view.size(64, 64, 1); }
        TM.World.prototype.bakeG = function* () {}; view.begin(TM.cityAt(doc, y)); while (!(view.world && view.world.fixed) && !view.step()) await 0; const W = view.world;
        return W.marks.map(m => { const g = m.y !== undefined ? m.y : W.height(m.x, m.z), B = new TM.Builder(W); let a = [1e9, 1e9, 1e9], z = [-1e9, -1e9, -1e9]; B.at(0, 0, 0, 0, b => TM.models[m.model].build(b, m, W)); for (const k in B.g) { const P = B.g[k].p; for (let i = 0; i < P.length; i++) { const j = i % 3; if (P[i] < a[j]) a[j] = P[i]; if (P[i] > z[j]) z[j] = P[i]; } } const f = v => Math.round(v * 10) / 10; return [[m.model, m.x, m.z, ...(m.r ? [m.r] : [])].join('|'), z[0] < a[0] ? [f(g)] : [f(g), f(z[0] - a[0]), f(z[2] - a[2]), f(z[1])]]; });
      }, [id, y]);
      for (const [k, v] of R) { const L = out[id][k] = out[id][k] || []; if (!L.length || JSON.stringify(L[L.length - 1].slice(1)) !== JSON.stringify(v)) L.push([y, ...v]); }
      process.stdout.write(id + ' ' + y + '  \r');
    }
    await p.close(); console.log(id, Object.keys(out[id]).length, 'landmarks,', Y.length, 'years');
  }));
  if (process.exitCode) process.exit(); fs.writeFileSync(O, '{\n' + Object.entries(out).sort().map(([c, o]) => `"${c}": {\n` + Object.entries(o).map(([k, v]) => JSON.stringify(k) + ': ' + JSON.stringify(v)).join(',\n') + '}').join(',\n') + '}\n'); await b.close(); srv.close();
})().catch(e => { console.log(e); process.exit(1); });
