"""Read the unmodified Peach83 checkout. Coordinates in mm."""
import hashlib
import json
import math
import re
from collections import defaultdict
from pathlib import Path


def read_loops(path):
    """Join the exact endpoints of the source LINE entities into cycles."""
    lines = path.read_text().splitlines()
    groups = [(int(k), v.strip()) for k, v in zip(lines[::2], lines[1::2])]
    entities = groups[groups.index((2, "ENTITIES")) + 1:]
    edges = defaultdict(list)
    i = 0
    while entities[i] != (0, "ENDSEC"):
        assert entities[i] == (0, "LINE"), entities[i]
        j = i + 1
        while entities[j][0] != 0:
            j += 1
        data = dict(entities[i + 1:j])
        a, b = [(float(data[k]), float(data[k + 10])) for k in (10, 11)]
        edges[a].append(b)
        edges[b].append(a)
        i = j
    assert all(len(n) == 2 for n in edges.values())
    loops = []
    while edges:
        start = next(iter(edges))
        loop = [start]
        prev, curr = start, edges[start][0]
        while curr != start:
            loop.append(curr)
            n = edges[curr]
            prev, curr = curr, n[1] if n[0] == prev else n[0]
        for p in loop:
            del edges[p]
        loops.append(loop)
    return sorted(loops, key=lambda p: max(x for x,y in p)-min(x for x,y in p), reverse=True)


def extents(loop):
    x,y = zip(*loop)
    return min(x),min(y),max(x),max(y)


def load_inputs(repo, pitch, strip):
    repo = Path(repo)
    files = [repo / f for f in ('plate/switch-plate.dxf','layout/keyboard-layout.json','kicad/keyboard83.kicad_pcb')]
    outline, *cuts = read_loops(files[0])
    x0, _, _, y0 = extents(outline)
    keys = []
    y = 0
    for row in json.loads(files[1].read_text(encoding='utf-8')):
        x, w = 0, 1
        for key in row:
            if isinstance(key, dict):
                x += key.get('x',0)
                y += key.get('y',0)
                w = key.get('w',w)
            else:
                keys.append(((x+w/2)*pitch,strip+(y+0.5)*pitch,w,key))
                x += w
                w = 1
        y += 1
    pcb = files[2].read_text(encoding='utf-8')
    rect, = [r for r in re.findall(r'\n\t\(gr_rect (.*?)\n\t\)',pcb.replace('(gr_rect\n','(gr_rect '),re.S) if '"Edge.Cuts"' in r]
    def xy(term, data):
        return tuple(map(float,re.search(r'\('+term+r' ([-.\d]+) ([-.\d]+)', data).groups()))
    bx,by=xy('start',rect)
    ex,ey=xy('end',rect)
    fps={}
    for fp in pcb.split('\n\t(footprint ')[1:]:
        ref=re.search(r'\(property "Reference" "([^"]+)',fp)[1]
        fx,fy=xy('at',fp)
        fps[ref] = (fx-bx,fy-by)
        if re.fullmatch(r'H\d+',ref):
            assert '"MountingHole_M2"' in fp and 'np_thru_hole' in fp and '(drill 2.2)' in fp
    assert len(keys)==83
    pcb_errors=[math.dist(k[:2],fps['SW'+str(i)]) for i,k in enumerate(keys,1)]
    # Use the symmetrical 14-mm switch opening, including for compound stab profiles.
    centre_errors=[]
    used=set()
    for kx,ky,w,label in keys:
        cx,cy=x0+kx,y0-(ky-strip)
        candidates=[]
        for i,loop in enumerate(cuts):
            xmin,ymin,xmax,ymax=extents(loop)
            if xmin<cx<xmax and ymin<cy<ymax:
                # The two horizontal switch ledges cross its centreline.
                crosses=[a[1] for a,b in zip(loop,loop[1:]+loop[:1])
                         if a[1]==b[1] and min(a[0],b[0])<cx<max(a[0],b[0])]
                assert len(crosses)==2 and abs(abs(crosses[0]-crosses[1])-14)<0.015
                candidates.append((i,math.hypot((xmin+xmax)/2-cx,sum(crosses)/2-cy)))
        assert len(candidates)==1
        i,error=candidates[0]
        assert i not in used
        used.add(i)
        centre_errors.append(error)
    return dict(outline=outline,cuts=cuts,keys=keys,origin=(x0,y0),size=(ex-bx,ey-by),
                holes=[fps['H'+str(i)] for i in range(1,9)],controller=fps['U1'],
                switch_error=max(centre_errors),pcb_error=max(pcb_errors),
                hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
