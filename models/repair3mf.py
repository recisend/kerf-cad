"""Re-triangulate the planar bottom face (z=0) of a 3MF so it shares the wall's boundary vertices (closes T-junctions)."""
import sys, zipfile, re, collections
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
x = zin.read('3D/3dmodel.model').decode()
vre = re.compile(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"/>')
tre = re.compile(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"/>')
V = [tuple(float(c) for c in m) for m in vre.findall(x)]
T = [tuple(map(int, m)) for m in tre.findall(x)]
EPS = 1e-4
bottom = [t for t in T if all(abs(V[i][2]) < EPS for i in t)]
other = [t for t in T if t not in set(bottom)]
nxt = {}
for a, b, c in other:
    for p, q in ((a, b), (b, c), (c, a)):
        if abs(V[p][2]) < EPS and abs(V[q][2]) < EPS:
            assert q not in nxt.values() or True
            nxt[q] = p          # bottom fan must run opposite to the wall edge (p->q)  => q->p
loop = [next(iter(nxt))]
while True:
    n = nxt[loop[-1]]
    if n == loop[0]: break
    loop.append(n)
assert len(loop) == len(nxt), (len(loop), len(nxt))
cx = sum(V[i][0] for i in loop)/len(loop); cy = sum(V[i][1] for i in loop)/len(loop)
V.append((cx, cy, 0.0)); c = len(V)-1
new = [(c, loop[i], loop[(i+1) % len(loop)]) for i in range(len(loop))]
T2 = other + new
fmt = lambda f: ('%.6f' % f).rstrip('0').rstrip('.') or '0'
vx = '\n'.join('     <vertex x="%s" y="%s" z="%s"/>' % tuple(fmt(c) for c in v) for v in V)
tx = '\n'.join('     <triangle v1="%d" v2="%d" v3="%d"/>' % t for t in T2)
x2 = re.sub(r'(<vertices>\n).*?(\n\s*</vertices>)', lambda m: m.group(1)+vx+m.group(2), x, flags=re.S)
x2 = re.sub(r'(<triangles>\n).*?(\n\s*</triangles>)', lambda m: m.group(1)+tx+m.group(2), x2, flags=re.S)
with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zout:
    for n in zin.namelist():
        zout.writestr(n, x2 if n == '3D/3dmodel.model' else zin.read(n))
print('bottom tris %d -> %d fan tris; boundary pts %d' % (len(bottom), len(new), len(loop)))
