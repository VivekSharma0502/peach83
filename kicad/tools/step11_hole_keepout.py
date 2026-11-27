# keyboard83 - step 11: copper keep-out around the 8 M2 mounting holes + re-route.
# Why: the case standoffs (5 mm) and screw heads (4 mm) sit on these holes, so no copper within 3 mm of a hole centre.
# What it does: (1) adds a 3 mm rule area (no tracks / no vias / no pours, F.Cu + B.Cu) on each hole,
#               (2) replaces all tracks and vias with routes.json (rerouted by router.py with KO_R = 3.0). Safe to run again.
# Run in PCB Editor > Tools > Scripting Console:
#   exec(open(r"C:\Users\sharm\Documents\KiCad\keyboard83\kicad\tools\step11_hole_keepout.py").read())
import pcbnew, json, os, math
from pcbnew import VECTOR2I, FromMM
b = pcbnew.GetBoard()
TAG = "M2 keep-out"
R = 3.0
# ---- 1. rule areas ----
def areas():   # KiCad 10: iterate zones via GetArea (b.Zones() items are not wrapped)
    return [b.GetArea(i) for i in range(b.GetAreaCount())]
have = {z.GetZoneName() for z in areas() if z.GetIsRuleArea()}   # re-run safe: never delete zones from here (crashes the editor)
holes = sorted([f for f in b.GetFootprints() if f.GetReference().startswith("H")], key=lambda f: f.GetReference())
try:
    ls = pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.B_Cu)
except Exception:
    ls = pcbnew.LSET.AllCuMask(2)          # 2-layer board: F.Cu + B.Cu
for f in holes:
    if TAG + " " + f.GetReference() in have: continue
    c = f.GetPosition()
    z = pcbnew.ZONE(b)
    z.SetIsRuleArea(True)
    z.SetZoneName(TAG + " " + f.GetReference())
    z.SetLayerSet(ls)
    z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True)
    for fn in ("SetDoNotAllowZoneFills", "SetDoNotAllowCopperPour"):
        if hasattr(z, fn): getattr(z, fn)(True); break
    z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
    o = z.Outline(); o.NewOutline()
    for k in range(36):
        a = 2 * math.pi * k / 36
        o.Append(c.x + FromMM(R * math.cos(a)), c.y + FromMM(R * math.sin(a)))
    b.Add(z)
# ---- 2. tracks ----
data = json.load(open(os.path.join(os.path.dirname(b.GetFileName()), "tools", "routes.json")))
for t in list(b.GetTracks()):
    b.Remove(t)
LAY = {"F": pcbnew.F_Cu, "B": pcbnew.B_Cu}
W = FromMM(data["track"])
missing = set()
for net, L, x1, y1, x2, y2 in data["segs"]:
    ni = b.FindNet(net)
    if ni is None: missing.add(net); continue
    t = pcbnew.PCB_TRACK(b)
    t.SetStart(VECTOR2I(FromMM(x1), FromMM(y1))); t.SetEnd(VECTOR2I(FromMM(x2), FromMM(y2)))
    t.SetWidth(W); t.SetLayer(LAY[L]); t.SetNet(ni)
    b.Add(t)
for net, x, y in data["vias"]:
    ni = b.FindNet(net)
    if ni is None: missing.add(net); continue
    v = pcbnew.PCB_VIA(b)
    v.SetPosition(VECTOR2I(FromMM(x), FromMM(y)))
    v.SetWidth(FromMM(0.6)); v.SetDrill(FromMM(0.3))
    try: v.SetViaType(pcbnew.VIATYPE_THROUGH)
    except Exception: pass
    v.SetNet(ni)
    b.Add(v)
b.BuildConnectivity()
pcbnew.Refresh()
ka = [z.GetZoneName() for z in areas() if z.GetIsRuleArea() and z.GetZoneName().startswith(TAG)]
print("keep-outs", len(ka), "| tracks", len(data["segs"]), "vias", len(data["vias"]), "| missing nets", missing or "none")
