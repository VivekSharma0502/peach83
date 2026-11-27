# keyboard83 — Complete PCB Build Report

Nov 27, 2026 · Vivek Sharma

## 1. Summary

The keyboard83 PCB is finished: all 12 KiCad steps are done, ERC and DRC are clean, and the order file is `kicad\keyboard83-gerbers-JLCPCB.zip`.

This report records everything done on the PCB on 27 Nov 2026: every decision, script, track, menu click and check. Your friend can follow it without asking anything.

| Item | Result |
| --- | --- |
| Board | 83 keys, 16.5u × 6.5u layout, 2-layer PCB, 314.325 × 148.825 mm, 1.6 mm |
| Controller | Waveshare RP2040-Zero (U1), soldered flat on the PCB bottom, USB-C at the back edge |
| Switches | Outemu Silent Peach V3 (5-pin) in Kailh MX hotswap sockets |
| Matrix | 6 rows × 14 columns, COL2ROW, 83 × 1N4148W diodes |
| Parts on the PCB | 83 switches (SW), 83 diodes (D), 4 stabilizers (ST), 1 controller (U1), 8 screw holes (H) |
| Copper | 709 track segments (0.25 mm), 113 vias (0.6 mm / 0.3 mm drill); no copper within 3 mm of any screw hole |
| Schematic check (ERC) | 0 errors, 0 warnings |
| PCB check (DRC) | 0 violations, 0 warnings, 0 unconnected, 0 schematic-parity issues |
| Order file | `kicad\keyboard83-gerbers-JLCPCB.zip` (12 files) |
| Project folder | `C:\Users\sharm\Documents\KiCad\keyboard83` |
| Firmware | QMK, `firmware\qmk\keyboard83`, passes `qmk lint` |

Nothing was installed on Vivek's PC. The only download was 9 files from the marbastlib library (7 footprints, 1 symbol library, the licence; about 102 KB), copied into the project with his approval.

One check is still open before ordering. The RP2040-Zero footprint was built from the pad layout of Waveshare's RP2040-Matrix, which has the same 23.5 × 18 mm outline. Print the PCB bottom at 1:1 and lay a real Zero on it to confirm the pads line up.

## Revision 2 (28 Nov 2026): copper keep-out around the screw holes

The case review found three traces running under mounting hardware: ROW4 (bottom) and COL9 (top) next to H4, and ROW3 (bottom) next to H6. Nearest copper was 1.5 mm from a hole centre, so the 5 mm case standoffs sat on bottom-layer traces and an M2 screw head (4 mm) sat on a top-layer trace. Nothing could short (plastic standoffs, a single trace under the screw), but copper under fasteners is avoided on purpose, so the board was rerouted before ordering.

| Change | Detail |
| --- | --- |
| Rule areas | 8 keep-outs named `M2 keep-out H1` … `H8`: 3.0 mm radius on F.Cu and B.Cu; no tracks, vias or pours; pads and footprints allowed |
| Router | `KO_R = 3.0` blocks copper within 3 mm of each NPTH centre; COL12, COL13 and COL11 now connect to U1 first (COL12 failed with the default order) |
| Applied with | `kicad\tools\step11_hole_keepout.py` in the PCB Editor scripting console, then Ctrl+S |
| Copper | 709 segments, 113 vias (was 576 / 119); total track length 6.07 m (was 5.53 m) |
| DRC | 0 violations, 0 unconnected pads, 0 footprint errors |
| Gerbers | Re-plotted with the same settings and re-zipped (12 files). Measured on the Gerber render: nearest copper to any hole centre is now 3.15 mm |
| Backups | `kicad\backup\` on the PC holds the revision 1 PCB, routes, router, DRC report and Gerber zip |

Everything else (placement, holes, schematic, firmware) is unchanged. Sections 6 and 7 below describe revision 1; the numbers in the summary table and the per-net table are for revision 2.

## 2. Project folder: every file

Everything lives in one folder, `C:\Users\sharm\Documents\KiCad\keyboard83`, and the shared zip holds the same tree. KiCad also keeps `kicad\.history` (automatic backups) and `~*.lck` lock files while it is open; ignore both.

**Top level**

| File | Size | What it is |
| --- | --- | --- |
| `README.md` | 3 KB | Folder map, pin map, progress, case numbers, doc links |

**`kicad\`: the KiCad 10 project (open `keyboard83.kicad_pro`)**

| File | Size | What it is |
| --- | --- | --- |
| `keyboard83.kicad_pro` | 17 KB | Project file; open this one |
| `keyboard83.kicad_sch` | 380 KB | Schematic: 83 SW + 83 D + 4 ST + U1, power symbols (KiCad 10 format) |
| `keyboard83.kicad_pcb` | 1.7 MB | The finished PCB: placement, 709 tracks, 113 vias, 8 holes, 8 keep-out areas, outline |
| `keyboard83.kicad_prl` | 3 KB | KiCad's local view settings (safe to ignore) |
| `keyboard83-schematic.pdf` | 712 KB | Printable schematic |
| `sym-lib-table` | 0.3 KB | Project symbol libraries: `PCM_marbastlib-mx`, `keyboard83` |
| `fp-lib-table` | 0.4 KB | Project footprint libraries: `PCM_marbastlib-mx`, `keyboard83` |
| `DRC.rpt` | 39 KB | DRC report from the first routing attempt (the 139 issues that were then fixed) |
| `keyboard83-gerbers-JLCPCB.zip` | 94 KB | **Upload this to JLCPCB.** The 12 files below, zipped |

**`kicad\gerbers\`: manufacturing files**

| File | Size | Layer |
| --- | --- | --- |
| `keyboard83-F_Cu.gtl` | 30 KB | Top copper (columns) |
| `keyboard83-B_Cu.gbl` | 69 KB | Bottom copper (rows, diode links, U1 fan-out) |
| `keyboard83-F_Mask.gts` | 17 KB | Top solder mask |
| `keyboard83-B_Mask.gbs` | 32 KB | Bottom solder mask |
| `keyboard83-F_Paste.gtp` | 0.5 KB | Top paste (almost empty: no SMD parts on top) |
| `keyboard83-B_Paste.gbp` | 15 KB | Bottom paste (sockets, diodes) |
| `keyboard83-F_Silkscreen.gto` | 17 KB | Top silkscreen |
| `keyboard83-B_Silkscreen.gbo` | 467 KB | Bottom silkscreen (part labels) |
| `keyboard83-Edge_Cuts.gm1` | 0.7 KB | Board outline |
| `keyboard83-PTH.drl` | 5 KB | Plated holes: 0.300 mm vias, 3.000 mm switch pins, 3.048 mm stab holes |
| `keyboard83-NPTH.drl` | 5 KB | Non-plated holes: 1.750 mm pegs, 2.200 mm M2 holes, 3.988 mm centre/stab holes |
| `keyboard83-job.gbrjob` | 3 KB | Gerber job file (layer list for the fab) |

**`kicad\libs\`: project libraries (do not move or rename)**

| File | Size | What it is |
| --- | --- | --- |
| `keyboard83.kicad_sym` | 6 KB | Our RP2040-Zero symbol |
| `keyboard83.pretty\RP2040-Zero_Castellated.kicad_mod` | 8 KB | Our RP2040-Zero footprint |
| `marbastlib-mx.kicad_sym` | 31 KB | marbastlib symbols (`MX_SW_HS_CPG151101S11`, `MX_stab`) |
| `marbastlib-mx.pretty\SW_MX_HS_CPG151101S11_1u / 1.25u / 1.5u / 1.75u` | 11 KB each | Hotswap switch footprints |
| `marbastlib-mx.pretty\STAB_MX_P_2u / 2.25u / 6.25u` | 7 KB each | PCB-mount stabilizer footprints |
| `marbastlib-LICENSE.txt` | 9 KB | marbastlib's licence (CERN-OHL-P) |

**`kicad\tools\`: the scripts that built the PCB (section 8)**

| File | Size | What it is |
| --- | --- | --- |
| `place_keys.py` | 7 KB | Step 8: places all parts, draws the outline, self-checks pins |
| `step9_holes.py` | 2 KB | Step 9: 8 M2 holes + diode label positions |
| `dump_board.py` | 2 KB | Exports pads/nets to `board_dump.json` for the router |
| `board_dump.json` | 234 KB | 960 pads with position, size, layer, net |
| `router.py` | 13 KB | The 2-layer router (runs on a PC with Python + numpy, not in KiCad) |
| `routes.json` | 36 KB | Router output: all 709 segments and 113 vias with coordinates |
| `step10_tracks.py` | 1 KB | Steps 10–11: writes `routes.json` into the PCB |
| `routing-preview.png` | 283 KB | Picture of the routing |
| `generators\` | 14 files | Scripts that made the schematic and the RP2040-Zero part (section 8.6) |

**Other folders**

| File | Size | What it is |
| --- | --- | --- |
| `layout\keyboard-layout.json` | 2 KB | KLE layout, 83 keys (the source of every position) |
| `layout\keyboard-layout.png` | 56 KB | Picture of the layout |
| `plate\switch-plate.dxf` | 164 KB | Plate for laser cutting, 314.325 × 123.825 mm |
| `plate\switch-plate-preview.png` | 48 KB | Picture of the plate |
| `firmware\qmk\keyboard83\keyboard.json` | 6 KB | QMK keyboard definition (pins, matrix, layout) |
| `firmware\qmk\keyboard83\keymaps\default\keymap.json` | 2 KB | Default keymap |
| `firmware\qmk\keyboard83\readme.md` | 0.4 KB | QMK readme (needed by `qmk lint`) |
| `docs\` | MD + PNGs | This report (`BUILD_REPORT.md`) and the Gerber renders |
| `reference\case-side-profile.png` | 51 KB | Case side view (friend's sketch) |
| `reference\switch-plate-pcb-stack.png` | 40 KB | Switch/plate/PCB stack cross-section |
| `reference\matrix-example-tkl-NOT-our-board.png` | 1.2 MB | A TKL matrix example used for reference only; **not** our wiring |

## 3. Design decisions, matrix and pin map

The board is an 83-key, 16.5u × 6.5u wired keyboard with a 6 × 14 diode matrix read by an RP2040-Zero. These choices were fixed before the PCB work and drove every later step.

| Decision | Choice | Why |
| --- | --- | --- |
| Connection | Wired USB-C only | Wireless (nice!nano + nRF52840 dongle), battery and dongle were dropped to keep it simple |
| Lighting | None | RGB (SK6812MINI-E) was dropped; no LED parts on the PCB |
| Switch mounting | Kailh MX hotswap sockets (CPG151101S11) | Switches can be swapped without soldering |
| Switches | Outemu Silent Peach V3, 5-pin silent linear | Friend's choice; the 2 extra plastic pins use the PCB's 1.75 mm peg holes |
| Controller | Waveshare RP2040-Zero, 23.5 × 18 mm | USB-C on board, 20 GPIO on the edge pads, QMK support |
| Matrix | 6 rows × 14 columns, COL2ROW | 20 edge GPIO = 14 + 6 exactly; 6 × 15 would need 21 |
| Folded keys | F7, 3 and I moved to ROW5 | Their own rows were full at 14 columns; ROW5 had free spots |
| Firmware | QMK, Bootmagic on Esc | Friend's job; files already made and linted |
| Case | 6° wedge, tray-mount screws | Friend's job; hole list in section 11 |
| Controller position | Under a 25 mm back strip, USB-C out of the back wall | Cable exits at the back, not the side |
| PCB | 2 layers, 1.6 mm, 314.325 × 148.825 mm | Plate size (314.325 × 123.825) + 25 mm strip |

### How one key is wired

Each key is a switch and a diode in series, between its column and its row. Current flows column → switch → diode → row, which QMK calls COL2ROW.

1. Switch pin 1 (and socket pad 1) connects to its column net COL0–COL13.
2. Switch pin 2 (and socket pad 2) connects to the diode anode (pad 2, net `Net-(Dn-A)`).
3. The diode cathode (pad 1, the striped end) connects to its row net ROW0–ROW5.

### Matrix grid

Columns run left to right across the board; rows follow the physical rows except the three folded keys. C4 has only 5 keys, so ROW5 C4 is empty.

|  | C0 | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | C10 | C11 | C12 | C13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **R0** | Esc | F1 | F2 | F3 | F4 | F5 | F6 | F8 | F9 | F10 | F11 | F12 | Del | PrtScr |
| **R1** | Grave | 1 | 2 | 4 | 5 | 6 | 7 | 8 | 9 | 0 | - | = | Backspace | Home |
| **R2** | Tab | Q | W | E | R | T | Y | U | O | P | \[ | \] | Backslash | End |
| **R3** | Caps Lock | A | S | D | F | G | H | J | K | L | ; | ' | Enter | Page Up |
| **R4** | Shift | Z | X | C | V | B | N | M | , | . | / | Shift | ↑ | Page Down |
| **R5** | Ctrl | Win | Alt | 3 | — | Space | F7 | I | Alt | Fn | Ctrl | ← | ↓ | → |

### RP2040-Zero pin map

| Net | GPIO | U1 pad | Where the pad is (seen from the top of the PCB, module on the bottom) |
| --- | --- | --- | --- |
| COL0 | GP0 | 23 | Left side, top |
| COL1 | GP1 | 22 | Left side |
| COL2 | GP2 | 21 | Left side |
| COL3 | GP3 | 20 | Left side |
| COL4 | GP4 | 19 | Left side |
| COL5 | GP5 | 18 | Left side |
| COL6 | GP6 | 17 | Left side |
| COL7 | GP7 | 16 | Left side |
| COL8 | GP8 | 15 | Left side, bottom |
| COL9 | GP9 | 14 | Bottom row, left |
| COL10 | GP10 | 13 | Bottom row |
| COL11 | GP11 | 12 | Bottom row, middle |
| COL12 | GP12 | 11 | Bottom row |
| COL13 | GP13 | 10 | Bottom row, right |
| ROW0 | GP14 | 9 | Right side, bottom |
| ROW1 | GP15 | 8 | Right side |
| ROW2 | GP26 | 7 | Right side |
| ROW3 | GP27 | 6 | Right side |
| ROW4 | GP28 | 5 | Right side |
| ROW5 | GP29 | 4 | Right side |
| GND | GND | 2 | Right side, 2nd from top; tied to the GND net + PWR\_FLAG |
| (unused) | 5V | 1 | Right side, top; no-connect, the board runs from its own USB-C |
| (unused) | 3V3 | 3 | Right side, 3rd from top; no-connect |

The module's back-side pads (GP17–GP25) and GP16 (its onboard WS2812 LED) are not used. Because the module is flipped onto the bottom, its left and right sides are mirrored compared with Waveshare's top-view pinout picture.

### Every key: matrix position and PCB coordinates

Numbering follows the order of keys in `keyboard-layout.json`, so SWn, Dn and the key always share the same n. That is why SW72 is Page Down and SW73 is ↑. Coordinates are KiCad page coordinates in mm (y grows toward the front); 1u = 19.05 mm and the key area's back-left corner is at (50, 60). Keys 2u and wider use the 1u socket footprint plus a stabilizer. Each diode Dn sits at the switch centre + (7.2, 2.5) mm, vertical, anode up.

| SW / D | Key | Width | KLE x, y (u) | Matrix | Footprint | Switch centre (mm) | Stabilizer |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Esc | 1u | 0.0, 0.0 | R0 C0 | 1u | 59.5250, 69.5250 |  |
| 2 | F1 | 1u | 1.25, 0.0 | R0 C1 | 1u | 83.3375, 69.5250 |  |
| 3 | F2 | 1u | 2.25, 0.0 | R0 C2 | 1u | 102.3875, 69.5250 |  |
| 4 | F3 | 1u | 3.25, 0.0 | R0 C3 | 1u | 121.4375, 69.5250 |  |
| 5 | F4 | 1u | 4.25, 0.0 | R0 C4 | 1u | 140.4875, 69.5250 |  |
| 6 | F5 | 1u | 5.5, 0.0 | R0 C5 | 1u | 164.3000, 69.5250 |  |
| 7 | F6 | 1u | 6.5, 0.0 | R0 C6 | 1u | 183.3500, 69.5250 |  |
| 8 | F7 | 1u | 7.5, 0.0 | R5 C6 | 1u | 202.4000, 69.5250 |  |
| 9 | F8 | 1u | 8.5, 0.0 | R0 C7 | 1u | 221.4500, 69.5250 |  |
| 10 | F9 | 1u | 9.75, 0.0 | R0 C8 | 1u | 245.2625, 69.5250 |  |
| 11 | F10 | 1u | 10.75, 0.0 | R0 C9 | 1u | 264.3125, 69.5250 |  |
| 12 | F11 | 1u | 11.75, 0.0 | R0 C10 | 1u | 283.3625, 69.5250 |  |
| 13 | F12 | 1u | 12.75, 0.0 | R0 C11 | 1u | 302.4125, 69.5250 |  |
| 14 | Del | 1u | 14.0, 0.0 | R0 C12 | 1u | 326.2250, 69.5250 |  |
| 15 | PrtScr | 1u | 15.5, 0.0 | R0 C13 | 1u | 354.8000, 69.5250 |  |
| 16 | Grave | 1u | 0.0, 1.25 | R1 C0 | 1u | 59.5250, 93.3375 |  |
| 17 | 1 | 1u | 1.0, 1.25 | R1 C1 | 1u | 78.5750, 93.3375 |  |
| 18 | 2 | 1u | 2.0, 1.25 | R1 C2 | 1u | 97.6250, 93.3375 |  |
| 19 | 3 | 1u | 3.0, 1.25 | R5 C3 | 1u | 116.6750, 93.3375 |  |
| 20 | 4 | 1u | 4.0, 1.25 | R1 C3 | 1u | 135.7250, 93.3375 |  |
| 21 | 5 | 1u | 5.0, 1.25 | R1 C4 | 1u | 154.7750, 93.3375 |  |
| 22 | 6 | 1u | 6.0, 1.25 | R1 C5 | 1u | 173.8250, 93.3375 |  |
| 23 | 7 | 1u | 7.0, 1.25 | R1 C6 | 1u | 192.8750, 93.3375 |  |
| 24 | 8 | 1u | 8.0, 1.25 | R1 C7 | 1u | 211.9250, 93.3375 |  |
| 25 | 9 | 1u | 9.0, 1.25 | R1 C8 | 1u | 230.9750, 93.3375 |  |
| 26 | 0 | 1u | 10.0, 1.25 | R1 C9 | 1u | 250.0250, 93.3375 |  |
| 27 | - | 1u | 11.0, 1.25 | R1 C10 | 1u | 269.0750, 93.3375 |  |
| 28 | = | 1u | 12.0, 1.25 | R1 C11 | 1u | 288.1250, 93.3375 |  |
| 29 | Backspace | 2u | 13.0, 1.25 | R1 C12 | 1u | 316.7000, 93.3375 | ST29 (2u) |
| 30 | Home | 1u | 15.5, 1.25 | R1 C13 | 1u | 354.8000, 93.3375 |  |
| 31 | Tab | 1.5u | 0.0, 2.25 | R2 C0 | 1.5u | 64.2875, 112.3875 |  |
| 32 | Q | 1u | 1.5, 2.25 | R2 C1 | 1u | 88.1000, 112.3875 |  |
| 33 | W | 1u | 2.5, 2.25 | R2 C2 | 1u | 107.1500, 112.3875 |  |
| 34 | E | 1u | 3.5, 2.25 | R2 C3 | 1u | 126.2000, 112.3875 |  |
| 35 | R | 1u | 4.5, 2.25 | R2 C4 | 1u | 145.2500, 112.3875 |  |
| 36 | T | 1u | 5.5, 2.25 | R2 C5 | 1u | 164.3000, 112.3875 |  |
| 37 | Y | 1u | 6.5, 2.25 | R2 C6 | 1u | 183.3500, 112.3875 |  |
| 38 | U | 1u | 7.5, 2.25 | R2 C7 | 1u | 202.4000, 112.3875 |  |
| 39 | I | 1u | 8.5, 2.25 | R5 C7 | 1u | 221.4500, 112.3875 |  |
| 40 | O | 1u | 9.5, 2.25 | R2 C8 | 1u | 240.5000, 112.3875 |  |
| 41 | P | 1u | 10.5, 2.25 | R2 C9 | 1u | 259.5500, 112.3875 |  |
| 42 | \[ (left bracket) | 1u | 11.5, 2.25 | R2 C10 | 1u | 278.6000, 112.3875 |  |
| 43 | \] (right bracket) | 1u | 12.5, 2.25 | R2 C11 | 1u | 297.6500, 112.3875 |  |
| 44 | Backslash | 1.5u | 13.5, 2.25 | R2 C12 | 1.5u | 321.4625, 112.3875 |  |
| 45 | End | 1u | 15.5, 2.25 | R2 C13 | 1u | 354.8000, 112.3875 |  |
| 46 | Caps Lock | 1.75u | 0.0, 3.25 | R3 C0 | 1.75u | 66.6688, 131.4375 |  |
| 47 | A | 1u | 1.75, 3.25 | R3 C1 | 1u | 92.8625, 131.4375 |  |
| 48 | S | 1u | 2.75, 3.25 | R3 C2 | 1u | 111.9125, 131.4375 |  |
| 49 | D | 1u | 3.75, 3.25 | R3 C3 | 1u | 130.9625, 131.4375 |  |
| 50 | F | 1u | 4.75, 3.25 | R3 C4 | 1u | 150.0125, 131.4375 |  |
| 51 | G | 1u | 5.75, 3.25 | R3 C5 | 1u | 169.0625, 131.4375 |  |
| 52 | H | 1u | 6.75, 3.25 | R3 C6 | 1u | 188.1125, 131.4375 |  |
| 53 | J | 1u | 7.75, 3.25 | R3 C7 | 1u | 207.1625, 131.4375 |  |
| 54 | K | 1u | 8.75, 3.25 | R3 C8 | 1u | 226.2125, 131.4375 |  |
| 55 | L | 1u | 9.75, 3.25 | R3 C9 | 1u | 245.2625, 131.4375 |  |
| 56 | ; | 1u | 10.75, 3.25 | R3 C10 | 1u | 264.3125, 131.4375 |  |
| 57 | ' | 1u | 11.75, 3.25 | R3 C11 | 1u | 283.3625, 131.4375 |  |
| 58 | Enter | 2.25u | 12.75, 3.25 | R3 C12 | 1u | 314.3188, 131.4375 | ST58 (2.25u) |
| 59 | Page Up | 1u | 15.5, 3.25 | R3 C13 | 1u | 354.8000, 131.4375 |  |
| 60 | Left Shift | 2.25u | 0.0, 4.25 | R4 C0 | 1u | 71.4313, 150.4875 | ST60 (2.25u) |
| 61 | Z | 1u | 2.25, 4.25 | R4 C1 | 1u | 102.3875, 150.4875 |  |
| 62 | X | 1u | 3.25, 4.25 | R4 C2 | 1u | 121.4375, 150.4875 |  |
| 63 | C | 1u | 4.25, 4.25 | R4 C3 | 1u | 140.4875, 150.4875 |  |
| 64 | V | 1u | 5.25, 4.25 | R4 C4 | 1u | 159.5375, 150.4875 |  |
| 65 | B | 1u | 6.25, 4.25 | R4 C5 | 1u | 178.5875, 150.4875 |  |
| 66 | N | 1u | 7.25, 4.25 | R4 C6 | 1u | 197.6375, 150.4875 |  |
| 67 | M | 1u | 8.25, 4.25 | R4 C7 | 1u | 216.6875, 150.4875 |  |
| 68 | , | 1u | 9.25, 4.25 | R4 C8 | 1u | 235.7375, 150.4875 |  |
| 69 | . | 1u | 10.25, 4.25 | R4 C9 | 1u | 254.7875, 150.4875 |  |
| 70 | / | 1u | 11.25, 4.25 | R4 C10 | 1u | 273.8375, 150.4875 |  |
| 71 | Right Shift | 1.75u | 12.25, 4.25 | R4 C11 | 1.75u | 300.0312, 150.4875 |  |
| 72 | Page Down | 1u | 15.5, 4.25 | R4 C13 | 1u | 354.8000, 150.4875 |  |
| 73 | ↑ | 1u | 14.25, 4.5 | R4 C12 | 1u | 330.9875, 155.2500 |  |
| 74 | Left Ctrl | 1.25u | 0.0, 5.25 | R5 C0 | 1.25u | 61.9062, 169.5375 |  |
| 75 | Win | 1.25u | 1.25, 5.25 | R5 C1 | 1.25u | 85.7188, 169.5375 |  |
| 76 | Left Alt | 1.25u | 2.5, 5.25 | R5 C2 | 1.25u | 109.5312, 169.5375 |  |
| 77 | Space | 6.25u | 3.75, 5.25 | R5 C5 | 1u | 180.9688, 169.5375 | ST77 (6.25u) |
| 78 | Right Alt | 1u | 10.0, 5.25 | R5 C8 | 1u | 250.0250, 169.5375 |  |
| 79 | Fn | 1u | 11.0, 5.25 | R5 C9 | 1u | 269.0750, 169.5375 |  |
| 80 | Right Ctrl | 1u | 12.0, 5.25 | R5 C10 | 1u | 288.1250, 169.5375 |  |
| 81 | ← | 1u | 13.25, 5.5 | R5 C11 | 1u | 311.9375, 174.3000 |  |
| 82 | ↓ | 1u | 14.25, 5.5 | R5 C12 | 1u | 330.9875, 174.3000 |  |
| 83 | → | 1u | 15.25, 5.5 | R5 C13 | 1u | 350.0375, 174.3000 |  |

## 4. Tools, libraries and plugins

No KiCad plugin was installed: placement and routing were done with our own scripts in KiCad's built-in scripting console. The only download was 9 marbastlib files copied into the project, with Vivek's approval.

### On Vivek's PC

| Tool / library | Status | Used for |
| --- | --- | --- |
| KiCad 10.0.5 (`D:\hack clube\bin\kicad.exe`) | Already installed | Everything: schematic, PCB, ERC, DRC, Gerbers |
| KiCad built-in libraries | Come with KiCad | `Device:D` diode symbol, `power:GND`, `power:PWR_FLAG`, `Diode_SMD:D_SOD-123` footprint |
| KiCad scripting console (KiPython, Python 3.11.5) | Built into the PCB Editor: Tools → Scripting Console | Running our `.py` scripts with the `pcbnew` API |
| marbastlib (github.com/ebastler/marbastlib) | **Copied into `kicad\libs`**, not installed | Hotswap switch + stabilizer footprints and symbols |
| perigoso keyswitch-kicad-library | Was already installed via KiCad's Plugin and Content Manager | **Not used.** Used only to confirm marbastlib's footprint is mirrored (section 5) |
| kbplacer plugin | **Not installed** | Was in the original plan for step 8; replaced by `place_keys.py` |
| Freerouting autorouter | **Not installed** | Offered for step 10 (plugin + \~200 MB Java); Vivek chose scripted routing instead |

### What was copied from marbastlib (9 files, about 102 KB)

Vivek's KiCad had no marbastlib, so the schematic's footprints would have shown as missing. On 27 Nov 2026 he chose "Copy into project" over installing it through KiCad or switching libraries.

- 4 switch footprints: `SW_MX_HS_CPG151101S11_1u`, `_1.25u`, `_1.5u`, `_1.75u`.
- 3 stabilizer footprints: `STAB_MX_P_2u`, `_2.25u`, `_6.25u`.
- 1 symbol library: `marbastlib-mx.kicad_sym`.
- The licence file (CERN Open Hardware Licence v2, Permissive).

They are linked through the project's own `sym-lib-table` and `fp-lib-table` under the nickname `PCM_marbastlib-mx`, the same nickname KiCad's Plugin Manager would use. So the project also works on a PC that has marbastlib installed. The 3D model paths inside those footprints point at `${KICAD8_3RD_PARTY}`, so switches show no 3D model; this does not affect manufacturing.

### On the build machine (Linux, not the Windows PC)

| Tool | Used for |
| --- | --- |
| Python 3 + numpy, scipy, matplotlib | Layout parsing, matrix assignment, schematic generation, the router, previews |
| KiCad 7.0.11 `kicad-cli` | Loading the generated schematic, netlist export for checks, PDF export, footprint/symbol SVG previews (it cannot run ERC; KiCad 10 did that) |
| gerbv | Rendering the final Gerber files as an independent check |
| QMK firmware (shallow clone) | `qmk lint` on the keyboard definition |
| marbastlib (git clone) | Reading footprint geometry; source of the copied files |

### Design rules

| Rule | Value | Source |
| --- | --- | --- |
| Track width | 0.25 mm (all tracks) | Router setting; KiCad's default netclass minimum is 0.2 mm |
| Copper clearance | 0.2 mm | KiCad default netclass |
| Via | 0.6 mm pad, 0.3 mm drill | KiCad default netclass |
| Hole-to-hole / hole clearance | 0.25 mm | KiCad default; added to the router after the first DRC (section 10) |
| Copper to board edge | 0.5 mm | KiCad default |

All of these are within JLCPCB's standard 2-layer capabilities.

## 5. Symbols and footprints

We created one part ourselves, the RP2040-Zero (symbol + footprint); every other part comes from marbastlib or KiCad's built-in libraries.

| Ref | Qty | Symbol | Footprint | Side on PCB |
| --- | --- | --- | --- | --- |
| SW1–SW83 | 83 | `PCM_marbastlib-mx:MX_SW_HS_CPG151101S11` | `PCM_marbastlib-mx:SW_MX_HS_CPG151101S11_1u` / `_1.25u` / `_1.5u` / `_1.75u` | Bottom (flipped) |
| D1–D83 | 83 | `Device:D`, value 1N4148W | `Diode_SMD:D_SOD-123` | Bottom (flipped) |
| ST29, ST58, ST60, ST77 | 4 | `PCM_marbastlib-mx:MX_stab` (no pins) | `PCM_marbastlib-mx:STAB_MX_P_2u` / `_2.25u` / `_2.25u` / `_6.25u` | Top |
| U1 | 1 | **`keyboard83:RP2040-Zero`** (ours) | **`keyboard83:RP2040-Zero_Castellated`** (ours) | Bottom (flipped) |
| #PWR01, #FLG01 | 2 | `power:GND`, `power:PWR_FLAG` | none (schematic only) | — |
| H1–H8 | 8 | none (board-only) | Made by `step9_holes.py`: one 2.2 mm non-plated hole + 2.5 mm courtyard circle | Both |

### Our RP2040-Zero symbol (`kicad\libs\keyboard83.kicad_sym`)

- Body 20.32 × 38.1 mm, 23 pins, 2.54 mm pin length, reference `U`.
- Left side, top to bottom: GP0–GP13 (pads 23 → 10), all bidirectional. These become COL0–COL13.
- Right side, top to bottom: GP14, GP15, GP26, GP27, GP28, GP29 (pads 9 → 4), bidirectional; these become ROW0–ROW5. Below them: 5V (pad 1, power output), 3V3 (pad 3, power output), GND (pad 2, power input).
- The Footprint field is pre-filled with `keyboard83:RP2040-Zero_Castellated`; the datasheet field links the Waveshare wiki.

### Our RP2040-Zero footprint (`kicad\libs\keyboard83.pretty\RP2040-Zero_Castellated.kicad_mod`)

It was made by `gen_parts.py` and is meant to be placed on B.Cu, the bottom. The module is soldered flat by its castellated edge pads.

- **Where the geometry came from:** Waveshare publishes no footprint or dimension numbers on its wiki. marbastlib's experimental `RP2040-Matrix_AC` footprint is for Waveshare's RP2040-Matrix, which retailers list at the same 23.5 × 18 mm with the same 20-GPIO edge pinout. We copied its pad positions and sizes exactly.
- **What we changed from the Matrix footprint:**
  - Pad numbers follow the Zero's pinout (1 = 5V, anticlockwise from USB).
  - We dropped its PCB cut-out (an Edge.Cuts hole under the module).
  - We added a keep-out zone under the module.
  - The symbol has the right pin types (the Matrix symbol marks P4 and P6 as power outputs).
- **Pads:** 23 SMD roundrect pads, 3.5 × 1.8 mm, corner ratio 0.25, on F.Cu + F.Mask. There is no paste layer because the module is hand-soldered.
- **Outline:** F.Fab board outline 18 × 23.5 mm (±9, ±11.75) with a USB-C box at the top.
- **Silkscreen:** a top edge line, two bottom corner lines, "USB" and a pin-1 "1".
- **Courtyard:** x ±10.95, y −13.0 to +13.45.
- **Keep-out zone** "RP2040-Zero underside": x ±6.9, y −11.5 to +9.45 on F.Cu (becomes B.Cu when flipped). No tracks, vias or copper pour are allowed there, so nothing touches the module's bare test pads underneath.

| Pad | Signal | x (mm) | y (mm) | Pad rotation |
| --- | --- | --- | --- | --- |
| 1 | 5V | −8.92 | −10.16 | 0° |
| 2 | GND | −8.92 | −7.62 | 0° |
| 3 | 3V3 | −8.92 | −5.08 | 0° |
| 4 | GP29 | −8.92 | −2.54 | 0° |
| 5 | GP28 | −8.92 | 0 | 0° |
| 6 | GP27 | −8.92 | 2.54 | 0° |
| 7 | GP26 | −8.92 | 5.08 | 0° |
| 8 | GP15 | −8.92 | 7.62 | 0° |
| 9 | GP14 | −8.92 | 10.16 | 0° |
| 10 | GP13 | −5.08 | 11.46 | 270° |
| 11 | GP12 | −2.54 | 11.46 | 270° |
| 12 | GP11 | 0 | 11.46 | 270° |
| 13 | GP10 | 2.54 | 11.46 | 270° |
| 14 | GP9 | 5.08 | 11.46 | 270° |
| 15 | GP8 | 8.92 | 10.16 | 180° |
| 16 | GP7 | 8.92 | 7.62 | 180° |
| 17 | GP6 | 8.92 | 5.08 | 180° |
| 18 | GP5 | 8.92 | 2.54 | 180° |
| 19 | GP4 | 8.92 | 0 | 180° |
| 20 | GP3 | 8.92 | −2.54 | 180° |
| 21 | GP2 | 8.92 | −5.08 | 180° |
| 22 | GP1 | 8.92 | −7.62 | 180° |
| 23 | GP0 | 8.92 | −10.16 | 180° |

These coordinates are in the footprint's own frame (the module's top view, USB at −y). Flipping it onto the bottom mirrors x, so on the finished PCB, seen from the top, GP0 is at the top left and 5V at the top right.

### marbastlib hotswap footprint, and why it goes on the bottom

The socket pads in `SW_MX_HS_CPG151101S11_*` are drawn on F.Cu, and its switch pins are mirrored. We compared it with perigoso's `SW_Hotswap_Kailh_MX_1.00u`, which is drawn for normal top placement:

| Feature | perigoso (top placement) | marbastlib as drawn | marbastlib after flip to bottom (as placed) |
| --- | --- | --- | --- |
| Switch pin 1 | (−3.81, −2.54) | (3.81, −2.54) | (−3.81, −2.54) |
| Switch pin 2 | (2.54, −5.08) | (−2.54, −5.08) | (2.54, −5.08) |
| Socket pads on | B.Cu | F.Cu | B.Cu |

So marbastlib's footprint is meant to be flipped. After flipping, its pins land exactly at the standard MX positions, with the sockets on the bottom.

Pads of one switch footprint as placed (offsets from the switch centre, mm):

| Pad | Type | Offset (x, y) | Size | Net |
| --- | --- | --- | --- | --- |
| centre hole | non-plated | (0, 0) | 3.9878 mm | — |
| 2 × pegs | non-plated | (±5.08, 0) | 1.75 mm | — (5-pin switch legs) |
| 1 | plated pin | (−3.81, −2.54) | 3.3 mm pad, 3.0 mm drill | COLn |
| 1 | socket SMD | (−5.635, −2.54) rect + (−7.36, −2.54) roundrect | 1.65 × 2.5 + 2.55 × 2.5 | COLn |
| 2 | plated pin | (2.54, −5.08) | 3.3 mm pad, 3.0 mm drill | Net-(Dn-A) |
| 2 | socket SMD | (4.34, −5.08) rect + (6.09, −5.08) roundrect | 1.65 × 2.5 + 2.55 × 2.5 | Net-(Dn-A) |

### Stabilizers (`STAB_MX_P_*`, top side)

Each stabilizer footprint is centred on its switch. It has 2 plated holes (4.0 mm pad, 3.048 mm drill) at (±d, −6.985) and 2 non-plated 3.9878 mm holes at (±d, +8.255). Here d = 11.90625 mm for 2u and 2.25u, and 50.00625 mm for 6.25u (Space). The plate DXF's stab slots sit at ±11.90 and ±50.0 mm, so they match. They are symmetric left-right, so flipping would not change them; we left them on top. **Use screw-in PCB-mount stabilizers.**

### Diode (`Diode_SMD:D_SOD-123`)

The diode has 2 pads, 0.9 × 1.2 mm, 3.3 mm apart (pad centres 1.65 mm either side of the diode centre). Pad 1 is the cathode (ROW) and pad 2 the anode (to the switch). It is placed on the bottom, rotated vertical, anode toward the socket: on D1 the anode is at (66.725, 70.375) and the cathode at (66.725, 73.675).

## 6. Step-by-step log: steps 1–12

Steps 1–5 were built by scripts on a Linux build machine and copied to the PC. Steps 6–12 were done inside KiCad 10 on Vivek's PC. Every action is listed in order, including the ones that had to be redone.

### Steps 1–5: schematic (built by scripts, checked, copied to the PC)

1. **Step 1, setup and layout check.**
   1. `parse.py` read `keyboard-layout.json` into 83 keys (label, x, y, width in u).
   2. `checkdxf.py` read the plate DXF: outline 314.325 × 123.825 mm and 83 switch cutouts of 14.0 mm (15.6 mm with notches). Stab cutouts are 32.2 mm (2u/2.25u) and 108.4 mm (6.25u).
   3. All 83 cutouts sit on the layout's key centres within 0.001 mm. The plate is exactly 16.5u × 6.5u. Stab cutouts sit 0.37 mm off-centre, which is normal for MX stabs.
2. **Step 2, key units.**
   1. `gen_sch.py` wrote a schematic with SW1–SW83 and D1–D83, numbered in layout-file order.
   2. Switch footprints follow key width: 1u, 1.25u, 1.5u, 1.75u; 2u and wider use 1u. Each diode is `Device:D`, 1N4148W, `D_SOD-123`.
   3. Checked with `kicad-cli` netlist export: 83/83 switch→diode connections.
3. **Step 3, matrix wiring.**
   1. A 6 × 15 matrix needs 21 pins but the RP2040-Zero has 20 edge GPIO. Vivek chose option 1: 6 × 14 with F7, 3 and I folded into ROW5.
   2. `assign3.py` picked the columns with an optimal assignment (scipy `linear_sum_assignment`), keeping each column's keys as close to vertical as possible.
   3. `gen_sch3.py` added, per key, a short wire up from switch pin 1 to a `COLn` label (90°) and a wire down from the diode cathode to a `ROWn` label (270°).
   4. Verified: 20 matrix nets, every key in the right row and column, 0 errors.
   5. Wrote the QMK files (`keyboard.json`, `keymap.json`, `readme.md`); `qmk lint` passed.
4. **Step 4, stabilizers.**
   1. `gen_sch4.py` added ST29 (Backspace, 2u), ST58 (Enter, 2.25u), ST60 (left Shift, 2.25u) and ST77 (Space, 6.25u), each numbered like its switch.
   2. The `MX_stab` symbol was converted to KiCad 7 syntax (`stabsym.txt`).
   3. Checked: the footprint hole spacing (±11.90625 / ±50.00625 mm) matches the plate slots (±11.90 / ±50.0). Total: 170 parts.
5. **Project folder.** Vivek's `Documents` already had a `KiCad` folder, so the project went into `Documents\KiCad\keyboard83`. Access was asked for that folder only. All files were copied in with tidy names.
6. **Step 5, RP2040-Zero.**
   1. Found that Vivek's KiCad had no marbastlib (only perigoso's library). Asked; he chose to copy the needed files into the project.
   2. `gen_parts.py` made our RP2040-Zero symbol and footprint (section 5), previewed as SVG/PNG and loaded cleanly in `kicad-cli`.
   3. `gen_sch5.py` placed U1 at (190.5, 254) mm on the A3 sheet. It added a wire and `COLk` label on each left pin and a wire and `ROWk` label on each right pin. GND got a wire to `power:GND` + `power:PWR_FLAG`, and 5V and 3V3 got no-connect flags. A 5-line note sits at the left.
   4. Wrote `sym-lib-table` and `fp-lib-table` pointing to `${KIPRJMOD}/libs/...`.
   5. Netlist check: all 23 U1 pins on the right nets, 106 nets in total, 0 errors.
   6. Before overwriting anything on the PC, checked the file times to confirm Vivek had not edited them; then copied.

### Step 6: ERC (in KiCad on the PC)

1. Opened KiCad 10.0. It opened the last project (`hackpad_pcb`).
2. Double-clicked the title bar to maximise the window.
3. Pressed **Ctrl+O** (Open Existing Project), clicked the File name box, typed `C:\Users\sharm\Documents\KiCad\keyboard83\kicad\keyboard83.kicad_pro`, pressed **Enter**.
4. Clicked **Schematic Editor**. The first click, on the text, did nothing; clicking the icon opened it.
5. A yellow banner said the file was made by an older KiCad. Double-clicked the title bar to maximise, pressed **Ctrl+S** (it did not take effect), then used **File → Save**. The banner went away and the file was saved in KiCad 10 format.
6. **Inspect → Electrical Rules Checker**. In the dialog, the "Errors" filter was unticked by default, so ticked **Show: All**, then **Run ERC**.
7. Result: 0 errors, 83 warnings, all "Symbol MX\_SW\_HS\_CPG151101S11 doesn't match copy in library PCM\_marbastlib-mx".
8. Checked the library symbol against the copy in the schematic: identical pins, (−2.54, 2.54) and (2.54, −2.54). Only the description text differed ("45 deg" vs "45°").
9. Clicked **Close**, then **Tools → Update Symbols from Library…**.
10. The dialog's defaults would have reset the Footprint, Datasheet, Description and Key fields and their text. That would put every switch on the 1u footprint and wipe the key labels. Changed it:
    1. Selected **Update symbols matching library identifier** and typed `PCM_marbastlib-mx:MX_SW_HS_CPG151101S11`. The first attempt appended to the old text, so it was redone with Ctrl+A first.
    2. Clicked **Select None** under Update/Reset Fields.
    3. Unticked **Update/reset field text**.
    4. Left only "Update symbol shape and pins" (always on).
11. Clicked **Update**. The log listed all 83 switches updated, 0 errors, 0 warnings. Clicked **Close**, pressed **Esc**.
12. **File → Save**, then **Inspect → Electrical Rules Checker → Run ERC**. Result: **0 errors, 0 warnings**.
13. Opened the **Ignored Tests (4)** tab. These are KiCad's defaults and none affect this board: global label used once, four connection points joined, SPICE model issue, footprint doesn't match footprint filters.

### Step 7: create the PCB

1. Closed the ERC dialog. **Tools → Switch to PCB Editor**.
2. KiCad asked "PCB …keyboard83.kicad\_pcb does not exist. Do you wish to create it?". Clicked **Yes**; an empty PCB opened.
3. Clicked the canvas and pressed **F8** (Update PCB from Schematic). Defaults kept: "Replace footprints with those specified by symbols" and "Update footprint fields from symbols" on.
4. The change list ended with "Add U1 (footprint 'keyboard83:RP2040-Zero\_Castellated')" and "Total warnings: 0, errors: 0". Clicked **Update PCB**.
5. 171 footprints came in. Clicked **Close**; the footprints were stuck to the mouse, so moved the mouse and clicked to drop them, then pressed **Esc**.
6. Pressed **Ctrl+S**. Status bar: 106 nets, 249 unrouted.

### Step 8: placement

1. Wrote `place_keys.py` and copied it to `kicad\tools`.
2. **Tools → Scripting Console** opened the KiPython window. Double-clicked its title to maximise.
3. Clicked the `>>>` prompt and typed `exec(open(r"C:\Users\sharm\Documents\KiCad\keyboard83\kicad\tools\place_keys.py").read())`, then pressed **Enter**.
4. Output: `placed SW=83 D=83 ST=4 U1=ok board 314.325 x 148.825 mm`. Also `page size not changed: 'SwigPyObject' object has no attribute 'SetType'`; the page was set by hand later.
5. Checked SW1's pads from the console. Pin 1 was at (+3.81, +2.54) instead of (−3.81, −2.54), so the switches were rotated 180°.
6. Listed the flip options (`FLIP_DIRECTION_LEFT_RIGHT`, `FLIP_DIRECTION_TOP_BOTTOM`) and read `Flip()`'s signature. Cause: KiCad stores a left-right flip as "mirror top-bottom + 180°", and the script then set the rotation back to 0°.
7. Fixed the script: back-side parts get +180°, diodes are checked anode-up, and a self-check was added. Copied it over and re-ran the same `exec(...)` line.
8. Output: `switch pin check: OK | U1 orientation: OK (USB to back edge)` and `placed SW=83 D=83 ST=4 U1=ok`.
9. Closed the console, clicked the canvas, pressed **Home** (zoom to fit). Checked the layout visually: F-row, 5 rows, right column, arrows, 4 stabs, U1 in the back strip.
10. Pressed **Esc** (a label had been selected by the click, not moved), then **Ctrl+S**.
11. **Inspect → Design Rules Checker**. Ticked **Test for parity between PCB and schematic** and **Show: All**, then **Run DRC**.
12. Result: schematic parity 0; 249 unconnected (expected, nothing routed); 5 warnings, "Silkscreen clipped by board edge" on D15, D30, D45, D59 and D72. Those are the diode labels of the right-hand column. No overlap or clearance errors.

### Step 9: screw holes, USB position, labels

1. Searched the whole board for M2 hole spots with ≥ 3 mm free radius (away from switches, sockets, diodes, stabs, U1 and edges). Picked 8 (section 11).
2. Wrote `step9_holes.py`. Closed DRC, **Tools → Scripting Console**, ran `exec(open(r"…\step9_holes.py").read())`.
3. Output: `holes=8 diode labels moved=83` and the hole positions measured from the board corner.
4. Closed the console, **Ctrl+S**, **Inspect → Design Rules Checker → Run DRC**. Result: **0 violations, 0 warnings, 0 parity**, 249 unconnected, 960 pads.

### Steps 10–11: routing and checks

1. Asked how to route (scripted, Freerouting, or stop for today). Vivek chose **scripted routing**, with no download.
2. Wrote `dump_board.py` and ran it in the console. Output: `wrote …board_dump.json 960 pads {'track': 0.2, 'clearance': 0.2, 'via': 0.6, 'via_drill': 0.3}`. The first typed command was lost because the click landed on old output text; re-clicked on the prompt line and pressed Ctrl+End first.
3. Copying `board_dump.json` off the PC was refused (KiCad had written it as a hard-linked file). Made a plain copy, `board_dump_copy.json`, and transferred that.
4. **Router run 1** (on the build machine, 105 s): 554 segments, 119 vias, 0 failures. Rendered a preview and checked it.
5. Wrote `step10_tracks.py` + `routes.json`, copied them over, ran `exec(open(r"…\step10_tracks.py").read())`. Output: `tracks 554 vias 119 missing nets set()`.
6. Closed the console, **Ctrl+S**, DRC. Result: **0 unconnected**, but 1 error ("Items not allowed (keepout area 'RP2040-Zero underside' of U1)", a COL7 via) and 138 "drilled hole too close to other hole" warnings.
7. Clicked **Save…** in the DRC dialog and saved `DRC.rpt` in the `kicad` folder. Counted it: exactly 138 `hole_to_hole` + 1 `items_not_allowed`.
8. **Router fix 1:** vias keep 0.25 mm from every drill hole of any net, no via inside an SMD pad, and the U1 keep-out is sized for a full via. Run 2: COL7 could not reach U1.
9. Rendered a zoom of U1. COL6's route ran down beside the module and boxed in COL7's pad.
10. **Router fix 2:** reserve a straight exit stub out of every U1 pad before anything else is routed. Run 3: COL11 and COL12 failed (their bottom-row stubs ended in a crowded spot by F7).
11. **Router fix 3:** stubs only on the side pads; bottom-row pads route straight from the pad. Run 4: **576 segments, 119 vias, 0 failures**. Checked the U1 zoom again.
12. Copied the new `routes.json` over. **Tools → Scripting Console**, ran `step10_tracks.py` again (it deletes the old tracks first). Output: `tracks 576 vias 119 missing nets set()`.
13. Closed the console, **Ctrl+S**, **Inspect → Design Rules Checker → Run DRC**. Result: **Violations 0, Unconnected 0, Schematic Parity 0, Errors 0, Warnings 0**. Status bar: Unrouted 0, 576 track segments, 119 vias.
14. No ground pour: the board has a single GND pin, so a pour would only make floating islands.

### Step 12: manufacturing files

1. **File → Page Settings…**: Size **A3 297 × 420 mm**, Revision `v1`, Title `keyboard83 - 83-key wired keyboard (RP2040-Zero)`. The first click landed beside the fields, so it was redone. Clicked **OK**, then **Ctrl+S**.
2. **File → Fabrication Outputs → Gerbers (.gbr)…** opened the Plot dialog:
   1. Output directory: typed `gerbers/`.
   2. Layers (ticked by default, kept): F.Cu, B.Cu, F.Paste, B.Paste, F.Silkscreen, B.Silkscreen, F.Mask, B.Mask, Edge.Cuts.
   3. Ticked **Use Protel filename extensions**.
   4. Ticked **Subtract soldermask from silkscreen**.
   5. Unticked **Use extended X2 format**.
   6. Kept: Generate Gerber job file, Include netlist attributes, Check zone fills before plotting, coordinate format 4.6 mm.
3. Clicked **Plot**. Output: "Done.", 0 errors, 0 warnings.
4. Clicked **Generate Drill Files…**. Settings kept: output folder `gerbers/`, Excellon, origin Absolute, units Millimeters, zeros Decimal format, PTH and NPTH in separate files, no map. Clicked **Generate**: `keyboard83-PTH.drl` and `keyboard83-NPTH.drl` were created.
5. Clicked **Close** (drill dialog), **Close** (Plot dialog), **Ctrl+S**.
6. Zipped the 12 files in `gerbers` into `kicad\keyboard83-gerbers-JLCPCB.zip` (93,597 bytes).
7. Rendered the actual Gerber files with gerbv (outside KiCad): copper, holes and outline line up on both layers.

### Clean-up

1. Saved `router.py`, `routing-preview.png` and the Gerber renders into the project; updated `README.md`.
2. Updated the docs. KiCad was left open with everything saved.

## 7. How the tracks were created

All 576 track segments and 119 vias came from our own router (`kicad\tools\router.py`). It reads KiCad's exact pad data, routes on a 0.2 mm grid on both copper layers, and writes `routes.json`. `step10_tracks.py` then adds those tracks to the PCB inside KiCad.

### The pipeline

1. **Export** (in KiCad): `dump_board.py` writes every pad's position, bounding box, size, drill, layers and net to `board_dump.json`, along with the outline and design rules.
2. **Route** (on a PC with Python + numpy): run `python3 router.py board_dump.json` to write `routes.json`. It takes about 100 seconds.
3. **Import** (in KiCad): `step10_tracks.py` deletes all existing tracks and vias, then adds every segment and via from `routes.json` with its net. It ends with `BuildConnectivity()` and a refresh.
4. **Check** (in KiCad): DRC with schematic parity.

### How the router works

1. **Grid.** The board (50–364.325 × 35–183.825 mm) is covered by a 0.2 mm grid on two layers, F (top) and B (bottom): 1,573 × 745 cells per layer.
2. **Two maps per layer.** A "track map" says where the centre of a 0.25 mm track may go; a "via map" says where the centre of a 0.6 mm via may go. Each cell holds FREE, a net's number (only that net may use it), HARD (nobody), or CONFLICT (nobody).
3. **What gets marked.**
   - Every pad: its shape grown by 0.2 mm clearance + half the track width + a 0.12 mm grid margin, owned by its net (no-net pads are HARD).
   - Every non-plated hole: grown by 0.25 mm hole clearance, HARD on both layers.
   - Every drill, plated or not: no via centre within drill radius + 0.25 + 0.15 mm (hole-to-hole rule).
   - Every SMD pad: no via inside it.
   - The board edge: 0.5 mm copper-to-edge.
   - The U1 keep-out under the module, on B only.
   - Each new track or via is marked as soon as it is placed, so later nets keep clear of it.
4. **Search.** A\* (shortest path with a distance estimate) with 8 directions: straight moves cost 1 cell, diagonals 1.414, a direction change adds 0.15 mm. A layer change is a via. Diagonal moves need both side cells free too, so corners keep their clearance.
5. **Layer preference.**
   - Rows prefer B: horizontal ×1.0, vertical ×1.6, diagonal ×1.3, anything on F ×2.5, via = 6 mm.
   - Columns prefer F: vertical ×1.0, horizontal ×1.6, diagonal ×1.3, anything on B ×2.5, via = 6 mm.
   - Controller links have no preference (×1.2 both layers), via = 4 mm.
6. **Growing each net.** Terminals are joined one at a time to the copper the net already has. Rows are joined left to right along each physical row; columns top to bottom; the controller link last.
7. **Simplifying.** Grid steps in the same direction merge into one straight segment, so a path becomes a few long segments and 45° jogs.

### Order of routing

1. **Diode links (structured, no search).** For each key: one straight bottom-layer track from the diode anode (switch centre + (7.2, 0.85)) up to the middle of socket pad 2 (+ (7.2, −5.08)). Each is exactly 5.93 mm, 83 tracks.
2. **Exit stubs for U1.** For each side pad of U1 that carries a signal: a straight bottom-layer stub 3.28 mm outward (to x = U1 centre ± 12.2 mm). Placed first so nothing else can block a pad. Bottom-row pads get no stub.
3. **Rows ROW0–ROW5:** diode cathodes, left to right.
4. **Columns COL0–COL13:** switch pin-1 holes, top to bottom.
5. **Controller links:** COL0–COL13, then ROW0–ROW5, each from its stub end (or bottom pad) to the nearest copper of the same net.

### The four runs

| Run | Change | Segments | Vias | Failed | KiCad DRC |
| --- | --- | --- | --- | --- | --- |
| 1 | First version | 554 | 119 | none | 0 unconnected; 1 error (via in U1 keep-out) + 138 hole-to-hole warnings |
| 2 | Vias keep 0.25 mm from every drill; no via in SMD pads; keep-out sized for vias | 558 | 116 | COL7 → U1 | not run |
| 3 | Reserved exit stubs on every U1 pad | 557 | 112 | COL11, COL12 → U1 | not run |
| 4 | Stubs only on side pads; bottom pads route directly | 576 | 119 | none | 0 errors, 0 warnings, 0 unconnected |
| 5 (rev 2) | 3 mm copper keep-out around the 8 M2 holes; COL12/13/11 to U1 first | **709** | **113** | **none** | **0 violations, 0 unconnected** |

### Every net

The top layer carries mostly columns and the bottom mostly rows and diode links. Lengths are centreline lengths of the segments. These figures are for the final routing (revision 2, with the screw-hole keep-out). The exact coordinates of all 709 segments and 113 vias are in `kicad\tools\routes.json`: each segment is `[net, layer, x1, y1, x2, y2]`, each via `[net, x, y]`, in mm.

| Net | Connects | Top segments | Top length (mm) | Bottom segments | Bottom length (mm) | Vias |
| --- | --- | --- | --- | --- | --- | --- |
| COL0 | 6 switch pin-1s + U1 | 12 | 131.9 | 10 | 156.8 | 5 |
| COL1 | 6 switch pin-1s + U1 | 17 | 138.0 | 8 | 131.9 | 5 |
| COL2 | 6 switch pin-1s + U1 | 15 | 132.7 | 8 | 111.6 | 5 |
| COL3 | 6 switch pin-1s + U1 | 26 | 169.7 | 8 | 46.8 | 6 |
| COL4 | 5 switch pin-1s + U1 | 24 | 139.7 | 6 | 30.7 | 5 |
| COL5 | 6 switch pin-1s + U1 | 17 | 135.3 | 10 | 46.6 | 5 |
| COL6 | 6 switch pin-1s + U1 | 25 | 116.1 | 12 | 22.4 | 5 |
| COL7 | 6 switch pin-1s + U1 | 21 | 154.7 | 7 | 7.2 | 6 |
| COL8 | 6 switch pin-1s + U1 | 29 | 170.9 | 9 | 22.1 | 6 |
| COL9 | 6 switch pin-1s + U1 | 19 | 199.4 | 7 | 3.7 | 6 |
| COL10 | 6 switch pin-1s + U1 | 19 | 166.9 | 16 | 54.7 | 9 |
| COL11 | 6 switch pin-1s + U1 | 20 | 201.7 | 9 | 40.8 | 7 |
| COL12 | 6 switch pin-1s + U1 | 17 | 166.0 | 23 | 93.9 | 6 |
| COL13 | 6 switch pin-1s + U1 | 15 | 129.8 | 7 | 142.3 | 5 |
| ROW0 | 14 diode cathodes + U1 | 3 | 22.9 | 20 | 310.7 | 2 |
| ROW1 | 14 diode cathodes + U1 | 5 | 33.1 | 22 | 330.2 | 4 |
| ROW2 | 14 diode cathodes + U1 | 5 | 67.2 | 23 | 315.4 | 4 |
| ROW3 | 14 diode cathodes + U1 | 19 | 108.4 | 22 | 305.6 | 4 |
| ROW4 | 14 diode cathodes + U1 | 8 | 76.8 | 23 | 351.3 | 6 |
| ROW5 | 13 diode cathodes + U1 | 11 | 69.3 | 49 | 526.9 | 12 |
| Net-(D1-A) … Net-(D83-A) | 83 nets, socket pad 2 → diode anode | 0 | 0.0 | 83 | 492.2 | 0 |
| **Total** |  | **327** | **2,530.3** | **382** | **3,543.8** | **113** |

ROW5 is the longest and has the most vias because it collects the bottom row, the 3 arrows and the 3 folded keys (F7 in the F-row, 3 in the number row, I in the Q row). GND has no tracks: it is a single pad on U1. The two unused U1 pads (5V, 3V3) have no tracks.

### Pictures

`kicad\tools\routing-preview.png` shows the route on the pads (red = top, blue = bottom, white dots = vias). `docs\images\gerber-top.png` and `docs\images\gerber-bottom.png` are renders of the final Gerber files. In KiCad, press **Alt+3** (View → 3D Viewer) to look at the board; switch 3D models will be missing because of the `${KICAD8_3RD_PARTY}` path.

## 8. Every script

Ten scripts built this board: four run inside KiCad's scripting console, the router runs in normal Python, and five generators built the schematic and the RP2040-Zero part (plus three earlier schematic versions kept for the record). The files in `kicad\tools` are the master copies; the code below is copied from them.

### How to run a KiCad script

1. Open the project, then the PCB Editor.
2. **Tools → Scripting Console** (the KiPython window opens).
3. Click the `>>>` prompt (press Ctrl+End if the cursor is elsewhere) and type `exec(open(r"C:\Users\sharm\Documents\KiCad\keyboard83\kicad\tools\<script>.py").read())`.
4. Press **Enter**, read the printed result, close the console and press **Ctrl+S**.

On another PC, change the folder in that path. Every KiCad script is safe to run again: it replaces what it made last time.

| # | Script | Runs in | Step | What it does | Output |
| --- | --- | --- | --- | --- | --- |
| 1 | `tools\place_keys.py` | KiCad console | 8 | Places 83 SW, 83 D, 4 ST and U1; flips SW/D/U1 to the bottom; draws the outline; self-checks | `switch pin check: OK … placed SW=83 D=83 ST=4 U1=ok` |
| 2 | `tools\step9_holes.py` | KiCad console | 9 | Adds 8 M2 holes; moves 83 diode labels inside the board | `holes=8 diode labels moved=83` |
| 3 | `tools\dump_board.py` | KiCad console | 10 | Writes `board_dump.json` (pads, nets, outline, rules) | `wrote … 960 pads` |
| 4 | `tools\router.py` | Python 3 + numpy | 10 | Routes all nets, writes `routes.json` | `segments 576 vias 119 fails []` |
| 5 | `tools\step10_tracks.py` | KiCad console | 10–11 | Replaces all tracks/vias with `routes.json` | `tracks 576 vias 119 missing nets set()` |
| 6 | `tools\step11_hole_keepout.py` | KiCad console | rev 2 | Adds the 8 hole keep-outs, then replaces all tracks/vias with `routes.json` | 709 tracks, 113 vias; DRC clean |
| 6 | `generators\parse.py` | Python 3 | 1 | KLE JSON → `keys.json` | `83` + key list |
| 7 | `generators\checkdxf.py` | Python 3 | 1 | Checks plate cutouts against the layout | `keys matched 83 / 83` |
| 8 | `generators\assign3.py` | Python 3 + numpy + scipy | 3 | Picks the 6 × 14 matrix → `assigned.json` | the matrix grid + folded keys |
| 9 | `generators\gen_parts.py` | Python 3 | 5 | RP2040-Zero symbol + footprint | `23 pins 23 pads` |
| 10 | `generators\gen_sch5.py` | Python 3 | 2–5 | Writes the whole schematic (supersedes `gen_sch.py`, `gen_sch3.py`, `gen_sch4.py`) | `written 83` |
| — | `gen_sch.py`, `gen_sch3.py`, `gen_sch4.py` | Python 3 | 2, 3, 4 | Earlier versions kept for the record; each is `gen_sch5.py` minus the later steps | — |

### 8.1 `place_keys.py` (step 8)

This places every part at its exact layout position. The two lessons from the first run are built in: back-side parts need +180°, and every switch's pins are self-checked.

```python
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
```

### 8.2 `step9_holes.py` (step 9)

This adds 8 board-only M2 holes, each with a 2.5 mm courtyard circle on both sides so DRC checks their clearance. It also moves every diode label 3.9 mm below its diode at 0.8 mm text size.

```python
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
```

### 8.3 `dump_board.py` (step 10, export)

This exports every pad on the board for the router. It writes `tools\board_dump.json` next to the PCB file.

```python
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
```

The pad codes in that file follow KiCad 10:

- `attr`: 0 = plated through-hole, 1 = SMD, 3 = non-plated hole.
- `shape`: 0 = circle, 1 = rectangle, 4 = rounded rectangle.

### 8.4 `step10_tracks.py` (steps 10–11, import)

This deletes all existing tracks and vias, then adds every segment (0.25 mm) and via (0.6/0.3 mm) from `tools\routes.json`, each on its net.

```python
# keyboard83 - step 10: adds all routed tracks and vias (generated by the router). Safe to run again.
# Run in PCB Editor > Tools > Scripting Console:
#   exec(open(r"C:\\Users\\sharm\\Documents\\KiCad\\keyboard83\\kicad\\tools\\step10_tracks.py").read())
import pcbnew, json, os
from pcbnew import VECTOR2I, FromMM
b = pcbnew.GetBoard()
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
print("tracks", len(data["segs"]), "vias", len(data["vias"]), "missing nets", missing)
```

The doubled backslashes in that comment line are harmless; it is only a comment. Use the same single-backslash `exec(...)` line as for the other scripts.

### 8.5 `router.py` (step 10, the router)

This runs outside KiCad. It needs Python 3 and numpy: `pip install numpy`, then `python3 router.py board_dump.json` in the `tools` folder. It takes about 100 seconds and writes `routes.json` in the current folder. Section 7 explains how it works.

```python
"""keyboard83 router: structured + 2-layer A* maze router.
Input : board_dump.json (pads exported from KiCad)
Output: routes.json (segments + vias) and preview PNG
"""
import json, math, heapq, sys, time
import numpy as np

D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'board_dump.json'))
PADS = D['pads']
X0, Y0, X1, Y1 = 50.0, 35.0, 364.325, 183.825      # board outline (exact)
RES = 0.2                                          # grid (mm)
TW = 0.25                                          # track width
CLR = 0.2                                          # copper clearance
HCLR = 0.25                                        # hole clearance
EDGE = 0.5                                         # copper to edge
VIA_D, VIA_DR = 0.6, 0.3
M = 0.12                                           # grid-discretisation margin
NX = int(round((X1 - X0) / RES)) + 1
NY = int(round((Y1 - Y0) / RES)) + 1
LAYERS = ('F', 'B')

def gx(x): return int(round((x - X0) / RES))
def gy(y): return int(round((y - Y0) / RES))
def wx(i): return X0 + i * RES
def wy(j): return Y0 + j * RES

nets = sorted({p['net'] for p in PADS if p['net']})
NID = {n: i for i, n in enumerate(nets)}
FREE, HARD, CONFL = -1, -2, -3
# owner maps: T = where a track centre may go, V = where a via centre may go
T = {L: np.full((NY, NX), FREE, np.int32) for L in LAYERS}
V = {L: np.full((NY, NX), FREE, np.int32) for L in LAYERS}
JJ, II = np.mgrid[0:NY, 0:NX]
XX = X0 + II * RES; YY = Y0 + JJ * RES

def window(x0, y0, x1, y1, r):
    i0 = max(gx(x0 - r) - 1, 0); i1 = min(gx(x1 + r) + 2, NX)
    j0 = max(gy(y0 - r) - 1, 0); j1 = min(gy(y1 + r) + 2, NY)
    return slice(j0, j1), slice(i0, i1)

def mark(arr, sl, mask, owner):
    sub = arr[sl]
    if owner == HARD:
        sub[mask] = HARD; return
    cur = sub[mask]
    cur = np.where(cur == FREE, owner, np.where((cur == owner), owner, np.where(cur == HARD, HARD, CONFL)))
    sub[mask] = cur

def dist_rect(sl, x0, y0, x1, y1):
    X = XX[sl]; Y = YY[sl]
    dx = np.maximum(np.maximum(x0 - X, 0), X - x1)
    dy = np.maximum(np.maximum(y0 - Y, 0), Y - y1)
    return np.hypot(dx, dy)

def dist_seg(sl, ax, ay, bx, by):
    X = XX[sl]; Y = YY[sl]
    vx, vy = bx - ax, by - ay
    L2 = vx * vx + vy * vy
    t = np.zeros_like(X) if L2 == 0 else np.clip(((X - ax) * vx + (Y - ay) * vy) / L2, 0, 1)
    return np.hypot(X - (ax + t * vx), Y - (ay + t * vy))

def add_shape_rect(L, x0, y0, x1, y1, owner, extra_t=0.0, extra_v=0.0):
    rt = CLR + TW / 2 + M + extra_t; rv = CLR + VIA_D / 2 + M + extra_v
    sl = window(x0, y0, x1, y1, max(rt, rv))
    d = dist_rect(sl, x0, y0, x1, y1)
    mark(T[L], sl, d < rt, owner); mark(V[L], sl, d < rv, owner)

def add_shape_circle(L, cx, cy, r, owner, rt_base=CLR, rv_base=CLR):
    rt = r + rt_base + TW / 2 + M; rv = r + rv_base + VIA_D / 2 + M
    sl = window(cx, cy, cx, cy, max(rt, rv))
    d = np.hypot(XX[sl] - cx, YY[sl] - cy)
    mark(T[L], sl, d < rt, owner); mark(V[L], sl, d < rv, owner)

def add_segment(L, ax, ay, bx, by, owner, w=TW):
    rt = w / 2 + CLR + TW / 2 + M; rv = w / 2 + CLR + VIA_D / 2 + M
    sl = window(min(ax, bx), min(ay, by), max(ax, bx), max(ay, by), max(rt, rv))
    d = dist_seg(sl, ax, ay, bx, by)
    mark(T[L], sl, d < rt, owner); mark(V[L], sl, d < rv, owner)

def add_via(x, y, owner):
    for L in LAYERS:
        add_shape_circle(L, x, y, VIA_D / 2, owner)
    rr = VIA_DR + HCLR + M
    sl = window(x, y, x, y, rr)
    dd = np.hypot(XX[sl] - x, YY[sl] - y)
    for L in LAYERS:
        sub = V[L][sl]; sub[(dd < rr) & (dd > 1e-6)] = HARD

# ---------------- obstacles ----------------
# board edge
for L in LAYERS:
    for arr, r in ((T[L], EDGE + TW / 2 + M), (V[L], EDGE + VIA_D / 2 + M)):
        edge = (XX < X0 + r) | (XX > X1 - r) | (YY < Y0 + r) | (YY > Y1 - r)
        arr[edge] = HARD
PAD_BY_REF = {}
for p in PADS:
    PAD_BY_REF.setdefault(p['ref'], []).append(p)
    owner = NID[p['net']] if p['net'] else HARD
    x0, y0, x1, y1 = p['bbox']
    if p['attr'] == 3:       # NPTH hole (KiCad PAD_ATTRIB::NPTH = 3)
        r = max(p['drill'], p['w']) / 2
        for L in LAYERS:
            add_shape_circle(L, p['x'], p['y'], r, HARD, rt_base=HCLR, rv_base=HCLR)
        continue
    for L in p['layers']:
        if p['shape'] == 0 or (abs(p['w'] - p['h']) < 1e-6 and p['shape'] == 0):   # circle
            add_shape_circle(L, p['x'], p['y'], p['w'] / 2, owner)
        else:
            add_shape_rect(L, x0, y0, x1, y1, owner)
    if p['drill'] > 0:                        # any drill: via drill must keep hole-to-hole clearance (all nets)
        rr = p['drill'] / 2 + HCLR + VIA_DR / 2 + M
        sl = window(p['x'], p['y'], p['x'], p['y'], rr)
        dd = np.hypot(XX[sl] - p['x'], YY[sl] - p['y'])
        for L in LAYERS:
            sub = V[L][sl]; sub[dd < rr] = HARD
    if p['attr'] == 1:                        # no via inside SMD pads
        sl = window(x0, y0, x1, y1, VIA_D / 2 + M)
        dd = dist_rect(sl, x0, y0, x1, y1)
        for L in LAYERS:
            sub = V[L][sl]; sub[dd < VIA_D / 2 + M] = HARD
# U1 keep-out on B (rule area in footprint): no tracks/vias
u1 = PAD_BY_REF['U1']
ux = (min(p['x'] for p in u1) + max(p['x'] for p in u1)) / 2
uy = min(p['y'] for p in u1) + 10.16            # pad 23/1 row is at -10.16
for arr, rr in ((T['B'], TW / 2 + M), (V['B'], VIA_D / 2 + M)):
    sl = window(ux - 6.9, uy - 11.5, ux + 6.9, uy + 9.45, 1.0)
    d = dist_rect(sl, ux - 6.9, uy - 11.5, ux + 6.9, uy + 9.45)
    sub = arr[sl]; sub[d < rr] = HARD
# vias also may not sit under the module on F? (allowed: module is on B only)

SEGS = []   # (net, layer, x1,y1,x2,y2)
VIAS = []   # (net, x, y)

def commit_path(net, pts):
    """pts: list of (layer, x, y) in world coords, consecutive; layer change = via"""
    n = NID[net]
    for (La, ax, ay), (Lb, bx, by) in zip(pts, pts[1:]):
        if La != Lb:
            VIAS.append((net, ax, ay)); add_via(ax, ay, n)
        elif (ax, ay) != (bx, by):
            SEGS.append((net, La, ax, ay, bx, by)); add_segment(La, ax, ay, bx, by, n)

# ---------------- A1: diode anode -> socket pad (structured, B.Cu) ----------------
def pads_of(ref, num=None):
    return [p for p in PAD_BY_REF[ref] if num is None or p['num'] == num]

keys = sorted([r for r in PAD_BY_REF if r.startswith('SW')], key=lambda r: int(r[2:]))
for sw in keys:
    n = sw[2:]
    an = pads_of('D' + n, '2')[0]; ca = pads_of('D' + n, '1')[0]
    # socket pad with same net as anode, largest B pad
    sp = [p for p in PAD_BY_REF[sw] if p['net'] == an['net'] and p['layers'] == ['B']]
    sp = max(sp, key=lambda p: p['w'] * p['h'])
    x = an['x']
    commit_path(an['net'], [('B', x, an['y']), ('B', x, sp['y'])])

# ---------------- U1 escape stubs (reserved before anything else is routed) ----------------
STUB_END = {}
for p in PAD_BY_REF['U1']:
    if not p['net'].startswith('/'): continue
    px, py = p['x'], p['y']
    if abs(py - (uy + 11.46)) < 0.3:   continue                         # bottom row: routed straight from the pad
    if px < ux:                      ex, ey = ux - 12.2, py          # left column -> left
    else:                              ex, ey = ux + 12.2, py          # right column -> right
    commit_path(p['net'], [('B', px, py), ('B', ex, ey)])
    STUB_END[p['net']] = (gx(ex), gy(ey))

# ---------------- maze router ----------------
DIRS = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
        (1, 1, 1.4142), (1, -1, 1.4142), (-1, 1, 1.4142), (-1, -1, 1.4142)]

def route(net, src_cells, dst_cells, pref, via_cost=6.0, max_exp=2_500_000):
    """src/dst: sets of (L, i, j). pref: dict layer-> (cost_h, cost_v, cost_d) multipliers."""
    n = NID[net]
    okT = {L: ((T[L] == FREE) | (T[L] == n)) for L in LAYERS}
    okV = {L: ((V[L] == FREE) | (V[L] == n)) for L in LAYERS}
    okVia = okV['F'] & okV['B']
    dst = set(dst_cells)
    tx = np.mean([c[1] for c in dst]); ty = np.mean([c[2] for c in dst])
    def h(i, j):
        return min(math.hypot(i - c[1], j - c[2]) for c in dst) * 0.95 if len(dst) < 40 else math.hypot(i - tx, j - ty) * 0.5
    g = {}; prev = {}; pq = []
    for c in src_cells:
        g[c] = 0.0; heapq.heappush(pq, (h(c[1], c[2]), 0.0, c))
    exp = 0
    while pq:
        f, gc, c = heapq.heappop(pq)
        if gc > g.get(c, 1e18): continue
        if c in dst:
            path = [c]
            while path[-1] in prev: path.append(prev[path[-1]])
            return path[::-1]
        exp += 1
        if exp > max_exp: return None
        L, i, j = c
        ch, cv, cd = pref[L]
        for di, dj, base in DIRS:
            ni, nj = i + di, j + dj
            if not (0 <= ni < NX and 0 <= nj < NY): continue
            if not okT[L][nj, ni]: continue
            if di and dj:
                # diagonal: both orthogonal neighbours must be free too (keeps clearance on the corner)
                if not (okT[L][j, ni] and okT[L][nj, i]): continue
                step = base * cd
            elif di: step = base * ch
            else: step = base * cv
            nc = (L, ni, nj); ng = gc + step * RES
            # discourage turning: small penalty when direction changes
            if c in prev:
                pL, pi, pj = prev[c]
                if pL == L and (i - pi, j - pj) != (di, dj): ng += 0.15
            if ng < g.get(nc, 1e18):
                g[nc] = ng; prev[nc] = c; heapq.heappush(pq, (ng + h(ni, nj) * RES, ng, nc))
        if okVia[j, i]:
            oL = 'B' if L == 'F' else 'F'
            nc = (oL, i, j); ng = gc + via_cost
            if ng < g.get(nc, 1e18):
                g[nc] = ng; prev[nc] = c; heapq.heappush(pq, (ng + h(i, j) * RES, ng, nc))
    return None

def cells_of_pad(p, net):
    n = NID[net]; out = set()
    x0, y0, x1, y1 = p['bbox']
    for L in p['layers']:
        for j in range(gy(y0), gy(y1) + 1):
            for i in range(gx(x0), gx(x1) + 1):
                x, y = wx(i), wy(j)
                inside = (x0 + 0.05 <= x <= x1 - 0.05 and y0 + 0.05 <= y <= y1 - 0.05)
                if p['shape'] == 0: inside = math.hypot(x - p['x'], y - p['y']) <= p['w'] / 2 - 0.1
                if inside and T[L][j, i] in (FREE, n):
                    out.add((L, i, j))
    if not out:     # fall back to centre cell
        for L in p['layers']:
            out.add((L, gx(p['x']), gy(p['y'])))
    return out

def path_to_pts(path):
    pts = [(L, wx(i), wy(j)) for L, i, j in path]
    # simplify collinear runs
    out = [pts[0]]
    for k in range(1, len(pts) - 1):
        a, b_, c = out[-1], pts[k], pts[k + 1]
        if a[0] == b_[0] == c[0]:
            d1 = (round((b_[1] - a[1]) / RES), round((b_[2] - a[2]) / RES))
            d2 = (round((c[1] - b_[1]) / RES), round((c[2] - b_[2]) / RES))
            g1 = math.gcd(abs(d1[0]), abs(d1[1])) or 1; g2 = math.gcd(abs(d2[0]), abs(d2[1])) or 1
            if (d1[0] // g1, d1[1] // g1) == (d2[0] // g2, d2[1] // g2):
                continue
        out.append(b_)
    out.append(pts[-1])
    return out

TREE = {}   # net -> set of cells on its copper (for multi-terminal growth)
def tree_add(net, path=None, cells=None):
    s = TREE.setdefault(net, set())
    if cells: s |= set(cells)
    if path:
        for c in path: s.add(c)

FAIL = []
def connect(net, pad, pref, via_cost=6.0, label=''):
    src = cells_of_pad(pad, net)
    if net not in TREE or not TREE[net]:
        tree_add(net, cells=src); return True
    if src & TREE[net]:
        tree_add(net, cells=src); return True
    path = route(net, src, TREE[net], pref, via_cost)
    if path is None:
        FAIL.append((net, label)); print('FAIL', net, label, flush=True); return False
    pts = path_to_pts(path)
    commit_path(net, pts)
    tree_add(net, path=path, cells=src)
    return True

ROWP = {'B': (1.0, 1.6, 1.3), 'F': (2.5, 2.5, 2.5)}
COLP = {'F': (1.6, 1.0, 1.3), 'B': (2.5, 2.5, 2.5)}

t0 = time.time()
# rows: cathodes, left to right per row
for r in range(6):
    net = f'/ROW{r}'
    cath = [p for p in PADS if p['net'] == net and p['ref'].startswith('D')]
    cath.sort(key=lambda p: (round(p['y'] / 5), p['x']))
    # grow from the leftmost key of the most populated physical row
    for p in cath:
        connect(net, p, ROWP, 6.0, p['ref'])
    print('row', r, 'done', round(time.time() - t0, 1), 's', flush=True)
# columns: switch pin-1 THT pads, top to bottom
for c in range(14):
    net = f'/COL{c}'
    pins = [p for p in PADS if p['net'] == net and p['ref'].startswith('SW') and p['drill'] > 0]
    pins.sort(key=lambda p: p['y'])
    for p in pins:
        connect(net, p, COLP, 6.0, p['ref'])
    print('col', c, 'done', round(time.time() - t0, 1), 's', flush=True)
# controller links
U1P = {p['net']: p for p in PAD_BY_REF['U1'] if p['net'].startswith('/')}
FAN = {'F': (1.2, 1.2, 1.3), 'B': (1.2, 1.2, 1.3)}
order = sorted(U1P, key=lambda n: (0 if 'COL' in n else 1, int(''.join(ch for ch in n if ch.isdigit()))))
for net in order:
    if net in STUB_END:
        i, j = STUB_END[net]; src = {('B', i, j)}
    else:
        src = cells_of_pad(U1P[net], net)
    path = route(net, src, TREE[net], FAN, 4.0)
    if path is None:
        FAIL.append((net, 'U1')); print('FAIL', net, 'U1')
    else:
        commit_path(net, path_to_pts(path)); tree_add(net, path=path)
    print('U1', net, round(time.time() - t0, 1), 's', flush=True)

json.dump({'segs': SEGS, 'vias': VIAS, 'fail': FAIL, 'track': TW}, open('routes.json', 'w'))
print('segments', len(SEGS), 'vias', len(VIAS), 'fails', FAIL)
```

The router's own `routes.json` carries full-precision coordinates. The copy in `tools\routes.json` that KiCad reads has the same data rounded to 0.0001 mm.

### 8.6 Generators (steps 1–5, run on the build machine)

These ran in Python 3 on a Linux machine, not in KiCad, and are saved in `kicad\tools\generators` with a README. They expect their input files in the current folder.

#### `parse.py`: layout → keys

This reads the KLE file (copy `layout\keyboard-layout.json` to `layout.json` first) and writes `keys.json`.

```python
import json
kle=json.load(open('layout.json'))
keys=[];y=0.0
for row in kle:
    x=0.0;w=1;h=1
    for it in row:
        if isinstance(it,dict):
            x+=it.get('x',0); y+=it.get('y',0); w=it.get('w',w); h=it.get('h',h)
        else:
            lab=it.split('\n')[-1] if '\n' in it else it
            if it.startswith('Delete'): lab='Del'
            keys.append(dict(lab=lab or 'Space',x=x,y=y,w=w))
            x+=w; w=1;h=1
    y+=1
json.dump(keys,open('keys.json','w'))
print(len(keys))
for k in keys: print(k)
```

#### `checkdxf.py`: plate check

This reads the plate DXF (copy `plate\switch-plate.dxf` to `plate.dxf`), joins its lines into closed shapes, and matches every key centre to a cutout.

```python
import json,re
L=open('plate.dxf').read().split('\n')
segs=[]
i=0
while i<len(L):
    if L[i].strip()=='LINE':
        d={}
        j=i+1
        while j<len(L) and L[j].strip()!='0':
            code=L[j].strip(); val=L[j+1].strip(); d[code]=float(val) if code in('10','20','11','21') else val; j+=2
        segs.append((d['10'],d['20'],d['11'],d['21'])); i=j
    else: i+=1
print('segments',len(segs))
# group into closed loops by connectivity
from collections import defaultdict
pts=defaultdict(list)
def k(x,y): return (round(x,2),round(y,2))
for s in segs: pts[k(s[0],s[1])].append(s); pts[k(s[2],s[3])].append(s)
seen=set(); loops=[]
for s in segs:
    if s in seen: continue
    stack=[s]; comp=[]
    while stack:
        t=stack.pop()
        if t in seen: continue
        seen.add(t); comp.append(t)
        for p in (k(t[0],t[1]),k(t[2],t[3])): stack+=pts[p]
    xs=[c[0] for c in comp]+[c[2] for c in comp]; ys=[c[1] for c in comp]+[c[3] for c in comp]
    loops.append((min(xs),max(xs),min(ys),max(ys),len(comp)))
loops.sort(key=lambda l:-(l[1]-l[0])*(l[3]-l[2]))
outline=loops[0]; print('outline',[round(v,3) for v in outline[:4]])
H=outline[3]
cut=[]
for l in loops[1:]:
    w=l[1]-l[0]; h=l[3]-l[2]
    cut.append(((l[0]+l[1])/2,(l[2]+l[3])/2,w,h))
print('cutouts',len(cut), 'sizes',sorted(set((round(c[2],2),round(c[3],2)) for c in cut)))
keys=json.load(open('keys.json'))
U=19.05
# plate origin: top-left of key area = outline minx, outline maxy (DXF y up)
x0=outline[0]; ytop=outline[3]
bad=[];matched=0
for kk in keys:
    cx=x0+(kk['x']+kk['w']/2)*U; cy=ytop-(kk['y']+0.5)*U
    best=min(cut,key=lambda c:(c[0]-cx)**2+(c[1]-cy)**2)
    d=((best[0]-cx)**2+(best[1]-cy)**2)**.5
    # stab cutouts wider: compare center only
    if d>0.15: bad.append((kk['lab'],round(d,3)))
    else: matched+=1
print('keys matched',matched,'/',len(keys),'mismatches',bad[:10])
```

#### `assign3.py`: the 6 × 14 matrix

This gives each key a physical row (`r`) and scores each of the 14 columns by distance from a target x position. Keys from the top three rows may also fold into ROW5, at a penalty. scipy's optimal assignment then picks the cheapest valid layout and writes `assigned.json`.

```python
import json, numpy as np
from scipy.optimize import linear_sum_assignment
keys=json.load(open('keys.json'))
for k in keys:
    k['cx']=k['x']+k['w']/2; k['r']=int(k['y']+0.01) if k['y']<4.4 else (4 if k['y']<5 else 5)
R,C=6,14
colx=np.array([0.9,2.3,3.4,4.4,5.4,6.4,7.4,8.4,9.4,10.4,11.4,12.6,14.3,16.0])
BIG=1e6
cost=np.full((len(keys),R*C),BIG)
for i,k in enumerate(keys):
    for c in range(C):
        d=abs(k['cx']-colx[c]); d=d if d<1.3 else d*3
        cost[i,k['r']*C+c]=d
        if k['r']<3: cost[i,5*C+c]=d+4.0+0.3*(5-k['r'])   # fold into ROW5
ri,ci=linear_sum_assignment(cost)
for i,s in zip(ri,ci): keys[i]['R']=int(s//C); keys[i]['C']=int(s%C)
grid=[['' for _ in range(C)] for _ in range(R)]
for k in keys: grid[k['R']][k['C']]=k['lab']
for r in range(R): print(r,' | '.join(f"{g:5}" for g in grid[r]))
print('folded:',[(k['lab'],k['r'],k['C']) for k in keys if k['r']!=k['R']])
print('jogs>0.9u:',[(k['lab'],k['C'],round(k['cx']-colx[k['C']],2)) for k in keys if abs(k['cx']-colx[k['C']])>0.9])
json.dump(keys,open('assigned.json','w'),ensure_ascii=False)
```

#### `gen_parts.py`: RP2040-Zero symbol + footprint

This writes `keyboard83.kicad_sym`, `keyboard83.pretty\RP2040-Zero_Castellated.kicad_mod`, and `symsrc_rp2040zero.txt` (the symbol text that `gen_sch5.py` embeds).

```python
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
```

#### `gen_sch5.py`: the whole schematic

This writes `keyboard83/keyboard83.kicad_sch` (KiCad 7 format) from `assigned.json`, with every switch, diode, stabilizer, label, U1 and the power symbols. It expects:

- KiCad 7's `Device.kicad_sym` at `/usr/share/kicad/symbols/` (Linux path);
- `stabsym.txt` and `pwrsym.txt` in the current folder;
- `symsrc_rp2040zero.txt` in a `parts/` subfolder;
- an existing `keyboard83/` output folder.

The schematic on Vivek's PC has since been saved by KiCad 10 and had its switch symbols updated, so only re-run this to rebuild the schematic from scratch. On the schematic sheet, keys are spaced 20.32 mm per unit across and 25.4 mm per row. Each diode sits 8.89 mm right of its switch, rotated 180°, and each stabilizer symbol 10.16 mm below its switch.

```python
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
```

The two text snippets it embeds (`stabsym.txt`, the stabilizer symbol; `pwrsym.txt`, the GND and PWR\_FLAG symbols) are in the same `generators` folder.

## 9. Verification results

Every check passed with zero errors and zero warnings, and the final Gerber files were checked outside KiCad too.

| # | Check | Tool | Result |
| --- | --- | --- | --- |
| 1 | Layout vs plate DXF | `checkdxf.py` | 83 / 83 cutouts on key centres within 0.001 mm; plate 314.325 × 123.825 mm = 16.5u × 6.5u |
| 2 | Switch → diode wiring | Netlist export (kicad-cli 7) | 83 / 83 pairs |
| 3 | Matrix nets | Netlist export | 20 nets (COL0–13, ROW0–5); every key in its assigned row and column; 0 errors |
| 4 | Stabilizer spacing | Footprint vs DXF | ±11.90625 / ±50.00625 mm vs slots at ±11.90 / ±50.0 mm |
| 5 | QMK definition | `qmk lint` | Passed |
| 6 | RP2040-Zero part | kicad-cli SVG export + netlist | Symbol and footprint load; 23 / 23 U1 pins on the right nets; 106 nets total |
| 7 | ERC (KiCad 10) | Inspect → Electrical Rules Checker | **0 errors, 0 warnings** (after the symbol update in step 6) |
| 8 | Update PCB from Schematic | F8 | 171 footprints, 0 warnings, 0 errors |
| 9 | Switch pin positions after flip | `place_keys.py` self-check | All 83 switches: pin 1 at (−3.81, −2.54), pin 2 at (2.54, −5.08) |
| 10 | U1 orientation | `place_keys.py` self-check | Pad 1 (5V) top-right, USB-C toward the back edge |
| 11 | DRC after placement + holes | Inspect → Design Rules Checker | 0 violations, 0 warnings, 0 parity; 249 unconnected (before routing) |
| 12 | DRC after routing | Inspect → Design Rules Checker (with parity test) | **Violations 0, Unconnected 0, Schematic parity 0, Errors 0, Warnings 0** |
| 13 | Board statistics | KiCad status bar | 960 pads, 113 vias, 709 track segments, 106 nets, 0 unrouted |
| 14 | Gerber plot | Plot dialog | "Done.", 0 errors, 0 warnings |
| 15 | Drill files | Generate Drill Files | PTH: 0.300, 3.000, 3.048 mm; NPTH: 1.750, 2.200, 3.988 mm |
| 16 | Final Gerbers | gerbv render (outside KiCad) | Top and bottom copper, holes and outline line up; no stray copper |

Two checks could not be done here and should be done by hand:

- **RP2040-Zero footprint fit.** In the PCB Editor, use File → Print with only B.Cu ticked, scale 1:1, and "Print mirrored" on, so the print shows the board as seen from underneath. Lay a real RP2040-Zero on it components-up, USB-C toward the back edge. Every castellated edge should sit on a pad, with 5V at top-left and GP0 at top-right.
- **3D clearance.** Switch 3D models are missing, so heights were not checked in 3D. The case numbers in section 11 come from part heights, not a 3D model.

## 10. Every problem we hit, and the fix

Thirty problems came up; all are fixed except two that don't affect the PCB (the YouTube video and the footprint print check, which is a manual step). They are listed in the order they happened.

| # | Step | Problem | Cause | Fix |
| --- | --- | --- | --- | --- |
| 1 | Plan | The YouTube link in the brief could not be opened | Video pages can't be fetched here | **Not resolved**; the plan was built without it |
| 2 | Plan | The 6 × 15 matrix needs 21 pins | The RP2040-Zero has 20 edge GPIO | Vivek chose 6 × 14 with F7, 3, I folded into ROW5 |
| 3 | Setup | Could not install KiCad 10 on the build machine | The KiCad package repository was blocked | Used Ubuntu's KiCad 7.0.11 for checks; KiCad 10 on the PC upgrades files on save |
| 4 | 2 | Generated schematic would not load | The Backslash key label put an unescaped `\"` in the file | Escape backslashes and quotes in key labels |
| 5 | 3 | `qmk lint` failed | QMK requires a `readme.md` | Added `readme.md` |
| 6 | 3–4 | Two doc-tool errors while updating the build plan | `\u` escapes in widget code; an empty replacement text | Wrote literal characters; replaced the whole progress list |
| 7 | 5 | No footprint dimensions for the RP2040-Zero | Waveshare's wiki has no numbers and its dimension image could not be fetched | Used marbastlib's RP2040-Matrix pad geometry (same 23.5 × 18 mm outline); **print check still to do** (section 9) |
| 8 | 5 | marbastlib missing on Vivek's PC | Only perigoso's library was installed | Copied the 9 needed files into `kicad\libs` (Vivek's choice) |
| 9 | 5 | marbastlib's Matrix part not usable as-is | It cuts a hole in the PCB and marks GPIO 4/6 as power outputs | Made our own RP2040-Zero symbol and footprint |
| 10 | 5 | Local KiCad 7 has no ERC command | `kicad-cli sch erc` arrived in KiCad 8 | Checked the netlist with a script; real ERC done in KiCad 10 at step 6 |
| 11 | 5 | U1 note ran into the title block; title lines spilled over | Text placed too far right / too long | Moved the note to the left; shortened title and comment 3 |
| 12 | 6 | Schematic Editor did not open on the first click | Click landed on the label text | Clicked the icon |
| 13 | 6 | Ctrl+S did not save the first time | Keyboard focus was elsewhere | Used File → Save |
| 14 | 6 | ERC: 83 warnings "symbol doesn't match library" | Our embedded copy said "45 deg" where the library says "45°"; pins identical | Tools → Update Symbols from Library, shape only |
| 15 | 6 | That dialog would reset footprints and key labels | Its defaults tick Footprint/Datasheet/Description/Key and "field text" | Select None + untick "Update/reset field text" |
| 16 | 6 | The library ID went in twice | Typing appended to the existing text | Ctrl+A then typed again |
| 17 | 8 | kbplacer not installed | Not on Vivek's PC; would be a download | Wrote `place_keys.py` |
| 18 | 8 | Switches rotated 180° after the first placement | KiCad's left-right flip = top-bottom mirror + 180°; script reset rotation to 0° | Back-side parts get +180°; self-check added |
| 19 | 8 | Page size could not be set from the script | `GetPageSettings()` returns an unwrapped object in KiCad 10 | Set A3 by hand in File → Page Settings |
| 20 | 8 | marbastlib hotswap footprint looked mirrored | It is drawn for back mounting | Confirmed against perigoso's footprint; placed on the bottom |
| 21 | 8 | 5 DRC warnings: silkscreen clipped by board edge | Diode labels on the right column (D15, D30, D45, D59, D72) stuck out past the edge | `step9_holes.py` moved all 83 labels below their diodes |
| 22 | 10 | Freerouting would need downloads | Plugin + Java | Vivek chose our own router |
| 23 | 10 | Typed console command was lost | Click landed on old output, not the prompt | Click the prompt line + Ctrl+End before typing |
| 24 | 10 | Could not copy `board_dump.json` off the PC | KiCad wrote it as a hard-linked file, which the bridge refuses | Made a plain copy and transferred that |
| 25 | 10 | DRC: 138 "drilled hole too close to other hole" | Router let vias sit near same-net switch-pin holes | Vias keep 0.25 mm from every drill of any net; no vias in SMD pads |
| 26 | 10 | DRC: 1 error, via in U1 keep-out (COL7) | Keep-out marked only for track width, not via size | Keep-out sized for a full 0.6 mm via |
| 27 | 10 | COL7 could not reach U1 | COL6's route boxed in COL7's pad | Reserved straight exit stubs on U1's pads before routing |
| 28 | 10 | COL11 and COL12 could not reach U1 | Bottom-row stubs ended in a crowded spot by F7 | Stubs on side pads only; bottom pads route straight |
| 29 | 12 | Title/revision did not go in the first time | Click landed beside the text boxes | Clicked inside the boxes and typed again |
| 31 | Clean-up | Doubled backslashes in the comment line of `step10_tracks.py` | Escaping when the file was generated | Harmless (comment only); noted in section 8.4 |

## 11. For the friend: firmware and case

The firmware needs no changes from the PCB work. The case needs the board size, 8 hole positions, the USB-C slot and the clearances below.

### Firmware (QMK)

| Setting in `keyboard.json` | Value |
| --- | --- |
| keyboard\_name / maintainer | keyboard83 / VivekSharma0502 |
| processor / bootloader | RP2040 / rp2040 |
| USB VID / PID / version | 0xFEED / 0x0083 / 1.0.0 |
| Column pins | GP0, GP1, GP2, GP3, GP4, GP5, GP6, GP7, GP8, GP9, GP10, GP11, GP12, GP13 |
| Row pins | GP14, GP15, GP26, GP27, GP28, GP29 |
| diode\_direction | COL2ROW |
| Features | bootmagic, extrakey, nkro on; mousekey off |
| Layout | `LAYOUT`, 83 keys in layout-file order, each with its `[row, col]` from section 3 |

The default keymap has two layers. Layer 0 is a standard 75% map, with `MO(1)` on the Fn key (key 79). Layer 1 is all `KC_TRNS` (pass-through), ready for media and RGB-free extras.

1. Install QMK MSYS (Windows) and run `qmk setup`.
2. Copy `firmware\qmk\keyboard83` into `qmk_firmware\keyboards\`.
3. Run `qmk lint -kb keyboard83` (it passed on our side), then `qmk compile -kb keyboard83 -km default`. This produces `keyboard83_default.uf2`.
4. **First flash:** plug the RP2040-Zero in. A blank or new board shows up as a USB drive called `RPI-RP2`; otherwise hold its BOOT button while plugging in. Copy the `.uf2` onto that drive.
5. **Later flashes:** hold **Esc** while plugging in the keyboard (Bootmagic), then copy the new `.uf2`. Once the module is soldered under the PCB its BOOT button faces into the case, so this is the normal way in. If a bad firmware ever stops Esc from working, open the case and press BOOT.
6. Fill in layer 1 (Fn) as you like. A Vial port is optional.

### Case

| Item | Value |
| --- | --- |
| PCB size | **314.325 × 148.825 mm**, 1.6 mm thick, square corners |
| Key area (plate area) | Front 123.825 mm of the PCB; plate DXF = 314.325 × 123.825 mm |
| Back strip | Back 25 mm of the PCB; holds the controller. Extend the plate 25 mm at the back if you want it covered |
| Plate | 1.5 mm plate, top 5.0 mm above the PCB top (standard MX); screw-in PCB-mount stabilizers, so the plate needs only the stab slots already in the DXF |
| Parts under the PCB | Hotswap sockets + diodes across the key area; RP2040-Zero in the back strip |
| Clearance under the key area | ≥ 3 mm (Kailh sockets stand about 1.8 mm, SOD-123 diodes about 1.1 mm) |
| Clearance under the back strip | ≥ 6 mm (RP2040-Zero with its USB-C is about 5.7 mm tall in total) |
| Controller position | Centred left-right: module centre 157.16 mm from the left edge; its USB-C opening at the back edge, below the PCB |
| USB-C slot in the back wall | Centred 157.16 mm from the left edge, at the module's USB-C height under the PCB; ≥ 12 × 7 mm for a normal cable plug |
| Wedge | 6°; about 17 mm at the front and 34 mm at the back (from the plan) |

**8 × M2 screw holes (2.2 mm, non-plated).** Coordinates are hole centres in mm, measured from the PCB's back-left corner with the board seen from above: x to the right, y toward the front. Each has at least 3 mm of free radius, so an M2 screw head fits on top and a standoff up to 5 mm diameter fits underneath.

| Hole | x from left edge | y from back edge | Where on the keyboard |
| --- | --- | --- | --- |
| H1 | 20.25 | 13.75 | Back strip, left |
| H2 | 289.75 | 14.25 | Back strip, right |
| H3 | 21.5 | 45.0 | Gap between F-row and number row, left (between Esc/F1 and Grave/1) |
| H4 | 182.25 | 45.5 | Same gap, middle (between F8/F9 and 9) |
| H5 | 264.25 | 45.0 | Same gap, right (between F12/Del and Backspace) |
| H6 | 30.5 | 101.75 | Between Caps Lock and A |
| H7 | 147.75 | 105.0 | Between the home row and the shift row, middle (between H/J and N) |
| H8 | 264.25 | 110.25 | Right of right Shift, under Enter, left of ↑ |

In KiCad page coordinates (as in `step9_holes.py`), add 50 to x and 35 to y.

The heights in the clearance rows are typical part sizes, not measured from a 3D model. Measure one socket and the module before cutting the case.

## 12. What to do next, properly

The PCB design is done; what remains is the fit check, ordering, soldering in the right order, flashing and the case.

### Before ordering

- [ ] Print the bottom copper mirrored at 1:1 and check the RP2040-Zero sits on its pads (section 9).
- [ ] Open `keyboard83.kicad_pcb` once more and press **Alt+3** for the 3D view as a last look.
- [ ] Friend confirms the hole positions and USB-C slot work for the case (section 11).

### Ordering the PCB (JLCPCB)

1. On jlcpcb.com choose **Order now → Add gerber file** and upload `kicad\keyboard83-gerbers-JLCPCB.zip`.
2. Check the detected size is about 314.3 × 148.8 mm with 2 layers.
3. Choose: FR-4, 1.6 mm thickness, 1 oz outer copper, any colour, HASL lead-free or ENIG finish, quantity 5 (the minimum).
4. Use JLCPCB's Gerber viewer to look at both sides before paying. Nothing has been ordered yet.

### Parts list

| Part | Qty on board | Suggested order | Notes |
| --- | --- | --- | --- |
| PCB (this design) | 1 | 5 (minimum) | 2 layers, 1.6 mm |
| Kailh MX hotswap socket (CPG151101S11) | 83 | 90 | Bottom side |
| 1N4148W diode, SOD-123 | 83 | 100 | Bottom side; the SOD-123 package matters (not SOD-323) |
| Waveshare RP2040-Zero | 1 | 1–2 | The version **without** pre-soldered headers |
| Outemu Silent Peach V3 switch | 83 | 83 + spares | 5-pin; friend already chose them |
| Screw-in PCB-mount stabilizers | 4 | 1 × 2u, 2 × 2.25u, 1 × 6.25u | Plate-mount stabs will not fit the PCB holes |
| M2 screws + standoffs | 8 each | 8 each | Standoff height from the case design |
| Plate | 1 | 1 | Laser-cut from `plate\switch-plate.dxf` (+25 mm at the back if wanted) |
| Keycaps | 83 | 1 set | 75% kit with 6.25u space, 1.75u right shift, 1u right mods |
| USB-C cable | 1 | 1 |  |

### Assembly order (all soldering is on the bottom)

1. **Diodes first** (lowest parts). Each diode stands vertical just right of its switch. Its stripe (cathode, pad 1) goes toward the **front** of the keyboard; the other end (anode) faces the socket. Check a few with a meter before moving on.
2. **Hotswap sockets.** Seat each socket in its two holes, solder both metal tabs, and check none is tilted.
3. **RP2040-Zero.** Lay it flat on the U1 pads in the back strip, components facing away from the PCB and USB-C at the back edge. Tack one corner, check every castellated edge sits on its pad, then solder all 23 pads. Nothing else may touch its underside; the PCB has a no-copper zone there.
4. **Flash and test** before adding switches. Flash QMK (section 11), then short each socket's two pads with tweezers and watch for the key press, using QMK Configurator's key tester or any keyboard tester site.
5. **Stabilizers.** Screw the 4 stabilizers in from the top before adding the plate.
6. **Plate + switches.** Clip switches into the plate, then press the plate and switches into the sockets together.
7. **Case.** Fit standoffs, screw the PCB down through H1–H8, close the case, then fit the keycaps.

### If the layout or parts ever change: re-run order

1. `parse.py` → `assign3.py`: new keys and matrix. Update the QMK `keyboard.json` pins/layout to match.
2. `gen_sch5.py` (and `gen_parts.py` if the controller changes) → new schematic. Open it in KiCad 10, save, update symbols from library (shape only), run ERC.
3. PCB Editor → **F8** Update PCB from Schematic.
4. Update the `KEYS` list in `place_keys.py` (positions = 50 + (x + w/2) × 19.05, 60 + (y + 0.5) × 19.05) and run it.
5. Re-check hole spots and edit `HOLES` in `step9_holes.py`, run it, then run DRC.
6. `dump_board.py` → `router.py` → `step10_tracks.py` → DRC must show 0 / 0 / 0.
7. File → Fabrication Outputs → Gerbers + Drill Files with the settings in section 6, then zip.

### Related files

- `README.md` at the repo root: quick start and folder map.
- `docs/images/gerber-top.png`, `docs/images/gerber-bottom.png`: renders of the final Gerbers.
