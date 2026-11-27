"""Render the dimension sheet, plate comparison and CAD assembly contact sheet."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from peach83 import *

out=Path(__file__).resolve().parents[1]   # keyboard83/mechanical
data=load_inputs(str(Path(__file__).resolve().parents[2]),PITCH,STRIP)
ink='#25383b';muted='#51666a';line='#a9b8b5';teal='#23796f';orange='#ac503b'
paper='#fcfaf5'; panels='#eff2ed';peach='#e9a48d'
def font(n,bold=False,mono=False):
    f='consola' if mono else 'segoeuib' if bold else 'segoeui'
    return ImageFont.truetype('C:/Windows/Fonts/'+f+'.ttf',n)
def txt(d,x,y,s,n=24,c=ink,b=False,mono=False,anchor=None):
    d.text((x,y),s,font=font(n,b,mono),fill=c,anchor=anchor)
def rule(d,x1,y1,x2,y2,c=line,w=2):
    d.line((x1,y1,x2,y2),fill=c,width=w)
def sheet(w,h,tag,title,sub):
    im=Image.new('RGB',(w,h),paper);d=ImageDraw.Draw(im)
    txt(d,64,36,tag,23,teal,True);txt(d,61,70,title,62,ink,True)
    txt(d,65,158,sub,25,muted);rule(d,64,213,w-64,213)
    return im,d
def dimh(d,x1,x2,y,label):
    rule(d,x1,y,x2,y,muted)
    for x in (x1,x2):rule(d,x-4,y+7,x+4,y-7,muted)
    txt(d,(x1+x2)/2,y-7,label,22,muted,True,anchor='ms')
def dimv(d,x,y1,y2,label,side=1):
    rule(d,x,y1,x,y2,muted)
    for y in (y1,y2):rule(d,x-6,y+3,x+6,y-3,muted)
    txt(d,x+side*10,(y1+y2)/2,label,22,muted,True,anchor='lm' if side==1 else 'rm')

def plate_sheet():
    im,d=sheet(2060,914,'PEACH83   /   PLATE GEOMETRY','Switch plate profiles',
               'Both DXFs use millimetres and the same cutting datum. All internal contours are shared.')
    ox,oy=data['origin']
    for i,(x0,name,ext) in enumerate([(66,'Key area',0),(1064,'Extended back',STRIP)]):
        scale=2.90
        y0=357+(25-ext)*scale
        ht=(DEPTH-STRIP+ext)*scale
        txt(d,x0,256,name,36,ink,True)
        txt(d,x0,311,f'314.325 × {DEPTH-STRIP+ext:.3f} × 1.5 mm',22,muted)
        d.rectangle((x0,y0,x0+WIDTH*scale,y0+ht),fill='#e9c4ac',outline=ink,width=2)
        for loop in data['cuts']:
            pts=[(x0+(x-ox)*scale,y0+(oy-y+ext)*scale) for x,y in loop]
            d.polygon(pts,fill=paper,outline=ink,width=2)
        if ext:
            txt(d,x0+WIDTH*scale/2,y0+ext*scale/2,'25 mm solid controller cover',21,orange,True,anchor='mm')
    rule(d,64,839,1996,839)
    txt(d,64,857,'83 closed openings per plate, including 4 combined stabilizer profiles. Nominal finished geometry; apply kerf or cutter compensation in CAM.',22,muted)
    im.save(out/'plates'/'plate-preview.png')

def drawing(report):
    im,d=sheet(2200,1850,'PEACH83   /   MECHANICAL DRAWING   /   REV 02','Tray, mounts and switch stack',
               'All dimensions in mm. Plan is normal to the PCB. Elevation uses the desk as its horizontal datum. Dimensions govern.')
    txt(d,65,238,'A   Board-normal plan',31,ink,True)
    txt(d,1540,238,'B   Standoff schedule',31,ink,True)
    scale=3.91; ox=138;oy=364
    def px(x):return ox+x*scale
    def py(s):return oy+s*scale
    def rr(g,c):d.rectangle((px(-g),py(-g),px(WIDTH+g),py(DEPTH+g)),fill=c)
    rr(MARGIN,'#576d70');rr(CLEAR,'#d5dfda');rr(0,'#eaf0e9')
    rule(d,px(0),py(STRIP),px(WIDTH),py(STRIP),line,2)
    dimh(d,px(0),px(WIDTH),307,'314.325  PCB')
    for x in (0,WIDTH):rule(d,px(x),315,px(x),py(0)-5,line)
    dimv(d,px(WIDTH)+56,py(0),py(DEPTH),'148.825',1)
    txt(d,px(4),py(STRIP)-26,'25.00  controller strip',20,muted)
    for i,(x,s) in enumerate(HOLES,1):
        xx,yy=px(x),py(s)
        for rad,c in [(BOSS/2,teal),(BOARD_DRILL/2,paper)]:
            d.ellipse((xx-rad*scale,yy-rad*scale,xx+rad*scale,yy+rad*scale),fill=c)
        rule(d,xx-15,yy,xx+15,yy,teal,1);rule(d,xx,yy-15,xx,yy+15,teal,1)
        txt(d,xx+16,yy,'H'+str(i),22,teal,True,anchor='lm')
    for i in range(17):
        rule(d,px(SEAM),py(2+i*8.6),px(SEAM),py(6+i*8.6),'#9ba4a2')
    txt(d,px(SEAM)+10,py(DEPTH)-35,'Split  X 125',19,muted)
    d.rectangle((px(USB_X-USB_W/2),py(-MARGIN),px(USB_X+USB_W/2),py(-CLEAR)),fill=peach)
    txt(d,px(USB_X),py(2),'USB-C  X 157.16',20,orange,True,anchor='mt')
    txt(d,px(0),py(DEPTH)+31,'Back-left PCB corner = (0, 0)     •     X right, Y toward typist     •     Teal annuli show PCB holes over boss seats',21,muted)
    cols=[1545,1650,1804,1980]
    for x,s in zip(cols,['ID','X','Y','Height*']):txt(d,x,324,s,23,teal,True)
    for i,((x,y),h) in enumerate(zip(HOLES,report['seats_mm'])):
        yy=377+i*56
        for xx,v in zip(cols,[f'H{i+1}',f'{x:.2f}',f'{y:.2f}',f'{h:.3f}']):txt(d,xx,yy,v,25,ink,mono=True)
        rule(d,1545,yy+41,2120,yy+41)
    txt(d,1545,847,'*Vertical floor-to-seat height at hole center.',21,muted)
    txt(d,1545,886,'Seat Ø6.0 × 4.0  /  pilot Ø3.2 × 4.0.',22,muted)
    txt(d,1545,925,'PCB drill Ø2.2 NPTH. Axes tilt 6°.',22,muted)
    rule(d,64,1042,2136,1042)
    txt(d,65,1066,'C   Side elevation',31,ink,True)
    txt(d,1540,1066,'D   Stack normal to PCB',31,ink,True)
    # Screen x points forward. This is a true equal-scale longitudinal section.
    sc=7.05; sx=241;sy=1497
    def proj(s,n):
        _,y,z=point(0,s,n)
        return sx-sc*y,sy-sc*z
    front,back=DEPTH+MARGIN,-MARGIN
    def bottom(s,z):
        n=(z-BACK_Z+s*SIN)/COS
        return proj(s,n)
    def polygon(path,fill):d.polygon(path,fill=fill,outline=ink,width=2)
    polygon([bottom(back,0),bottom(front,0),bottom(front,FLOOR),bottom(back,FLOOR)],'#b8c6c5')
    for a,b in [(back,-CLEAR),(DEPTH+CLEAR,front)]:
        polygon([bottom(a,FLOOR),bottom(b,FLOOR),proj(b,RIM),proj(a,RIM)],'#738889')
    for low,hi,col in [(0,PCB,'#468e78'),(PCB+5-PLATE,PCB+5,'#d49b72')]:
        polygon([proj(0,low),proj(DEPTH,low),proj(DEPTH,hi),proj(0,hi)],col)
    polygon([proj(0,-5.7),proj(23.5,-5.7),proj(23.5,0),proj(0,0)],'#4d777d')
    rule(d,*proj(back,RIM),*proj(front,RIM),'#718485',2)
    for s in (13.75,45,105):
        polygon([bottom(s-4.8,FLOOR),bottom(s+4.8,FLOOR),proj(s+4.8,-7),
                 proj(s+3,-4),proj(s+3,0),proj(s-3,0),proj(s-3,-4),proj(s-4.8,-7)],'#92b7ae')
    sk=report['frontmost_key_center_y_mm']
    polygon([proj(sk-9,10.6),proj(sk+9,10.6),proj(sk+7.2,19.6),proj(sk-7.2,19.6)],peach)
    kx,ky=proj(sk,19.6)
    rule(d,kx,ky,kx-35,ky-46,orange)
    txt(d,kx-41,ky-50,f"{report['frontmost_keytop_center_bare_mm']:.2f}  key top",22,orange,True,anchor='rs')
    rule(d,85,sy,1480,sy,ink,3)
    dimv(d,161,proj(back,RIM)[1],sy,f"{report['rim_back_mm']:.2f}",-1)
    dimv(d,1413,proj(front,RIM)[1],sy,f"{report['rim_front_mm']:.2f}")
    txt(d,188,1153,'BACK  /  USB',21,muted,True);txt(d,1244,1270,'FRONT',21,muted,True)
    txt(d,680,1318,'6°',29,teal,True)
    txt(d,210,1532,'Flat underside, feet excluded. Section superimposes three boss stations for clarity.',21,muted)
    for i,(s,v) in enumerate([('Raised rim','+9.60'),('Plate top','+6.60'),('Plate underside','+5.10'),('PCB top','+1.60'),('PCB underside','0.00'),('USB center','−2.75')]):
        txt(d,1545,1123+i*51,s,24,ink);txt(d,2052,1123+i*51,v,24,teal,mono=True,anchor='rt')
    txt(d,1545,1440,'USB port 18 × 10, R1.5; verify height',23,orange,True)
    txt(d,1545,1478,'against the real module and cable.',23,orange,True)
    txt(d,1545,1535,'Floor 3.00  /  walls 4.00  /  side gap 0.95',21,muted)
    rule(d,64,1605,2136,1605)
    txt(d,65,1631,'E   Boss and floor',31,ink,True)
    txt(d,65,1692,'Ø6 neck for 4.0 below PCB. Flare to Ø9.6 at depth 7.0.',24,muted)
    txt(d,65,1735,'Three ribs at 120°: 1.6 wide, 7.3 radial reach.',24,muted)
    txt(d,65,1778,'Ø10 local floor pads rise 2.4; 1.4 skin behind blind pilots.',24,muted)
    txt(d,1160,1631,'F   Split seam',31,ink,True)
    txt(d,1160,1692,'Front and rear rim tongues engage 2.0; fit allowance 0.20.',24,muted)
    txt(d,1160,1735,'Three 36 × 12 floor straps and one 36 × 8 rear strap.',24,muted)
    txt(d,1160,1778,'All straps 3.0 thick; rear screw spacing 24.0.',24,muted)
    im.save(out/'mechanical-drawing.png')

def render(items,view,size):
    # Orthographic triangle rasterizer with a depth buffer. Uses exported CAD topology.
    cam=np.array(view,dtype=float);cam/=np.linalg.norm(cam)
    right=np.cross([0,0,1],cam);right/=np.linalg.norm(right)
    up=np.cross(cam,right)
    matrix=np.array([right,up,cam]).T
    triangles=[]
    for shape,color in items:
        vertices,faces=shape.tessellate(.12,.22)
        v=np.array([p.toTuple() for p in vertices]);f=np.array(faces)
        vv=v@matrix
        for face in f:
            pts=v[face]
            normal=np.cross(pts[1]-pts[0],pts[2]-pts[0]);mag=np.linalg.norm(normal)
            if mag<1e-12:continue
            normal/=mag
            if normal@cam<-.00001:continue
            tone=.62+.38*max(0,normal@np.array([-.23,-.38,.89]))
            triangles.append((vv[face],np.array(color)*tone))
    w,h=size;allpts=np.concatenate([q for q,c in triangles])
    low,high=allpts.min(axis=0),allpts.max(axis=0)
    scale=min((w-30)/(high[0]-low[0]),(h-20)/(high[1]-low[1]))
    offx=w/2-scale*(high[0]+low[0])/2
    offy=h/2+scale*(high[1]+low[1])/2
    zb=np.full((h,w),-np.inf);pix=np.full((h,w,3),[239,242,237],dtype=np.uint8)
    for tri,color in triangles:
        x=tri[:,0]*scale+offx;y=offy-tri[:,1]*scale
        x0=max(0,int(min(x)));x1=min(w-1,int(max(x))+1)
        y0=max(0,int(min(y)));y1=min(h-1,int(max(y))+1)
        if x0>x1 or y0>y1:continue
        den=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
        if abs(den)<1e-8:continue
        gy,gx=np.ogrid[y0:y1+1,x0:x1+1]
        a=((y[1]-y[2])*(gx+.5-x[2])+(x[2]-x[1])*(gy+.5-y[2]))/den
        b=((y[2]-y[0])*(gx+.5-x[2])+(x[0]-x[2])*(gy+.5-y[2]))/den
        c=1-a-b;z=a*tri[0,2]+b*tri[1,2]+c*tri[2,2]
        zone=zb[y0:y1+1,x0:x1+1];visible=(a>=0)&(b>=0)&(c>=0)&(z>zone)
        zone[visible]=z[visible];pix[y0:y1+1,x0:x1+1][visible]=color
    return Image.fromarray(pix)

def assembly_sheet():
    im,d=sheet(2000,1825,'PEACH83   /   ASSEMBLY STUDY   /   REV 02','Reinforced split tray',
               '3 mm floor, four seam straps and eight reinforced mounting bosses.')
    tray,_,_=build_tray();pcb,plate,mod,caps=components(data)
    colors=[(73,94,95),(69,145,121),(239,218,185),(57,153,167),(242,169,144)]
    parts=[tray,pcb,plate,mod,caps]
    im.paste(render(list(zip(parts,colors)),(-.37,-.92,.78),(1330,565)),(64,242))
    txt(d,1430,270,'Assembled',38,ink,True)
    for i,s in enumerate(['The solid rear strip covers','the underside controller.','The rim rises 3 mm above','the switch plate.']):
        txt(d,1432,355+42*i,s,28,muted)
    im.paste(render([(pcb,colors[1]),(mod,colors[3])],(.22,.35,-1),(490,220)),(1432,540))
    txt(d,1432,768,'PCB underside with RP2040-Zero',24,muted)
    rule(d,64,843,1936,843)
    txt(d,65,861,'Exploded stack',34,ink,True);txt(d,1140,861,'Split joint and USB port',34,ink,True)
    elev=[0,36,64,24,86]
    exploded=[(p.translate((0,0,z)),c) for p,c,z in zip(parts,colors,elev)]
    im.paste(render(exploded,(-.30,-1,.55),(1020,474)),(64,930))
    left,right,strap=split_parts(tray)
    items=[(left,colors[0]),(right.translate((15,0,0)),colors[0])]
    items += [(strap.translate((SEAM+7.5,-s,FLOOR+13)),(214,151,111)) for s in BRIDGE_AT]
    items.append((mount_wall(wall_strap()).translate((7.5,-8,7)),(242,169,144)))
    im.paste(render(items,(-.36,-1,1.15),(800,474)),(1136,930))
    txt(d,65,1420,'From top: caps, plate, drilled PCB, module envelope, tray.',22,muted)
    txt(d,1140,1420,'Three floor straps and the upright rear-wall strap, exploded.',22,muted)
    rule(d,64,1484,1936,1484)
    for filename,x in [('test-boss',64),('test-usb',1090)]:
        if filename=='test-boss':
            xx,ss=HOLES[0];_,yy,_=point(xx,ss)
            patch=box(xx-10,yy-10,0,20,20,FLOOR).fuse(post_at(xx,ss)[0])
            patch=patch.cut(tilt(cyl(xx,-ss,-PILOT_DEPTH,PILOT,PILOT_DEPTH+1)))
            heading='H1 insert test';desc=['20 × 20 floor patch','Ø3.2 pilot, 4.0 deep','Ø9.6 base with three ribs']
        else:
            patch=tray.intersect(box(USB_X-20,-18,-1,40,40,60))
            heading='USB fit test';desc=['40 mm section','18 × 10 opening','Production wall and floor']
        im.paste(render([(patch,colors[0])],(.60,1,.78),(380,245)),(x,1530))
        txt(d,x+398,1533,heading,32,ink,True)
        for j,t in enumerate(desc):txt(d,x+398,1601+42*j,t,25,muted)
    im.save(out/'preview'/'assembly.png')

if __name__=='__main__':
    report=json.loads((out/'verification.json').read_text())
    plate_sheet();drawing(report);assembly_sheet()
