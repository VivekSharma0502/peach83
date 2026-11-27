"""Build from a Peach83 checkout: python peach83.py PATH_TO_REPO OUTPUT_DIR

Requires CadQuery 2.8 and ezdxf 1.4. The drawing system is right-handed:
X right, Y towards the back, Z up. The PCB datum has s positive to the front.
All feature dimensions are millimetres. STL coordinates are millimetres.
"""
import argparse
import json
import math
import hashlib
from pathlib import Path
import cadquery as cq
import ezdxf
from geometry_input import load_inputs, extents
from mesh_quality import check as check_mesh
from component_check import envelopes, nearest, keepout_zones

WIDTH, DEPTH, STRIP, PITCH = 314.325, 148.825, 25., 19.05
PCB, PLATE, PLATE_ABOVE_PCB = 1.6, 1.5, 5.
ANGLE, FLOOR, FRONT_GAP = 6., 3., 4.6
CLEAR, WALL, RIM_RISE, OUTER_RADIUS = .95, 4., 3., 2.5
POCKET_TOOL_R, RELIEF_OFFSET = 2.5, 1.65
HOLES = [(20.25,13.75),(289.75,14.25),(21.5,45.),(182.25,45.5),
         (264.25,45.),(30.5,101.75),(147.75,105.),(264.25,110.25)]
BOARD_DRILL, BOSS, PILOT, PILOT_DEPTH = 2.2, 6., 3.2, 4.
NECK, BASE_OD, FLARE_RUN = 4., 9.6, 3.
GUSSET_W, GUSSET_R, GUSSET_TIP_H = 1.6, 7.3, 1.2
PAD_H, PAD_D = 2.4, 10.
TONGUE_DEPTH, TONGUE_W, JOINT_FIT = 2., 1.2, .20
WALL_STRAP_Z, WALL_STRAP_H, WALL_PAD = -11.8, 8., 1.4
FOOT_PROJECTION = .8
USB_X, USB_DROP, USB_W, USB_H, USB_RADIUS = 157.16, 2.75, 18., 10., 1.5
MODULE_W, MODULE_D, MODULE_H = 18., 23.5, 5.7
FOOT_D, FOOT_DEPTH, FOOT_INSET = 10.4, 1.2, 9.
SEAM, SEAM_GAP = 125., .2
BRIDGE_AT = (20.,60.,84.)  # desk-plane distances; allow for the raised insert pads
BRIDGE_W, BRIDGE_D, BRIDGE_T, BRIDGE_R = 36., 12., 3., 2.
SCREW_OFFSET, PIN_OFFSET, PIN_D, PIN_HEIGHT, PIN_CLEAR = 12., 6., 3., 2., .18
SEAM_SCREW_HEAD_H, SEAM_SCREW_HEAD_D = 1.6, 4.
CAP_INSET, CAP_BOTTOM, CAP_TRAVEL = .5, 4., 4.
CAP_HEIGHTS = (10.,10.,9.,8.,8.,9.)  # illustrative Cherry row envelopes
BED = 220.
SIN, COS = math.sin(math.radians(ANGLE)), math.cos(math.radians(ANGLE))
BACK_Z = FLOOR + FRONT_GAP + DEPTH*SIN
RIM = PCB + PLATE_ABOVE_PCB + RIM_RISE
MARGIN = CLEAR + WALL

def tilt(shape):
    return shape.rotate((0,0,0),(1,0,0),ANGLE).translate((0,0,BACK_Z))

def point(x,s,n=0):
    return (x,-s*COS-n*SIN,BACK_Z-s*SIN+n*COS)

def box(x,y,z,dx,dy,dz):
    return cq.Solid.makeBox(dx,dy,dz,(x,y,z))

def rounded_box(x,y,z,dx,dy,dz,r):
    return cq.Workplane(obj=box(x,y,z,dx,dy,dz)).edges('|Z').fillet(r).val()

def cyl(x,y,z,d,h):
    return cq.Solid.makeCylinder(d/2,h,(x,y,z))

def rim_box(gap,low,high,rad=0):
    args=(-gap,-DEPTH-gap,low,WIDTH+2*gap,DEPTH+2*gap,high-low)
    return rounded_box(*args,rad) if rad else box(*args)

def post_at(x,s):
    base_depth=NECK+FLARE_RUN
    axis_depth=(point(x,s)[2]-FLOOR)/COS
    bottom=-axis_depth-3
    tube=cyl(0,0,-NECK,BOSS,NECK)
    cone=cq.Solid.makeCone(BASE_OD/2,BOSS/2,FLARE_RUN,(0,0,-base_depth))
    base=cyl(0,0,bottom,BASE_OD,-base_depth-bottom)
    ribs=[]
    for angle in (0,120,240):
        # Follow the true floor at each rib end before clipping the inclined post.
        tip_n=-axis_depth-GUSSET_R*math.sin(math.radians(angle))*SIN/COS+GUSSET_TIP_H/COS
        vertices=[(2.8,-GUSSET_W/2,bottom),(GUSSET_R,-GUSSET_W/2,bottom),
                  (GUSSET_R,-GUSSET_W/2,tip_n),(2.8,-GUSSET_W/2,-NECK-.4)]
        rib=cq.Solid.extrudeLinear(cq.Wire.makePolygon(vertices,close=True),[],(0,GUSSET_W,0))
        ribs.append(rib.rotate((0,0,0),(0,0,1),angle))
    reinforced=cone.fuse(base,*ribs).clean()
    clip=box(x-14,-s-15,FLOOR,28,32,60)
    def fit(shape):
        return tilt(shape.translate((x,-s,0))).intersect(clip).clean()
    return fit(tube.fuse(reinforced)),fit(reinforced)

def build_tray():
    # Trim the outer inclined extrusion at the desk and the cavity at the flat floor.
    depth_tool=BACK_Z+DEPTH+20
    above_desk=box(-50,-DEPTH-50,0,WIDTH+100,DEPTH+100,depth_tool)
    above_floor=above_desk.translate((0,0,FLOOR))
    outer=tilt(rim_box(MARGIN,-depth_tool,RIM,OUTER_RADIUS)).intersect(above_desk)
    cavity=rim_box(CLEAR,-depth_tool,RIM+2,POCKET_TOOL_R)
    # Cutter-radius corner pockets admit the fixed square PCB, including tolerance.
    reliefs=[cyl(x,-s,-depth_tool,2*POCKET_TOOL_R,depth_tool+RIM+2)
             for x in (-CLEAR+RELIEF_OFFSET,WIDTH+CLEAR-RELIEF_OFFSET)
             for s in (-CLEAR+RELIEF_OFFSET,DEPTH+CLEAR-RELIEF_OFFSET)]
    pocket=tilt(cavity.fuse(*reliefs)).intersect(above_floor)
    shell=outer.cut(pocket)
    # Bores are coaxial with the tilted board holes. Boss caps are the PCB datum.
    posts=[post_at(x,s)[0] for x,s in HOLES]
    shell=shell.fuse(*posts)
    cutters=[tilt(cyl(x,-s,-PILOT_DEPTH,PILOT,PILOT_DEPTH+1)) for x,s in HOLES]
    usb_tool=box(USB_X-USB_W/2,-2,-USB_DROP-USB_H/2,USB_W,MARGIN+4,USB_H)
    usb_tool=cq.Workplane(obj=usb_tool).edges('|Y').fillet(USB_RADIUS).val()
    cutters.append(tilt(usb_tool))
    for x in (FOOT_INSET,WIDTH-FOOT_INSET):
        for s in (FOOT_INSET,DEPTH-FOOT_INSET):
            cutters.append(cyl(x,-s,-1,FOOT_D,1+FOOT_DEPTH))
    return shell.cut(*cutters).clean(), shell, tilt(usb_tool)

def split_parts(tray):
    # Shared assembly coordinates on both halves. Leave an actual seam tolerance.
    joined=tray
    for s in BRIDGE_AT:
        for sign in (-1,1):
            xx=SEAM+sign*SCREW_OFFSET
            joined=joined.fuse(cyl(xx,-s,FLOOR,PAD_D,PAD_H),
                               cyl(SEAM+sign*PIN_OFFSET,-s,FLOOR,PIN_D,PAD_H+PIN_HEIGHT))
            joined=joined.cut(cyl(xx,-s,FLOOR+PAD_H-PILOT_DEPTH,PILOT,PILOT_DEPTH+1))
    # Two inward-facing pads for the rear strap. Pilot direction runs toward the outside.
    for sign in (-1,1):
        xx=SEAM+sign*SCREW_OFFSET
        pad=cq.Solid.makeCylinder(PAD_D/2,WALL_PAD+.1,(xx,CLEAR-WALL_PAD,WALL_STRAP_Z),(0,1,0))
        bore=cq.Solid.makeCylinder(PILOT/2,PILOT_DEPTH+1,(xx,CLEAR-WALL_PAD-1,WALL_STRAP_Z),(0,1,0))
        joined=joined.fuse(tilt(pad)).cut(tilt(bore))
    left=joined.intersect(box(-50,-DEPTH-50,-1,SEAM+50-SEAM_GAP/2,DEPTH+100,100))
    right=joined.intersect(box(SEAM+SEAM_GAP/2,-DEPTH-50,-1,WIDTH,DEPTH+100,100))
    for yy in (CLEAR+WALL/2,-DEPTH-CLEAR-WALL/2):
        # End below the rim surface and start above the inside floor.
        def key(clearance):
            start=SEAM-SEAM_GAP/2-.1
            stop=SEAM+SEAM_GAP/2+TONGUE_DEPTH+clearance
            wid=TONGUE_W+2*clearance
            solid=tilt(box(start,yy-wid/2,-60,stop-start,wid,60+RIM-1.4+clearance))
            return solid.intersect(box(SEAM-2,-DEPTH-30,FLOOR+1.6-clearance,8,DEPTH+60,60))
        left=left.fuse(key(0))
        right=right.cut(key(JOINT_FIT))
    bridge=rounded_box(-BRIDGE_W/2,-BRIDGE_D/2,0,BRIDGE_W,BRIDGE_D,BRIDGE_T,BRIDGE_R)
    for sign in (-1,1):
        bridge=bridge.cut(cyl(sign*PIN_OFFSET,0,-1,PIN_D+2*PIN_CLEAR,BRIDGE_T+2),
                          cyl(sign*SCREW_OFFSET,0,-1,BOARD_DRILL,BRIDGE_T+2))
    return left.clean(),right.clean(),bridge.clean()

def wall_strap():
    strap=rounded_box(-BRIDGE_W/2,-WALL_STRAP_H/2,0,BRIDGE_W,WALL_STRAP_H,BRIDGE_T,BRIDGE_R)
    return strap.cut(*[cyl(sign*SCREW_OFFSET,0,-1,BOARD_DRILL,BRIDGE_T+2) for sign in (-1,1)])

def mount_wall(item):
    return tilt(item.rotate((0,0,0),(1,0,0),90).translate((SEAM,CLEAR-WALL_PAD,WALL_STRAP_Z)))

def write_plates(data, path):
    ox,oy=data['origin']
    for name,extension in [('key-area',0),('extended',STRIP)]:
        doc=ezdxf.new('R2000')
        doc.units=4
        doc.header['$MEASUREMENT']=1
        outline=[(ox,oy+extension),(ox+WIDTH,oy+extension),
                 (ox+WIDTH,oy-(DEPTH-STRIP)),(ox,oy-(DEPTH-STRIP))]
        for loop in [outline,*data['cuts']]:
            doc.modelspace().add_lwpolyline(loop,close=True)
        file=path/f'plate-{name}.dxf'
        if not file.exists():
            doc.saveas(file)
        read=ezdxf.readfile(file)
        assert read.units==4 and not read.audit().errors
        polys=list(read.modelspace())
        assert all(p.closed for p in polys)
        decoded=[[(float(x),float(y)) for x,y in p.get_points('xy')] for p in polys]
        assert decoded==[outline,*data['cuts']]
        xmin,ymin,xmax,ymax=extents(decoded[0])
        assert math.isclose(xmax-xmin,WIDTH) and math.isclose(ymax-ymin,DEPTH-STRIP+extension)

def poly_wire(points,z):
    return cq.Wire.makePolygon([(x,y,z) for x,y in points],close=True)

def components(data):
    pcb=rim_box(0,0,PCB)
    pcb=pcb.cut(*[cyl(x,-s,-1,BOARD_DRILL,PCB+2) for x,s in HOLES])
    ox,oy=data['origin']
    plate_base=PCB+PLATE_ABOVE_PCB-PLATE
    wires=[poly_wire([(x-ox,y-oy-STRIP) for x,y in loop],plate_base) for loop in data['cuts']]
    outer=poly_wire([(0,0),(WIDTH,0),(WIDTH,-DEPTH),(0,-DEPTH)],plate_base)
    plate=cq.Solid.extrudeLinear(outer,wires,(0,0,PLATE))
    def polygon_area(loop):
        return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(loop,loop[1:]+loop[:1]))/2)
    expected_volume=(WIDTH*DEPTH-sum(polygon_area(p) for p in data['cuts']))*PLATE
    assert plate.isValid() and abs(plate.Volume()-expected_volume)<.01
    mx,ms=data['controller']
    module=box(mx-MODULE_W/2,-ms-MODULE_D/2,-MODULE_H,MODULE_W,MODULE_D,MODULE_H)
    # Footprint F.Fab receptacle extends 0.75 mm behind the back edge.
    plug=box(mx-4.5,.75-5,-USB_DROP-1.6,9,5,3.2)
    module=module.fuse(plug)
    caps=[]
    for x,s,w,name in data['keys']:
        wid,dep=PITCH*w-2*CAP_INSET,PITCH-2*CAP_INSET
        row=min(5,max(0,round((s-STRIP)/PITCH-.5)))
        z=PCB+PLATE_ABOVE_PCB+CAP_BOTTOM
        def rect(width,depth):
            return [(x-width/2,-s-depth/2),(x+width/2,-s-depth/2),
                    (x+width/2,-s+depth/2),(x-width/2,-s+depth/2)]
        caps.append(cq.Solid.makeLoft([poly_wire(rect(wid,dep),z),
                                     poly_wire(rect(wid-3.6,dep-3.6),z+CAP_HEIGHTS[row])],True))
    return [tilt(pcb),tilt(plate),tilt(module),tilt(cq.Compound.makeCompound(caps))]

def bounds(shape):
    bb=shape.BoundingBox()
    return [round(v,4) for v in (bb.xlen,bb.ylen,bb.zlen)]

def volume(shape):
    return sum(s.Volume() for s in shape.Solids())

def build(repo,output):
    output=Path(output)
    for folder in ['plates','case','preview']:
        (output/folder).mkdir(parents=True,exist_ok=True)
    data=load_inputs(repo,PITCH,STRIP)
    assert math.dist(data['size'],(WIDTH,DEPTH))<1e-6
    assert max(math.dist(a,b) for a,b in zip(data['holes'],HOLES))<1e-6
    assert data['switch_error']<.01 and data['pcb_error']<.001
    write_plates(data,output/'plates')
    tray,unbored,port=build_tray()
    left,right,bridge=split_parts(tray)
    rear=wall_strap()
    wall_installed=mount_wall(rear)
    pieces={'tray-one-piece':tray,'tray-left':left,'tray-right':right,'bridge-print-3':bridge,
            'back-wall-strap':rear}
    # The coupons use the production post and USB wall geometry in print orientation.
    x,s=HOLES[0]
    px,py,_=point(x,s)
    blank=box(px-10,py-10,0,20,20,FLOOR)
    boss_coupon=blank.fuse(post_at(x,s)[0]).cut(tilt(cyl(x,-s,-PILOT_DEPTH,PILOT,PILOT_DEPTH+1))).clean()
    usb_coupon=tray.intersect(box(USB_X-20,-18,-1,40,40,60)).clean()
    coupons={'test-boss':boss_coupon,'test-usb':usb_coupon}
    stats={}
    for name,part in {**pieces,**coupons}.items():
        assert part.isValid() and len(part.Solids())==1
        step=output/'case'/f'{name}.step'
        if name in pieces:
            cq.exporters.export(part,str(step))
        part.exportStl(str(step.with_suffix('.stl')),tolerance=.025,angularTolerance=.10)
        if name in pieces:
            reread=cq.importers.importStep(str(step)).val()
            assert reread.isValid() and abs(reread.Volume()-part.Volume())<.01
        stats[name]={'size':bounds(part),'cm3':part.Volume()/1000}
        mesh=check_mesh(step.with_suffix('.stl'))
        assert abs(mesh['volume_cm3']-stats[name]['cm3'])<.1
        stats[name]['stl']=mesh
        if name!='tray-one-piece':
            assert max(bounds(part)[:2])<=BED
    board,plate,module,caps=components(data)
    assembled_bridges=[bridge.translate((SEAM,-s,FLOOR+PAD_H)) for s in BRIDGE_AT]+[wall_installed]
    screws=[cyl(SEAM+sign*SCREW_OFFSET,-s,FLOOR+PAD_H+BRIDGE_T,SEAM_SCREW_HEAD_D,SEAM_SCREW_HEAD_H)
            for s in BRIDGE_AT for sign in (-1,1)]
    screws += [mount_wall(cyl(sign*SCREW_OFFSET,0,BRIDGE_T,SEAM_SCREW_HEAD_D,SEAM_SCREW_HEAD_H))
               for sign in (-1,1)]
    hardware=cq.Compound.makeCompound(assembled_bridges+screws)
    planes=[point(x,s)[2]-FLOOR for x,s in HOLES]
    # Independent seat/bore check against PCB coordinates on the final solid:
    # extract circular rims from actual CAD faces and invert the board transform.
    rims=[]
    seats=[]
    for edge in tray.Edges():
        if edge.geomType()!='CIRCLE':
            continue
        p=edge.arcCenter()
        if abs(p.z-(BACK_Z+p.y*SIN/COS))<.00001:
            if abs(edge.radius()-PILOT/2)<.00001:
                rims.append((p.x,-p.y/COS))
            if abs(edge.radius()-BOSS/2)<.00001:
                seats.append((p.x,-p.y/COS))
    assert len(rims)==len(seats)==8
    errors=[max(min(math.dist(h,r) for r in collection) for collection in (rims,seats))
            for h in data['holes']]
    assert max(errors)<.1
    down=caps.translate((0,CAP_TRAVEL*SIN,-CAP_TRAVEL*COS))
    distances={'tray_plate':tray.distance(plate),'tray_caps_up':tray.distance(caps),
               'tray_caps_down':tray.distance(down),'bridge_to_pcb':hardware.distance(board)}
    back_keepout=tilt(box(0,-STRIP,-100,WIDTH,STRIP,200))
    rear_hardware=hardware.intersect(back_keepout)
    distances['rear_bridge_to_pcb']=rear_hardware.distance(board)
    assert distances['tray_plate']>=CLEAR-1e-5
    assert min(distances['tray_caps_up'],distances['tray_caps_down'])>=1
    assert distances['bridge_to_pcb']>=3
    assert distances['rear_bridge_to_pcb']>=6
    checks=[(tray,board),(tray,module),(tray,plate),(tray,caps),(tray,down),
            *((side,part) for side in (left,right,hardware) for part in (board,module,plate)),
            (left,right),*( (side,b) for side in (left,right) for b in assembled_bridges)]
    assert all(volume(a.intersect(b))<1e-5 for a,b in checks)
    assert unbored.intersect(port).Volume()>1 and volume(tray.intersect(port))<1e-5
    for s in (-CLEAR-WALL/2,DEPTH+CLEAR+WALL/2):
        probe=point(SEAM+SEAM_GAP/2+TONGUE_DEPTH-.01,s,RIM-2.)
        assert left.isInside(probe) and not right.isInside(probe)
        assert right.isInside(point(SEAM+SEAM_GAP/2+TONGUE_DEPTH+JOINT_FIT+.01,s,RIM-2.))
    assert volume(usb_coupon.intersect(port))<1e-5
    assert min(FLOOR+PAD_H-PILOT_DEPTH,WALL+WALL_PAD-PILOT_DEPTH)>=1.2
    assembly=cq.Assembly(name='Peach83')
    for name,shape,color in [('Tray_left',left,(.24,.30,.33)),('Tray_right',right,(.24,.30,.33)),
                             ('Straps_and_screw_heads',hardware,(.68,.51,.37)),('PCB',board,(.14,.40,.32)),
                             ('Extended_POM',plate,(.88,.79,.65)),('RP2040_envelope',module,(.16,.53,.54)),
                             ('Cherry_keycap_envelopes',caps,(.91,.60,.49))]:
        assembly.add(shape,name=name,color=cq.Color(*color))
    assembly.export(str(output/'preview'/'assembly.step'))
    targets=envelopes(repo,(50.,35.),module,tilt)
    posts,reinforcements=zip(*[post_at(x,s) for x,s in HOLES])
    clearance={group:{'full_boss':nearest(posts,items),'flare_and_gussets':nearest(reinforcements,items),
                      'envelope_count':len(items)} for group,items in targets.items()}
    def cap_top(s):
        row=min(5,max(0,round((s-STRIP)/PITCH-.5)))
        n=PCB+PLATE_ABOVE_PCB+CAP_BOTTOM+CAP_HEIGHTS[row]
        return point(0,s,n)[2]
    last=max(k[1] for k in data['keys'])
    space=next(k[1] for k in data['keys'] if k[2]==6.25)
    report={'sources':data['hashes'],'plate_error_mm':data['switch_error'],'pcb_error_mm':data['pcb_error'],
            'revision':2,'floor_mm':FLOOR,'pilot_diameter_depth_mm':[PILOT,PILOT_DEPTH],
            'pcb_keepouts':keepout_zones(repo,HOLES,(50.,35.)),'boss_top_od_neck_base_od_mm':[BOSS,NECK,BASE_OD],
            'wall_joint':{'engagement_mm':TONGUE_DEPTH,'clearance_mm':JOINT_FIT,'tongue_width_mm':TONGUE_W,
                         'verified_front_and_back':True,'halves_overlap_mm3':volume(left.intersect(right))},
            'component_clearances':clearance,'rear_strap_to_module_mm':wall_installed.distance(module),
            'floor_pad_bottom_skin_mm':FLOOR+PAD_H-PILOT_DEPTH,'wall_pad_outer_skin_mm':WALL+WALL_PAD-PILOT_DEPTH,
            'frontmost_keytop_center_bare_mm':cap_top(last),'frontmost_keytop_center_with_feet_mm':cap_top(last)+FOOT_PROJECTION,
            'spacebar_center_bare_mm':cap_top(space),'spacebar_center_with_feet_mm':cap_top(space)+FOOT_PROJECTION,
            'frontmost_key_center_y_mm':last,'spacebar_center_y_mm':space,
            'plate_dxf_sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in (output/'plates').glob('*.dxf')},
            'seats_mm':planes,'boss_axis_errors_mm':errors,'distances_mm':distances,'parts':stats,
            'rim_front_mm':point(0,DEPTH+MARGIN,RIM)[2],'rim_back_mm':point(0,-MARGIN,RIM)[2],
            'usb_outer_z':point(USB_X,-MARGIN,-USB_DROP)[2],'usb_edge_z':point(USB_X,0,-USB_DROP)[2],
            'floor_gaps_mm':[FRONT_GAP,point(0,STRIP)[2]-FLOOR,BACK_Z-FLOOR]}
    (output/'verification.json').write_text(json.dumps(report,indent=2))
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo',type=Path)
    p.add_argument('output',type=Path)
    args=p.parse_args()
    print(json.dumps(build(args.repo,args.output),indent=2))
