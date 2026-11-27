"""Make conservative underside envelopes from placed KiCad footprints (board-normal axes)."""
import math
import re
from pathlib import Path
import cadquery as cq

def keepout_zones(repo,holes,origin):
    board=(Path(repo)/'kicad/keyboard83.kicad_pcb').read_text(encoding='utf8')
    zones={}
    for zone in board.split('\n\t(zone\n')[1:]:
        name=re.search(r'\(name "M2 keep-out H(\d+)"',zone)
        if not name:continue
        i=int(name[1]); x,y=holes[i-1]; x+=origin[0]; y+=origin[1]
        assert all(t in zone for t in ('(layers "F.Cu" "B.Cu")','(tracks not_allowed)','(vias not_allowed)','(copperpour not_allowed)'))
        points=[(float(a),float(b)) for a,b in re.findall(r'\(xy ([-.\d]+) ([-.\d]+)\)',zone.split('(polygon',1)[1])]
        radii=[math.dist((x,y),p) for p in points]
        assert len(points)==36 and max(abs(r-3) for r in radii)<.00001
        zones[f'H{i}']={'vertices':len(points),'nominal_radius_mm':3.}
    assert len(zones)==8,'Use the revised PCB with the eight named M2 keep-outs.'
    return zones

def envelopes(repo, origin, module, tilt):
    board=(Path(repo)/'kicad/keyboard83.kicad_pcb').read_text(encoding='utf8')
    result={'socket':[], 'diode':[], 'stabilizer':[], 'module':[('U1',module)]}
    for fp in board.split('\n\t(footprint ')[1:]:
        ref=re.search(r'\(property "Reference" "([^"]+)',fp)[1]
        kind=re.fullmatch(r'(SW|D|ST)\d+',ref)
        if not kind:
            continue
        x,y,*angles=map(float,re.search(r'\(at ([^)]+)',fp)[1].split())
        angle=math.radians(angles[0] if angles else 0)
        def locate(u,v):
            return (x-origin[0]+u*math.cos(angle)+v*math.sin(angle),
                    -(y-origin[1]-u*math.sin(angle)+v*math.cos(angle)))
        items=fp.split('\n\t\t(')
        if kind[1]=='ST':
            # Reserve a 6 mm washer/head at both actual screw holes and the clip holes.
            for obj in items:
                if not obj.startswith('pad '): continue
                xy=locate(*map(float,re.search(r'\(at ([-.\d]+) ([-.\d]+)',obj).groups()))
                shape=cq.Solid.makeCylinder(3.,3.,(*xy,-3.))
                result['stabilizer'].append((ref,tilt(shape)))
        else:
            pts=[locate(float(u),float(v)) for obj in items
                 if obj.startswith(('fp_line','fp_arc')) and '"B.CrtYd"' in obj
                 for u,v in re.findall(r'\((?:start|mid|end) ([-.\d]+) ([-.\d]+)\)',obj)]
            xs,ys=zip(*pts)
            # Full courtyard bounding rectangle, including half the 0.05 mm pen width.
            shape=cq.Solid.makeBox(max(xs)-min(xs)+.05,max(ys)-min(ys)+.05,3.,
                                   (min(xs)-.025,min(ys)-.025,-3.))
            result['socket' if kind[1]=='SW' else 'diode'].append((ref,tilt(shape)))
    assert [len(v) for v in result.values()]==[83,83,16,1]
    return result

def nearest(solids,targets):
    # Bounding-box distances prune only pairs that cannot improve the exact minimum.
    def interval(bb):
        return [(bb.xmin,bb.xmax),(bb.ymin,bb.ymax),(bb.zmin,bb.zmax)]
    def bound(a,b):
        return math.sqrt(sum(max(0,lo-v,u-hi)**2 for (lo,hi),(u,v) in zip(a,b)))
    cache=[(ref,shape,interval(shape.BoundingBox())) for ref,shape in targets]
    pairs=[]
    for h,post in enumerate(solids,1):
        bb=interval(post.BoundingBox())
        pairs.extend((bound(bb,other),h,i) for i,(_,_,other) in enumerate(cache))
    best=math.inf
    for lower,h,i in sorted(pairs):
        if lower>best+.0001:break
        ref,shape,_=cache[i]
        gap=solids[h-1].distance(shape)
        if gap<best:
            best=gap
            match={'boss':f'H{h}','component':ref,'gap_mm':gap}
    assert best>0.00001,match
    return match
