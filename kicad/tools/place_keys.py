# keyboard83 - places every part from keyboard-layout.json (step 8). Safe to run again.
# Run in PCB Editor > Tools > Scripting Console:
#   exec(open(r"C:\Users\sharm\Documents\KiCad\keyboard83\kicad\tools\place_keys.py").read())
import pcbnew
from pcbnew import VECTOR2I, FromMM

U = 19.05                      # 1u key pitch (mm)
ORX, ORY = 50.0, 60.0            # top-left corner of the key area
STRIP = 25.0                   # back strip for the controller
W, H = 314.3250, 123.8250       # key area 16.5u x 6.5u = plate size
DIODE = (7.2, 2.5)             # diode offset from switch centre (right of the hole, clear of socket + pegs)

# (SW number, centre x, centre y) in KLE order = SW/D/ST numbering
KEYS = [
    (1, 59.5250, 69.5250),  # 'Esc' 1u
    (2, 83.3375, 69.5250),  # 'F1' 1u
    (3, 102.3875, 69.5250),  # 'F2' 1u
    (4, 121.4375, 69.5250),  # 'F3' 1u
    (5, 140.4875, 69.5250),  # 'F4' 1u
    (6, 164.3000, 69.5250),  # 'F5' 1u
    (7, 183.3500, 69.5250),  # 'F6' 1u
    (8, 202.4000, 69.5250),  # 'F7' 1u
    (9, 221.4500, 69.5250),  # 'F8' 1u
    (10, 245.2625, 69.5250),  # 'F9' 1u
    (11, 264.3125, 69.5250),  # 'F10' 1u
    (12, 283.3625, 69.5250),  # 'F11' 1u
    (13, 302.4125, 69.5250),  # 'F12' 1u
    (14, 326.2250, 69.5250),  # 'Del' 1u
    (15, 354.8000, 69.5250),  # 'PrtScr' 1u
    (16, 59.5250, 93.3375),  # '`' 1u
    (17, 78.5750, 93.3375),  # '1' 1u
    (18, 97.6250, 93.3375),  # '2' 1u
    (19, 116.6750, 93.3375),  # '3' 1u
    (20, 135.7250, 93.3375),  # '4' 1u
    (21, 154.7750, 93.3375),  # '5' 1u
    (22, 173.8250, 93.3375),  # '6' 1u
    (23, 192.8750, 93.3375),  # '7' 1u
    (24, 211.9250, 93.3375),  # '8' 1u
    (25, 230.9750, 93.3375),  # '9' 1u
    (26, 250.0250, 93.3375),  # '0' 1u
    (27, 269.0750, 93.3375),  # '-' 1u
    (28, 288.1250, 93.3375),  # '=' 1u
    (29, 316.7000, 93.3375),  # 'Backspace' 2u
    (30, 354.8000, 93.3375),  # 'Home' 1u
    (31, 64.2875, 112.3875),  # 'Tab' 1.5u
    (32, 88.1000, 112.3875),  # 'Q' 1u
    (33, 107.1500, 112.3875),  # 'W' 1u
    (34, 126.2000, 112.3875),  # 'E' 1u
    (35, 145.2500, 112.3875),  # 'R' 1u
    (36, 164.3000, 112.3875),  # 'T' 1u
    (37, 183.3500, 112.3875),  # 'Y' 1u
    (38, 202.4000, 112.3875),  # 'U' 1u
    (39, 221.4500, 112.3875),  # 'I' 1u
    (40, 240.5000, 112.3875),  # 'O' 1u
    (41, 259.5500, 112.3875),  # 'P' 1u
    (42, 278.6000, 112.3875),  # '[' 1u
    (43, 297.6500, 112.3875),  # ']' 1u
    (44, 321.4625, 112.3875),  # '\\' 1.5u
    (45, 354.8000, 112.3875),  # 'End' 1u
    (46, 66.6688, 131.4375),  # 'Caps Lock' 1.75u
    (47, 92.8625, 131.4375),  # 'A' 1u
    (48, 111.9125, 131.4375),  # 'S' 1u
    (49, 130.9625, 131.4375),  # 'D' 1u
    (50, 150.0125, 131.4375),  # 'F' 1u
    (51, 169.0625, 131.4375),  # 'G' 1u
    (52, 188.1125, 131.4375),  # 'H' 1u
    (53, 207.1625, 131.4375),  # 'J' 1u
    (54, 226.2125, 131.4375),  # 'K' 1u
    (55, 245.2625, 131.4375),  # 'L' 1u
    (56, 264.3125, 131.4375),  # ';' 1u
    (57, 283.3625, 131.4375),  # "'" 1u
    (58, 314.3188, 131.4375),  # 'Enter' 2.25u
    (59, 354.8000, 131.4375),  # 'Page Up' 1u
    (60, 71.4313, 150.4875),  # 'Shift' 2.25u
    (61, 102.3875, 150.4875),  # 'Z' 1u
    (62, 121.4375, 150.4875),  # 'X' 1u
    (63, 140.4875, 150.4875),  # 'C' 1u
    (64, 159.5375, 150.4875),  # 'V' 1u
    (65, 178.5875, 150.4875),  # 'B' 1u
    (66, 197.6375, 150.4875),  # 'N' 1u
    (67, 216.6875, 150.4875),  # 'M' 1u
    (68, 235.7375, 150.4875),  # ',' 1u
    (69, 254.7875, 150.4875),  # '.' 1u
    (70, 273.8375, 150.4875),  # '/' 1u
    (71, 300.0312, 150.4875),  # 'Shift' 1.75u
    (72, 354.8000, 150.4875),  # 'Page Down' 1u
    (73, 330.9875, 155.2500),  # '↑' 1u
    (74, 61.9062, 169.5375),  # 'Ctrl' 1.25u
    (75, 85.7188, 169.5375),  # 'Win' 1.25u
    (76, 109.5312, 169.5375),  # 'Alt' 1.25u
    (77, 180.9688, 169.5375),  # 'Space' 6.25u
    (78, 250.0250, 169.5375),  # 'Alt' 1u
    (79, 269.0750, 169.5375),  # 'Fn' 1u
    (80, 288.1250, 169.5375),  # 'Ctrl' 1u
    (81, 311.9375, 174.3000),  # '←' 1u
    (82, 330.9875, 174.3000),  # '↓' 1u
    (83, 350.0375, 174.3000),  # '→' 1u
]
STABS = [29, 58, 60, 77]

b = pcbnew.GetBoard()
B = pcbnew.B_Cu

def flip_to_back(fp):
    if fp.GetLayer() == B:
        return
    p = fp.GetPosition()
    try:
        fp.Flip(p, pcbnew.FLIP_DIRECTION_LEFT_RIGHT)   # KiCad 9/10
    except Exception:
        fp.Flip(p, True)                                # older API

def place(ref, x, y, back, rot=0):
    fp = b.FindFootprintByReference(ref)
    if fp is None:
        print("MISSING", ref); return None
    if back: flip_to_back(fp)
    fp.SetPosition(VECTOR2I(FromMM(x), FromMM(y)))
    # KiCad stores a left-right flip as "mirror top/bottom + 180 deg", so back-side parts need +180
    fp.SetOrientationDegrees((rot + 180) % 360 if back else rot)
    return fp

n_sw = n_d = n_st = 0
for n, x, y in KEYS:
    if place(f"SW{n}", x, y, back=True): n_sw += 1
    d = place(f"D{n}", x + DIODE[0], y + DIODE[1], back=True, rot=90)
    if d:
        # anode (pad 2) must point up toward the switch's socket pad, cathode (pad 1) down to the ROW trace
        if d.FindPadByNumber("2").GetPosition().y > d.FindPadByNumber("1").GetPosition().y:
            d.SetOrientationDegrees((d.GetOrientationDegrees() + 180) % 360)
        n_d += 1
    if n in STABS and place(f"ST{n}", x, y, back=False): n_st += 1

# RP2040-Zero: bottom side, centred, USB-C edge flush with the back edge
u1 = place("U1", ORX + W / 2, ORY - STRIP + 11.75, back=True)

# board outline: key area + back strip
for d in list(b.GetDrawings()):
    if d.GetLayer() == pcbnew.Edge_Cuts:
        b.Remove(d)
r = pcbnew.PCB_SHAPE(b)
r.SetShape(pcbnew.SHAPE_T_RECT)
r.SetStart(VECTOR2I(FromMM(ORX), FromMM(ORY - STRIP)))
r.SetEnd(VECTOR2I(FromMM(ORX + W), FromMM(ORY + H)))
r.SetLayer(pcbnew.Edge_Cuts)
r.SetWidth(FromMM(0.1))
b.Add(r)

try:
    pi = b.GetPageSettings(); pi.SetType("A3"); b.SetPageSettings(pi)
except Exception as e:
    print("page size not changed:", e)

# self-check: MX pins seen from the top must be at (-3.81,-2.54) and (2.54,-5.08); U1 pad 1 (5V) top-right
bad = []
for n, x, y in KEYS:
    fp = b.FindFootprintByReference(f"SW{n}")
    c = fp.GetPosition()
    thts = sorted((p.GetNumber(), round(pcbnew.ToMM(p.GetPosition().x - c.x), 2), round(pcbnew.ToMM(p.GetPosition().y - c.y), 2))
                  for p in fp.Pads() if p.GetNumber() and p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH)
    if thts != [("1", -3.81, -2.54), ("2", 2.54, -5.08)]:
        bad.append((n, thts))
c = u1.GetPosition(); p1 = u1.FindPadByNumber("1").GetPosition()
u1_ok = pcbnew.ToMM(p1.x - c.x) > 8 and pcbnew.ToMM(p1.y - c.y) < -10
print("switch pin check:", "OK" if not bad else bad[:3], "| U1 orientation:", "OK (USB to back edge)" if u1_ok else "WRONG")
pcbnew.Refresh()
print(f"placed SW={n_sw} D={n_d} ST={n_st} U1={'ok' if u1 else 'MISSING'}  board {W:.3f} x {H + STRIP:.3f} mm")
