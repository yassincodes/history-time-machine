#!/usr/bin/env python3
"""Fixes the list the percentage is counted against: atlas/roster.tsv
First circle = every place that was at least an important regional city (size 3 or more in site/data/hist.txt)
at some time before 1900, plus the most important place of every present-day country that would otherwise have none.
Run again only on purpose: a changed list changes the percentage."""
import json, os, re, unicodedata
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
L = open(os.path.join(R, 'site/data/hist.txt'), encoding='utf8').read().split('\n')[1:]
CC = {}  # places without a country code take that of the nearest modern town
towns = [l.split(',') for l in open(os.path.join(R, 'site/data/cities.csv'), encoding='utf8').read().split('\n')[1:] if l]
towns = [(float(t[2]), float(t[3]), t[5]) for t in towns if len(t) > 5]
def near(la, lo): return min(towns, key=lambda t: (t[0] - la) ** 2 + ((t[1] - lo + 180) % 360 - 180) ** 2)[2]
REG = {'North Africa': 'EG LY TN DZ MA EH SD', 'Africa south of the Sahara': 'SS MR ML NE TD SN GM GW GN SL LR CI GH TG BJ NG BF CM CF GQ GA CG CD AO ZM ZW MW MZ BW NA ZA LS SZ MG KM MU SC RE YT ET ER DJ SO KE UG RW BI TZ CV ST SH',
 'West Asia': 'TR SY LB IL PS JO IQ KW SA YE OM AE QA BH IR CY GE AM AZ', 'Central and North Asia': 'KZ UZ TM KG TJ AF MN', 'South Asia': 'IN PK BD LK NP BT MV',
 'East Asia': 'CN TW HK MO KR KP JP', 'Southeast Asia': 'MM TH LA KH VN MY SG ID BN PH TL', 'Oceania': 'AU NZ PG SB VU NC FJ TO WS TV KI NR MH FM PW MP GU AS CK NU PF WF TK NF PN',
 'North America': 'US CA GL PM BM', 'Middle America and Caribbean': 'MX GT BZ HN SV NI CR PA CU JM HT DO PR BS BB TT GD VC LC DM AG KN AI MS GP MQ CW AW BQ SX MF BL VG VI KY TC',
 'South America': 'CO VE GY SR GF BR EC PE BO PY UY AR CL FK'}
region = {c: r for r, s in REG.items() for c in s.split()}
P = []
for i, l in enumerate(L):
    if not l: continue
    c = l.split('\t'); s = max(int(p.split(':')[1] or 1) for p in c[10].split(';'))
    la, lo = int(c[0]) / 100, int(c[1]) / 100
    pop = max([0] + [float(p.split(':')[1].split('-')[0]) for p in c[11].split(';') if p])
    P.append(dict(la=la, lo=lo, cc=c[2] or near(la, lo), n=c[4], a=c[5], e=c[6], s=s, pop=pop))
pick = [p for p in P if s and p['s'] >= 3]; have = {p['cc'] for p in pick}
for cc in sorted({p['cc'] for p in P} - have): pick.append(max((p for p in P if p['cc'] == cc), key=lambda p: (p['s'], p['pop'], -int(p['a']))))
# places with their own 3D scene are always on the list
P += [dict(la=29.98, lo=31.13, cc='EG', n='Giza', a='-2600', e='', s=3, pop=0), dict(la=-13.16, lo=-72.55, cc='PE', n='Machu Picchu', a='1450', e='1572', s=3, pop=0)]
pick += [p for p in P[-2:] if not any(q['n'] == p['n'] for q in pick)]
# the same place twice in the data (same name within about 60 km): keep the larger record
base = lambda n: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', n.split(',')[0]).encode('ascii', 'ignore').decode().lower())
keep = []
for p in sorted(pick, key=lambda p: (-p['s'], -p['pop'], int(p['a']))):
    if any(base(p['n']) == base(q['n']) and abs(p['la'] - q['la']) < .6 and abs(p['lo'] - q['lo']) < .6 for q in keep): continue
    keep.append(p)
print(len(pick) - len(keep), 'duplicates dropped'); pick = keep
ids = {}; out = []
for p in sorted(pick, key=lambda p: (-p['s'], p['n'])):
    k = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', p['n']).encode('ascii', 'ignore').decode().lower()).strip('-') or 'place'
    if k in ids: k += '-' + p['cc'].lower()
    while k in ids: k += '2'
    ids[k] = 1; out.append('\t'.join([k, p['n'], f"{p['la']:.2f}", f"{p['lo']:.2f}", p['cc'], region.get(p['cc'], 'Europe'), p['a'], p['e'], str(p['s'])]))
open(os.path.join(R, 'atlas/roster.tsv'), 'w', encoding='utf8').write('id\tname\tlat\tlon\tcountry\tregion\tfirst\tlast\tsize\n' + '\n'.join(out) + '\n')
print(len(out), 'places,', len(P), 'in the whole data')
