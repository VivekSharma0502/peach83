import json,re
L=open('plate.dxf').read().split('\n')
segs=[]
i=0
while i<len(L):
    if L[i].strip()=='LINE':
        d={}
        j=i+1
        while j<len(L) and L[j].strip()!='0':
            code=L[j].strip(); val=L[j+1].strip(); d[code]=float(val) if code in('10','20','11','21') else val; j+=2
        segs.append((d['10'],d['20'],d['11'],d['21'])); i=j
    else: i+=1
print('segments',len(segs))
# group into closed loops by connectivity
from collections import defaultdict
pts=defaultdict(list)
def k(x,y): return (round(x,2),round(y,2))
for s in segs: pts[k(s[0],s[1])].append(s); pts[k(s[2],s[3])].append(s)
seen=set(); loops=[]
for s in segs:
    if s in seen: continue
    stack=[s]; comp=[]
    while stack:
        t=stack.pop()
        if t in seen: continue
        seen.add(t); comp.append(t)
        for p in (k(t[0],t[1]),k(t[2],t[3])): stack+=pts[p]
    xs=[c[0] for c in comp]+[c[2] for c in comp]; ys=[c[1] for c in comp]+[c[3] for c in comp]
    loops.append((min(xs),max(xs),min(ys),max(ys),len(comp)))
loops.sort(key=lambda l:-(l[1]-l[0])*(l[3]-l[2]))
outline=loops[0]; print('outline',[round(v,3) for v in outline[:4]])
H=outline[3]
cut=[]
for l in loops[1:]:
    w=l[1]-l[0]; h=l[3]-l[2]
    cut.append(((l[0]+l[1])/2,(l[2]+l[3])/2,w,h))
print('cutouts',len(cut), 'sizes',sorted(set((round(c[2],2),round(c[3],2)) for c in cut)))
keys=json.load(open('keys.json'))
U=19.05
# plate origin: top-left of key area = outline minx, outline maxy (DXF y up)
x0=outline[0]; ytop=outline[3]
bad=[];matched=0
for kk in keys:
    cx=x0+(kk['x']+kk['w']/2)*U; cy=ytop-(kk['y']+0.5)*U
    best=min(cut,key=lambda c:(c[0]-cx)**2+(c[1]-cy)**2)
    d=((best[0]-cx)**2+(best[1]-cy)**2)**.5
    # stab cutouts wider: compare center only
    if d>0.15: bad.append((kk['lab'],round(d,3)))
    else: matched+=1
print('keys matched',matched,'/',len(keys),'mismatches',bad[:10])
