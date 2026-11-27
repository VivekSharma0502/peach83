# keyboard83

83-key wired hotswap keyboard (16.5u x 6.5u), Waveshare RP2040-Zero, 6x14 COL2ROW matrix.

* Hardware: custom PCB (KiCad), Kailh MX hotswap sockets, 1N4148W diodes
* Folded keys: F7 = [5,6], 3 = [5,3], I = [5,7] (wired to ROW5)

Make example:

    make keyboard83:default

Flashing: hold BOOT on the RP2040-Zero while plugging in USB (or hold Esc while plugging in, Bootmagic), then copy the .uf2 to the RPI-RP2 drive.
