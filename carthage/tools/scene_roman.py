#!/usr/bin/env python3
"""Writes site/cities/carthage2.json: Carthage from the new colony of 29 BC on, from the numbers in carthage/doc/roman.md.

Same ground, shore and origin as scene_punic.py. IDs in the comments (R20 ...) are those of carthage/LIST.md; what is a guess is said in data/models.txt.
The street grid: decumani run to the sea along U, cardines along V. The direction is measured on the pier row of the aqueduct, the walls of the Villa
of the Aviary, the walls of the Bordj Djedid cisterns and the arena of the amphitheatre, which agree within one degree. Needs shapely.
"""
import json, math
import docid
from shapely.geometry import Polygon, LineString, box, MultiPolygon
from shapely.affinity import affine_transform
from scene_punic import R, land, old, CX, CZ, RO, RI, rect, quayrot
BC, LAST = -29, 901
VAN, BYZ, ARAB = 439, 533, 698
A0 = math.radians(29.8); U, V = (math.cos(A0), math.sin(A0)), (math.sin(A0), -math.cos(A0))
O = (-110, -390)                                                      # the crossing of the two main streets on Byrsa (R02, R04)
G = math.pi / 2 - A0                                                  # rot that turns a front to the sea along the decumani; +x then runs up the cardines
SOUTH, NORTH, LANDW = G - math.pi / 2, G + math.pi / 2, G + math.pi   # fronts down and up the cardines, and inland
uv = lambda u, v: (round(O[0] + U[0] * u + V[0] * v, 1), round(O[1] + U[1] * u + V[1] * v, 1))
PU, PV = 41, 147                                                      # one block and its street: 35 and 141 m, streets 6 m

sea_p = Polygon(old).buffer(0); ground = box(-1790, -1790, 1790, 1790).difference(sea_p.buffer(20))
uvbox = lambda u0, v0, u1, v1: Polygon([uv(u0, v0), uv(u1, v0), uv(u1, v1), uv(u0, v1)])
port = Polygon([(-190, 700), (-165, 520), (-120, 390), (30, 318), (190, 400), (222, 520), (205, 1140), (205, 1500), (-60, 1500), (-60, 1130), (-200, 1080)])
def polys(g):
    """a shape as simple rings for the engine"""
    g = g.simplify(3); return [[[round(x), round(z)] for x, z in p.exterior.coords[:-1]] for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' and p.area > 900]
b0 = ((893 - O[0]) * U[0] + (-520 - O[1]) * U[1], (893 - O[0]) * V[0] + (-520 - O[1]) * V[1])   # the baths in street coordinates
core = lambda *b: uvbox(*b).intersection(ground).difference(port).difference(uvbox(b0[0] - 20, b0[1] - 118, b0[0] + 400, b0[1] + 118))
corner = uv(3, 3)                                                     # where four blocks meet: half a street from the axis
def grid(shape, a, b, **k): return [{'poly': p, 'angle': round(G, 4), 'block': [141, 35], 'lane': 6, 'grid': corner, 'ends': 13, **k, 'from': a, 'to': b} for p in polys(shape)]

S1 = core(-240, -430, 1500, 440)
S2 = core(-480, -735, 1500, 735)
S3 = core(-520, -882, 1500, 882)
off = affine_transform(box(-32, -26, 32, 26), [math.cos(G), math.sin(G), -math.sin(G), math.cos(G), -690, -905])   # R57 keeps its ground free of houses
WEST = core(-890, -590, -520, 882).difference(off)
SUBN = core(-240, 882, 700, 1030); SUBS = core(330, -1240, 900, -888)
S5 = core(0, -735, 1500, 735)
S6 = core(120, -588, 1500, 735)
districts = [{'poly': polys(port.intersection(ground))[0], 'density': .0001, 'green': .05, 'from': BC, 'to': LAST}]
districts += grid(S1, BC, 60, floors=[1, 2], density=.72, green=.3)
districts += grid(S2, 60, 145, floors=[1, 3], density=.86)
districts += grid(S3, 145, VAN, floors=[1, 4], density=.93) + grid(WEST, 145, VAN, floors=[1, 2], density=.45, green=.6) + grid(SUBS, 145, VAN, floors=[1, 2], density=.7)
districts += grid(S3, VAN, BYZ, floors=[1, 3], density=.72, green=.5) + grid(SUBS, VAN, BYZ, floors=[1, 2], density=.5)
districts += grid(S5, BYZ, ARAB, floors=[1, 2], density=.62, green=.6)
districts += grid(S6, ARAB, LAST, floors=[1, 2], density=.3, green=.6, ruin=1) + grid(core(-480, -735, 120, 735), ARAB, LAST, floors=[1, 1], density=.14, green=.6, ruin=1)
districts += [{'poly': [[-560, -900], [-440, -900], [-400, -960], [-430, -1010], [-560, -1000]], 'angle': .35, 'block': [26, 22], 'lane': 4, 'organic': .8, 'floors': [1, 1], 'density': .6, 'green': .6, 'kit': 'mudvillage', 'from': ARAB, 'to': LAST}]
country = polys(box(-1780, -1780, 1300, 1500).intersection(ground).difference(uvbox(-900, -900, 1500, 1040)).difference(port.buffer(60)))
for a, b, n in ((BC, 60, 90), (60, VAN, 190), (VAN, ARAB, 110), (ARAB, LAST, 30)):
    big = sum(Polygon(p).area for p in country)
    for p in country:
        k = round(n * Polygon(p).area / big)
        if k > 2: districts.append({'poly': p, 'scatter': k, 'floors': [1, 2] if a < VAN else [1, 1], 'green': .6, 'from': a, 'to': b, **({'ruin': .7} if a == ARAB else {})})

# ----- streets (R02): the two axes and the other decumani; the lanes between the blocks are drawn by the grid itself
plat = uvbox(-128, -92, 128, 92)
def street(a, b, shape, w, y0, y1, **k):
    g = LineString([a, b]).intersection(shape).difference(plat); o = []
    for l in (g.geoms if hasattr(g, 'geoms') else [g]):
        if l.length > 40: o.append({'pts': [[round(x, 1), round(z, 1)] for x, z in l.coords], 'w': w, 'paved': 1, 'from': y0, 'to': y1, **k})
    return o
streets = []
for shape, y0, y1 in ((S1, BC, 60), (S2, 60, 145), (S3.union(WEST), 145, VAN), (S3, VAN, BYZ), (S5, BYZ, ARAB)):
    sh = shape.buffer(4).union(port.intersection(uvbox(-900, -900, 1500, 0)) if y0 >= 60 else shape).buffer(0)
    for i in range(-6, 7):
        n = len(streets); streets += street(uv(-900, i * PV), uv(1500, i * PV), sh.difference(port), 9 if i == 0 else 6, y0, y1, front=False)
        if i == 0:
            for s in streets[n:]: s['name'] = 'Decumanus maximus'
    n = len(streets); streets += street(uv(0, -900), uv(0, 1100), sh.difference(port), 9, y0, y1, front=False)
    for s in streets[n:]: s['name'] = 'Cardo maximus'
    for u in (246, 451, 656): streets += street(uv(u, -900), uv(u, 1100), sh.difference(port), 6, y0, y1, front=False)
roads = [[uv(-900, 0), (-1300, -900), (-1795, -1010)], [uv(0, 890), (430, -1420), (720, -1790)], [uv(0, -890), (-640, 640), (-1200, 800), (-1795, 960)], [uv(451, -900), (-60, 1160), (-140, 1420), (-300, 1600)]]
streets += [{'pts': [list(p) for p in r], 'w': 6, 'from': BC, 'front': False, 'props': False} for r in roads[:3]]

T = lambda a, b, s, **k: {'from': a, 'to': b, 'state': s, **k}
def lm(model, p, rot=G, a=BC, b=LAST, **k): return {'model': model, 'x': round(p[0], 1), 'z': round(p[1], 1), 'rot': round(rot, 4), 'from': a, 'to': b, **k}
def ruined(y, **k): return [T(y, LAST, 'ruin', **k)]
AM = (-907, -705)
DA = math.atan2(129, -76)                                            # B01: from the apse to the court, north-east. Direction and centre fit the outline on the map of today (106 by 53 m, bearing 58)
def dp(x, z): return (round(549 + x * math.cos(DA) + z * math.sin(DA), 1), round(-1321 - x * math.sin(DA) + z * math.cos(DA), 1))
def dm(up, u): return (round(630 + V[0] * up + U[0] * u, 1), round(-585 + V[1] * up + U[1] * u, 1))   # metres up the cardo and towards the sea from Dermech I
landmarks = [
  # R03, R04, R05, R08, R09, R10, R11, R13, R15
  lm('carthage2_forum', O, y=57.5, blend=20, lh=12, name='Byrsa forum', info='The Romans cut off the top of the hill and held the earth with great walls. On the platform, about 160 metres wide, lay two paved squares of 13,000 and 12,000 square metres with columns around them.',
     sure='The levelling, the width and the size of the squares are from excavations. The columns, statues and halls are drawn simply.',
     states=[T(BC, 0, 'build', info='The top of the hill is being cut away for the main square of the new colony. The rubble was pushed down the slopes, in places more than 8 metres deep, and it buried the old Punic houses.'), T(ARAB, 800, 'ruin', name='Ruins of the Byrsa', info='The old Roman square is empty and its stones are carried away.'), T(800, LAST, 'ruin', name='Ruins of the Byrsa', info='The old Roman square is empty and its stones are carried away.')]),
  # R06: 26 by 57 metres
  lm('temple', uv(-38, 0), y=57.5, w=26, d=57, h=13, n=6, podium=3.4, run=9, style='ionic', col='#ece6d8', ccol='#ece6d8', cella='#e6d9bd', frieze='meander', rc='#b9694a', a=-15, b=500, name='Great temple', info='The main temple of the forum, 26 by 57 metres, with columns on all sides. The whole square was laid out to fit it. It was destroyed in the 5th or 6th century.', sure='Its size and age are from excavations. Its spot on the platform and its height are imagined.'),
  # R07
  lm('carthage2_basilica', uv(95, 0), LANDW, y=57.5, blend=1, w=120, d=30, name='Judicial basilica', a=0, info='A long hall with rows of columns for the law courts, on the edge of the forum. Below it stood the great wall with half-round niches that held up the hill.', sure='The basilica and the wall are known. The size of the hall is imagined.', states=ruined(ARAB, info='Only the floor and broken columns of the great hall are left.')),
  # R16, R17, R19: on the slope towards the sea
  lm('carthage2_augusta', uv(168, 62), name='Temple of the Gens Augusta', a=5, b=ARAB, info='A small temple for the family of Augustus. Its marble altar was found in 1916 on the slope of Byrsa.', sure='The altar and the area are known. The temple is imagined.'),
  lm('temple', uv(168, -62), w=13, d=20, h=7, n=4, podium=2, run=5, style='ionic', per=False, col='#ece6d8', ccol='#ece6d8', rc='#b9694a', a=60, b=410, name='Metroon', info='A temple of Cybele, the Great Mother, stood on the slope of Byrsa.', sure='The temple is known from sources. Its form, spot and dates are imagined.'),
  # R20, R21
  lm('carthage2_theater', (383, -879), SOUTH, a=115, blend=16, name='Theatre', info='An open-air theatre of the 2nd century for about 5,000 people. Its seats rest on the hill. It was repaired in the 4th century.', sure='The place and dates are known. The stage front is imagined.', states=[T(115, 125, 'build'), T(VAN, LAST, 'ruin', info='The Vandals destroyed the theatre early. People later lived in its ruins.')]),
  lm('carthage2_odeon', (474, -1003), NORTH, a=200, blend=16, name='Odeon', info='A hall for music and poetry contests, built back to back with the theatre under Septimius Severus or later in the 3rd century.', sure='The place and dates are known. Its roof is imagined.', states=[T(200, 208, 'build'), T(VAN, LAST, 'ruin', info='The concert hall is a shell without its roof.')]),
  # R22: more than 200 by 100 metres
  lm('carthage2_baths', (893, -520), blend=14, a=145, name='Antonine Baths', info='The largest Roman baths in Africa, built on the shore from 145 to 162. They were more than 200 metres long and 100 metres wide, and the vaults of the cold hall rose more than 29 metres.', sure='The place, size and dates are known. The upper parts are drawn simply.',
     states=[T(145, 162, 'build', info='The great baths by the sea are being built under Emperor Antoninus Pius.'), T(400, 638, 'changed', info='Part of the vaults of the cold hall fell around 400. The baths stayed in use, in a smaller form.', sure='The fall of the vaults is known. Sources disagree on when the baths closed.'), T(638, LAST, 'ruin', info='The great baths are a ruin by the sea.')]),
  # R24: the arena is measured on the map
  lm('carthage2_amphitheater', AM, a=100, b=230, w=120, d=93, blend=18, name='Amphitheatre', info='The arena for fights and animal hunts. The first building measured 120 by 93 metres. Its arena is 65 metres long.', sure='Place, direction and size are from excavations and the map of today. The outer wall is imagined.', states=[T(100, 112, 'build')]),
  lm('carthage2_amphitheater', AM, a=230, w=156, d=128, blend=18, name='Amphitheatre', info='In the 3rd century the building was enlarged to 156 by 128 metres, with room for about 30,000 people.', sure='Place, direction and size are from excavations and the map of today. The outer wall is imagined.',
     states=[T(540, ARAB, 'ruin', lv=1, info='The games are over and people take stone from the empty amphitheatre.', sure='The date when it was given up is imagined.'), T(ARAB, LAST, 'ruin', lv=.6, info='Much of its stone has been taken away.')]),
  # R26: 580 by 129 metres, track 496 by 77.5
  lm('carthage2_circus', (-1017, -117), .698, a=150, blend=30, name='Circus', info='The chariot race track, one of the largest of the empire. The building was 580 metres long and 129 metres wide. A statue of Cybele on a lion stood in the middle, as on the mosaic found in Carthage.', sure='Place and size are known. Its direction follows the flattest ground and is imagined. Sources disagree on its date.', states=[T(150, 165, 'build'), T(560, ARAB, 'ruin', lv=1, info='The race track stands empty and is used as a source of stone.', sure='The date when racing stopped is imagined.'), T(ARAB, LAST, 'ruin', lv=.5, info='The race track is a long hollow in the ground with a few broken walls.')]),
  # R27, R28, R30
  lm('carthage2_cisterns', (-553, -1061), a=60, blend=14, name='La Malga cisterns', info='Fifteen vaulted tanks side by side, each 102 metres long and 7.4 metres wide. First they stored rain, and from about 131 the water of the aqueduct.', sure='Place and size are known. The direction follows the street grid and is imagined.', states=[T(60, 70, 'build'), T(ARAB, LAST, 'ruin', info='The water was cut in 698 and the vaults are slowly breaking.')]),
  lm('carthage2_cisterns', (840, -787), a=100, w=113, d=30, n=18, vents=3, blend=10, name='Bordj Djedid cisterns', info='Eighteen vaulted basins side by side. They stored 25 to 30 million litres and fed the Antonine Baths.', sure='The place, the number and the length of the walls are known. The date is not known, only that they are older than the baths.', states=[T(100, 110, 'build'), T(ARAB, LAST, 'ruin')]),
  lm('carthage2_aqueduct', (-1206, -1043), .06, w=1160, h=9, lh=16, a=120, nopad=1, name='Zaghouan aqueduct', info='It carried spring water from the mountain of Zaghouan to Carthage. With its branches it was 132 kilometres long, 17 of them on arches. In the plain west of the city the arches were up to 20 metres high.', sure='The aqueduct is known. Its last stretch to the cisterns is imagined.', states=[T(120, 131, 'build'), T(ARAB, LAST, 'ruin', info='The conquerors cut the water in 698. The arches still march over the fields.')]),
  lm('carthage2_aqueduct', (533, -975), G, w=135, h=6, lh=11, a=131, name='Aqueduct piers', info='A row of piers still stands here. They carried water past the odeon.', sure='The place and direction of the row are on the map of today. Its height is imagined.', states=ruined(ARAB)),
  # R31 to R39, R41: buildings and houses
  lm('carthage2_columns', (20, -751), a=130, name='Building with columns', info='A great hall with twin columns and mosaic floors. Its columns were raised again in the 1920s.', sure='The place is known. Scholars disagree on the date and the use. The upper parts are imagined.', states=ruined(560)),
  lm('carthage2_villa', (66, -790), SOUTH, a=300, b=LAST, name='House of the Horses', info='A rich house beside the hall with columns. Its floor of 12 by 9 metres shows race horses in small squares.', sure='The floor is known. The house is imagined.', states=ruined(560)),
  lm('carthage2_rotunda', (255, -868), a=180, name='Round monument', info='A round building on a square base. No one knows what it was for.', sure='The place and the plan are known. Its size, height, roof and date are imagined.', states=ruined(560)),
  lm('carthage2_villa', (571, -905), SOUTH, a=160, name='Villa of the Aviary', info='A rich house with a square garden court and columns of pink marble. It is named after its mosaic full of birds.', sure='The place, direction and court are known. The upper parts are imagined.', states=ruined(VAN)),
  lm('carthage2_villa', (573, -830), SOUTH, a=160, name='House of the Cryptoporticus', info='A house on the hillside with a vaulted passage under its terrace.', sure='The place is known. The form is imagined.', states=ruined(VAN)),
  lm('carthage2_villa', (257, -683), SOUTH, a=200, name='House of the Boar Hunt', info='A Roman house named after its mosaic.', sure='The place is known. The form and date are imagined.', states=ruined(600)),
  lm('carthage2_villa', (185, -638), SOUTH, a=200, name='House of the Chariot Race', info='A Roman house named after its mosaic.', sure='The place is known. The form and date are imagined.', states=ruined(600)),
  lm('carthage2_villa', (159, -494), SOUTH, a=150, name='Roman house', info='Remains of a Roman house were found on this land.', sure='The place is known. The form and date are imagined.', states=ruined(600)),
  lm('carthage2_villa', (1254, -982), a=150, name='Houses of Amilcar', info='Roman houses stood on this slope above the sea.', sure='The place is known. The form and date are imagined.', states=ruined(600)),
  lm('carthage2_villa', (-655, -985), a=200, name='House of Scorpianus', info='The house of a chariot driver, near the cisterns and the cemetery of the officials.', sure='The area is known. The exact spot, form and date are imagined.', states=ruined(600)),
  # R40
  lm('carthage_spring', (985, -690), .5, a=BC, b=ARAB, name='Fountain of the Thousand Amphorae', info='A room partly cut in the rock gathered the water of the spring. A passage 20 metres long led to it. About 2,000 jars were found beside it.', sure='The passage and the jars are from excavations. The form and exact spot are imagined.'),
  # R46, R48, R49, R61
  lm('carthage2_serapeum', (470, -567), a=110, b=400, name='Temple of Serapis', info='A temple for the Egyptian god Serapis, from the early 2nd century. It may have covered 1,244 square metres.', sure='The street corner is what the study proposes. The form and end date are imagined.', states=[T(110, 115, 'build')]),
  lm('carthage2_caelestis', uv(-390, 330), a=165, b=421, name='Temple of Juno Caelestis', info='The temple of the great goddess of Carthage, the Roman form of Tanit, founded under Marcus Aurelius. It was closed in 399, became a church, and was torn down in 421.', sure='The dates are from the sources. Its place was never found; spot and form are imagined.', states=[T(165, 172, 'build'), T(399, 421, 'changed', name='Church in the temple of Caelestis')]),
  lm('temple', (-262, 945), math.pi / 2, w=13, d=20, h=6.6, n=4, podium=1.8, run=4, style='ionic', per=False, col='#e6dcc6', rc='#b9694a', a=100, b=400, name='Temple of Saturn', info='The Romans built a temple of Saturn over the old burial ground of the Tophet.', sure='The temple is known from sources. Its form and dates are imagined.'),
  lm('carthage_work', (-205, 985), 1.2, a=100, b=VAN, kind='kiln', w=30, d=22, seed=21, name='Kilns and stores', info='Kilns and storehouses covered part of the old Tophet.', sure='They are known from excavations. Their arrangement is imagined.'),
  lm('carthage_tophet', (-240, 952), math.pi / 2, a=BC, b=100, w=86, d=70, state='ruin', name='The old Tophet', info='The sacred burial ground of Punic Carthage. No one uses it any more.', sure='The place and size are from excavations.'),
  # R53 to R56: the harbours
  lm('carthage2_harbor', (CX, CZ), 0, a=BC, b=186, y=2.2, round=RO + 42, blend=40, r=RO + 9, ri=50, state='ruin', lh=9, name='The old war harbour', info='The basin that once hid the Punic fleet is quiet. Its ship sheds have fallen.', sure='Its state in these years is imagined.', states=[T(BC, 186, 'ruin')]),
  lm('carthage2_harbor', (CX, CZ), 0, a=186, y=2.2, round=RO + 42, blend=40, r=RO + 9, ri=50, lh=16, name='Roman round harbour', info='Under Emperor Commodus the harbour got a new round square with columns. A temple and an eight-sided building stood on the island. The grain fleet of Africa was set up in 186.', sure='Place, temple and eight-sided building are from excavations. The columns around the basin are drawn simply.', states=[T(186, 192, 'build'), T(ARAB, LAST, 'ruin', info='The harbour was destroyed in 698, and Tunis became the port.')]),
  lm('warehouse', (-112, 880), quayrot if quayrot > 0 else quayrot + math.pi / 2, a=30, b=ARAB, w=120, d=15, name='Merchant harbour', lx=70, lh=9, info='Trading ships moored here, in the old Punic merchant harbour. After an earthquake in 306 its quays were paved again.', sure='The basin is known. The stores are imagined.'),
  lm('warehouse', (146, 900), -math.pi / 2, a=30, b=ARAB, w=84, d=14), lm('warehouse', (146, 1010), -math.pi / 2, a=30, b=ARAB, w=84, d=14), lm('warehouse', (-146, 1010), math.pi / 2 - .23, a=60, b=ARAB, w=70, d=14),
  # R57, R58, R60: the dead outside the city
  lm('carthage2_officiales', (-690, -905), a=60, b=ARAB, name='Cemetery of the officials', info='Workers of the emperor were buried here under small pillars of plaster, with the ashes in urns inside. Two tombs had carved plaster walls.', sure='The pillars and the two tombs are from excavations. The exact spot and the rows are imagined.'),
  lm('carthage2_officiales', (534, -1294), a=60, b=385, w=30, d=22, name='Old cemetery', info='Jars with the dead were placed in a tomb here before the church was built.', sure='Known from excavations. The surface is imagined.'),
  # B01, B05, B06, B07, B28: the axis of the great church is measured on the map of the ruins (bearing 60 degrees)
  lm('carthage2_damous', dp(0, 0), DA, y=40, a=390, blend=16, name='Damous el Karita', info='The largest group of churches known in Carthage, outside the walls. The great church was 65 metres long and 45 wide, with nine aisles and columns of green marble. In front lay a half-round court with a fountain and a small chapel shaped like a clover leaf.', sure='Size, direction, aisles and court are from excavations. The heights and the roof over the crossing are imagined.',
     states=[T(390, 398, 'build'), T(620, ARAB, 'changed', info='In its last form the great church was much smaller, with three aisles and five bays. No one knows why it shrank.', sure='The smaller last form is known. Its date is an estimate.'), T(ARAB, LAST, 'ruin', info='Rows of broken columns mark the great church.')]),
  lm('carthage2_damous2', dp(-43, -34), DA, y=40, a=430, name='Second church of Damous el Karita', info='A smaller church of 36 by 25 metres, with a square baptistery and a six-sided basin of green marble.', sure='The size is from excavations. The exact spot and the date are imagined.', states=ruined(ARAB)),
  lm('carthage2_hall', dp(-6, -88), DA, y=40, w=24, d=16, a=405, b=ARAB, name='Secretarium', info='In a building between the great church and the round chapel the bishops of Africa met for their councils.', sure='That it stood between the two is known. Its form is imagined.'),
  lm('carthage2_graves', dp(48, 10), DA, a=390, w=30, d=84, fill=.55, seed=18, name='Christian cemetery', info='Thousands of people were buried around and inside the church. By 1892 about 14,000 pieces of their inscriptions had been found.', sure='The number is from excavations. The rows of graves are imagined.'),
  lm('carthage2_graves', dp(0, 66), DA, a=390, w=60, d=24, fill=.45, seed=19),
  # B02
  lm('carthage2_tholos', (437, -1250), DA, a=400, blend=8, name='Rotunda of Damous el Karita', info='Two stairs led down to a round room under the ground, 9 metres wide, with 16 columns of pink marble. Pilgrims may have visited the grave of a martyr here. Above stood a round building with a passage around it.', sure='The room under the ground is known. The upper building is drawn from proposals of scholars.', states=[T(400, 405, 'build'), T(ARAB, LAST, 'ruin')]),
  # B08, B23
  lm('carthage2_crypt', (1107, -1568), math.pi / 2, w=6, d=9, a=370, b=390, name='Chapel of Saint Cyprian', info='Augustine writes that his mother Monica spent a night in a place of Saint Cyprian by the sea, when he left for Rome in 383.', sure='The visit is known from his book. That it was here is likely. The form of the chapel is imagined.'),
  lm('carthage2_church', (1107, -1568), math.pi / 2, a=390, w=35.55, d=71.3, nw=11.2, k=3, bays=14, ap=4.8, court=26, h=6.4, up=5.8, blend=12, lh=17, name='Basilica of Saint Cyprian', info='A great church above the sea, outside the walls. With its apse it was 81 metres long and 35.5 metres wide. The columns came from older buildings, and a court with columns lay in front.', sure='Size and place are from excavations. The name is likely but not proven. One study counts seven aisles, another five.', states=[T(390, 396, 'build'), T(ARAB, LAST, 'ruin')]),
  # B09, B10, B11, B12
  lm('carthage2_dermech', (630, -585), LANDW, a=430, name='Dermech basilica', info='A church with five aisles, 35.5 by 21 metres. Every column was taken from an older building, so they have many colours. The door was on the long south side.', sure='The plan, size and place are known. Sources date it between the late 4th and the 6th century.',
     states=[T(430, 550, 'whole'), T(550, ARAB, 'changed', info='In late Byzantine times a baptistery with a basin of white marble and a small chapel were added on the north side.', sure='The rooms and their sizes are known. The year is an estimate.'), T(ARAB, LAST, 'ruin', info='The church burned. The digger believed it happened in 698.')]),
  lm('carthage2_church', dm(66, -8), LANDW, a=480, w=18, d=30, nw=9.8, k=1, bays=7, ap=3.6, h=5.6, up=4.4, mat='rubble', col='#dcc6a0', name='Second Dermech church', info='A church with three aisles and floors with patterns and birds.', sure='Width, nave and aisles are measured. The length is 20 or 30 metres. The exact spot is imagined.', states=ruined(ARAB, seed=6)),
  lm('carthage2_church', uv(735, 748), G, a=520, w=17.5, d=46.5, nw=8.6, k=1, bays=11, ap=3.4, ap2=1, h=5.4, up=4.2, mat='rubble', col='#dcc6a0', name='Third Dermech church', info='A long narrow building with an apse at both ends, north-west of the baths. It may have been two grave chapels facing each other.', sure='The size is known. The exact spot and the date are imagined.', states=ruined(ARAB, seed=7)),
  # B13, B14, B15
  lm('carthage2_church', (14, 122), G, a=385, b=540, w=20, d=30, nw=9, k=1, bays=7, name='Church with columns', info='A church of the late 4th century stood here before the larger one.', sure='The church is known. Its size and form are imagined.'),
  lm('carthage2_church', (14, 122), G, a=540, w=25, d=36, nw=9.4, k=2, bays=8, ap2=1, name='Carthagenna church', info='A church of the 6th century with five aisles, two apses and a baptistery.', sure='The place, the aisles and the two apses are known. Its size is imagined.', states=[T(540, 546, 'build'), T(ARAB, LAST, 'ruin', seed=8)]),
  lm('carthage2_villa', (-18, 92), SOUTH, a=370, name='House of the Greek Charioteers', info='A house around a court with columns. Its mosaic shows four chariot drivers with Greek names, one for each team: blue, white, green and red.', sure='The house and mosaic are known. Its upper parts and exact spot are imagined.', states=ruined(600)),
  # B16, B17, B18
  lm('carthage2_crypt', (900, -1010), G, a=586, w=3, d=6.6, name='Chapel of Asterius', info='A small grave chapel cut partly into the rock, 6.6 by 3 metres. In 1951 it was moved to the park of the Antonine Baths.', sure='The size is known, and that it stood on this plateau. The exact spot is imagined.', states=ruined(ARAB)),
  lm('carthage2_crypt', uv(690, 585), LANDW, a=560, w=4, d=6.5, name='Chapel of Redemptus', info='A small plain grave chapel, 6.5 by 4 metres, with the name of Redemptus.', sure='The size is known. The date and the exact spot are imagined.', states=ruined(ARAB)),
  lm('carthage2_monastery', dm(64, 44), LANDW, a=540, name='Monastery of Saint Stephen', info='A monastery north of the Dermech church. It was lost when the railway was built.', sure='Only its place is known. Its form and date are imagined.', states=ruined(ARAB)),
  # B19
  lm('carthage2_church', (-518, 683), math.atan2(math.sin(math.radians(157.5)), -math.cos(math.radians(157.5))), a=420, w=25.6, d=46.6, nw=12, k=1, bays=10, name='Bir el Knissia', info='A cemetery church in the south of the city, 46.6 by 25.6 metres, with three aisles. Each side aisle was 6.8 metres wide.', sure='The size and direction were measured in the excavation of 1923. The date and the height are imagined.', states=ruined(ARAB, seed=12)),
  # B24, B25
  lm('carthage2_huts', (376, -867), 0, a=VAN + 5, b=ARAB, w=22, d=20, n=6, seed=4, name='Homes in the theatre', info='After the Vandals ruined the theatre and the odeon, poor people lived in the ruins.', sure='Known from excavations. The huts are imagined.'),
  lm('carthage2_huts', (480, -1013), 0, a=VAN + 5, b=ARAB, w=20, d=18, n=5, seed=5),
  lm('carthage2_graves', (-1060, -66), .698, a=600, b=ARAB, w=22, d=80, poor=1, fill=.4, seed=21, name='Graves in the circus', info='In the 7th century poor people lived in the empty race track and buried their dead there. The bones show hunger.', sure='Known from excavations. The exact spots are imagined.'),
  # B27
  lm('carthage2_villa', (960, -985), SOUTH, a=440, name='House of the Lady of Carthage', info='A rich house on the Sayda hill. The famous mosaic of the Lady of Carthage was found here in 1953.', sure='The hill and the mosaic are known. The exact spot and the house are imagined.', states=ruined(ARAB)),
]
RF = lambda x, z, w, dd, n, seed, a, b, **k: lm('carthage2_ruinfield', (x, z), 0, a=a, b=b, w=w, d=dd, n=n, seed=seed, **k)
landmarks += [  # what was left of the Punic city, until the new one grew over it
  RF(80, 130, 240, 200, 90, 34, BC, 60, burnt=1, lh=9, name='Burned city', info='Between the new colony and the harbours the ruins of Punic Carthage still lie open.', sure='The ruins are imagined from the destruction of 146 BC.'), RF(-280, 330, 220, 260, 70, 35, BC, 60, burnt=1), RF(300, 180, 140, 160, 40, 36, BC, 60, burnt=1),
  RF(-260, -60, 200, 180, 50, 37, BC, 60, burnt=1), RF(380, -700, 200, 120, 34, 38, BC, 60, burnt=1),
  RF(260, -300, 300, 240, 60, 51, ARAB, LAST, drums=40, rh=3, lh=9, name='Fallen city', info='Carthage was abandoned after 698. Its columns and cut stones went to other cities.', sure='The taking of stone is known. The ruins you see are imagined.'), RF(250, 40, 220, 230, 40, 52, ARAB, LAST, drums=14, rh=3), RF(-160, 160, 230, 300, 40, 53, ARAB, LAST, drums=14, rh=3)]

plazas = [
  {'x': O[0], 'z': O[1], 'w': 160, 'd': 232, 'rot': round(G, 4), 'clean': 1, 'col': '#cbbb98', 'from': BC, 'to': ARAB},
  {'x': CX, 'z': CZ, 'w': 84, 'd': 84, 'clean': 1, 'col': '#cdbf9d', 'from': 186, 'to': ARAB},
  {'x': 98, 'z': 930, 'w': 74, 'd': 300, 'stalls': 12, 'from': 30, 'to': ARAB}, {'x': -98, 'z': 905, 'w': 22, 'd': 300, 'rot': -.23, 'stalls': 6, 'from': 30, 'to': ARAB}, {'x': 30, 'z': 735, 'w': 150, 'd': 34, 'stalls': 6, 'from': 30, 'to': ARAB},
  {'x': uv(410, -73)[0], 'z': uv(410, -73)[1], 'w': 128, 'd': 30, 'rot': round(G, 4), 'stalls': 22, 'from': 60, 'to': ARAB},
]
water = [
  {'type': 'poly', 'pts': [[round(x), round(z)] for x, z in old]},
  {'type': 'circle', 'x': CX, 'z': CZ, 'r': RO, 'inner': RI, 'hard': 1, 'bank': 1.2, 'col': '#cdbb93'}, {'type': 'poly', 'pts': rect, 'hard': 1, 'bank': 1.6, 'col': '#cdbb93'},
  {'type': 'line', 'w': 21, 'pts': [[30, 670], [28, 720], [24, 775]], 'hard': 1, 'col': '#cdbb93'}, {'type': 'line', 'w': 21, 'pts': [[-44, 1055], [-20, 1200], [0, 1410], [4, 1480]], 'hard': 1, 'col': '#cdbb93'},
]
# ----- R64: the wall of 425. Only the distance to Damous el Karita, 150 metres, is known
shoreline = LineString([p for p in old])
def tosea(p, d):
    hit = LineString([p, (p[0] + d[0] * 2600, p[1] + d[1] * 2600)]).intersection(sea_p)
    q = min((c for g in (hit.geoms if hasattr(hit, 'geoms') else [hit]) for c in g.coords), key=lambda c: math.dist(c, p)); return (round(q[0] - d[0] * 6, 1), round(q[1] - d[1] * 6, 1))
wv = (534 - O[0]) * V[0] + (-1294 - O[1]) * V[1] - 33 - 150
wp = [tosea(uv(200, wv), U), uv(-980, wv), uv(-1010, -1010), uv(-420, -1170), uv(200, -1330), (-262, 1130), tosea((-262, 1130), (0, 1))]
def on(a, b, f): return [round(a[0] + (b[0] - a[0]) * f, 1), round(a[1] + (b[1] - a[1]) * f, 1)]
f0 = lambda u: uv(u, wv)
gates = [{'at': list(f0(0)), 'w': 9}, {'at': on(wp[1], wp[2], (wv - 0) / (wv + 1010)), 'w': 10}, {'at': list(f0(451)), 'w': 6}, {'at': on(wp[3], wp[4], .55), 'w': 8}]
wt = {'every': 58, 'w': 8, 'h': 13}
walls = [{'pts': [list(p) for p in wp], 'h': 9, 't': 3.4, 'col': '#d3c199', 'tower': wt, 'gates': gates, 'from': 425, 'to': ARAB}, {'pts': [list(p) for p in wp], 'h': 2.2, 't': 3.2, 'mat': 'rubble', 'col': '#c9b58c', 'merlon': False, 'gates': [{**g, 'w': 34, 'tower': {'h': 1.5, 'w': 4}, 'doors': False} for g in gates], 'from': ARAB, 'to': LAST}]
if any(k in w for w in walls[1:] for k in ('gates',)): walls[1]['gates'] = []
# R30: the arches across the plain of La Soukra, up to 20 metres high, seen from far
far = [{'type': 'arches', 'pts': [[-1786, -1078], [-3400, -1180], [-5000, -1270], [-6680, -1356]], 'top': 24, 'gap': 7, 't': 3.4, 'step': 60, 'col': '#c9b48b', 'from': 131, 'to': LAST}]
boats = [{'model': 'merchant', 'x': x, 'z': z, 'rot': r, 'from': 30, 'to': ARAB, **k} for x, z, r, k in ((-30, 800, .2, {'sail': False}), (10, 866, .2, {}), (-56, 930, -.2, {'sail': False}), (20, 960, .3, {'sail': '#d9b27a'}), (-40, 1010, .1, {}), (620, 220, 1.1, {}), (420, 620, 2.4, {'sail': '#c98f5a'}), (900, -100, -.6, {}), (1120, -260, .8, {}))] + [
  {'model': 'merchant', 'x': 120, 'z': 575, 'rot': .5, 'sail': False, 'from': 186, 'to': ARAB}, {'model': 'merchant', 'x': -70, 'z': 500, 'rot': -.4, 'from': 186, 'to': ARAB}, {'model': 'galley', 'x': 560, 'z': 420, 'rot': .9, 'from': ARAB, 'to': ARAB + 2}, {'model': 'galley', 'x': 640, 'z': 520, 'rot': .9, 'from': ARAB, 'to': ARAB + 2}]
fields = [{'x': x, 'z': z, 'w': w, 'd': dd, 'rot': r} for x, z, w, dd, r in ((-1500, -600, 260, 180, G), (-1480, 420, 260, 200, .3), (-900, 700, 240, 180, .4), (-1300, 1000, 260, 200, .4), (-1300, -1400, 280, 200, G), (-300, -1500, 260, 180, G), (200, -1600, 220, 160, G), (-700, -1500, 220, 180, G))]
n0 = uv(330, 30)
notes = [
  {'x': n0[0], 'z': n0[1], 'h': 9, 'name': 'Roman street grid', 'info': 'Straight streets divide the city into blocks of 35 by 141 metres. The surveyors measured them from one point on Byrsa.', 'sure': 'The size of the blocks is known, and the direction is measured on the ruins. Single houses are imagined.', 'from': 0, 'to': ARAB},
  {'x': f0(0)[0], 'z': f0(0)[1], 'h': 15, 'name': 'Theodosian wall', 'info': 'Roman Carthage long had no wall. This one was built in 425, when the empire was under attack.', 'sure': 'The date is known, and that it passed 150 metres from the church of Damous el Karita. The rest of its line is imagined.', 'from': 425, 'to': ARAB},
  {'x': 552, 'z': -860, 'h': 12, 'name': 'Quarter of the villas', 'info': 'A quarter of rich houses on the hill, built in the 2nd century after a great fire.', 'sure': 'Known from excavations.', 'from': 160, 'to': VAN}]
spec = {
  'id': 'carthage2', 'name': 'Carthage', 'years': [BC, 900], 'level': 'marks', 'kit': 'roman', 'lively': 1, 'pinkFrom': 1800, 'climate': 'med', 'lat': 36.85, 'lm': ['carthage'],
  'half': 1800, 'dem': land['dem'], 'low': 1.7, 'beach': 12, 'open': 'es', 'folk': 60, 'trees': 1.6, 'clear': 5,
  'eras': [
    {'to': 60, 'kit': 'roman', 'folk': 60, 'trees': 2, 'sub': 'A new Roman colony on the ruins'}, {'from': 60, 'to': 145, 'kit': 'roman', 'folk': 85, 'sub': 'Capital of the Roman province of Africa'}, {'from': 145, 'to': VAN, 'kit': 'roman', 'folk': 100, 'sub': 'One of the largest cities of the Roman Empire'},
    {'from': VAN, 'to': BYZ, 'kit': 'roman', 'folk': 80, 'sub': 'Capital of the Vandal kingdom'}, {'from': BYZ, 'to': ARAB, 'kit': 'byzantine', 'folk': 60, 'sub': 'Capital of Byzantine Africa'}, {'from': ARAB, 'kit': 'mudvillage', 'folk': 10, 'trees': 3, 'sub': 'Quarried ruins after the conquest of 698'}],
  'hills': [], 'water': water, 'walls': walls, 'streets': streets, 'plazas': plazas, 'districts': districts, 'fields': fields, 'landmarks': landmarks, 'notes': notes, 'boats': boats, 'far': far,
  'horizon': [{'prof': land['skyline']}],
  'spawns': [{'to': 145, 'x': uv(200, 0)[0], 'z': uv(200, 0)[1], 'yaw': round(G, 3)}, {'from': 145, 'x': uv(265, 0)[0], 'z': uv(265, 0)[1], 'yaw': round(G - math.pi, 3)}],
  'known': [
    'Places and distances are real: the shore, the hills and the harbour lagoons are measured on the map of today',
    'The street grid with blocks of 35 by 141 metres. Its direction is measured on walls that still stand',
    'Byrsa cut flat for the forum, about 160 metres wide, with two squares and a temple of 26 by 57 metres',
    'The Antonine Baths, the theatre, the odeon, the amphitheatre, the circus and both groups of cisterns stand where they were found, at their real size',
    'The round harbour with a temple and an eight-sided building on its island, and the merchant harbour',
    'The wall of 425 and the conquest of 698',
    'The churches of Damous el Karita, Saint Cyprian and Dermech stand where they were found, with their real plans and sizes'],
  'guess': [
    'Ordinary houses, their colours and heights. How far the city reached at each time',
    'The people, their clothes and their work, and the shops at the ends of the blocks',
    'Where the halls stood on the forum, and how high all great buildings were above their floors',
    'The direction of the circus, and the last stretch of the aqueduct to the cisterns',
    'The temple of Juno Caelestis: its place was never found',
    'The upper parts of the villas, the hall with columns and the round monument',
    'The line of the wall of 425, except near the church of Damous el Karita',
    'The heights and roofs of the churches. The size of the Carthagenna church, the date of Bir el Knissia, and the whole form of the monastery of Saint Stephen',
    'How ruined each building was in a given year, and the small village after 698'],
  'sources': [['Roman Carthage', 'https://en.wikipedia.org/wiki/Roman_Carthage'], ['Site archéologique de Carthage', 'https://fr.wikipedia.org/wiki/Site_arch%C3%A9ologique_de_Carthage'], ['Byrsa', 'https://fr.wikipedia.org/wiki/Byrsa'], ['Baths of Antoninus', 'https://en.wikipedia.org/wiki/Baths_of_Antoninus'], ['Amphithéâtre de Carthage', 'https://fr.wikipedia.org/wiki/Amphith%C3%A9%C3%A2tre_de_Carthage'], ['Carthage Circus Mosaic', 'https://en.wikipedia.org/wiki/Carthage_Circus_Mosaic'], ['Basilique de Damous El Karita', 'https://fr.wikipedia.org/wiki/Basilique_de_Damous_El_Karita'], ['Basilica of Saint-Cyprien', 'https://en.wikipedia.org/wiki/Basilica_of_Saint-Cyprien'], ['Basilica of Dermech I', 'https://en.wikipedia.org/wiki/Basilica_of_Dermech_I'], ['Zaghouan Aqueduct', 'https://en.wikipedia.org/wiki/Zaghouan_Aqueduct'], ['Shore, lagoons and ruins: © OpenStreetMap contributors, Overture Maps', 'https://overturemaps.org/'], ['Heights: Terrain Tiles', 'https://registry.opendata.aws/terrain-tiles/']],
}
if __name__ == '__main__':
    docid.tag(spec['landmarks'], docid.PUNIC, docid.ROMAN)
    json.dump(spec, open(R + 'site/cities/carthage2.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print('carthage2.json', len(landmarks), 'landmarks', len(districts), 'districts', len(streets), 'streets; wall', round(sum(math.dist(a, b) for a, b in zip(wp, wp[1:])) / 1000, 1), 'km', wp)
