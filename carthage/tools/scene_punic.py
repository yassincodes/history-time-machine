#!/usr/bin/env python3
"""Writes site/cities/carthage.json: Punic Carthage from 814 BC to the Roman rebuilding, from the numbers in carthage/doc/punic.md.

Metres from 36.84975 N, 10.32512 E; +x east, +z south. The shore, lagoons and heights come from carthage/data/land.json.
IDs in the comments (P11 ...) are those of carthage/LIST.md. What is a guess is said in data/models.txt.
"""
import json, math, os
import docid
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
land = json.load(open(R + 'carthage/data/land.json'))
H, END = 1800, -29
FALL = -146

def cut(ring, a, b, new):
    """replace the stretch of a ring between the points nearest to a and b"""
    n = lambda p: min(range(len(ring)), key=lambda i: math.dist(ring[i], p))
    i, j = n(a), n(b); return ring[:i + 1] + new + ring[j:] if i < j else ring[j:i + 1] + new
def offset(pts, d):
    """a line moved d metres to its right hand side"""
    o = []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; L = math.dist(a, b) or 1
        o.append([round(p[0] - (b[1] - a[1]) / L * d, 1), round(p[1] + (b[0] - a[0]) / L * d, 1)])
    return o
def thin(pts, step):
    o = [pts[0]]
    for p in pts[1:-1]:
        if math.dist(p, o[-1]) >= step: o.append(p)
    return o + [pts[-1]]
def circle(x, z, r, a0, a1, n): return [[round(x + math.sin(a0 + (a1 - a0) * i / n) * r, 1), round(z + math.cos(a0 + (a1 - a0) * i / n) * r, 1)] for i in range(n + 1)]

# ----- the shore: today's, without the modern harbours. In front of the round harbour the sea has eaten the land, so the shore is set further out there
ring = [tuple(p) for p in land['shore']]
old = cut(ring, (1258, -649), (844, -317), [(1150, -545), (1040, -450), (950, -395)])
old = cut(old, (366, 216), (3, 1421), [(330, 300), (300, 400), (278, 520), (268, 640), (262, 760), (262, 1300), (240, 1430), (170, 1452), (80, 1432)])
i0 = min(range(len(old)), key=lambda i: math.dist(old[i], (2470, -2000))); i1 = min(range(len(old)), key=lambda i: math.dist(old[i], (-660, 2370)))
def shore_line(r):
    a = min(range(len(r)), key=lambda i: math.dist(r[i], (2126, -1843))); return [p for p in r[a:]]
sea = lambda r, **k: {'type': 'poly', 'pts': [[round(x), round(z)] for x, z in r], **k}

CX, CZ, RO, RI = 33, 528, 162.5, 62.5                                # P11, P12: 325 and 125 metres across (the study of the harbours); the centre is that of today's lagoon
rect = [[-42, 744], [-112, 1046], [20, 1076], [91, 774]]              # P15: the elongated lagoon today
W = -200                                                             # both basins: 2nd century BC (P11); quay from the second half of the 3rd (P15)

wall_col = '#d9c69c'
line = [p for p in shore_line(old) if p[0] < 1790 or p[1] > -1500]
coast = offset(thin(line, 55), 16)
kram = min(range(len(coast)), key=lambda i: math.dist(coast[i], (-240, 1500)))
coast = coast[:kram + 1]
# past the harbours the wall runs behind the earth quay, not at the water
def inside(p): return not (p[1] > 740 and p[0] > 130)
A = [p for p in coast if p[1] <= 740]; B = [p for p in coast if p[1] > 740 and p[0] < 60]
seawall = A + [[178, 790], [166, 860], [166, 1380], [120, 1408]] + B
gate = lambda x, z, w=7, **k: {'at': [x, z], 'w': w, **k}
def snap(p, L):
    best = None
    for a, b in zip(L, L[1:]):
        l2 = (b[0]-a[0])**2 + (b[1]-a[1])**2 or 1; t = max(.1, min(.9, ((p[0]-a[0])*(b[0]-a[0]) + (p[1]-a[1])*(b[1]-a[1])) / l2)); q = [a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t]
        if best is None or math.dist(p, q) < best[0]: best = (math.dist(p, q), q)
    return [round(v, 1) for v in best[1]]
G1 = snap((545, -125), seawall); G2 = snap((330, 300), seawall); G3 = snap((900, -390), seawall); G4 = snap((0, 1410), seawall)

T = {'every': 58, 'w': 10, 'h': 13}
walls = [
  {'pts': seawall, 'h': 10, 't': 5, 'col': wall_col, 'tower': T, 'from': -450, 'to': FALL + 1, 'gates': [gate(*G1, 7), gate(*G2, 6), gate(*G3, 6), gate(*G4, 21, doors=False)]},   # P04, P07, P16
  # P05: the citadel on Byrsa
  {'pts': [[-250, -420], [-200, -490], [-90, -515], [10, -470], [60, -390], [40, -310], [-40, -300], [-130, -322], [-215, -335]], 'closed': 1, 'h': 10, 't': 5, 'col': '#cdb88c', 'tower': {'every': 46, 'w': 9, 'h': 13.5}, 'from': -400, 'to': FALL + 1,
   'gates': [gate(-85, -311, 8), gate(50, -350, 6), gate(-233, -378, 5)]},
  # P11: the double wall around the round harbour
  {'pts': circle(CX, CZ, 194, -math.pi + .42 + math.pi, math.pi * 2 - .42, 40), 'h': 9, 't': 2.6, 'col': '#d6c6a3', 'merlon': False, 'from': W, 'to': FALL + 1, 'gates': [gate(CX, CZ - 194, 6)]},
  {'pts': circle(CX, CZ, 203, .40, math.pi * 2 - .40, 40), 'h': 7, 't': 2.2, 'col': '#d6c6a3', 'merlon': False, 'from': W, 'to': FALL + 1, 'gates': [gate(CX, CZ - 203, 6)]},
  # P60 is far away; here only what the ruined sea wall looked like afterwards
  {'pts': seawall, 'h': 2.2, 't': 5, 'col': '#bfae88', 'merlon': False, 'mat': 'rubble', 'from': FALL + 1, 'to': END + 1, 'gates': [gate(*G1, 9), gate(*G2, 40), gate(*G3, 30), gate(*G4, 60)]},
]

AG = (36, 240)                                                        # P22: between the harbours and Byrsa; the place itself was never found
av = [  # P39: three avenues from the square to Byrsa (Appian)
  [[10, 200], [-16, 90], [-34, -20], [-52, -130], [-74, -235], [-85, -311]],
  [[70, 200], [92, 90], [100, -30], [92, -150], [78, -262], [50, -350]],
  [[-24, 212], [-86, 110], [-140, 10], [-176, -100], [-214, -210], [-268, -330], [-233, -378]]]
streets = [{'pts': p, 'w': 7.5, 'from': -400, 'name': 'The climbing street'} for p in av[:2]] + [{'pts': av[2], 'w': 7, 'from': -400}] + [
  {'pts': [[round(G1[0] - .875 * 330, 1), round(G1[1] - .485 * 330 + 40, 1)], [round(G1[0] - .875 * 150), round(G1[1] - .485 * 150)], G1, [round(G1[0] + 14), round(G1[1] + 8)]], 'w': 9, 'from': -450, 'name': 'Sea Gate street'},   # P40
  {'pts': [[96, 232], [180, 250], [260, 290], G2, [round(G2[0] + 14), round(G2[1] + 6)]], 'w': 6.5, 'from': -350},
  {'pts': [[36, 285], [CX, CZ - 206], [CX, CZ - 188]], 'w': 7, 'paved': 1, 'from': W, 'front': False, 'props': False},
  # P41: Dupont-Sommer's reading of the inscription, 700 to 900 m from the harbours up to a gate of the upper city
  {'pts': [[-150, 620], [-186, 500], [-160, 380], [-90, 300], [-30, 262]], 'w': 7, 'from': -350, 'to': FALL + 60, 'name': 'New Gate street'},
  {'pts': [[-150, 620], [-160, 760], [-150, 870]], 'w': 6, 'from': -500},
  {'pts': [[170, 215], [250, 120], [345, -10], [430, -90], [500, -190], [600, -330], [720, -420], [880, -400]], 'w': 6, 'from': -600},
  {'pts': [[250, 120], [200, 0], [180, -130], [150, -260], [100, -350]], 'w': 6, 'from': -600},
  {'pts': [[345, -10], [180, -30], [100, -30], [-34, -20], [-160, -30], [-330, -10], [-600, 30], [-1100, -60], [-1790, -160]], 'w': 6, 'from': -500, 'front': True},
  {'pts': [[-268, -330], [-330, -480], [-360, -700], [-420, -960], [-520, -1300], [-560, -1790]], 'w': 5.5, 'from': -400, 'front': False, 'props': False},
  {'pts': [[500, -190], [470, -400], [520, -640], [650, -820], [900, -930], [1080, -1160], [1300, -1500], [1500, -1790]], 'w': 5, 'from': -600, 'front': False, 'props': False},
  {'pts': [[-186, 500], [-420, 520], [-800, 640], [-1300, 760], [-1790, 900]], 'w': 6, 'from': -500, 'front': False, 'props': False},
]
for s in streets: s.setdefault('from', -814)

plazas = [
  {'x': AG[0], 'z': AG[1], 'w': 116, 'd': 76, 'stalls': 26, 'paved': True, 'from': -400, 'to': FALL + 1},
  {'x': AG[0], 'z': AG[1], 'w': 116, 'd': 76, 'paved': False, 'clean': 1, 'from': FALL + 1},
  {'x': -90, 'z': -400, 'w': 130, 'd': 70, 'rot': .1, 'clean': 1, 'from': -400, 'to': FALL + 1},                       # inside the citadel
  {'x': 98, 'z': 930, 'w': 74, 'd': 300, 'rot': -.0, 'stalls': 14, 'from': -250, 'to': FALL + 1},
  {'x': -98, 'z': 905, 'w': 22, 'd': 300, 'rot': -.23, 'stalls': 6, 'from': -250, 'to': FALL + 1},
  {'x': 30, 'z': 735, 'w': 150, 'd': 34, 'stalls': 6, 'from': W, 'to': FALL + 1},                      # quay of the merchant harbour
  {'x': 214, 'z': 1050, 'w': 84, 'd': 560, 'clean': 1, 'paved': False, 'col': '#b9a988', 'from': -250},                 # P17: the earth quay (choma)
]

EARLY = [[205, -50], [300, -95], [420, -90], [445, -20], [380, 80], [290, 190], [210, 200], [180, 90]]     # P01: about 10 ha north of the later harbours, by the shore
LOW = [[110, -330], [260, -300], [420, -330], [500, -260], [560, -140], [480, 20], [400, 160], [310, 330], [270, 440], [262, 700], [226, 560], [200, 420], [130, 345], [96, 285], [100, 150], [110, -100]]
MAGON = [[420, -330], [560, -330], [640, -250], [590, -160], [470, 60], [400, 180], [370, 60], [430, -90], [470, -200]]       # P32
HANN = [[-250, -320], [-130, -315], [-60, -296], [40, -300], [95, -340], [120, -250], [105, -60], [100, 60], [-50, 60], [-150, 0], [-230, -120], [-300, -260]]   # P33 and the slopes
AVEN = [[-210, -200], [-60, -240], [100, -230], [120, 60], [105, 190], [-40, 205], [-120, 90], [-190, -60]]
WEST = [[-300, -120], [-190, -60], [-90, 90], [-50, 215], [-30, 300], [-60, 330], [-140, 400], [-172, 520], [-150, 640], [-110, 730], [-150, 820], [-190, 900], [-270, 860], [-420, 820], [-520, 420], [-480, 60], [-400, -80]]
SOUTH = [[-190, 700], [-110, 730], [-150, 1000], [-90, 1090], [60, 1110], [140, 1150], [150, 1370], [-30, 1400], [-240, 1470], [-330, 1500], [-420, 1300], [-330, 1040], [-270, 860]]
NORTH = [[500, -330], [640, -420], [840, -370], [650, -230], [600, -250]]
JUNO = [[-60, -540], [100, -480], [180, -330], [400, -350], [440, -520], [300, -600], [120, -560]]
MEG = [[-1780, -1780], [1250, -1780], [1330, -1000], [1080, -640], [700, -560], [440, -560], [60, -720], [-380, -640], [-560, -100], [-620, 700], [-440, 1400], [-1000, 1560], [-1780, 1500]]
d = lambda poly, **k: {'poly': poly, **k}
CITA = [[-250, -420], [-200, -490], [-90, -515], [10, -470], [60, -390], [40, -310], [-40, -300], [-130, -322], [-215, -335]]
PORT = [[-180, 690], [-150, 420], [30, 315], [215, 380], [262, 540], [255, 760], [160, 800], [160, 1390], [-40, 1400], [-190, 1010]]
districts = [
  d(CITA, density=.0001, green=.12, **{'from': -400}), d(PORT, density=.0001, green=.08, **{'from': -250}),
  d(EARLY, angle=.5, block=[26, 24], lane=4, floors=[1, 1], density=.35, organic=.6, **{'from': -814, 'to': -760}),
  d(EARLY, angle=.5, block=[26, 24], lane=4, floors=[1, 1], density=.8, organic=.5, **{'from': -760, 'to': -600}),
  d(LOW, angle=.5, block=[30, 26], lane=5, floors=[1, 2], density=.86, organic=.3, **{'from': -600, 'to': -450}),
  d(LOW, angle=.5, block=[31, 28], lane=5, floors=[1, 3], **{'from': -450, 'to': FALL}),
  d(MAGON, angle=-.505, block=[44, 30], lane=3, floors=[1, 3], **{'from': -450, 'to': FALL}),
  d(AVEN, angle=.16, block=[31, 30], lane=6, floors=[3, 5], **{'from': -300, 'to': FALL}),
  d(AVEN, angle=.16, block=[31, 30], lane=6, floors=[1, 3], **{'from': -400, 'to': -300}),
  d(HANN, angle=.16, block=[31, 31], lane=6, floors=[2, 4], **{'from': -195, 'to': FALL}),
  d(WEST, angle=.3, block=[34, 28], lane=5, floors=[1, 3], **{'from': -400, 'to': FALL}),
  d(SOUTH, angle=.22, block=[34, 28], lane=5, floors=[1, 3], **{'from': -300, 'to': FALL}),
  d(NORTH, angle=-.5, block=[34, 28], lane=5, floors=[1, 2], **{'from': -400, 'to': FALL}),
  d(JUNO, angle=.1, block=[34, 28], lane=5, floors=[1, 2], density=.7, **{'from': -300, 'to': FALL}),
  d(MEG, scatter=150, floors=[1, 1], green=.6, **{'from': -600, 'to': -300}),
  d(MEG, scatter=420, floors=[1, 2], green=.6, **{'from': -300, 'to': FALL}),
]
for y0, y1, ru, bu in ((FALL, FALL + 1, .45, 1), (FALL + 1, END + 1, 1, 0)):
    for P, a, bl, ln, dn in ((LOW, .5, [31, 28], 5, .8), (MAGON, -.505, [44, 30], 3, .8), (AVEN, .16, [31, 30], 6, .85), (HANN, .16, [31, 31], 6, .85), (WEST, .3, [34, 28], 5, .75), (SOUTH, .22, [34, 28], 5, .7), (NORTH, -.5, [34, 28], 5, .7), (JUNO, .1, [34, 28], 5, .5)):
        districts.append(d(P, angle=a, block=bl, lane=ln, floors=[1, 3], density=dn if y0 == FALL else dn * .55, ruin=ru, burnt=bu, green=.5, **{'from': y0, 'to': y1}))
    districts.append(d(MEG, scatter=160, floors=[1, 1], ruin=ru, green=.6, **{'from': y0, 'to': y1}))

def lm(model, x, z, rot=0, a=None, b=FALL + 1, **k):
    o = {'model': model, 'x': x, 'z': z, 'rot': rot, **k}
    if a is not None: o['from'] = a
    o['to'] = b; return o
ax = lambda i: rect[i]
quayrot = math.atan2(rect[1][0] - rect[0][0], rect[1][1] - rect[0][1])
landmarks = [
  # P24, P25: the temple of Eshmun and its sixty steps
  lm('carthage_eshmun', -52, -420, .1, -500, w=46, d=48, rise=13.2, y=52, blend=16, states=[{'from': FALL, 'to': FALL + 1, 'state': 'ruin'}], name='Temple of Eshmun', info='The greatest temple of the city, on top of Byrsa. Sixty steps led up to an open court with columns on three sides. The last defenders burned it over themselves in 146 BC.', sure='The steps and the court are from the sources. Its size, the shrine and the exact spot are imagined.'),
  lm('court', -165, -420, .12, -400, FALL + 1, w=52, d=40, h=8, style='ionic', col='#e6d6b4', trim='#7a2142', y=53, name='Byrsa citadel', info='The citadel of Carthage stood on this hill, inside its own wall.', sure='The citadel and its wall are from the sources. This building is imagined.'),
  # P11 to P14: the war harbour
  lm('shedring', CX, CZ, 0, W, y=2.2, round=RO + 42, blend=40, r=RO, n=153, low=3, len=38, h=5.6, store=2.6, skip=[[0, .16], [2.99, 3.29], [6.12, 6.3]], lz=-RO, lh=13, name='War harbour', info='A round harbour for the fleet. Excavators count 160 to 170 ship sheds in all, 30 on the island and 135 to 140 around it. The ancient writer Appian says 220.', sure='The size, the number of sheds and their columns are from the excavations and Appian, who also tells of stores above the sheds. The heights and roofs are imagined. The studies date the basin to the early or the middle of the 2nd century BC; here it stands from 200.'),
  lm('shedring', CX, CZ, 0, W, y=2.2, r=RI - .5, n=34, low=3, len=30, h=5.4, store=2.4, out=1, ships=True, skip=[[2.98, 3.31], [0, .1], [6.18, 6.3]]),
  lm('carthage_tower', CX, CZ, 0, W, y=2.2, name="Admiral's Island", info='The admiral watched the sea from here, and trumpets gave the signals. The middle of the island was an open space with a tower at its side.', sure='The open space and a tower are from the sources. How the tower looked is imagined.'),
  # P15: the merchant harbour and its stores
  lm('warehouse', -112, 880, math.pi / 2 - .23 + .0, -250, w=120, d=15, name='Merchant harbour', lx=70, lh=9, info='Quays and stores were found around it, and a quay from the second half of the 3rd century BC. A channel joined it to the war harbour.', sure='Place and size are those of the long lagoon of today. The stores are imagined.'),
  lm('warehouse', 146, 900, -math.pi / 2, -250, w=84, d=14), lm('warehouse', 146, 1010, -math.pi / 2, -250, w=84, d=14), lm('warehouse', -146, 1010, math.pi / 2 - .23, -250, w=70, d=14),
  # P30: the tophet, 6000 square metres
  lm('carthage_tophet', -240, 952, math.pi / 2, -750, -600, w=48, d=36, n=220, name='The Tophet', info='A sacred burial ground of urns under carved stones, used for about six centuries.', sure='Place and age are from excavations.'),
  lm('carthage_tophet', -240, 952, math.pi / 2, -600, FALL + 1, w=86, d=70, name='The Tophet', info='A sacred burial ground of about 6,000 square metres. Some 20,000 urns were found in it, in layers from about six centuries.', sure='Place, size and the kind of stones are from excavations. The fence is imagined.'),
  lm('carthage_tophet', -240, 952, math.pi / 2, FALL + 1, END + 1, w=86, d=70, state='ruin', name='The Tophet', info='The burial ground was no longer used after the city fell.', sure='Place and size are from excavations.'),
  # P22, P23, P26: the square
  lm('stoa', AG[0], AG[1] - 46, 0, -400, FALL + 1, w=70, d=10, style='ionic', fl=2, h=4.4, roof='flat', col='#ece0c4', name='The great square', lz=44, lh=6, info='The market square, between the harbours and Byrsa.', sure='Archaeologists have not found it yet. Its spot and buildings are imagined.'),
  lm('court', 122, 246, -math.pi / 2, -400, FALL + 1, w=40, d=32, h=8, style='ionic', col='#e9dcc0', trim='#7a2142', name='Senate house', info='The council of Carthage met by the square.', sure='The building is imagined.'),
  lm('temple', -48, 246, math.pi / 2, -400, FALL + 1, w=15, d=24, h=7.5, n=4, style='ionic', podium=1.8, per=False, roof='flat', col='#e9dcc0', trim='#d5a240', cella='#d9b45c', disc=1, name='Temple of Apollo', info='In 146 BC Roman soldiers stopped here to strip its gold with their swords.', sure='The gold leaf is from the sources. The form and the exact spot are imagined.'),
  # P27: the temple of Tanit, east of Byrsa on the lower hill
  lm('temple', 160, -420, math.pi / 2, -500, FALL + 1, w=16, d=26, h=7.5, n=4, style='ionic', podium=2, per=False, roof='flat', col='#ece0c4', trim='#7a2142', disc=1, name='Temple of Tanit', info='The goddess of the city probably had her temple on this slope, east of Byrsa.', sure='The slope is what the source calls likely. The form is imagined.'),
  # P29: the small chapel of Salammbo
  lm('temple', -300, 1090, math.pi / 2, -200, FALL + 1, w=8, d=11, h=4.4, n=2, style='ionic', podium=.8, per=False, roof='flat', col='#ece0c4', trim='#7a2142', name='Salammbo chapel', info='A small shrine found after the First World War, with an incense burner shaped like the head of Baal Hammon.', sure='The exact spot and the form are imagined.'),
  # P42 to P46: work
  lm('carthage_work', -40, -190, .16, -500, W, kind='iron', noise='smith', w=30, d=22, seed=3, name='Iron workshops', info='Metal was worked on the slopes of Byrsa from the 5th to the 3rd century BC.', sure='The workshops are from excavations. Their arrangement is imagined.'),
  lm('carthage_work', 30, -150, .16, -300, W, kind='iron', noise='smith', w=26, d=20, seed=4),
  lm('carthage_work', -168, 640, 1.4, W, FALL, kind='iron', noise='smith', w=28, d=20, seed=5, name='Iron workshops', info='Three metal workshops were found beside the harbours.', sure='The exact spot is imagined.'),
  lm('carthage_work', 232, 350, -2.0, -400, FALL, kind='kiln', w=30, d=22, seed=6, name="Potters' kilns", info='Kilns were found between the square and the harbours.', sure='The exact spot is imagined.'),
  lm('carthage_work', 500, -30, 2.07, -750, -450, kind='purple', w=26, d=22, seed=7, name='Purple dye works', info='Crushed murex shells show that cloth was dyed here already in the 8th century BC.', sure='The shells are from excavations. The spot is imagined.'),
  lm('carthage_work', -470, 300, 1.2, -400, FALL, kind='wool', w=26, d=22, seed=8, name="Fuller's shop", info='Woollen cloth was washed and thickened here, at the edge of the city.', sure='The spot is imagined.'),
  lm('carthage_spring', 800, -470, .5, -400, END + 1, name='The spring', info='The only spring known in Carthage. A passage 20 metres long led to it.', sure='A Punic spring house is known below the Roman one. This form is imagined.'),
]
# P48 to P58: the cemeteries
def graves(x, z, w, dd, a, b, rot=0, name=None, info=None, sure='The area is known. The rows are imagined.', **k):
    o = lm('carthage_graves', x, z, rot, a, b, w=w, d=dd, seed=abs(x + z), **k)
    if name: o.update(name=name, info=info, sure=sure)
    landmarks.append(o)
graves(-190, -215, 74, 46, -700, -500, .3, 'Byrsa cemetery', 'Graves of the 7th or 6th century BC. Nearly a hundred were dug up around 1900.')
graves(140, -640, 100, 60, -750, -400, .1, 'Juno cemetery', 'One of the first cemeteries, used from the 8th to the 5th century BC.')
graves(650, -470, 110, 60, -780, -400, .5, 'Dermech cemetery', 'One of the first cemeteries of Carthage, near the shore.')
graves(330, -560, 90, 60, -750, -400, .2, 'Douimes cemetery', 'Used from the 8th to the 5th century BC.')
graves(388, -870, 80, 60, -400, FALL + 1, .3, 'Theatre hill cemetery', 'In use from the 4th century BC.')
graves(500, -1000, 110, 80, -400, FALL + 1, .2, 'Odeon hill cemetery', 'Simpler graves from the 4th century BC on.')
graves(1190, -935, 130, 110, -500, FALL + 1, .1, 'Cemetery of the Rabs', 'A cemetery of rich people, perhaps of priests and priestesses. Shafts 12 metres deep on average lead to about 1,000 chambers cut in the rock. It was used from the 5th to the 2nd century BC.', 'The place, number and depth are from excavations. The surface is imagined.', gx=4.6, gz=4.6)
graves(960, -640, 80, 60, -400, FALL + 1, .4, 'Ard el-Kheraib cemetery', 'On the hill of Bordj Djedid, from the 4th century BC.')

# the siege: the earth quay and the brick wall (P62), the mole (P61)
landmarks += [
  lm('carthage_siegewall', 212, 1130, -math.pi / 2, FALL - 1, FALL + 1, w=150, h=11, name='Roman siege wall', info='On the quay the Romans raised a brick wall as high as the city wall. From it 4,000 men could shoot at the defenders.', sure='The wall is from the sources. Its length is imagined.'),
  lm('carthage_bank', 10, 1590, .18, FALL - 1, None, w=430, d=24, top=1.7, name='The siege mole', info='Scipio built a great mole in 147 BC to close the harbour mouth.', sure='The mole is from the sources. Its line and material are imagined.'),
]
for p in av: landmarks.append(lm('carthage_steps', p[0][0], p[0][1], 0, -400, FALL + 1, pts=p, w=7))      # P33: "in situ stairs compensate for the slope of the hill"
landmarks = docid.tag([{k: v for k, v in o.items() if v is not None} for o in landmarks], docid.PUNIC)

water = [
  sea(old),
  {'type': 'line', 'w': 16, 'pts': [[-150, 1530], [-128, 1400], [-126, 1250], [-140, 1130]], 'from': -600, 'to': -350, 'hard': 1, 'col': '#a8966c', 'mat': 'mud'},                     # P18: the old channel, about 400 m
  {'type': 'circle', 'x': CX, 'z': CZ, 'r': RO, 'inner': RI, 'hard': 1, 'bank': 1.2, 'col': '#cdbb93', 'from': W},
  {'type': 'poly', 'pts': rect, 'hard': 1, 'bank': 1.6, 'col': '#cdbb93', 'from': -250},
  {'type': 'line', 'w': 21, 'pts': [[30, 670], [28, 720], [24, 775]], 'hard': 1, 'col': '#cdbb93', 'from': W},
  {'type': 'line', 'w': 21, 'pts': [[-44, 1055], [-20, 1200], [G4[0], G4[1]], [G4[0] + 4, G4[1] + 60]], 'hard': 1, 'col': '#cdbb93', 'from': -250},                 # P16: 70 feet wide
  {'type': 'line', 'w': 20, 'pts': [[178, 535], [240, 548], [330, 560]], 'hard': 1, 'col': '#a8966c', 'mat': 'rubble', 'from': FALL - 1},                        # P19
]
far = [
  # P03: three lines across the isthmus, where the land is as wide as the wall is long
  {'type': 'wall', 'pts': [[-3600, 480], [-3560, -900], [-3620, -2400], [-3700, -3920]], 'h': 17, 't': 9, 'mat': 'brick', 'col': '#c79a72', 'tower': {'w': 14, 'h': 23}, 'from': -400, 'to': FALL + 1},
  {'type': 'wall', 'pts': [[-3650, 480], [-3610, -900], [-3670, -2400], [-3750, -3920]], 'h': 8, 't': 4, 'from': -400, 'to': FALL + 1},
  {'type': 'wall', 'pts': [[-3695, 480], [-3655, -900], [-3715, -2400], [-3795, -3920]], 'h': 5, 't': 4, 'from': -400, 'to': FALL + 1},
  # P02: the rest of the ring
  {'type': 'wall', 'pts': [[-300, 1840], [-800, 1900], [-1750, 1650], [-2600, 1100], [-3600, 480]], 'h': 10, 't': 5, 'tower': {'w': 9, 'h': 13}, 'from': -400, 'to': FALL + 1},
  {'type': 'wall', 'pts': [[1830, -1660], [2230, -1810], [2560, -2060], [2480, -2350], [1700, -3300], [500, -4350], [-300, -4700], [-650, -5600], [-420, -6900], [-1000, -7350], [-2300, -7700], [-3000, -7300], [-2700, -5900], [-2900, -4500], [-3700, -3920]], 'h': 10, 't': 5, 'tower': {'w': 9, 'h': 13}, 'from': -400, 'to': FALL + 1},
  # P60: Scipio's works in front of the isthmus wall; P63: camps
  {'type': 'trench', 'pts': [[-3900, 430], [-3860, -900], [-3920, -2400], [-3990, -3900]], 'w': 10, 'from': FALL - 1, 'to': FALL + 1},
  {'type': 'trench', 'pts': [[-4120, 380], [-4080, -900], [-4140, -2400], [-4200, -3850]], 'w': 10, 'from': FALL - 1, 'to': FALL + 1},
  {'type': 'wall', 'pts': [[-3915, 430], [-3875, -900], [-3935, -2400], [-4005, -3900]], 'h': 3.6, 't': 3, 'col': '#8c744e', 'mat': 'mud', 'tower': {'w': 6, 'h': 9}, 'from': FALL - 1, 'to': FALL + 1},
  {'type': 'camp', 'pts': [[-4500, -1500]], 'size': 420, 'from': FALL - 3, 'to': FALL + 1}, {'type': 'camp', 'pts': [[-900, 2900]], 'size': 300, 'from': FALL - 3, 'to': FALL + 1},
]
for w in list(far[3:5]): far.append({**w, 'h': 2.5, 'tower': None, 'mat': 'rubble', 'from': FALL + 1, 'to': END + 1})
far = [{k: v for k, v in w.items() if v is not None} for w in far]

boats = [{'model': 'merchant', 'x': x, 'z': z, 'rot': r, 'from': -250, 'to': FALL, **k} for x, z, r, k in ((-30, 800, .2, {'sail': False}), (10, 866, .2, {}), (-56, 930, -.2, {'sail': False}), (20, 960, .3, {'sail': '#d9b27a'}), (-40, 1010, .1, {}), (40, 820, 2.9, {'sail': False}))] + [
  {'model': 'galley', 'x': 130, 'z': 590, 'rot': .5, 'from': W, 'to': FALL}, {'model': 'galley', 'x': -72, 'z': 500, 'rot': -.4, 'from': W, 'to': FALL},
  {'model': 'merchant', 'x': 620, 'z': 220, 'rot': 1.1}, {'model': 'merchant', 'x': 420, 'z': 620, 'rot': 2.4, 'sail': '#d9b27a'}, {'model': 'merchant', 'x': 900, 'z': -100, 'rot': -.6},
  {'model': 'galley', 'x': 520, 'z': 480, 'rot': .9, 'from': -600, 'to': FALL - 1},
  {'model': 'merchant', 'x': 470, 'z': 190, 'rot': .5, 'sail': False, 'to': -250}, {'model': 'merchant', 'x': 520, 'z': 90, 'rot': .6, 'sail': False, 'to': -250}] + [
  {'model': 'galley', 'x': 330 + i * 46, 'z': 1240 + (i % 3) * 60, 'rot': 1.4, 'from': FALL - 3, 'to': FALL + 1} for i in range(7)]

notes = [
  {'x': -102, 'z': -262, 'h': 9, 'name': 'Hannibal quarter', 'info': 'Blocks of houses from the early 2nd century BC, on straight streets about 6 metres wide with steps on the slope. Each house had a cistern below.', 'sure': 'Known from excavations. The houses you see are drawn after them, not one by one.', 'from': -195, 'to': FALL},
  {'x': G1[0], 'z': G1[1], 'h': 14, 'name': 'Sea Gate', 'info': 'A gate in the sea wall, at the end of a street 9 metres wide. The other streets here were about 3 metres.', 'sure': 'Known from excavations.', 'from': -450, 'to': FALL},
  {'x': 540, 'z': -215, 'h': 9, 'name': 'Magon quarter', 'info': 'Houses behind the sea wall of the 5th century BC.', 'sure': 'Known from excavations.', 'from': -450, 'to': FALL},
  {'x': 300, 'z': 60, 'h': 7, 'name': 'The first city', 'info': 'The oldest houses lay on this low ground by the shore. They had mud brick walls and floors of beaten clay, on about 10 hectares in the 7th century BC.', 'sure': 'Tradition says 814 BC. The place is from excavations.', 'to': -500},
  {'x': 200, 'z': 1040, 'h': 6, 'name': 'The outer quay', 'info': 'A platform of earth and stone where ships were unloaded, sheltered from the wind.', 'sure': 'The platform is known. Its size here is imagined.', 'from': -250, 'to': FALL - 1},
  {'x': -700, 'z': -500, 'h': 8, 'name': 'Megara', 'info': 'A suburb with fewer houses than Byrsa. Many Punic cisterns were found in it.', 'sure': 'The gardens and houses are imagined.', 'from': -300, 'to': FALL},
]
fields = []
import random
rr = random.Random(4)
for i in range(74):
    x, z = rr.uniform(-1720, 1200), rr.uniform(-1720, 1500)
    if -620 < x and z > -640 and not x < -620: continue
    fields.append({'x': round(x), 'z': round(z), 'w': rr.randrange(70, 160), 'd': rr.randrange(60, 130), 'rot': round(rr.uniform(-.3, .3), 2)})
yr = lambda y: f'{-y} BC'
spec = {
  'id': 'carthage', 'name': 'Carthage', 'years': [-814, END], 'level': 'marks', 'kit': 'punicwhite', 'lively': 1, 'pinkFrom': 1800, 'climate': 'med', 'lat': 36.85,
  'half': H, 'dem': land['dem'], 'low': 1.7, 'beach': 12, 'open': 'es', 'folk': 100, 'trees': 1.6, 'clear': 5,
  'eras': [
    {'to': -760, 'sub': 'A few houses on the shore', 'folk': 36}, {'from': -760, 'to': -600, 'sub': 'The first city, about 10 hectares by the sea', 'folk': 60}, {'from': -600, 'to': -450, 'sub': 'The city grows along the shore'},
    {'from': -450, 'to': -300, 'sub': 'The sea wall stands'}, {'from': -300, 'to': W, 'sub': 'A great city of the sea'}, {'from': W, 'to': FALL - 3, 'sub': 'The two harbours and the last Punic generations'},
    {'from': FALL - 3, 'to': FALL, 'sub': 'The city under siege'}, {'from': FALL, 'to': FALL + 1, 'sub': 'The year the city burned', 'fire': .3, 'folk': 0, 'clear': 1.5}, {'from': FALL + 1, 'sub': 'Ruins', 'folk': 0, 'trees': 2.6}],
  'hills': [], 'water': water, 'walls': walls, 'streets': streets, 'plazas': plazas, 'districts': districts, 'fields': fields, 'landmarks': landmarks, 'notes': notes, 'boats': boats, 'far': far,
  'horizon': [{'prof': land['skyline']}],
  'spawns': [{'to': -500, 'x': 380, 'z': 90, 'yaw': .9}, {'from': -500, 'to': -400, 'x': 170, 'z': 215, 'yaw': .6}, {'from': -400, 'to': FALL, 'x': 40, 'z': 262, 'yaw': .25}, {'from': FALL, 'x': 40, 'z': 262, 'yaw': .25}],
  'known': [
    'Places and distances are real: the shore, the hills and the harbour lagoons are measured on the map of today',
    'The round war harbour with its island and sheds, and the merchant harbour joined to it',
    'Byrsa with its citadel, the houses of the Hannibal quarter and the straight streets of beaten earth with steps',
    'The sea wall of the 5th century BC, the Sea Gate street 9 metres wide and the narrow streets of the Magon quarter',
    'The Tophet, about 6,000 square metres, and the cemeteries on the hills',
    'The triple wall across the isthmus, 4.0 to 4.8 kilometres long. It stands to the west at its real distance',
    'The fire and the end of the city in 146 BC, and the siege works of Scipio'],
  'guess': [
    'The form of the temple of Eshmun beyond its sixty steps and its open court',
    'The square, the council house and the temple of Apollo: archaeologists have not found the square',
    'The hilltop: the Romans cut it away, so its old height is not known',
    'The exact line of the city wall, and the height of houses. Appian says six storeys, excavations have not proven it',
    'The old shoreline in front of the harbours, and the course of the early channel',
    'The people, their clothes and their work, the shops on the streets and what they sell',
    'The steps on the three streets up to Byrsa: steps were found on the southern slope, but not on these streets',
    'The few small openings high in the white walls. The source says the houses were blank to the street',
    'Workshops, stores, the houses one by one, and all colours',
    'The city before 450 BC: very little of it is known'],
  'sources': [['Carthage', 'https://en.wikipedia.org/wiki/Carthage'], ['Ports puniques de Carthage', 'https://fr.wikipedia.org/wiki/Ports_puniques_de_Carthage'], ['Site archéologique de Carthage', 'https://fr.wikipedia.org/wiki/Site_arch%C3%A9ologique_de_Carthage'], ['Byrsa', 'https://fr.wikipedia.org/wiki/Byrsa'], ["Temple d'Eshmoun", 'https://fr.wikipedia.org/wiki/Temple_d%27Eshmoun_(Carthage)'], ['Siege of Carthage', 'https://en.wikipedia.org/wiki/Siege_of_Carthage_(Third_Punic_War)'], ['Tophet of Carthage', 'https://en.wikipedia.org/wiki/Carthage_tophet'], ['Shore, lagoons and ruins: © OpenStreetMap contributors, Overture Maps', 'https://overturemaps.org/'], ['Heights: Terrain Tiles', 'https://registry.opendata.aws/terrain-tiles/']],
}
json.dump(spec, open(R + 'site/cities/carthage.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('carthage.json', len(landmarks), 'landmarks', len(districts), 'districts; ring of walls', round((sum(sum(math.dist(a, b) for a, b in zip(w['pts'], w['pts'][1:])) for w in (far[0], far[3], far[4])) + sum(math.dist(a, b) for a, b in zip(seawall, seawall[1:]))) / 1000, 1), 'km; gates', G1, G2, G3, G4)
