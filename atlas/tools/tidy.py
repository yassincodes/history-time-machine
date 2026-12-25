#!/usr/bin/env python3
"""Looks for each event's year on its page.   tidy.py <id> ...   (RESIM_CACHE as for source.py; --write to save)
Year on another source of the same city that tells the same thing: the source is corrected. Nowhere, and the text does not say it is approximate: "about" goes in front
when the page gives only the century, and what is left is printed for a reader."""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import source as s
ROUGH = re.compile(r'\babout\b|century|centuries|\bearly\b|\blate\b|around|millennium|\d0s|by this', re.I); P = s.files()
def run(i, write):
    f = os.path.join(s.SELF, i + '.json'); o = json.load(open(f, encoding='utf8')); K = {}; moved = rough = 0; left = []
    for k, v in o['sources'].items():
        r = s.raw(urllib.parse.unquote(v['url'].split('/wiki/')[-1]), P) if '/wiki/' in v['url'] else None
        K[k] = ' ' + s.fold(s.text(r) + ' ' + s.box(r)) + ' ' if r else ''
    for r in o['eras']:
        for e in r.get('events') or []:
            y = abs(e['year']); on = lambda k: [m.start() for m in re.finditer(fr' {y}(?: |s )', K.get(k, ''))]
            if any(on(k) for k in e['src']) or not any(K.get(k) for k in e['src']): continue
            W = {w for w in s.fold(e['what']).split() if len(w) > 4}
            like = lambda k: max([len({w for w in W if w[:6] in K[k][max(0, x - 260):x + 260]}) for x in on(k)] or [0])
            b = max(K, key=like)
            if like(b) >= 3: e['src'] = [b]; moved += 1; continue
            # 1286 on a page that writes "1280-86"
            if y > 999 and any(re.search(fr' {str(y)[:2]}\d\d {str(y)[2:]} ', K[k]) for k in e['src']): continue
            if ROUGH.search(e['what']): continue
            c = (y + 99) // 100; o2 = {1: 'st', 2: 'nd', 3: 'rd'}.get(c % 10 if c not in (11, 12, 13) else 0, 'th')
            if any(f' {c}{o2} century' in K[k] or f' {str(y)[:-1]}0s ' in K[k] for k in e['src']) and y % 10 in (0, 1): e['what'] = 'About this time: ' + e['what'][0].lower() * (e['what'].split()[0] in ('The', 'A', 'An', 'Its', 'In')) + e['what'][0] * (e['what'].split()[0] not in ('The', 'A', 'An', 'Its', 'In')) + e['what'][1:]; rough += 1; continue
            left.append(f"{i} {e['year']} {e['what'][:140]}")
    if write and (moved or rough):
        q = open(f, encoding='utf8').read(); nl = '\n' in q.strip()[:300]; open(f, 'w', encoding='utf8').write(json.dumps(o, ensure_ascii=False, indent=1 if nl else None) + '\n')
    return moved, rough, left
if __name__ == '__main__':
    M = R = 0; L = []
    for i in [a for a in sys.argv[1:] if a[0] != '-']:
        m, r, l = run(i, '--write' in sys.argv); M += m; R += r; L += l
    print('source corrected', M, '| marked as approximate', R, '| left to read', len(L)); print('\n'.join(L))
