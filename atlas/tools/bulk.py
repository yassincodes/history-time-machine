"""Takes many Wikipedia pages at once from Wikipedia's own download copy, reading only the parts that hold them.
bulk.py <folder> <index.bz2> <titles.txt>    titles.txt: one title per line; pages go to <folder>/<title>.txt (first line: the title)
The index is enwiki-latest-pages-articles-multistream-index.txt.bz2 from https://dumps.wikimedia.org/enwiki/latest/ (about 290 MB).
Redirects are followed once. The site allows 3 connections; this uses 2. Pages already in the folder are not asked for again."""
import sys, os, re, bz2, html, subprocess, threading, queue, time
URL = 'https://dumps.wikimedia.org/enwiki/latest/enwiki-latest-pages-articles-multistream.xml.bz2'
def name(t): return re.sub(r'[/\\:]', '_', t.replace(' ', '_'))[:150] + '.txt'
def norm(t): t = t.replace('_', ' ').strip(); return t[:1].upper() + t[1:]
def find(index, want):
    """title -> (start, end) of the block that holds it"""
    p = subprocess.Popen(['bzip2', '-dc', index], stdout=subprocess.PIPE); out = {}; now = None; wait = []
    for l in p.stdout:
        a, _, t = l.split(b':', 2)
        if a != now:
            for w in wait: out[w] = (out[w], int(a) - 1)
            wait = []; now = a
        t = t[:-1]
        if t in want or b'&' in t and html.unescape(t.decode()).encode() in want:
            k = html.unescape(t.decode()); out[k] = int(a); wait.append(k)
    for w in wait: out[w] = (out[w], '')
    return out
def block(a, b):
    for k in range(4):
        r = subprocess.run(['curl', '-sf', '-m', '60', '-A', 'history-text-reader/1.0', '-r', f'{a}-{b}', URL], capture_output=True)
        if r.returncode == 0:
            try: return bz2.decompress(r.stdout).decode('utf8')
            except Exception: pass
        time.sleep(5 * (k + 1))
    return None
def run(folder, index, titles):
    os.makedirs(folder, exist_ok=True); have = lambda t: os.path.exists(os.path.join(folder, name(t)))
    ask = {norm(t) for t in titles}; ask = {t for t in ask if not have(t)}; moved = {}
    for turn in (1, 2):
        at = find(index, {t.encode() for t in ask}); miss = sorted(ask - set(at)); blocks = {}; got = [0, 0]; lock = threading.Lock()
        for t, k in at.items(): blocks.setdefault(k, set()).add(t)
        q = queue.Queue(); [q.put(x) for x in sorted(blocks.items(), key=lambda x: x[0][0])]
        def work():
            while True:
                try: (a, b), ts = q.get_nowait()
                except queue.Empty: return
                x = block(a, b)
                if x is None: print('failed', *sorted(ts)); continue
                for p in re.findall(r'<page>(.*?)</page>', x, re.S):
                    t = html.unescape(re.search(r'<title>(.*?)</title>', p)[1])
                    if t not in ts: continue
                    m = re.search(r'<redirect title="(.*?)"', p); c = re.search(r'<text[^>]*>(.*?)</text>', p, re.S)
                    if m: moved[t] = html.unescape(m[1]).split('#')[0]
                    elif c: open(os.path.join(folder, name(t)), 'w', encoding='utf8').write(t + '\n' + html.unescape(c[1]))
                with lock: got[0] += 1; got[1] += len(x)
        T = [threading.Thread(target=work) for _ in range(2)]; [t.start() for t in T]; [t.join() for t in T]
        print(f'turn {turn}: asked {len(ask)}, blocks {got[0]}, not in the index {len(miss)}', *miss[:40], sep=' | ', flush=True)
        ask = {t for t in moved.values() if not have(t)}
        if not ask: break
    open(os.path.join(folder, 'MOVED'), 'a', encoding='utf8').write(''.join(f'{a}\t{b}\n' for a, b in moved.items()))
if __name__ == '__main__': run(sys.argv[1], sys.argv[2], [l.strip() for l in open(sys.argv[3], encoding='utf8') if l.strip()])
