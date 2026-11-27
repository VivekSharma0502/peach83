# Generators (run on a Linux machine with Python 3, not inside KiCad)

Order they were used:
1. `parse.py` – reads `layout.json` (= layout/keyboard-layout.json) → `keys.json` (83 keys: label, x, y, width in units).
2. `checkdxf.py` – reads `plate.dxf` (= plate/switch-plate.dxf) and checks all 83 cutouts sit exactly on the layout key centres.
3. `assign3.py` – picks the 6×14 matrix (scipy linear_sum_assignment; F7, 3, I folded into ROW5) → `assigned.json` (adds R, C to each key).
4. `gen_sch.py` → `gen_sch3.py` → `gen_sch4.py` → `gen_sch5.py` – each builds the schematic one step further
   (step 2 switches+diodes, step 3 COL/ROW labels, step 4 stabilizers, step 5 RP2040-Zero). Only gen_sch5.py is needed now;
   it embeds `stabsym.txt`, `pwrsym.txt` and `symsrc_rp2040zero.txt` and writes keyboard83/keyboard83.kicad_sch (KiCad 7 format; KiCad 10 upgrades it on save).
5. `gen_parts.py` – writes the RP2040-Zero symbol (`keyboard83.kicad_sym`) and footprint (`keyboard83.pretty/RP2040-Zero_Castellated.kicad_mod`).

The schematic on the PC has since been saved by KiCad 10 and had its switch symbols updated from the library (step 6),
so do NOT re-run gen_sch5.py over it unless you want to start the schematic again.
