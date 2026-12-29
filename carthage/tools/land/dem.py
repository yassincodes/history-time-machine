import sys,subprocess,os
import numpy as np
from PIL import Image
d=sys.argv[1]; z=14; X=range(8656,8668); Y=range(6376,6392)
big=np.zeros((len(Y)*256,len(X)*256),np.float32)
for j,y in enumerate(Y):
  for i,x in enumerate(X):
    f=f'{d}/{z}_{x}_{y}.png'
    if not os.path.exists(f): subprocess.run(['curl','-sf','-o',f,f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'],check=True)
    a=np.asarray(Image.open(f).convert('RGB')).astype(np.float32); big[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
np.save(d+'/dem.npy',big); print(big.shape,big.min(),big.max())
import math
def px(la,lo): n=2**z*256; return ((lo+180)/360*n-X[0]*256,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n-Y[0]*256)
for n,la,lo in (('byrsa',36.8529,10.3235),('port',36.8456,10.3265),('sidi',36.8708,10.3475),('sea',36.85,10.34),('lagoon rect',36.8425,10.3248)):
  x,y=px(la,lo); print(n,[round(float(v),1) for v in big[int(y)-2:int(y)+3:2,int(x)-2:int(x)+3:2].ravel()])
im=np.clip((big+10)*3,0,255).astype(np.uint8); Image.fromarray(im).save(d+'/dem.png')
