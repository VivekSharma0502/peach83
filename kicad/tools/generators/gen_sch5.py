import json, uuid, re
keys=json.load(open('assigned.json'))
PROJ='keyboard83'
ROOT=str(uuid.uuid4())
def U(): return str(uuid.uuid4())
def fmt(v): 
    s=('%.4f'%v).rstrip('0').rstrip('.'); return '0' if s=='-0' else s
# ---- lib symbols (KiCad 7 syntax) ----
dev=open('/usr/share/kicad/symbols/Device.kicad_sym').read()
i=dev.find('(symbol "D" '); d=0; j=i
while True:
    c=dev[j]; d+= c=='('; d-= c==')'
    if d==0 and c==')': break
    j+=1
dsym=dev[i:j+1].replace('(symbol "D" ','(symbol "Device:D" ',1)
swsym='''(symbol "PCM_marbastlib-mx:MX_SW_HS_CPG151101S11" (pin_numbers hide) (pin_names (offset 1.016) hide) (in_bom yes) (on_board yes)
      (property "Reference" "MX" (at 3.048 1.016 0)
        (effects (font (size 1.27 1.27)) (justify left))
      )
      (property "Value" "MX_SW_HS" (at 0 -3.81 0)
        (effects (font (size 1.27 1.27)))
      )
      (property "Footprint" "PCM_marbastlib-mx:SW_MX_HS_CPG151101S11_1u" (at 0 0 0)
        (effects (font (size 1.27 1.27)) hide)
      )
      (property "Datasheet" "" (at 0 0 0)
        (effects (font (size 1.27 1.27)) hide)
      )
      (property "ki_keywords" "switch normally-open pushbutton push-button" (at 0 0 0)
        (effects (font (size 1.27 1.27)) hide)
      )
      (property "ki_description" "Push button switch, normally open, two pins, 45 deg tilted, Kailh CPG151101S11 for Cherry MX style switches" (at 0 0 0)
        (effects (font (size 1.27 1.27)) hide)
      )
      (symbol "MX_SW_HS_CPG151101S11_0_1"
        (polyline (pts (xy -2.54 2.54) (xy -1.524 1.524) (xy -1.524 1.524)) (stroke (width 0) (type default)) (fill (type none)))
        (circle (center -1.1684 1.1684) (radius 0.508) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy -0.508 2.54) (xy 2.54 -0.508)) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy 1.016 1.016) (xy 2.032 2.032)) (stroke (width 0) (type default)) (fill (type none)))
        (circle (center 1.143 -1.1938) (radius 0.508) (stroke (width 0) (type default)) (fill (type none)))
        (polyline (pts (xy 1.524 -1.524) (xy 2.54 -2.54) (xy 2.54 -2.54) (xy 2.54 -2.54)) (stroke (width 0) (type default)) (fill (type none)))
        (pin passive line (at -2.54 2.54 0) (length 0)
          (name "1" (effects (font (size 1.27 1.27))))
          (number "1" (effects (font (size 1.27 1.27))))
        )
        (pin passive line (at 2.54 -2.54 180) (length 0)
          (name "2" (effects (font (size 1.27 1.27))))
          (number "2" (effects (font (size 1.27 1.27))))
        )
      )
    )'''
def fp(w):
    return {1:'1u',1.25:'1.25u',1.5:'1.5u',1.75:'1.75u'}.get(w,'1u')
eff='(effects (font (size 1.27 1.27))'
items=[]
for n,k in enumerate(keys,1):
    X=30.48+(k['x']+k['w']/2)*20.32; Y=40.64+k['y']*25.4
    key=k["lab"].replace("\\","\\\\").replace("\"","\\\"")
    items.append(f'''  (symbol (lib_id "PCM_marbastlib-mx:MX_SW_HS_CPG151101S11") (at {fmt(X)} {fmt(Y)} 0) (unit 1)
    (in_bom yes) (on_board yes) (dnp no)
    (uuid {U()})
    (property "Reference" "SW{n}" (at {fmt(X+3.048)} {fmt(Y-1.016)} 0)
      {eff} (justify left))
    )
    (property "Value" "MX_SW_HS" (at {fmt(X)} {fmt(Y+3.81)} 0)
      {eff} hide)
    )
    (property "Footprint" "PCM_marbastlib-mx:SW_MX_HS_CPG151101S11_{fp(k['w'])}" (at {fmt(X)} {fmt(Y)} 0)
      {eff} hide)
    )
    (property "Datasheet" "" (at {fmt(X)} {fmt(Y)} 0)
      {eff} hide)
    )
    (property "Key" "{key}" (at {fmt(X+1.27)} {fmt(Y-6.35)} 0)
      {eff} (justify left))
    )
    (property "Key width" "{k['w']}u" (at {fmt(X)} {fmt(Y)} 0)
      {eff} hide)
    )
    (pin "1" (uuid {U()}))
    (pin "2" (uuid {U()}))
    (instances
      (project "{PROJ}"
        (path "/{ROOT}"
          (reference "SW{n}") (unit 1)
        )
      )
    )
  )''')
    Xd=X+8.89; Yd=Y+2.54
    items.append(f'''  (symbol (lib_id "Device:D") (at {fmt(Xd)} {fmt(Yd)} 180) (unit 1)
    (in_bom yes) (on_board yes) (dnp no)
    (uuid {U()})
    (property "Reference" "D{n}" (at {fmt(Xd)} {fmt(Yd+2.54)} 0)
      {eff})
    )
    (property "Value" "1N4148W" (at {fmt(Xd)} {fmt(Yd-2.54)} 0)
      {eff} hide)
    )
    (property "Footprint" "Diode_SMD:D_SOD-123" (at {fmt(Xd)} {fmt(Yd)} 0)
      {eff} hide)
    )
    (property "Datasheet" "~" (at {fmt(Xd)} {fmt(Yd)} 0)
      {eff} hide)
    )
    (pin "1" (uuid {U()}))
    (pin "2" (uuid {U()}))
    (instances
      (project "{PROJ}"
        (path "/{ROOT}"
          (reference "D{n}") (unit 1)
        )
      )
    )
  )''')
    items.append(f'''  (wire (pts (xy {fmt(X+2.54)} {fmt(Y+2.54)}) (xy {fmt(X+5.08)} {fmt(Y+2.54)}))
    (stroke (width 0) (type default))
    (uuid {U()})
  )''')
    items.append(f'''  (wire (pts (xy {fmt(X-2.54)} {fmt(Y-2.54)}) (xy {fmt(X-2.54)} {fmt(Y-5.08)}))
    (stroke (width 0) (type default))
    (uuid {U()})
  )
  (label "COL{k['C']}" (at {fmt(X-2.54)} {fmt(Y-5.08)} 90)
    (effects (font (size 1.27 1.27)) (justify left bottom))
    (uuid {U()})
  )
  (wire (pts (xy {fmt(X+12.7)} {fmt(Y+2.54)}) (xy {fmt(X+12.7)} {fmt(Y+5.08)}))
    (stroke (width 0) (type default))
    (uuid {U()})
  )
  (label "ROW{k['R']}" (at {fmt(X+12.7)} {fmt(Y+5.08)} 270)
    (effects (font (size 1.27 1.27)) (justify right bottom))
    (uuid {U()})
  )''')
    stabfp={2:'2u',2.25:'2.25u',6.25:'6.25u'}.get(k['w'])
    if stabfp:
        Xs=X+2.54; Ys=Y+10.16
        items.append(f'''  (symbol (lib_id "PCM_marbastlib-mx:MX_stab") (at {fmt(Xs)} {fmt(Ys)} 0) (unit 1)
    (in_bom yes) (on_board yes) (dnp no)
    (uuid {U()})
    (property "Reference" "ST{n}" (at {fmt(Xs-5.08)} {fmt(Ys+5.08)} 0)
      {eff} (justify left))
    )
    (property "Value" "MX_stab" (at {fmt(Xs-5.08)} {fmt(Ys+7.62)} 0)
      {eff} (justify left) hide)
    )
    (property "Footprint" "PCM_marbastlib-mx:STAB_MX_P_{stabfp}" (at {fmt(Xs)} {fmt(Ys)} 0)
      {eff} hide)
    )
    (property "Datasheet" "" (at {fmt(Xs)} {fmt(Ys)} 0)
      {eff} hide)
    )
    (property "Key" "{key} stabilizer {stabfp}" (at {fmt(Xs)} {fmt(Ys)} 0)
      {eff} hide)
    )
    (instances
      (project "{PROJ}"
        (path "/{ROOT}"
          (reference "ST{n}") (unit 1)
        )
      )
    )
  )''')
# ---------- step 5: RP2040-Zero ----------
Xu,Yu=190.5,254
import importlib.util,sys
sys.path.insert(0,'.')
pins=[]
for k in range(14): pins.append((f'GP{k}',str(23-k),'L',16.51-2.54*k,f'COL{k}'))
for i,(n,p) in enumerate([('GP14','9'),('GP15','8'),('GP26','7'),('GP27','6'),('GP28','5'),('GP29','4')]): pins.append((n,p,'R',16.51-2.54*i,f'ROW{i}'))
pins+=[('5V','1','R',-11.43,'NC'),('3V3','3','R',-13.97,'NC'),('GND','2','R',-16.51,'GND')]
pinuuid='\n'.join(f'    (pin "{p}" (uuid {U()}))' for _,p,_,_,_ in pins)
items.append(f"""  (symbol (lib_id "keyboard83:RP2040-Zero") (at {fmt(Xu)} {fmt(Yu)} 0) (unit 1)
    (in_bom yes) (on_board yes) (dnp no)
    (uuid {U()})
    (property "Reference" "U1" (at {fmt(Xu)} {fmt(Yu-21.59)} 0)
      {eff})
    )
    (property "Value" "RP2040-Zero" (at {fmt(Xu)} {fmt(Yu+21.59)} 0)
      {eff})
    )
    (property "Footprint" "keyboard83:RP2040-Zero_Castellated" (at {fmt(Xu)} {fmt(Yu)} 0)
      {eff} hide)
    )
    (property "Datasheet" "https://www.waveshare.com/wiki/RP2040-Zero" (at {fmt(Xu)} {fmt(Yu)} 0)
      {eff} hide)
    )
{pinuuid}
    (instances
      (project "{PROJ}"
        (path "/{ROOT}"
          (reference "U1") (unit 1)
        )
      )
    )
  )""")
for n,p,s,y,net in pins:
    px=Xu-12.7 if s=='L' else Xu+12.7; py=Yu-y
    if net=='NC':
        items.append(f"  (no_connect (at {fmt(px)} {fmt(py)}) (uuid {U()}))"); continue
    ex=px-5.08 if s=='L' else px+5.08
    items.append(f"""  (wire (pts (xy {fmt(px)} {fmt(py)}) (xy {fmt(ex)} {fmt(py)}))
    (stroke (width 0) (type default))
    (uuid {U()})
  )""")
    if net=='GND':
        for lib,ref,val,dy in [('power:GND','#PWR01','GND',3.81),('power:PWR_FLAG','#FLG01','PWR_FLAG',-3.81)]:
            items.append(f"""  (symbol (lib_id "{lib}") (at {fmt(ex)} {fmt(py)} 0) (unit 1)
    (in_bom yes) (on_board yes) (dnp no) (fields_autoplaced)
    (uuid {U()})
    (property "Reference" "{ref}" (at {fmt(ex)} {fmt(py+dy*2)} 0)
      {eff} hide)
    )
    (property "Value" "{val}" (at {fmt(ex+ (2.54 if dy<0 else 0))} {fmt(py+dy)} 0)
      {eff})
    )
    (property "Footprint" "" (at {fmt(ex)} {fmt(py)} 0)
      {eff} hide)
    )
    (property "Datasheet" "" (at {fmt(ex)} {fmt(py)} 0)
      {eff} hide)
    )
    (pin "1" (uuid {U()}))
    (instances
      (project "{PROJ}"
        (path "/{ROOT}"
          (reference "{ref}") (unit 1)
        )
      )
    )
  )""")
    else:
        a,j=(180,'right bottom') if s=='L' else (0,'left bottom')
        items.append(f"""  (label "{net}" (at {fmt(ex)} {fmt(py)} {a})
    (effects (font (size 1.27 1.27)) (justify {j}))
    (uuid {U()})
  )""")
note=("U1 = Waveshare RP2040-Zero, soldered FLAT on the PCB BOTTOM (B.Cu),\\n"
      "USB-C pointing to the back edge. Powered by its own USB-C:\\n"
      "5V and 3V3 pads unused (X). GND joins the GND net (pours / mounting holes).\\n"
      "COL0-COL13 = GP0-GP13. ROW0-ROW5 = GP14, GP15, GP26, GP27, GP28, GP29.\\n"
      "Back pads GP17-GP25 and GP16 (onboard LED) unused. No tracks/vias under U1.")
items.append(f"""  (text "{note}" (at 33.02 {fmt(Yu-10.16)} 0)
    (effects (font (size 1.27 1.27)) (justify left bottom))
    (uuid {U()})
  )""")
pass
sch=f'''(kicad_sch (version 20230121) (generator eeschema)

  (uuid {ROOT})

  (paper "A3")

  (title_block
    (title "keyboard83 - 83-key wired keyboard")
    (date "2026-11-27")
    (rev "v3-step5")
    (comment 1 "Step 2: 83 hotswap switches + 83 1N4148W diodes, numbered in keyboard-layout.json order")
    (comment 2 "6x14 matrix COL2ROW (F7, 3, I on ROW5). Stabilizers ST29 Bksp, ST58 Enter, ST60 LShift, ST77 Space")
    (comment 3 "Step 5: U1 RP2040-Zero on B.Cu. COL0-13 = GP0-13, ROW0-5 = GP14,15,26-29")
  )

  (lib_symbols
    {swsym}
    {dsym}
    {open('stabsym.txt').read()}
    {open('parts/symsrc_rp2040zero.txt').read()}
    {open('pwrsym.txt').read()}
  )

{chr(10).join(items)}

  (sheet_instances
    (path "/" (page "1"))
  )
)
'''
open(f'{PROJ}/{PROJ}.kicad_sch','w').write(sch)
json.dump({"meta":{"filename":f"{PROJ}.kicad_pro","version":1}},open(f'{PROJ}/{PROJ}.kicad_pro','w'),indent=2)
print('written', len(keys))
