# Peach83

**An 83-key, wired, hotswap mechanical keyboard.** It has a custom 2-layer PCB, a Waveshare RP2040-Zero brain, QMK firmware and Outemu Silent Peach V3 switches. That's where the name comes from.

![Peach83 PCB, bottom copper](docs/images/gerber-bottom.png)

| | |
| --- | --- |
| Layout | 83 keys, 16.5u × 6.5u (75%-style with a right-hand nav column and arrow cluster) |
| Connection | Wired USB-C, no battery, no RGB |
| Controller | Waveshare RP2040-Zero, soldered flat on the PCB bottom, USB-C out the back |
| Switches | Outemu Silent Peach V3 (5-pin silent linear) in Kailh MX hotswap sockets |
| Matrix | 6 rows × 14 columns, COL2ROW, 83 × 1N4148W (SOD-123) |
| PCB | 314.325 × 148.825 mm, 2 layers, 1.6 mm, 709 tracks, 113 vias, 8 × M2 holes with a 3 mm copper keep-out |
| Checks | ERC 0 errors / 0 warnings · DRC 0 violations / 0 unconnected / 0 parity issues |
| Firmware | QMK (`RP2040`), Bootmagic on Esc, passes `qmk lint` |
| Status | PCB and case designed, Gerbers and STLs ready. Next: footprint fit check, test prints, order, build |

## Repository layout

```
peach83/
├── kicad/                         KiCad 10 project (open keyboard83.kicad_pro)
│   ├── keyboard83.kicad_sch       schematic: 83 SW + 83 D + 4 stabs + RP2040-Zero
│   ├── keyboard83.kicad_pcb       finished, routed PCB
│   ├── keyboard83-schematic.pdf   printable schematic
│   ├── keyboard83-gerbers-JLCPCB.zip   ready-to-upload manufacturing files
│   ├── gerbers/                   the same 12 Gerber + drill files, unzipped
│   ├── libs/                      project libraries (nothing to install)
│   │   ├── keyboard83.kicad_sym / keyboard83.pretty/   custom RP2040-Zero part
│   │   └── marbastlib-mx.*        hotswap + stabilizer footprints (CERN-OHL-P)
│   ├── tools/                     placement, hole, export, routing and import scripts
│   │   └── generators/            scripts that generated the schematic and parts
│   ├── sym-lib-table, fp-lib-table
│   └── DRC.rpt                    DRC report: 0 violations, 0 unconnected
├── firmware/qmk/keyboard83/       QMK keyboard definition + default keymap
├── layout/                        KLE layout (source of every key position)
├── plate/                         switch plate DXF, 314.325 × 123.825 mm
├── mechanical/                    6° wedge case (STL/STEP), plate DXFs, fabrication guide, CAD source
└── docs/
    ├── BUILD_REPORT.md            the full build log: every step, script, track and check
    └── images/                    Gerber renders, routing preview, layout, plate
```

## Quick start

**Look at the board:** install [KiCad 10](https://www.kicad.org/download/) and open `kicad/keyboard83.kicad_pro`. The libraries are linked through the project's own tables, so nothing else is needed.

**Order the PCB:** upload `kicad/keyboard83-gerbers-JLCPCB.zip` to your PCB maker (2 layers, 1.6 mm FR-4, 1 oz copper). Check both sides in the maker's Gerber viewer before paying.

**Build the firmware:**

```sh
cp -r firmware/qmk/keyboard83 ~/qmk_firmware/keyboards/
qmk compile -kb keyboard83 -km default      # → keyboard83_default.uf2
```

The first time, plug in the RP2040-Zero and copy the `.uf2` onto the `RPI-RP2` drive. After that, hold **Esc** while plugging the keyboard in to enter flashing mode.

## Pin map

| Matrix | RP2040-Zero GPIO |
| --- | --- |
| COL0–COL13 | GP0–GP13 |
| ROW0, ROW1 | GP14, GP15 |
| ROW2–ROW5 | GP26, GP27, GP28, GP29 |

F7, 3 and I are wired to ROW5 so the matrix fits the module's 20 edge pins. The full key-by-key matrix is in [docs/BUILD_REPORT.md](docs/BUILD_REPORT.md#3-design-decisions-matrix-and-pin-map).

## Parts

| Part | Qty |
| --- | --- |
| Peach83 PCB | 1 |
| Kailh MX hotswap socket (CPG151101S11) | 83 |
| 1N4148W diode, SOD-123 | 83 |
| Waveshare RP2040-Zero (no headers) | 1 |
| Outemu Silent Peach V3 switches | 83 |
| Screw-in PCB-mount stabilizers | 1 × 2u, 2 × 2.25u, 1 × 6.25u |
| M2 heat-set inserts (M2 × 3, ~3.6 mm OD) | 16 (8 for a one-piece tray) |
| M2 × 4 screws (PCB) / M2 × 6 screws (case straps) | 8 / 8 |
| Plate, 1.5 mm (cut from `mechanical/plates/plate-extended.dxf`) | 1 |
| Case (`mechanical/case/`, 3D printed) | 1 |
| Rubber feet, Ø10 × 2 mm | 4 |

All parts except the stabilizers sit on the **bottom** of the PCB. The assembly order, diode orientation and case numbers (hole positions, USB-C slot, clearances) are in [the build report](docs/BUILD_REPORT.md#11-for-the-friend-firmware-and-case). The case, plate and hardware are in **[mechanical/](mechanical/README.md)**.

## How the PCB was made

1. The schematic and the custom RP2040-Zero part were generated from the KLE layout, with the 6 × 14 matrix chosen by optimal assignment.
2. Every part was placed in KiCad by a script, at the exact layout position: switches, diodes and the controller on the bottom, stabilizers on top.
3. All 249 connections were routed by a purpose-built 2-layer maze router (`kicad/tools/router.py`): rows on the bottom copper, columns on the top. No copper comes within 3 mm of a screw hole, so the case standoffs and screw heads never sit on a trace.
4. Everything was verified with ERC, DRC and an independent Gerber render.

Each script, with its full code, every click in KiCad and every problem hit along the way are documented in **[docs/BUILD_REPORT.md](docs/BUILD_REPORT.md)**.

## Before ordering

- [ ] Print the bottom copper at 1:1, mirrored, and check a real RP2040-Zero lines up with its pads. The footprint geometry comes from Waveshare's RP2040-Matrix, which has the same outline.
- [x] Case matches the 8 screw holes and the USB-C slot (read straight from the PCB file).
- [ ] Print `mechanical/case/test-boss.stl` and `test-usb.stl`: check one insert and the real USB-C cable.

## Credits

- **PCB:** Vivek Sharma ([@VivekSharma0502](https://github.com/VivekSharma0502)). **Case:** Vivek Sharma. **Firmware:** a friend.
- Hotswap and stabilizer footprints from [marbastlib](https://github.com/ebastler/marbastlib) by ebastler, under CERN-OHL-P v2 (licence in `kicad/libs/marbastlib-LICENSE.txt`).
- The design workflow, scripts and documentation were developed with the help of Claude, Anthropic's AI assistant.
