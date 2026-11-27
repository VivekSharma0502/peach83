# keyboard83 - exports pads, holes and outline to tools/board_dump.json (read by the routing generator)
import pcbnew, json, os
b = pcbnew.GetBoard()
mm = pcbnew.ToMM
out = {"pads": [], "outline": None}
for fp in b.GetFootprints():
    for p in fp.Pads():
        pos = p.GetPosition(); sz = p.GetSize()
        layers = []
        if p.IsOnLayer(pcbnew.F_Cu): layers.append("F")
        if p.IsOnLayer(pcbnew.B_Cu): layers.append("B")
        bb = p.GetBoundingBox()
        out["pads"].append({
            "ref": fp.GetReference(), "num": p.GetNumber(), "net": p.GetNetname(),
            "x": mm(pos.x), "y": mm(pos.y),
            "bbox": [mm(bb.GetLeft()), mm(bb.GetTop()), mm(bb.GetRight()), mm(bb.GetBottom())],
            "layers": layers, "attr": int(p.GetAttribute()),
            "drill": mm(p.GetDrillSize().x), "shape": int(p.GetShape()),
            "w": mm(sz.x), "h": mm(sz.y), "orient": p.GetOrientationDegrees(),
        })
bb = b.GetBoardEdgesBoundingBox()
out["outline"] = [mm(bb.GetLeft()), mm(bb.GetTop()), mm(bb.GetRight()), mm(bb.GetBottom())]
ds = b.GetDesignSettings()
try:
    nc = ds.m_NetSettings.GetDefaultNetclass()
    out["rules"] = {"track": mm(nc.GetTrackWidth()), "clearance": mm(nc.GetClearance()),
                    "via": mm(nc.GetViaDiameter()), "via_drill": mm(nc.GetViaDrill())}
except Exception as e:
    out["rules"] = str(e)
path = os.path.join(os.path.dirname(b.GetFileName()), "tools", "board_dump.json")
json.dump(out, open(path, "w"), indent=0)
print("wrote", path, len(out["pads"]), "pads", out["rules"])
