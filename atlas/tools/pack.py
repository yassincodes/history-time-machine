#!/usr/bin/env python3
"""Makes the text ready for the published site: pack.py <folder>. The cities go into 12 files, so a new version is a few files and not hundreds.
Writes atlas/0.json to 11.json, atlas/index.json (each city says its file in "p"), atlas/power.json, and agent.html that reads them."""
import json, os, shutil, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'site'); O = sys.argv[1]; N = 12; os.makedirs(O + '/atlas', exist_ok=True)
J = lambda f: json.load(open(os.path.join(R, 'atlas', f), encoding='utf8'))
def put(f, o): json.dump(o, open(os.path.join(O, 'atlas', f), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
x = J('index.json'); out = [{} for _ in range(N)]
for n, c in enumerate(sorted(x['cities'], key=lambda c: c['id'])): c['p'] = n % N; out[n % N][c['id']] = J(c['id'] + '.json')
for n, o in enumerate(out): put(f'{n}.json', o)
put('index.json', x); shutil.copy(os.path.join(R, 'atlas/power.json'), O + '/atlas/')
h = open(R + '/agent.html', encoding='utf8').read(); a = "file=i=>files[i]??=get(`atlas/${i}.json`).catch(e=>{delete files[i];throw e})"; assert h.count(a) == 1
open(O + '/agent.html', 'w', encoding='utf8').write(h.replace(a, "file=i=>{const p=list.find(c=>c.id===i).p;return(files[p]??=get(`atlas/${p}.json`).catch(e=>{delete files[p];throw e})).then(x=>x[i])}"))
print(x['done'], 'cities', sum(os.path.getsize(os.path.join(a, f)) for a, _, F in os.walk(O) for f in F) // 1024, 'KB')
