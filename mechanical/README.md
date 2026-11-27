# Peach83 case and plate (revision 2)

A 6° wedge tray case for the Peach83 PCB, plus the switch plate. Open `fabrication.html` for the full guide: dimensions, hardware, print settings and assembly order.

![Assembly](preview/assembly.png)

## What to print or cut

| File | What it is |
| --- | --- |
| `case/tray-left.stl` + `case/tray-right.stl` | Split tray for a 220 × 220 mm FDM bed (132 mm and 194 mm wide) |
| `case/bridge-print-3.stl` | Floor strap; print 3 |
| `case/back-wall-strap.stl` | Back-wall strap; print 1 |
| `case/tray-one-piece.stl` | Whole tray in one part, for a print service or a big bed (324 × 161 × 33 mm) |
| `case/test-boss.stl` | **Print first.** One standoff (H1) for testing the heat-set insert |
| `case/test-usb.stl` | **Print first.** Back-wall section to test the USB-C cable fit |
| `plates/plate-extended.dxf` | 1.5 mm switch plate covering the controller strip, 314.325 × 148.825 mm |
| `plates/plate-key-area.dxf` | 1.5 mm switch plate for the key area only, 314.325 × 123.825 mm |

STEP files sit next to the STLs. `preview/assembly.step` has the tray, PCB, module, plate and keycap envelopes as separate bodies.

## Key numbers

- 6° typing angle, 3.0 mm floor, 4.0 mm walls, rim 3 mm above the plate (16.6 mm at the front, 33.2 mm at the back)
- 8 standoffs on the PCB holes H1–H8: Ø6.0 top, flaring to a Ø9.6 base with 3 ribs, Ø3.2 × 4 mm insert holes
- Split joint: 1.2 mm tongue-and-groove on the front and back walls, 3 floor straps and 1 back-wall strap (8 × M2 × 6 screws)
- Front key tops about 28 mm above the desk

## Hardware

- 16 × M2 heat-set inserts, 3 mm long, ~3.6 mm OD (8 for the one-piece tray)
- 8 × M2 × 4 low pan-head screws (PCB)
- 8 × M2 × 6 low pan-head screws (straps, split version only)
- 4 × Ø10 × 2 mm self-adhesive rubber feet

Fit the screw-in stabilizers to the PCB before screwing it into the tray.

## Rebuilding

The CAD is parametric (CadQuery 2.8, ezdxf 1.4). From the repo root:

```
python mechanical/source/peach83.py . mechanical
```

It reads `kicad/keyboard83.kicad_pcb`, `plate/switch-plate.dxf` and `layout/keyboard-layout.json`, so hole positions always follow the PCB. `verification.json` records the clearance and mesh checks from the last build. Then `python mechanical/source/illustrate.py` redraws the drawing and previews, and `python mechanical/source/handbook.py` rewrites `fabrication.html`.
