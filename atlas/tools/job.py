#!/usr/bin/env python3
"""The one door for an agent that wants to write history. Nothing to install: Python 3, curl and this folder.
  job.py                     where the work stands, and the next cities that wait for a writer
  job.py start harar         takes the city's pages from Wikipedia (about 20 seconds), then prints how to write and everything worth reading
  job.py read harar          prints the reading again, without the rules
  job.py done harar my.txt   makes the city file from your short lines and checks it: ACCEPTED, or what to mend. Run it again after mending
Several cities: job.py start harar tunis, and job.py done harar a.txt tunis b.txt. Pages are kept in atlas/cache (or RESIM_CACHE), never in the project."""
import contextlib, csv, fcntl, io, json, os, re, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..'); C = os.environ.setdefault('RESIM_CACHE', os.path.join(R, 'atlas/cache')); os.makedirs(C, exist_ok=True); sys.path.insert(0, H)
import draft as d, source, pull
city = lambda i: os.path.join(R, 'site/atlas', i + '.json'); thin = lambda i: os.path.join(R, 'atlas/thin', i + '.txt')
read = lambda f: open(f, encoding='utf8').read()
KIND = re.compile(r'\b(Mosque|Fort|Fortress|Castle|Cathedral|Temple|Palace|Church|Bridge|Gate|Walls?|Theatre|Amphitheatre|Citadel|Synagogue|Monastery|Abbey|Shrine|Mausoleum|Basilica|Tomb|Madrasa|Bazaar|Minaret|Lighthouse|Pyramid|Arch|Stupa|Pagoda|Baths|Alcazaba|Kasbah|Medina|Town Hall|City Hall|Market)\b')
NOT = re.compile(r'^(?:List|Battle|Siege|Church of|Museum|Architecture|Archdiocese|Diocese)|Catholic Church$|Orthodox Church$|(?i:theology|century|airport|railway|metro|university|stadium|arena|\(disambiguation\))|Fort Worth')
def pages(i):
    """the pages to read, in order: key -> titles to try"""
    r = d.ROSTER[i]; two = list(dict.fromkeys((r['page'], r['name'])))
    return [(i, [r['page']])] + [(i + k, [a + t for t in two]) for k, a in (('+history', 'History of '), ('+timeline', 'Timeline of '))]
def take(k, titles):
    f = os.path.join(C, k + '.txt')
    if os.path.exists(f): return True
    for t in titles:
        n, b = pull.page(t)
        if b is None: continue
        if k.endswith(('+history', '+timeline')):   # a page of another town with this name is no use
            own = read(os.path.join(C, k.split('+')[0] + '.txt')).partition('\n')[0].replace('_', ' ')
            if own not in {x.strip().replace('_', ' ') for x in re.findall(r'\[\[([^\]|#]+)', b)} | {x.strip() for x in re.findall(r'\{\{(?:main|see also)\|([^|}]+)', b, re.I)}: continue
        open(f + '.part', 'w', encoding='utf8').write(n + '\n' + b); os.replace(f + '.part', f); return True
def fetch(i):
    if not all([take(k, t) for k, t in pages(i)][:1]): sys.exit(f'{i}: its page "{d.ROSTER[i]["page"]}" could not be read')
    a = d.where(read(os.path.join(C, i + '.txt'))); r = d.ROSTER[i]
    if a and source.way((float(r['lat']), float(r['lon'])), a)[0] > 60000: sys.exit(f'{i}: the page "{r["page"]}" is about a place far from the one on the list; tell the person who gave you this work')
    if [f for f in source.mine(i) if '+b' in f]: return
    o, _ = d.draft(i, C); T = [b['page'] for b in (o or {}).get('buildings') or [] if not NOT.search(b['page'])][:10]
    for x in ('', '+history'):
        f = os.path.join(C, i + x + '.txt')
        if os.path.exists(f): T += [t.strip() for t in re.findall(r'\[\[([^\]|#\n]+)', read(f)) if KIND.search(t) and ':' not in t and not NOT.search(t)]
    for n, t in enumerate(list(dict.fromkeys(T))[:12]): take(f'{i}+b{n:02}', [t])
def reading(i):
    """what is worth reading, every page with its number, every dated sentence with its own: "#12 1187". The writer picks numbers, so a year is never copied by hand"""
    b = io.StringIO(); import digest
    with contextlib.redirect_stdout(b): digest.digest(i)
    P = {read(os.path.join(C, i + '.txt')).partition('\n')[0].strip().replace('_', ' '): 1}; F = {}; out = []; now = None   # the city's own page is always 1
    for l in b.getvalue().split('\n'):
        m = re.match(r'=== (PAGE|PLACE) "(.*?)"(.*)', l)
        if m: now = P.setdefault(m[2], len(P) + 1); out.append(f'=== {m[1]} {now} "{m[2]}"{m[3]}'); continue
        if l.startswith('=== '): now = None; out.append(l); continue
        m = re.match(r'\((.+?)\) (.*)', l) if now is None else None; k = P.get(m[1]) if m else now; t = m[2] if m else l
        if m and k: l = t
        y = when(t) if k and len(t) > 15 and l[0] not in '|[' else None
        if y: F[len(F) + 1] = [*y, k, t]; l = f"#{len(F)} {'~' if y[1] else ''}{y[0]} [{k}] " + re.sub(r'^\* *(?:c\. ?)?-?\d{1,4}(?: ?(?:BCE?|AD|CE))?\s*[–:-]\s*', '', l)
        elif m and k: l += f' [{k}]'
        out.append(l)
    os.makedirs(os.path.join(C, 'facts'), exist_ok=True); json.dump({'pages': P, 'facts': F}, open(os.path.join(C, 'facts', i + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
    return '\n'.join(out)
def when(t):
    m = re.match(r'\* *(c\. ?)?(\d{1,4})( ?BCE?)?(?: ?(?:AD|CE))?\s*(?:[–:-]|$)', t)
    if m and int(m[2]) and (len(m[2]) > 2 or m[3]): return (int(m[2]) * (-1 if m[3] else 1), bool(m[1]), '') if m[3] or int(m[2]) <= 1900 else None
    y = d.year(t); m = re.search(r'(?<![\d,.–-])(1[0-8]\d\d|[5-9]\d\d)[–-](\d\d\d?\d?)(?!\d)(?! ?BC)', t)
    if m and y and y[0] > 0 and str(y[0]) in t[m.end():] and str(y[0]) not in t[:m.end()]: y = int(m[1]), False   # "1820–1870 ... from 500 to 1500 students"
    if y and re.search(r'\bbetween the years? 1[89]\d\d and 19', t, re.I): return None
    if y and not y[1]:   # "Karna (1072–1094) defeated ...": the years of a reign or a life, not of the event
        m = re.search(r'\((?:[^()]*?[;,] ?)?(r\. ?|reigned |ruled )?(?:c\. ?)?' + str(abs(y[0])) + r'\s?[–-]\s?(\d{2,4})', t)
        if m and (m[1] or len(m[2]) == len(str(abs(y[0]))) and abs(int(m[2]) - abs(y[0])) >= 8): y = (y[0], True)
    if y: return (*y, '')
    if d.LATE.search(t) or re.search(r'\b(?:19|20)\d\d\b', t): return None
    m = re.search(r'\b(\d{1,2})(?:st|nd|rd|th)[ -]centur(?:y|ies)( BCE?)?', t)
    if m and 0 < int(m[1]) <= 19: n = int(m[1]); return (-n * 100 + 50 if m[2] else n * 100 - 50, True, f'{n}{"th" if 10 < n < 14 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")} century' + (' BC' if m[2] else ''))
def rules():
    form = read(os.path.join(H, 'short.py')); return read(os.path.join(R, 'atlas/WRITE.md')).replace('{FORM}', form[form.index('One fact a line'):form.index('"""\nimport')])
def waiting(): return [r for i, r in d.ROSTER.items() if not os.path.exists(city(i)) and not os.path.exists(thin(i))]
def done(i, f):
    S, N = os.path.join(C, 'short'), os.path.join(C, 'net'); os.makedirs(S, exist_ok=True); os.makedirs(N, exist_ok=True)
    if os.path.abspath(f) != os.path.abspath(os.path.join(S, i + '.txt')): shutil.copy(f, os.path.join(S, i + '.txt'))
    run = lambda *a: subprocess.run([sys.executable, os.path.join(H, a[0]), *a[1:]], capture_output=True, text=True)
    old = read(city(i)) if os.path.exists(city(i)) else None; n = os.path.join(N, i + '.json')
    with open(os.path.join(C, 'lock'), 'w') as l:   # two writers may finish at the same moment
        fcntl.flock(l, fcntl.LOCK_EX); r = run('short.py', S, N, i); out = r.stdout + r.stderr[-600:]; print(out.strip())
        if f'{i}: ACCEPTED' not in out:
            if old is None and os.path.exists(city(i)): os.remove(city(i))
            elif old is not None: open(city(i), 'w', encoding='utf8').write(old)
            print('  not in yet: mend the lines above and run done again')
        elif 'network:' not in out: print('  network', run('net.py', n).stdout.strip())
        elif 'already in' not in out: print('  the city is in; its network waits until the lines above are mended')
        run('check.py')
def main():
    a, *x = sys.argv[1:] or ['']
    for i in (x[::2] if a == 'done' else x):
        if i not in d.ROSTER: sys.exit(f'{i} is not in atlas/roster.tsv')
    if a == 'start':
        print(rules())
        for i in x:
            if os.path.exists(city(i)): print(f'{i} is already written: site/atlas/{i}.json'); continue
            fetch(i); print(f'\n\n##### {i}\n' + reading(i))
    elif a == 'read': [print(f'\n\n##### {i}\n' + reading(i)) for i in x]
    elif a == 'done' and len(x) > 1: [done(i, f) for i, f in zip(x[::2], x[1::2])]
    elif a: sys.exit(__doc__)
    else:
        W = waiting(); W.sort(key=lambda r: (-int(r['size'] or 0), int(r['first'] or 1900))); print(f'{len(d.ROSTER)} places on the list, {len(W)} wait for a writer. Next:'); [print(f"  {r['id']:28}{r['name']}, {r['region']}, known from {r['first'] or '?'}") for r in W[:15]]; print('Begin with:  python3 atlas/tools/job.py start', W[0]['id'] if W else '')
if __name__ == '__main__': main()
