# keyboard83 - step 9: M2 mounting holes + diode label tidy-up. Safe to run again.
# Run in PCB Editor > Tools > Scripting Console:
#   exec(open(r"C:\Users\sharm\Documents\KiCad\keyboard83\kicad\tools\step9_holes.py").read())
import pcbnew
from pcbnew import VECTOR2I, FromMM
b = pcbnew.GetBoard()
ORX, ORY, STRIP = 50.0, 60.0, 25.0

# M2 screw holes (2.2 mm, non-plated). Chosen with >= 3 mm free radius from switches, sockets, diodes, stabs and U1.
HOLES = [(70.25, 48.75), (339.75, 49.25), (71.5, 80.0), (232.25, 80.5), (314.25, 80.0), (80.5, 136.75), (197.75, 140.0), (314.25, 145.25)]

for fp in list(b.GetFootprints()):
    if fp.GetReference().startswith("H") and fp.GetValue() == "MountingHole_M2":
        b.Remove(fp)

for i, (x, y) in enumerate(HOLES, 1):
    fp = pcbnew.FOOTPRINT(b)
    fp.SetReference(f"H{i}")
    fp.SetValue("MountingHole_M2")
    fp.SetBoardOnly(True)
    fp.SetExcludedFromBOM(True)
    fp.SetExcludedFromPosFiles(True)
    pad = pcbnew.PAD(fp)
    pad.SetAttribute(pcbnew.PAD_ATTRIB_NPTH)
    pad.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    pad.SetSize(VECTOR2I(FromMM(2.2), FromMM(2.2)))
    pad.SetDrillSize(VECTOR2I(FromMM(2.2), FromMM(2.2)))
    pad.SetLayerSet(pad.UnplatedHoleMask())
    fp.Add(pad)
    for layer in (pcbnew.F_CrtYd, pcbnew.B_CrtYd):
        c = pcbnew.PCB_SHAPE(fp)
        c.SetShape(pcbnew.SHAPE_T_CIRCLE)
        c.SetCenter(VECTOR2I(0, 0)); c.SetEnd(VECTOR2I(FromMM(2.5), 0))
        c.SetLayer(layer); c.SetWidth(FromMM(0.05))
        fp.Add(c)
    fp.Reference().SetLayer(pcbnew.F_Fab)
    fp.Value().SetVisible(False)
    fp.SetPosition(VECTOR2I(FromMM(x), FromMM(y)))
    b.Add(fp)

# diode labels: put each one just below its diode so none hangs off the board edge
moved = 0
for fp in b.GetFootprints():
    r = fp.GetReference()
    if r.startswith("D") and r[1:].isdigit():
        p = fp.GetPosition()
        t = fp.Reference()
        t.SetTextAngleDegrees(0)
        t.SetPosition(VECTOR2I(p.x, p.y + FromMM(3.9)))
        t.SetTextSize(VECTOR2I(FromMM(0.8), FromMM(0.8)))
        t.SetTextThickness(FromMM(0.12))
        moved += 1

pcbnew.Refresh()
print(f"holes={len(HOLES)} diode labels moved={moved}")
print("hole positions from board top-left corner (mm):", [(round(x - ORX, 2), round(y - (ORY - STRIP), 2)) for x, y in HOLES])
