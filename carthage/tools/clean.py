"""Turns the wikitext of a French or Arabic Wikipedia page into the plain text a reader sees."""
import re
DROP = re.compile(r'(sfn|harvsp|références|reference|portail|palette|coord|ébauche|article|voir|refnec|clr|note|autres projets|bibl|ouvrage|lien|chapitre|cite|reflist|efn|légende plume|en-tête|bon article|infobox|jumelage|multimedia|\.\.\.|traduction/r|polhis|tithis|pluvie|plume|image|colonnes|semi|sommaire|taxobox|message|à illustrer|confusion|homonyme|références|ص\.م|بذرة|شريط|مراجع|ضبط|روابط|معلومات|webarchive)', re.I)
SC = 's'
def cent(x, bc):
    q = [z for z in x.split('|') if '=' not in z]
    if len(q) >= 3 and re.fullmatch(r'[IVX]+', q[2].strip()): return f'{q[0]}e-{q[2]}e siècles' + (' av. J.-C.' if bc else '')
    p = [q for q in x.split('|') if '=' not in q]
    if len(p) >= 4: s = f'{p[0]}{p[1] if len(p[1])<3 else ""} {p[2] if len(p)>2 else ""} {p[3]}'
    else: s = p[0]
    a = 'Ier' if s.strip() == 'I' else (s.strip() + ('e' if re.fullmatch(r'[IVX]+', s.strip()) else ''))
    return f'{a} siècle' + (' av. J.-C.' if bc else '')
def one(m):
    b = m.group(1).replace('\n', ' '); name, _, rest = b.partition('|'); n = name.strip(); r = rest
    pos = [q for q in r.split('|') if not re.match(r'\s*[\w ]+=', q)]
    if DROP.match(n): return ''
    if n == ',': return ','
    if re.fullmatch(r'-s2?-?( ?mini-?)?|-s ?mini-?', n): return cent(r, 1)
    if re.fullmatch(r's2?-?( ?mini-?)?', n): return cent(r, 0)
    if n in ('sap', 'sap-'): return cent(r, 0) + ' apr. J.-C.'
    if re.fullmatch(r'-?sp-?', n):
        bc = n[0] == '-'; p = (pos + ['']*4)[:4]
        if len(pos) >= 5: p = [pos[0], pos[2], pos[3], '']
        t = f'{p[0]}e {p[1]} {p[2]}e'.replace('Ie ', 'Ier ', 1) if p[0] == 'I' else f'{p[0]}e {p[1]} {p[2]}e'
        return re.sub(r'\s+', ' ', t) + ' siècle' + (' av. J.-C.' if bc else '')
    if n == 'av JC': return (pos[0]+' ' if pos and pos[0] else '') + 'av. J.-C.'
    if n == 'ap JC': return 'apr. J.-C.'
    if n.lower() in ('date', 'date-'):
        t = ' '.join(q for q in pos if q.strip()); 
        return re.sub(r'(^| )-(\d+)', r'\1\2 av. J.-C.', t)
    if n.lower() in ('unité', 'nombre', 'nb', 'unite'):
        p = pos; sup = {'2': '²', '3': '³'}
        if len(p) >= 3 and p[2] in sup: return f'{p[0]} {p[1]}{sup[p[2]]}'
        return ' '.join(p)
    if n.startswith('formatnum:'): return n[10:] + rest
    if n in ('langue', 'lang', 'lien'):
        t = [q for q in r.split('|') if q.startswith('texte=')]; return t[0][6:] if t else (pos[-1] if pos else '')
    if n == 'lang-ar': return 'en arabe : ' + (pos[-1] if pos else '')
    if n in ('p.', 'n°', 'numéro'): return n + ' ' + ''.join(pos)
    if n in ('Début citation', 'Fin citation'): return '« ' if n[0] == 'D' else ' »'
    if n == 'citation' or n == 'Citation': return '« ' + (pos[0] if pos else '') + ' »'
    if n == 'e': return 'e'
    if re.match(r'^[IVX]+(er|e)?( siècle.*)?$', n): return n
    if pos: return pos[0]
    return n if re.match(r'^\w[\w ]*$', n) and len(n) < 25 else ''
def clean(x):
    x = re.sub(r'<!--.*?-->', '', x, flags=re.S)
    x = re.sub(r'<ref[^>/]*/>', '', x); x = re.sub(r'<ref[^>]*>.*?</ref>', '', x, flags=re.S)
    x = re.sub(r'<gallery.*?</gallery>', lambda m: '\n'.join(l.split('|', 1)[-1] for l in m.group(0).split('\n')[1:-1]), x, flags=re.S)
    for _ in range(3): x = re.sub(r'\[\[(?:Fichier|File|Image|ملف|صورة|Datei):(?:[^\[\]]|\[\[[^\[\]]*\]\])*\]\]', '', x)
    x = re.sub(r'\[\[(?:[^|\]\[]*\|)?([^\]\[]*)\]\]', r'\1', x)
    for _ in range(7): x = re.sub(r'\{\{([^{}]*)\}\}', one, x)
    x = re.sub(r'\{\|.*?\n\|\}', lambda m: re.sub(r'\n[|!][-+}]?', '\n', m.group(0)), x, flags=re.S)
    x = x.replace("'''", '').replace("''", ''); x = re.sub(r'<[^>]+>', '', x)
    x = x.replace('&nbsp;', ' ').replace('\u00a0', ' ').replace('\u202f', ' ')
    x = re.sub(r'[ \t]+', ' ', x); x = re.sub(r' ([,.])', r'\1', x); return re.sub(r'\n\s*\n+', '\n', x).strip()
