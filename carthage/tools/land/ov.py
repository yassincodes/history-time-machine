import sys,json,os,concurrent.futures as cf
import pyarrow.parquet as pq, pyarrow.compute as pc, pyarrow as pa
from pyarrow import fs
th,ty,out=sys.argv[1:4]; b=(10.24,36.80,10.40,36.92)
S=fs.S3FileSystem(anonymous=True,region='us-west-2',proxy_options=os.environ.get('HTTPS_PROXY') or None,tls_ca_file_path='/root/.ccr/ca-bundle.crt') if 0 else None
import urllib.request,re,io
base='https://overturemaps-us-west-2.s3.amazonaws.com/'
L=urllib.request.urlopen(base+f'?list-type=2&prefix=release/2026-12-16.0/theme={th}/type={ty}/').read().decode()
K=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',L) if k.endswith('parquet')]
class R(io.RawIOBase):
  def __init__(s,k,n): s.u=base+k; s.n=n; s.p=0; s.c={}
  def seekable(s): return True
  def readable(s): return True
  def tell(s): return s.p
  def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
  def read(s,m=-1):
    if m is None or m<0: m=s.n-s.p
    if m==0: return b''
    a=s.p;e=min(s.n,a+m)
    for t in range(4):
      try: d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={a}-{e-1}'}),timeout=40).read(); break
      except Exception as x:
        if t==3: raise
    s.p=a+len(d); return d
  def readinto(s,B): d=s.read(len(B)); B[:len(d)]=d; return len(d)
def one(q):
  k,n=q; f=pq.ParquetFile(R(k,n)); m=f.metadata; idx={m.schema.column(i).path:i for i in range(m.num_columns)}
  g=[]
  for i in range(m.num_row_groups):
    r=m.row_group(i); st=lambda c:r.column(idx['bbox.'+c]).statistics
    if st('xmin').min<=b[2] and st('xmax').max>=b[0] and st('ymin').min<=b[3] and st('ymax').max>=b[1]: g.append(i)
  o=[]
  for i in g:
    t=f.read_row_group(i); B=t['bbox'].combine_chunks()
    x=pc.and_(pc.and_(pc.less(B.field('xmin'),b[2]),pc.greater(B.field('xmax'),b[0])),pc.and_(pc.less(B.field('ymin'),b[3]),pc.greater(B.field('ymax'),b[1])))
    o+=t.filter(x).to_pylist()
  return o
A=[]
with cf.ThreadPoolExecutor(12) as E:
  for r in E.map(one,K): A+=r
for r in A: r['geometry']=r['geometry'].hex()
json.dump(A,open(out,'w'),default=str,ensure_ascii=False); print(ty,len(K),'files',len(A),'rows')
