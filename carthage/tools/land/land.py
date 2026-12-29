# makes the ground of Carthage for the page: heights near and far, shore, harbour lagoons, skyline
import json,math,pickle,sys,os,subprocess
import numpy as np
from PIL import Image
from shapely.geometry import Point,Polygon,box
from shapely import contains_xy
from scipy.ndimage import gaussian_filter,map_coordinates
O=(36.84975,10.32512); kx=111320*math.cos(math.radians(O[0])); kz=110980; R0=sys.argv[1]  # the repository folder, ending in /
w,near,near2,o=pickle.load(open('coast.pkl','rb'))
def grid(half,step):
  n=int(2*half/step)+1; a=np.arange(n)*step-half; return n,*np.meshgrid(a,a)
def pix(x,z,Z,X0,Y0):
  n=2**Z*256; lo=O[1]+x/kx; la=np.radians(O[0]-z/kz); return ((lo+180)/360*n-X0*256-.5,(1-np.arcsinh(np.tan(la))/math.pi)/2*n-Y0*256-.5)
dem=np.load('dem/dem.npy')
def samp(x,z,s):
  d=gaussian_filter(np.maximum(dem,0),s); px,pz=pix(x,z,14,8656,6376); return map_coordinates(d,[pz,px],order=1,mode='nearest')
n1,X,Z=grid(1980,12); H=samp(X,Z,2.2); 
n2,XF,ZF=grid(9000,90); HF=samp(XF,ZF,5); sea=contains_xy(w,XF,ZF); HF=np.where(sea,-6,np.maximum(HF,1.2))
os.makedirs('dem9',exist_ok=True)
open(R0+'site/cities/carthage.dem','wb').write((np.round(np.concatenate([H.ravel(),HF.ravel()])*10)).astype('<i2').tobytes())
main=max(near2.geoms,key=lambda g:g.area).simplify(2.5)
ring=[(round(x,1),round(z,1)) for x,z in main.exterior.coords[:-1]]
# skyline from coarse tiles, seen from 25 m above the sea
z=9;X0,Y0,NX,NY=268,197,5,5
big=np.zeros((NY*256,NX*256),np.float32)
ps=[]
for j in range(NY):
  for i in range(NX):
    f=f'dem9/{X0+i}_{Y0+j}.png'
    if not os.path.exists(f): ps.append(subprocess.Popen(['curl','-sf','-o',f,f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/9/{X0+i}/{Y0+j}.png']))
for p in ps: p.wait()
for j in range(NY):
  for i in range(NX):
    a=np.asarray(Image.open(f'dem9/{X0+i}_{Y0+j}.png').convert('RGB')).astype(np.float32); big[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
d=np.arange(9000,65000,250.); prof=[]
for az in range(0,360,1):
  x=np.sin(math.radians(az))*d; zz=-np.cos(math.radians(az))*d; px,pz=pix(x,zz,9,X0,Y0)
  h=map_coordinates(big,[pz,px],order=1,mode='nearest'); t=(np.maximum(h,0)-25-d*d/(2*6371000*1.15))/d; t=np.where(h>5,t,-1); k=int(t.argmax()); prof.append([round(max(float(t[k]),-.0028)*1000,1),round(float(d[k])/1000)])
isl=[g for g in near2.geoms if abs(g.centroid.x-33)<60 and abs(g.centroid.y-530)<60][0]; rect=[g for g in near2.geoms if 740<g.bounds[1]<760][0]
pts=np.array(isl.exterior.coords); c=np.array([33.,528.]); r=np.hypot(*(pts-c).T)
print('ring radii',np.percentile(r,[2,10,30,50,70,90,98]).round())
json.dump({'origin':O,'shore':ring,'circle_today':[[round(a),round(b)] for a,b in isl.simplify(3).exterior.coords],'rect_today':[[round(a),round(b)] for a,b in rect.simplify(4).exterior.coords],'skyline':prof,'dem':{'file':'carthage.dem','n':n1,'half':1980,'fn':n2,'fhalf':9000}},open(R0+'carthage/data/land.json','w'))
print(len(ring),n1,n2,H.max(),HF.max()); print('sky',[ (i*10,prof[i*10]) for i in range(36)]); print('rect',rect.minimum_rotated_rectangle.exterior.coords[:])
