#!/usr/bin/env python3
"""Writes site/cities/carthage3.json: Carthage from 901 to today, from the numbers in carthage/doc/islamic.md and modern.md.

Same ground, shore and origin as scene_punic.py; the ruins come from scene_roman.py in their last state. Streets, houses and outlines of today: data/today.json
(made by land/today.py). IDs in the comments (I01, M01 ...) are those of carthage/LIST.md; what is a guess is said in data/models.txt."""
import json, math, random
from scene_punic import R, land, old, cut, CX, CZ
import scene_roman as ro
import docid
A, LAST = 901, 2027
now = json.load(open(R + 'carthage/data/today.json'))
def lm(model, p, rot=0, a=A, b=LAST, **k): return {'model': model, 'x': round(p[0], 1), 'z': round(p[1], 1), 'rot': round(rot, 4), 'from': a, 'to': b, **k}
T = lambda a, b, s, **k: {'from': a, 'to': b, 'state': s, **k}
def face(deg): a = math.radians(deg); return math.atan2(math.sin(a), -math.cos(a))      # rot that turns the front to a compass bearing
BY = 57.5                                                             # the flat top of Byrsa

# ----- the shore: today's. The small harbour below the palace is left out before 1969
ring = [tuple(p) for p in land['shore']]
bare = cut(ring, (1258, -649), (844, -317), [(1150, -545), (1040, -450), (950, -395)])
P = lambda r: [[round(x), round(z)] for x, z in r]
water = [{'type': 'poly', 'pts': P(bare), 'to': 1969}, {'type': 'poly', 'pts': P(ring), 'from': 1969}, {'type': 'poly', 'pts': P(land['circle_today'][:-1]), 'hard': 1, 'bank': 1, 'col': '#b9ab88'}, {'type': 'poly', 'pts': P(land['rect_today'][:-1]), 'hard': 1, 'bank': 1, 'col': '#b9ab88'}]

# ----- what is left of the older cities (see scene_roman.py)
gone = {'carthage2_harbor': 0, 'carthage2_basilica': 1840, 'carthage2_ruinfield': 1906, 'carthage2_huts': 0}
note = {'Antonine Baths': 'The largest ruin of Carthage. Only the lower floor still stands, and one tall column was put up again.', 'Theatre': 'Little was left of the Roman theatre.', 'La Malga cisterns': 'For centuries farmers lived and kept their animals and grain inside the dry water tanks.'}
ruins = []
for l in ro.landmarks:
    if l['to'] != ro.LAST: continue
    m = {k: v for k, v in l.items() if k not in ('states', 'from', 'to')}
    if m['model'] in gone and not gone[m['model']]: continue
    st = (l.get('states') or [{}])[-1]; m.update({k: v for k, v in st.items() if k not in ('from', 'to')}); m.update({'from': A, 'to': gone.get(m['model'], LAST)})
    if m['model'] != 'carthage2_graves' and m['model'] != 'carthage2_ruinfield': m['states'] = [T(A, LAST, 'ruin')]; m.pop('state', None)
    if m.get('name') in note: m['info'] = note[m['name']]
    n = m.get('name')
    if n == 'Byrsa forum' or n == 'Ruins of the Byrsa': m['states'] = [T(A, 1840, 'ruin'), T(1840, LAST, 'ruin', bare=1)]
    if n == 'Theatre': m['states'] = [T(A, 1967, 'ruin'), T(1967, LAST, 'changed', name='Restored theatre', info='The theatre was rebuilt in 1967 for the International Festival of Carthage. Very little of what you see is Roman.', sure='The date and the place are known. The seats are drawn simply.')]          # M21
    if m['model'] == 'carthage2_graves' and not n: m['to'] = 1881          # M19 lies here
    if m['model'] == 'carthage2_aqueduct' and n == 'Zaghouan aqueduct':    # I07
        m['states'] = [T(A, 950, 'ruin'), T(950, 1574, 'whole', info='The Fatimids repaired the Roman aqueduct in the 10th century and the Hafsids strengthened it in the 13th, with a branch to Tunis.', sure='The repairs are known. The exact years and the last stretch are imagined.'), T(1574, LAST, 'ruin', info='The aqueduct stopped in the 16th century. Around 1574 its water was turned away.')]
    if n == 'Aqueduct piers': m['states'] = [T(A, LAST, 'ruin')]
    if m['model'] == 'carthage2_huts': continue
    ruins.append(m)

# ----- the modern town at its real outlines
rnd = random.Random(1906)
houses = []
for x, z, w, d, a, far in now['houses']:
    if w * d > 7000: continue                                          # three shapes round ruins and the harbour that are not houses
    q = rnd.random(); y = 1906 + 104 * min(1, .62 * q ** .7 + .38 * min(1, far / 1500))
    if 830 < x < 1010 and -1225 < z < -885: y = max(y, 1953)              # M10
    houses.append([x, z, w, d, a, round(y), 1 + (q > .45) + (w * d > 420)])
WID = {'motorway': 12, 'trunk': 12, 'primary': 10, 'secondary': 9, 'tertiary': 8, 'residential': 6, 'unclassified': 6, 'living_street': 5, 'pedestrian': 5}
cell = {}
for h in houses: cell.setdefault((int(h[0] // 60), int(h[1] // 60)), []).append(h)
def born(pts):
    ys = [h[5] for x, z in pts for i in (-1, 0, 1) for j in (-1, 0, 1) for h in cell.get((int(x // 60) + i, int(z // 60) + j), []) if math.dist((x, z), h[:2]) < 45]
    ys.sort(); return max(1906, ys[len(ys) // 8]) if ys else 1950
streets = [{'pts': pts, 'w': WID[c], 'paved': 1, 'col': '#8d8a83' if c in ('residential', 'living_street', 'pedestrian', 'unclassified') else '#77756f', 'smooth': 1, 'kerb': 1.1, 'front': False, 'props': False, 'from': 1906 if WID[c] >= 8 else born(pts)} for c, pts in now['streets']]
tracks = [[(-534, 893), (-577, 420), (-640, -300), (-620, -900)], [(-577, 420), (-300, 250), (-190, -240)], [(-620, -900), (-250, -760), (383, -800), (700, -500)], [(-190, -240), (300, -200), (640, -290)], [(-620, -960), (0, -1240), (549, -1230), (1107, -1500)], [(-577, 420), (-1200, 800), (-1795, 960)], [(-620, -960), (-1300, -900), (-1795, -1010)], [(-300, 250), (-60, 700), (-110, 1160), (-300, 1600)]]
streets += [{'pts': [list(p) for p in t], 'w': 4, 'front': False, 'props': False, 'to': 1906} for t in tracks]
def beside(pts, d): return [[round(p[0] + (b[1] - a[1]) / (math.dist(a, b) or 1) * d, 1), round(p[1] - (b[0] - a[0]) / (math.dist(a, b) or 1) * d, 1)] for i, p in enumerate(pts) for a, b in [(pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)])]]
def even(pts, step):
    l = ro.LineString(pts); n = max(1, round(l.length / step)); return [list(l.interpolate(i / n, normalized=True).coords[0]) for i in range(n + 1)]
rows = [{'pts': beside(even(pts, 30), d * (WID[c] / 2 + 2.4)), 'gap': 15, 'kind': 'palm' if i % 3 else 'cypress', 'from': 1925} for i, (c, pts) in enumerate(now['streets']) if WID[c] >= 8 for d in (-1, 1)]
# M11: the railway, two tracks on their real line
r0, r1 = now['rails']; mid = [[round((p[0] + q[0]) / 2, 1), round((p[1] + q[1]) / 2, 1)] for p, q in ((min(r0, key=lambda o: math.dist(o, c)), c) for c in reversed(r1))]
line = [mid[0]]
for p in mid[1:]:
    if math.dist(p, line[-1]) > 25: line.append(p)
streets.append({'pts': line, 'w': 9, 'col': '#a59a88', 'rail': 1, 'front': False, 'props': False, 'from': 1908})
def along(p):
    i = min(range(len(line) - 1), key=lambda i: math.dist(((line[i][0] + line[i + 1][0]) / 2, (line[i][1] + line[i + 1][1]) / 2), p) - math.dist(line[i], line[i + 1]) / 2)
    a, b = line[i], line[i + 1]; L = math.dist(a, b); u = ((b[0] - a[0]) / L, (b[1] - a[1]) / L); t = (p[0] - a[0]) * u[0] + (p[1] - a[1]) * u[1]
    return (a[0] + u[0] * t, a[1] + u[1] * t), math.atan2(u[0], u[1])
STA = [('Salammbo station', (-534, 893), 'Named after the old burial ground of Salammbo.'), ('Byrsa station', (-292, 391), 'Named after the hill of Byrsa.'), ('Dermech station', (51, -50), 'A stop on the line from Tunis to La Marsa.'), ('Hannibal station', (344, -422), 'Named after the general Hannibal.'), ('Presidence station', (883, -1322), 'Named after the presidential palace nearby.')]
halts = []
for i, (n, p, t) in enumerate(STA):
    q, rot = along(p); halts.append(lm('carthage3_halt', q, rot, 1908, name=n, info=t + ' The railway reached this side of Carthage in 1908.', sure='The place is on the map of today. The year of this single stop and the form of the buildings are imagined.', blend=6, **({'train': 4} if i in (1, 3) else {})))
def outline(k, model='carthage3_outline', **o):
    pts = now['outlines'][k]; x = sum(p[0] for p in pts) / len(pts); z = sum(p[1] for p in pts) / len(pts)
    return lm(model, (x, z), 0, pts=[[round(p[0] - round(x, 1), 1), round(p[1] - round(z, 1), 1)] for p in pts], **o)

QI = math.atan2(-math.sin(math.radians(113)), math.cos(math.radians(113)))   # back wall to bearing 113, the direction measured on the big mosque
fort = lambda **k: lm('carthage3_fort', (1010, -850), .5, **k)
am = lambda u, v: (447 + .876 * u + .482 * v, -1749 - .482 * u + .876 * v)
AM = face(61.2)
landmarks = [
  # I01, I08
  fort(b=1271, name='Fort of Carthage', info='After 698 the Muslims kept a small fort among the ruins. In 1270 the Crusaders of King Louis IX took it and killed the people inside.', sure='The fort is known only from a few lines. Its spot, form and size are imagined.', states=[T(1270, 1271, 'whole', flag='#2f4a7f')], blend=16),
  fort(a=1271, b=1960, name='Ruins of the fort', info='After the Crusaders left, the ruler al-Mustansir had the defences of Carthage pulled down so that no enemy could use them again.', sure='The order is known. The spot is imagined.', states=[T(1271, 1960, 'ruin')], blend=16),
  lm('carthage3_camp', (700, -330), .4, 1270, 1271, w=150, d=90, name='Camp of the Crusaders', info='In 1270 King Louis IX of France landed here with his army. Sickness spread in the camp and the king died on 25 August.', sure='The camp and the date are known. Its exact spot is not.'),
  # I14
  lm('carthage3_silos', (-155, -437), QI, A, 1884, y=BY, blend=3, name='Old cisterns and pits', info='Old water cisterns and grain pits were found here in 1884, when the cathedral was started. They may show that people still lived on Byrsa in the Middle Ages.', sure='The find is known, its age is not certain. The number and the form are imagined.'),
  # the village of the early 16th century (I02)
  lm('carthage3_mosque', (-300, 120), QI, 1500, 1540, name='Village mosque', info='In the early 16th century Carthage had a mosque, a school, about twenty shops and the huts of 500 peasants. Spanish soldiers from La Goulette destroyed it all.', sure='Known from a written source. The spot, the form and the exact years are imagined.', states=[T(1535, 1540, 'ruin')], w=20, d=20, mh=11),
  lm('court', (-262, 172), QI, 1500, 1535, w=26, d=26, h=4.4, col='#f0e8d6', name='School', info='A school stood beside the mosque.', sure='Its spot and form are imagined.'),
  # I06: the mosque of Douar Chott, 20 by 20 metres on the map
  lm('carthage3_mosque', (-577, 369), math.atan2(-.799, -.602), 1850, w=20, d=20, mh=13, name='Mosque of Douar Chott', info='The mosque of the old village of Douar Chott.', sure='The place and the size of 20 by 20 metres are on the map of today. The year and the form are imagined.'),
  # I10
  lm('carthage3_fort', (1170, -1640), .2, 1600, 1830, blend=14, name='Turkish fort', info='In Turkish times a fort stood near the old church of Saint Cyprian.', sure='The fort is known. Its exact spot, its form and the years are imagined.', flag='#a53a3a'),
  # I11, M18
  lm('carthage3_zarrouk', (659, -245), face(118), 1855, blend=12, name='Zarrouk palace', info='General Ahmed Zarrouk built this palace by the sea around 1860. In 1922 it went to the bey, and in 1943 Lamine Bey made it a royal palace.', sure='The place, the size and the U form open to the sea are read from the map. The arches and rooms are imagined.', states=[T(1855, 1860, 'build'), T(1983, LAST, 'whole', name='Beit al-Hikma', info='The old Zarrouk palace by the sea. Since 1983 it is the home of the Tunisian Academy.')]),
  # I12
  lm('carthage3_ministerpalace', (-690, 455), .5, 1870, name='Ben Ismail palace', info='Mustapha Ben Ismail, a powerful minister, built a palace in Douar Chott. Later it belonged to Hedi Bey and then became a police academy.', sure='The village and the owners are known. The exact spot, the year and the form are imagined.'),
  # I13
  lm('carthage3_chapel', (-20, -361), face(300), 1840, 1951, y=BY, blend=8, name='Chapel of Saint Louis', info='A small chapel with a brick dome inside an eight-sided garden wall, built in 1840 and 1841 for King Louis IX, who died at Carthage. The architect simply chose the most beautiful spot.', sure='The place, the dome and the form of the garden wall are known. The form and size of the chapel are imagined. It was pulled down in 1950.', states=[T(1840, 1841, 'build', p=.6)]),
  # M03
  lm('carthage3_seminary', (-63, -384), face(300), 1875, y=BY, blend=4, w=50, d=20, name='House of the White Fathers', info='The monks called White Fathers lived here from 1875 and collected finds from the ruins.', sure='The outline of 50 by 20 metres is on the map of today. The height and the arches are imagined.', states=[T(1875, 1876, 'build'), T(1899, 1964, 'whole', name='Lavigerie Museum'), T(1964, LAST, 'whole', name='National Museum', info='The finds of Carthage are kept here, in the old house of the White Fathers.')]),
  lm('carthage3_pavilion', (-104, -375), face(210), 1875, y=BY, blend=2, w=35, d=7, h=4.4, col='#efe3c8', tile='#b9694a'), lm('carthage3_pavilion', (-79, -352), face(210), 1899, y=BY, blend=2, w=22, d=10, h=5, col='#efe3c8', tile='#b9694a'),
  # M01
  lm('carthage3_cathedral', (-155, -437), face(300), 1884, y=BY, blend=6, name='Cathedral of Saint Louis', info='A cathedral of 65 by 30 metres in yellow Maltese stone, blessed on 15 May 1890. It has two square towers, and eight small towers stand round its great dome. Inside are 174 marble columns.', sure='The place, the length and the width are known. The heights and the side of the front are imagined.', states=[T(1884, 1890, 'build'), T(1964, LAST, 'whole', name='Acropolium', info='The old cathedral of Saint Louis, 65 by 30 metres. It belongs to the state since 1964 and has been used for concerts and exhibitions since the 1990s.')]),
  # M07
  lm('carthage3_monique', (1222, -1335), face(131), 1895, blend=14, name='Sainte-Monique', info='The first stone of this chapel of the White Sisters was blessed on 8 May 1895, and the chapel opened on 4 May 1896. The stone came from the ruins of a Roman church.', sure='The place and the outline are on the map of today. The height, the roof and the bell tower are imagined.', states=[T(1895, 1896, 'build', p=.5), T(1966, LAST, 'whole', info='The old chapel of the White Sisters. The state took it in 1966 and today it belongs to a business school.')]),
  # M19
  lm('carthage2_graves', (610, -1355), face(150), 1881, w=44, d=40, fill=.7, seed=33, name='Cemetery of the White Fathers', info='The White Fathers buried their dead beside the ruins of Damous el Karita.', sure='The place and size are on the map of today. The first year and the graves are imagined.'),
  lm('carthage3_wall4', (610, -1355), face(150), 1881, w=54, d=49, h=2),
  # M20
  lm('carthage3_arenachapel', (-907, -705), ro.G, 1887, name='Cross in the arena', info='A cross was put up here in 1887 for Perpetua and Felicity, Christians who were killed in Carthage.', sure='The cross is known. Its form is imagined.', cross=1, pad=False, states=[T(1903, LAST, 'whole', cross=0, name='Chapel of Perpetua', info='A small chapel in the arena for Perpetua and Felicity, Christians who were killed in Carthage. A cross was put up in 1887.', sure='The chapel is known. Its year and form are imagined.')]),
  # M05
  lm('carthage3_ocean', (88, 721), 0, 1924, blend=6, name='Oceanographic Museum', info='A long white building by the shore with green roof tiles, a double stair and a high arched door. It opened in 1924 and shows the life of the sea.', sure='The place, the colours and the stair are known. The heights are imagined.'),
  # M09
  lm('carthage3_baizeau', (1239, -938), face(123), 1928, blend=8, name='Villa Baizeau', info='The only house by Le Corbusier in Tunisia, built in 1928 and 1929. He never came to see it.', sure='The place and the years are known. The form is simplified.', states=[T(1928, 1929, 'build')]),
  # M10
  lm('carthage3_wall4', (918, -1053), math.atan2(61, -320), 1953, w=172, d=325, h=2.4, name='Lycee of Carthage', info='A French school from the 1950s, and a Tunisian state school since 1961.', sure='The grounds are on the map of today. The exact year is imagined.'),
  # M08
  lm('carthage3_memorial', am(-128, 52), AM, 1960, blend=10, name='American cemetery', info='2,841 American soldiers who fell in North Africa in the Second World War lie here. The names of 3,724 missing are cut in a wall.', sure='The place, the nine fields and the numbers are known. The fields are drawn closer together because the scene ends here, and the buildings are simplified.'),
] + [lm('carthage3_markers', am(8 + i * 56, 56 + j * 50), AM + math.pi / 2, 1960, w=42, d=42, n=316 if i or j else 313) for i in (-1, 0, 1) for j in (-1, 0, 1)] + [
  # M02
  outline('palace', a=1960, h=13, fl=4, top='#e9e3d4', up=2.5, blend=12, domes=[[0, 0, 7]], name='Presidential palace', info='Built from 1960 to 1969 on the shore by the architect Olivier-Clement Cacoub, in an Arab and Andalusian style. The president of Tunisia works here.', sure='The outline is on the map of today and the four floors are known. The height, windows and dome are imagined.', states=[T(1960, 1969, 'build')]),
  # M04
  lm('carthage3_pavilion', (-37, 151), face(30), 1984, w=17, d=11, h=4.6, name='Early Christian Museum', info='A small museum from 1984 beside the ruins of the Carthagenna church, where two Roman streets met.', sure='The place and the outline are on the map of today. The height is imagined.'),
  # M24, M25
  lm('carthage3_pavilion', (560, -140), face(60), 1985, w=11, d=8, h=3.8, name='Magon quarter museum', info='A small display with models of the Punic city, on the ground of the old Magon quarter.', sure='The display is known. Its exact spot, year and form are imagined.'),
  lm('carthage3_pavilion', (46, 548), .4, 1985, w=9, d=7, h=3.6, name='Harbour display', info='A small house on the round island shows models of the Punic war harbour.', sure='The display is known. Its exact spot, year and form are imagined.'),
  lm('carthage2_ruinfield', (28, 520), 0, A, w=44, d=40, n=9, seed=61, drums=5, rh=1, name='Island of the war harbour', info='Low walls of the ship sheds and of the Roman temple are left on the island.', sure='The island is measured on the map of today. The remains are drawn simply.'),
  # M23
  lm('carthage3_column', (900, -532), 0, 1960, pad=False, name='Raised column', info='One column of the cold hall of the baths was put up again.', sure='The place is on the map of today. The year and the height are imagined.'),
  # M06
  lm('carthage3_elabidine', (356, -1068), QI, 2003, blend=16, name='Malik ibn Anas mosque', info='This mosque opened on 11 November 2003. Its minaret is 55 metres high and the hall holds more than 1,000 people.', sure='The place, the direction and the height of the minaret are known. The hall, court and dome are drawn simply.'),
] + [lm('carthage3_rails', (0, 0), 0, 1908, pts=line)] + halts + ruins   # the newer places first, so the city guide names them first

# ----- villages before the modern town: places of I04 and I05 are known, their houses are imagined
V = lambda pts, a, b, **k: {'poly': [list(p) for p in pts], 'block': [30, 22], 'lane': 4, 'organic': .8, 'floors': [1, 1], 'from': a, 'to': b, **k}
def ell(x, z, w, d, n=10): return [(round(x + math.cos(i / n * 6.283) * w), round(z + math.sin(i / n * 6.283) * d)) for i in range(n)]
districts = [
  V(ell(-640, -935, 90, 60), A, 1906, density=.55, green=.5, kit='mudvillage'),      # I03, I04
  V(ell(-545, 440, 95, 60), 1540, 1906, density=.6, green=.5),                      # I05
  V(ell(560, -430, 200, 130), A, 1270, density=.4, green=.5), V(ell(-150, -130, 180, 90), A, 1100, density=.25, green=.6), V(ell(980, -720, 90, 55), A, 1270, density=.5, green=.4),   # I02
  V(ell(-300, 170, 190, 130), 1500, 1535, density=.72, green=.3, kit='mudvillage'), V(ell(-300, 170, 190, 130), 1535, 1560, density=.5, ruin=1, burnt=1, kit='mudvillage'),
  {'poly': ell(-300, 170, 420, 330, 14), 'scatter': 170, 'floors': [1, 1], 'green': .5, 'kit': 'mudvillage', 'from': 1500, 'to': 1535},
  {'poly': [[-1500, -1500], [-100, -1500], [-100, 1300], [-1500, 1300]], 'scatter': 26, 'floors': [1, 1], 'green': .6, 'from': A, 'to': 1906}]
# an open place in each old village, with a well, a trough and a fire: imagined
sq = lambda x, z, w, d, rot, a, b, *put: {'x': x, 'z': z, 'w': w, 'd': d, 'rot': rot, 'paved': False, 'from': a, 'to': b, 'put': [list(p) for p in put]}
plazas = [sq(-640, -905, 24, 18, .5, A, 1906, ('well', 0, 0), ('trough', 4, 2, .4), ('fire', -7, 3), ('cart', 8, -5, .7)), sq(-545, 440, 26, 18, .3, 1540, 1906, ('well', 1, 0), ('trough', -4, 2, .2), ('bench', 9, 3, 3.1), ('cart', -9, -4, 1.9)),
  sq(560, -430, 28, 20, .4, A, 1270, ('well', 0, 0), ('bench', 9, 3, 3.1), ('stall', -8, -4), ('stall', -4, -4), ('stall', 0, -7)), sq(980, -720, 20, 15, .2, A, 1270, ('well', 0, 0), ('fire', 5, 3)), sq(-150, -130, 20, 16, .9, A, 1100, ('well', 0, 0), ('fire', -5, 3)),
  {'x': -300, 'z': 152, 'w': 46, 'd': 14, 'rot': round(QI, 3), 'stalls': 20, 'paved': False, 'from': 1500, 'to': 1535}, {'x': -108, 'z': -403, 'w': 44, 'd': 40, 'rot': round(face(300), 3), 'clean': 1, 'col': '#d9ceb4', 'from': 1890},
  {'x': am(8, 56)[0], 'z': am(8, 56)[1], 'w': 176, 'd': 160, 'rot': round(AM + math.pi / 2, 3), 'paved': False, 'col': '#6f8f4a', 'grass': 1, 'from': 1960}]
fields = [{'x': x, 'z': z, 'w': w, 'd': d, 'rot': r, 'to': t} for x, z, w, d, r, t in ((-1500, -600, 260, 180, 1.05, 1950), (-1480, 420, 260, 200, .3, 1950), (-900, 700, 240, 180, .4, 1930), (-1300, 1000, 260, 200, .4, 1950), (-1300, -1400, 280, 200, 1.05, 1950), (-300, -1500, 260, 180, 1.05, 1930), (200, -1600, 220, 160, 1.05, 1950), (-700, -1500, 220, 180, 1.05, 1950), (-300, -900, 200, 150, 1.05, 1920), (100, -120, 200, 130, 1.05, 1906), (300, 330, 160, 120, .6, 1906), (-800, 100, 220, 170, .7, 1920))]
walls = [{**ro.walls[1], 'from': A, 'to': 1271, 'gates': []}]
boats = [{'model': 'galley', 'x': x, 'z': z, 'rot': 1.2, 'from': 1270, 'to': 1271} for x, z in ((960, -230), (1010, -170), (1060, -110), (900, -170), (940, -90))] + [{'model': 'dhow', 'x': x, 'z': z, 'rot': r, 'from': A, 'to': 1940} for x, z, r in ((860, -60, .5), (560, 420, 2.1), (1180, -330, -.7))]
far = [{**ro.far[0], 'from': A, 'to': LAST}]
notes = [
  {'x': 700, 'z': -330, 'h': 10, 'name': 'Siege of 1270', 'info': 'After the king died, the Crusaders made peace and sailed home. The defences of Carthage were then pulled down.', 'sure': 'Known from written sources.', 'from': 1270, 'to': 1290},
  {'x': -640, 'z': -935, 'h': 9, 'name': 'La Malga', 'info': 'A village of farmers. They lived inside and on top of the old Roman water tanks.', 'sure': 'The village is known. Its houses are imagined.', 'from': 1540, 'to': 1950},
  {'x': -545, 'z': 440, 'h': 9, 'name': 'Douar Chott', 'info': 'A village of farmers next to the old circus. By the 19th century only two villages were left at Carthage.', 'sure': 'The village is known. Its houses are imagined.', 'from': 1540, 'to': 1950},
  {'x': 0, 'z': -90, 'h': 12, 'name': 'Modern Carthage', 'info': 'The first European villas came in 1906 and the town was founded on 15 June 1919. In 2014 it had 17,010 people by one source and 24,216 by another.', 'sure': 'Every house stands on its real outline from the map of today. The year and the height of each house are imagined.', 'from': 1919},
  {'x': 700, 'z': -560, 'h': 10, 'name': 'Park of the baths', 'info': 'After the Second World War the ground round the Antonine Baths became an open museum with the churches of Dermech.', 'sure': 'Known. The trees are imagined.', 'from': 1946},
  {'x': 520, 'z': -930, 'h': 11, 'name': 'Park of the Roman villas', 'info': 'A park on the hill with the Villa of the Aviary, other Roman houses and the mosaic of the horses.', 'sure': 'Known. The trees are imagined.', 'from': 1960}]
spec = {
  'id': 'carthage3', 'name': 'Carthage', 'years': [A, LAST - 1], 'level': 'marks', 'kit': 'medina', 'pinkFrom': 1800, 'climate': 'med', 'lat': 36.85, 'lm': ['carthage', 'carthage2'],
  'lively': 1, 'half': 1800, 'dem': land['dem'], 'low': 1.7, 'beach': 12, 'open': 'es', 'folk': 30, 'trees': 2, 'clear': 5,
  'eras': [{'to': 1271, 'kit': 'medina', 'folk': 14, 'trees': 2.6, 'sub': 'A fort and villages among the ruins'}, {'from': 1271, 'to': 1500, 'kit': 'mudvillage', 'folk': 6, 'trees': 3, 'sub': 'Farmers in the ruins'}, {'from': 1500, 'to': 1535, 'kit': 'medina', 'folk': 26, 'trees': 2.4, 'sub': 'A village of 500 peasants'},
    {'from': 1535, 'to': 1840, 'kit': 'medina', 'folk': 8, 'trees': 3, 'sub': 'Two villages among the ruins'}, {'from': 1840, 'to': 1906, 'kit': 'medina', 'folk': 14, 'trees': 2.4, 'sub': 'Palaces, a chapel and diggers in the ruins'}, {'from': 1906, 'to': 1957, 'kit': 'villa', 'folk': 34, 'trees': 4, 'sub': 'A garden suburb on the railway'}, {'from': 1957, 'kit': 'villa', 'fauna': ['cat', 'dog'], 'folk': 44, 'trees': 7, 'sub': 'A quiet suburb of Tunis over the ruins'}],
  'hills': [], 'water': water, 'walls': walls, 'streets': streets, 'plazas': plazas, 'treeRows': rows, 'districts': districts, 'houses': houses, 'fields': fields, 'landmarks': landmarks, 'notes': notes, 'boats': boats, 'far': far, 'horizon': [{'prof': land['skyline']}],
  'spawns': [{'to': 1271, 'x': 880, 'z': -640, 'yaw': -2.4}, {'from': 1271, 'to': 1840, 'x': -470, 'z': 330, 'yaw': .6}, {'from': 1840, 'to': 1884, 'x': -60, 'z': -328, 'yaw': -.9}, {'from': 1884, 'x': -96, 'z': -388, 'yaw': .88}],
  'known': [
    'Places and distances are real: the shore, the hills, the lagoons, the streets and the outline of every modern house are from the map of today',
    'A fort stood here until 1270, when the army of King Louis IX took it. Its defences were pulled down afterwards',
    'A village with a mosque, a school, about twenty shops and 500 peasants in the early 16th century, destroyed by Spanish soldiers',
    'The villages of La Malga and Douar Chott, and homes inside the Roman water tanks',
    'The Zarrouk palace, the chapel of Saint Louis from 1841 and the cathedral of 65 by 30 metres from 1890',
    'The railway line and its stations, the museums, the American cemetery, the presidential palace from 1969 and the mosque from 2003 with its minaret of 55 metres'],
  'guess': [
    'The year, height, colour and windows of each modern house, and the year of each street',
    'The place and form of the old fort, of the camp of 1270, of the Turkish fort and of the village mosque',
    'The houses of the old villages',
    'The form and size of the chapel of Saint Louis, and the heights and details of the cathedral, palaces, museums and mosque',
    'The fields of the American cemetery are drawn closer together, because the scene ends there',
    'Which way each modern house faces, its garden wall, gate and plants, the shops, the parked cars and the pavements. Wires and shop signs are left out',
    'The open places, wells, stalls and people of the old villages',
    'How much of each ruin stood in a given year'],
  'sources': [['Carthage', 'https://fr.wikipedia.org/wiki/Carthage'], ['Eighth Crusade', 'https://en.wikipedia.org/wiki/Eighth_Crusade'], ['Cathédrale Saint-Louis de Carthage', 'https://fr.wikipedia.org/wiki/Cath%C3%A9drale_Saint-Louis_de_Carthage'], ['Palais Zarrouk', 'https://fr.wikipedia.org/wiki/Palais_Zarrouk'], ['Palais présidentiel de Carthage', 'https://fr.wikipedia.org/wiki/Palais_pr%C3%A9sidentiel_de_Carthage'], ['Chapelle Sainte-Monique de Carthage', 'https://fr.wikipedia.org/wiki/Chapelle_Sainte-Monique_de_Carthage'], ['Musée océanographique de Salammbô', 'https://fr.wikipedia.org/wiki/Mus%C3%A9e_oc%C3%A9anographique_de_Salammb%C3%B4'], ['Cimetière américain de Carthage', 'https://fr.wikipedia.org/wiki/Cimeti%C3%A8re_am%C3%A9ricain_de_Carthage'], ['Streets, houses and shore: © OpenStreetMap contributors, Overture Maps, Microsoft, Google', 'https://www.openstreetmap.org/copyright'], ro.spec['sources'][-1]],
}
if __name__ == '__main__':
    docid.tag(spec['landmarks'], docid.ROMAN, docid.MODERN)
    json.dump(spec, open(R + 'site/cities/carthage3.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('carthage3.json', len(landmarks), 'landmarks', len(houses), 'houses', len(streets), 'streets', line[:3], [(round(h['x']), round(h['z']), h['rot']) for h in halts])
