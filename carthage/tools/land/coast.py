import json,math,warnings; warnings.filterwarnings('ignore')
from shapely import wkb
from shapely.geometry import box,Point
from shapely.ops import transform,unary_union
O=(36.84975,10.32512); kx=111320*math.cos(math.radians(O[0])); kz=110980
P=lambda x,y,z=None:((x-O[1])*kx,(O[0]-y)*kz)
W=[]
for r in json.load(open('ov/water.json')):
  if r['class'] in('ocean','bay','lake','lagoon','reservoir','canal'):
    g=transform(lambda x,y,z=None:P(x,y),wkb.loads(bytes.fromhex(r['geometry'])))
    if g.area: W.append(g.buffer(0).intersection(box(-9500,-9500,9500,9500)))
w=unary_union(W).buffer(0)
near=w.intersection(box(-2300,-2300,2500,2500))
o=near.buffer(-28).buffer(28); G=list(getattr(o,'geoms',[o]))
for g in G: print('part',round(g.area),[round(v) for v in g.bounds],len(g.interiors))
near2=near.buffer(30).buffer(-60).buffer(30)
for g in getattr(near2,'geoms',[near2]): print('smooth',round(g.area),[round(v) for v in g.bounds],len(g.interiors))
import pickle; pickle.dump((w,near,near2,o),open('coast.pkl','wb'))
