#!/usr/bin/env python3
"""Makes the page that joins Carthage and Petra: python3 tools/page.py <empty folder> [<city folder> ...].
Each city folder brings one more finished city, and with one the page is the trial copy of the Time Machine. It holds:
  city.json    {"id", "row": as in TM.DOCS, "trips": [[place, year], ...], "stops": [[year, text], ...], "document": title}
  scene.json   the city file    scene.js   its models    document.html   its document    data/   files that the document links to
It is the whole site plus the two documents as pages. It is not the live Time Machine page and never replaces it."""
import html, json, base64, os, re, shutil, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); O = sys.argv[1]
if os.path.exists(O) and os.listdir(O): raise SystemExit(O + ' is not empty')
shutil.copytree(R + '/site', O, dirs_exist_ok=True, ignore=shutil.ignore_patterns('atlas', 'agent.html', '*.dem'))
subprocess.run([sys.executable, R + '/atlas/tools/pack.py', O], check=True)
rd = lambda p: open(p, encoding='utf8').read()
def wr(p, s): open(os.path.join(O, p), 'w', encoding='utf8').write(s)
def once(s, a, b): assert s.count(a) == 1, (a, s.count(a)); return s.replace(a, b)
# the ground heights travel inside the city file: a page serves only common kinds of files
for f in os.listdir(O + '/cities'):
    d = json.loads(rd(f'{O}/cities/{f}'))
    if 'dem' in d: d['dem']['b64'] = base64.b64encode(open(f"{R}/site/cities/{d['dem'].pop('file')}", 'rb').read()).decode(); wr('cities/' + f, json.dumps(d, ensure_ascii=False, separators=(',', ':')))
# the documents
P = rd(R + '/petra/PETRA.html'); BACK = '<p><a href="index.html">Back to the city</a></p>'
wr('petra-document.html', once(P, '<h1>Petra: the document</h1>', BACK + '<h1>Petra: the document</h1>'))
css = P[P.index('<style>'):P.index('</style>') + 8].replace('</style>', 'ul{padding-left:1.2rem}li{margin:.4rem 0;overflow-wrap:anywhere}blockquote{margin:1rem 0;padding:.2rem 1rem;border:1px solid var(--r)}summary{cursor:pointer;padding:.5rem 0;font-size:1.15rem}q{quotes:none;color:var(--m);font-size:.9rem}nav a{display:inline-block;padding:.5rem .8rem .5rem 0}</style>')
def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)', lambda m: f'<a href="{m[2].replace(chr(34), "%22")}">{m[1]}</a>' if m[2].startswith('http') else m[1], t)
    return re.sub(r'(?<![\w*])\*([^*]+)\*(?![\w*])', r'<em>\1</em>', re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t))
def page(md):
    out, li = [], 0
    def close():
        nonlocal li
        if li: out.append('</li></ul>'); li = 0
    for l in md.split('\n'):
        s = l.strip()
        if not s: continue
        if s.startswith('- ') and not l.startswith('  '): out.append('</li>' if li else '<ul>'); li = 1; out.append('<li>' + inline(s[2:]))
        elif li and l.startswith('  '): out.append('<br><q>' + inline(re.sub(r'^- ', '', s)) + '</q>')
        else:
            close()
            if s.startswith('# '): pass
            elif s.startswith('## '):
                if '<details' in ''.join(out[-400:]) or any(x.startswith('<details') for x in out): out.append('</details>')
                out.append(f'<details id="{s[3:].split(" ")[0]}"><summary>{inline(s[3:])}</summary>')
            elif s.startswith('>'): continue
            else: out.append('<p>' + inline(s) + '</p>')
    close(); return '\n'.join(out) + ('</details>' if any(x.startswith('<details') for x in out) else '')
G = []
for g in sys.argv[2:]:
    c = json.loads(rd(g + '/city.json')); i = c['id']; assert re.fullmatch('[a-z0-9]+', i); d = json.loads(rd(g + '/scene.json')); assert d['id'] == i; d['stops'] = c.get('stops', [])
    wr(f'cities/{i}.json', json.dumps(d, ensure_ascii=False, separators=(',', ':'))); shutil.copy(g + '/scene.js', f'{O}/lm/{i}.js')
    t = rd(g + '/document.html'); a = t.index('<body'); a = t.index('>', a) + 1; wr(f'{i}-document.html', t[:a] + '<p style="margin:0;padding:12px 16px"><a href="index.html">Back to the city</a></p>' + t[a:])
    for x in os.listdir(g + '/data') if os.path.isdir(g + '/data') else []: assert not os.path.exists(f'{O}/{x}'), x; shutil.copy(f'{g}/data/{x}', f'{O}/{x}')
    G.append(c)
L = [('punic', 'Punic'), ('roman', 'Roman'), ('christian', 'Christian, Vandal and Byzantine'), ('islamic', 'Islamic, to 1881'), ('modern', 'Modern')]
body = ''.join(f'<h2 id="{k}">{t}</h2>' + page(rd(f'{R}/carthage/doc/{k}.md')) for k, t in L)
n = len(json.loads(rd(R + '/carthage/carthage.json'))['landmarks']); assert body.count('<details') == n, (body.count('<details'), n)
wr('carthage-document.html', '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Carthage: the document</title>' + css + f'</head><body>{BACK}<h1>Carthage: the document</h1><p>{n} landmarks. This document is the standard: a fact changes here first, with its source, and only then in the 3D.</p><nav>' + ' '.join(f'<a href="#{k}">{t}</a>' for k, t in L) + '</nav>' + body + '</body></html>')
h = rd(O + '/index.html')
NAME = 'Time Machine trial' if G else 'Carthage and Petra'
h = once(h, '<title>Time Machine</title>', f'<title>{NAME}</title>\n<meta name="claude:search" content="A walk in 3D through ancient cities, first of all Carthage and Petra. Pick a place and a year, press Go, and walk its streets by thumb or keyboard. Both cities run from their beginning to 2026, and their documents with sources can be read here.">')
h = once(h, '<script src="app.js"></script>', "<script>TM.TRIPS = [['Carthage', -200], ['Carthage', 250], ['Carthage', 2026], ['Petra', 50], ['Petra', 2026], ['Little Petra', 50], ['Mount Aaron', 50], ['Wadi Musa', 2026]]; TM.DOCPAGES = [['Carthage: the document', 'carthage-document.html'], ['Petra: the document', 'petra-document.html']];</script>\n<script src=\"app.js\"></script>")
if G:
    J = lambda v: json.dumps(v, ensure_ascii=False).replace('<', '\\u003c')
    h = once(h, '<script src="city.js"></script>', '<script src="city.js"></script>\n<script>' + ' '.join(f"TM.addDoc({J(c['id'])}, {J(c['row'])});" for c in G) + '</script>')
    h = once(h, 'TM.TRIPS = [', 'TM.TRIPS = [' + ''.join(J(t) + ', ' for c in G for t in c['trips']))
    h = once(h, "'petra-document.html']]", "'petra-document.html']" + ''.join(', ' + J([c['document'], c['id'] + '-document.html']) for c in G) + ']')
    h = once(h, 'first of all Carthage and Petra.', 'first of all Carthage, Petra and ' + ' and '.join(c['row'][0] for c in G) + '.')
    h = once(h, 'Both cities run', 'They run')
wr('index.html', h)
N = [os.path.join(a, f) for a, _, F in os.walk(O) for f in F]; print(len(N), 'files', sum(map(os.path.getsize, N)) // 1024, 'KB')
