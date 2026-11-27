"""Check each delivered binary STL independently of the CAD kernel."""
import collections
import json
import math
import struct
from pathlib import Path

def check(path):
    raw=path.read_bytes()
    n,=struct.unpack_from('<I',raw,80)
    assert len(raw)==84+50*n and n>0
    edges=collections.Counter()
    neighbors=collections.defaultdict(set)
    verts=set()
    volume=0.
    for values in struct.iter_unpack('<12fH',raw[84:]):
        a,b,c=values[3:6],values[6:9],values[9:12]
        assert a!=b and b!=c and c!=a
        for u,v in ((a,b),(b,c),(c,a)):
            edges[u,v]+=1
            neighbors[u].add(v)
            neighbors[v].add(u)
        verts.update([a,b,c])
        volume+=(a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]))/6
    assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
    visited=set()
    todo=[next(iter(verts))]
    while todo:
        u=todo.pop()
        if u in visited: continue
        visited.add(u)
        todo.extend(neighbors[u]-visited)
    assert visited==verts and volume>0
    return dict(triangles=n,connected=True,watertight=True,oriented=True,volume_cm3=volume/1000)
