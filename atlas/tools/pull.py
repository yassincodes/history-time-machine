#!/usr/bin/env python3
"""Reads Wikipedia pages into a local cache, one at a time and slowly, and waits as long as the site asks.

    pull.py cache titles.txt      one line each: key <tab> title [<tab> second title to try ...]
    pull.py cache titles.txt --place   for city pages: keep the first title that is really about that place of the roster
    pull.py cache --roster        the page of every city in roster.tsv, and "History of" and "Timeline of" for it

Kept as cache/<key>.txt: first line the real title, then the wikitext. cache/MISSING lists what was not there.
Stop and start it as you like: what is in the cache is not read again. The cache is not part of the project."""
import csv, os, re, subprocess, sys, time, urllib.parse
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); PAUSE = .7
def page(t):
    for _ in range(8):
        r = subprocess.run(['curl', '-s', '-L', '--compressed', '-m', '25', '-A', 'history-text-reader/1.0', '-w', '\n%{http_code} %header{retry-after}',
                            'https://en.wikipedia.org/wiki/' + urllib.parse.quote(t.replace(' ', '_'), safe="/(),:'") + '?action=raw'], capture_output=True).stdout.decode('utf8', 'replace')
        b, _, c = r.rpartition('\n'); c, _, wait = c.partition(' ')
        if c in ('429', '503', '000'): time.sleep(min(int(wait) if wait.strip().isdigit() else 10, 120)); continue
        time.sleep(PAUSE)
        if c != '200': return t, None
        m = re.match(r'\s*#redirect\s*:?\s*\[\[([^\]|#]+)', b, re.I)
        if not m: return t, b
        t = m[1].strip()
    return t, None
def main():
    D = sys.argv[1]; os.makedirs(D, exist_ok=True); miss = os.path.join(D, 'MISSING')
    gone = set(open(miss, encoding='utf8').read().split('\n')) if os.path.exists(miss) else set()
    if sys.argv[2] == '--roster':
        L = [r for r in csv.DictReader(open(os.path.join(R, 'roster.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE)]
        L.sort(key=lambda r: -int(r['size'])); J = [(r['id'], r['name']) for r in L] + [(r['id'] + '+history', 'History of ' + r['name']) for r in L] + [(r['id'] + '+timeline', 'Timeline of ' + r['name']) for r in L]
    else: J = [tuple(l.split('\t')) for l in open(sys.argv[2], encoding='utf8').read().split('\n') if l]
    fits = None
    if '--place' in sys.argv: import draft; fits = lambda k, t: draft.same_place(t, draft.ROSTER[k])[0]
    for k, *T in J:
        f = os.path.join(D, k + '.txt')
        if (os.path.exists(f) and not (fits and not fits(k, open(f, encoding='utf8').read()))) or k in gone and not fits: continue
        for t in T:
            n, b = page(t)
            if b is not None and (not fits or fits(k, n + '\n' + b)): open(f + '.part', 'w', encoding='utf8').write(n + '\n' + b); os.replace(f + '.part', f); break
        else: open(miss, 'a', encoding='utf8').write(k + '\n')
if __name__ == '__main__': main()
