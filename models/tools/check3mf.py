import re, sys, zipfile
from collections import Counter
z=zipfile.ZipFile(sys.argv[1]); d=z.read('3D/3dmodel.model').decode()
print(re.findall(r'unit="[^"]+"',d)[0])
v=[tuple(map(float,m)) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"',d)]
tr=[tuple(map(int,m)) for m in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"',d)]
print(len(v),'verts',len(tr),'tris')
print('bbox',[(round(min(p[i] for p in v),3),round(max(p[i] for p in v),3)) for i in range(3)])
vol=sum((A[0]*(B[1]*C[2]-B[2]*C[1])-A[1]*(B[0]*C[2]-B[2]*C[0])+A[2]*(B[0]*C[1]-B[1]*C[0]))/6 for A,B,C in ((v[a],v[b],v[c]) for a,b,c in tr))
print('volume mm3',round(vol,1))
e=Counter()
for a,b,c in tr:
    for x,y in ((a,b),(b,c),(c,a)): e[(x,y)]+=1
bad=[k for k,n in e.items() if n!=1 or e.get((k[1],k[0]),0)!=1]
print('non-manifold/unpaired directed edges:',len(bad))
print('PASS' if not bad and vol>0 else 'FAIL')
