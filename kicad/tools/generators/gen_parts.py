# Builds the project-local RP2040-Zero symbol + footprint (KiCad 7 syntax; KiCad 10 upgrades on save)
import uuid
def U(): return str(uuid.uuid4())
E='(effects (font (size 1.27 1.27)))'
EH='(effects (font (size 1.27 1.27)) hide)'

# ---------- pin map: (name, pad, side, y) ----------
pins=[]
for k in range(14):                       # left side: GP0..GP13 -> COL0..COL13
    pins.append((f'GP{k}', str(23-k), 'L', 16.51-2.54*k, 'bidirectional'))
right=[('GP14','9'),('GP15','8'),('GP26','7'),('GP27','6'),('GP28','5'),('GP29','4')]
for i,(n,p) in enumerate(right):          # right side: ROW0..ROW5
    pins.append((n,p,'R',16.51-2.54*i,'bidirectional'))
pins += [('5V','1','R',-11.43,'power_out'),('3V3','3','R',-13.97,'power_out'),('GND','2','R',-16.51,'power_in')]

def symbol(name):
    pl=[]
    for n,p,s,y,t in pins:
        x,a=(-12.7,0) if s=='L' else (12.7,180)
        pl.append(f'''        (pin {t} line (at {x} {round(y,2)} {a}) (length 2.54)
          (name "{n}" {E})
          (number "{p}" {E})
        )''')
    return f'''(symbol "{name}" (in_bom yes) (on_board yes)
      (property "Reference" "U" (at 0 21.59 0)
        {E}
      )
      (property "Value" "RP2040-Zero" (at 0 -21.59 0)
        {E}
      )
      (property "Footprint" "keyboard83:RP2040-Zero_Castellated" (at 0 0 0)
        {EH}
      )
      (property "Datasheet" "https://www.waveshare.com/wiki/RP2040-Zero" (at 0 0 0)
        {EH}
      )
      (property "ki_keywords" "RP2040 Waveshare Zero castellated module" (at 0 0 0)
        {EH}
      )
      (property "ki_description" "Waveshare RP2040-Zero, 23 edge pads (20 GPIO). Pad numbers anticlockwise from USB: 1=5V ... 23=GP0" (at 0 0 0)
        {EH}
      )
      (symbol "{name.split(':')[-1]}_0_1"
        (rectangle (start -10.16 19.05) (end 10.16 -19.05)
          (stroke (width 0.254) (type default))
          (fill (type background))
        )
      )
      (symbol "{name.split(':')[-1]}_1_1"
{chr(10).join(pl)}
      )
    )'''

open('symsrc_rp2040zero.txt','w').write(symbol('keyboard83:RP2040-Zero'))
open('keyboard83.kicad_sym','w').write(f'''(kicad_symbol_lib (version 20220914) (generator kicad_symbol_editor)
  {symbol('RP2040-Zero')}
)
''')

# ---------- footprint ----------
pads=[]
for n in range(1,10):  pads.append((n,-8.92,round(-10.16+2.54*(n-1),2),0))
for n in range(10,15): pads.append((n,round(-5.08+2.54*(n-10),2),11.46,270))
for n in range(15,24): pads.append((n,8.92,round(10.16-2.54*(n-15),2),180))
F='(effects (font (size 1 1) (thickness 0.15)))'
def ln(x1,y1,x2,y2,layer,w=0.12):
    return f'  (fp_line (start {x1} {y1}) (end {x2} {y2}) (stroke (width {w}) (type solid)) (layer "{layer}") (tstamp {U()}))'
g=[]
# board outline (Fab) 18 x 23.5 mm, USB-C at top
g+= [ln(-9,-11.75,9,-11.75,'F.Fab',0.1),ln(9,-11.75,9,11.75,'F.Fab',0.1),ln(9,11.75,-9,11.75,'F.Fab',0.1),ln(-9,11.75,-9,-11.75,'F.Fab',0.1)]
g+= [ln(-4.5,-12.5,4.5,-12.5,'F.Fab',0.1),ln(4.5,-12.5,4.5,-7.5,'F.Fab',0.1),ln(4.5,-7.5,-4.5,-7.5,'F.Fab',0.1),ln(-4.5,-7.5,-4.5,-12.5,'F.Fab',0.1)]
# silkscreen: top edge + bottom corners, kept off the pads
g+= [ln(-6.9,-12.0,6.9,-12.0,'F.SilkS'),ln(-9.25,11.95,-6.3,11.95,'F.SilkS'),ln(6.3,11.95,9.25,11.95,'F.SilkS')]
# courtyard
g+= [ln(-10.95,-13.0,10.95,-13.0,'F.CrtYd',0.05),ln(10.95,-13.0,10.95,13.45,'F.CrtYd',0.05),ln(10.95,13.45,-10.95,13.45,'F.CrtYd',0.05),ln(-10.95,13.45,-10.95,-13.0,'F.CrtYd',0.05)]
padtxt='\n'.join(f'''  (pad "{n}" smd roundrect (at {x} {y}{'' if a==0 else ' '+str(a)}) (size 3.5 1.8) (layers "F.Cu" "F.Mask") (roundrect_rratio 0.25) (tstamp {U()}))''' for n,x,y,a in pads)
fpt=f'''(footprint "RP2040-Zero_Castellated" (version 20221018) (generator pcbnew)
  (layer "F.Cu")
  (descr "Waveshare RP2040-Zero (23.5 x 18 mm) soldered flat by its castellated edge pads. Pad geometry from marbastlib RP2040-Matrix (same Waveshare outline), no PCB cut-out. Place on B.Cu for this keyboard.")
  (tags "RP2040 Zero Waveshare castellated module")
  (attr smd)
  (fp_text reference "REF**" (at 0 -14.6) (layer "F.SilkS") (tstamp {U()})
    {F}
  )
  (fp_text value "RP2040-Zero" (at 0 14.6) (layer "F.Fab") (tstamp {U()})
    {F}
  )
  (fp_text user "USB-C" (at 0 -10) (layer "F.Fab") (tstamp {U()})
    {F}
  )
  (fp_text user "USB" (at 0 -13.0) (layer "F.SilkS") (tstamp {U()})
    (effects (font (size 0.8 0.8) (thickness 0.12)))
  )
  (fp_text user "1" (at -11.8 -10.16) (layer "F.SilkS") (tstamp {U()})
    (effects (font (size 0.8 0.8) (thickness 0.12)))
  )
  (fp_text user "Keep-out: module's bottom test pads sit here" (at 0 0 90) (layer "Cmts.User") (tstamp {U()})
    (effects (font (size 0.8 0.8) (thickness 0.12)))
  )
{chr(10).join(g)}
{padtxt}
  (zone (net 0) (net_name "") (layer "F.Cu") (tstamp {U()}) (name "RP2040-Zero underside") (hatch edge 0.5)
    (connect_pads (clearance 0))
    (min_thickness 0.25) (filled_areas_thickness no)
    (keepout (tracks not_allowed) (vias not_allowed) (pads allowed) (copperpour not_allowed) (footprints allowed))
    (fill (thermal_gap 0.5) (thermal_bridge_width 0.5))
    (polygon
      (pts
        (xy -6.9 -11.5)
        (xy 6.9 -11.5)
        (xy 6.9 9.45)
        (xy -6.9 9.45)
      )
    )
  )
)
'''
import os
os.makedirs('keyboard83.pretty',exist_ok=True)
open('keyboard83.pretty/RP2040-Zero_Castellated.kicad_mod','w').write(fpt)
print(len(pins),'pins', len(pads),'pads')
