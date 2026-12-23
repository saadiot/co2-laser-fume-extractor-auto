# Creepage and clearance check (PCB1, 2026-12-22)

## Method

- Copper geometry was read from EasyEDA: pads, tracks, vias, fills and the outlines of the GND pours.
- Distances were measured per layer with shapely. The script is `creep.py` in the session scratchpad.
- The GND pour is modelled by its outline. Its real copper can only be further away, so the figures are safe-side.
- Mains nets: L, L1, N, MOTOR, the snubber (R5–C3), GATE and OPTO_MT (U1-4 to R6). Everything else counts as low voltage (5 V side).
- Reference values for 230 VAC (about 250 V rms working voltage), pollution degree 2 and material group IIIb (FR-4), from IEC 62368-1:
  - Mains to the 5 V side, reinforced insulation: creepage at least 5.0 mm, clearance at least 3.0 mm.
  - Line to neutral or MOTOR (functional insulation): about 1.25 mm on bare copper, and 0.8 mm under solder mask (IPC-2221B).

## Result after the fixes (2026-12-22)

Fixes 1–3 below were applied, so the U1 area no longer matches the original Gerber. See `pcb-notes.md`, difference 5. Re-measured from the new copper (script `creep2.py` in the session scratchpad):

| Distance (straight line) | Between | Result |
|---|---|---|
| 5.11 mm | U1-4 and U1-6 ↔ new GND pour edge (x = 30.9 mm) | Pass |
| 5.30 mm | U1-4 ↔ the re-routed $1N129 track | Pass |
| 5.69 mm | U1-4 ↔ Q2 pin 3 | Pass |
| 6.64 mm | U1-4 ↔ Q2 pin 1 | Pass |
| 6.16 mm | Across the MOC3083 body (pin row 4–6 to 1–3) | Pass. The new 1 mm slot also lengthens the surface path. |

These are straight-line distances. Where the 1 mm slot is in the way, the creepage path along the surface must go around it, so it is longer. Bottom layer: unchanged at 8.5 mm. PCB DRC: 0 errors; unrouted: 0.

Still open: the L/N/MOTOR spacing (fix not needed if solder mask is kept) and nylon screws (fix 4).

## Before the fixes: mains to the 5 V side

Top layer:

| Distance | Between | Result |
|---|---|---|
| **2.50 mm** | U1-6 (MOTOR) and U1-4 (OPTO_MT) pads ↔ edge of the GND pour (x = 33.47 mm) | **FAIL** (basic insulation only) |
| **3.54 mm** | U1-4 ↔ the Q2-collector track ($1N129) at x ≈ 32.2 mm | **FAIL** |
| **3.94 mm** | U1-4 ↔ Q2 pin 3 | **FAIL** |
| 4.73 mm | U1-6 ↔ the $1N129 track | Marginal |
| 5.01 mm | U1-4 and U1-6 ↔ GND stitching vias at x = 30.7 mm | Pass, barely |
| 6.16 mm | U1 pin row 4–6 ↔ pin row 1–3, across the opto body | Pass |

Bottom layer: the closest mains copper to the 5 V side is 8.5 mm (L1 fill ↔ GND pour). **Pass.**

The HLK-PM01 (U5) has its own isolation. Its input and output pins are 29 mm apart. **Pass.**

## Between the mains nets

Line to neutral and line to MOTOR are 0.87 to 1.2 mm apart in several places. Examples:

- MOTOR fill ↔ N fill.
- L1 fill ↔ the N track near U5.
- The snubber pad R5-1 ↔ the L1 fill.

These gaps are covered by solder mask, so they meet the 0.8 mm figure for coated boards. They do not meet 1.25 mm for bare copper. Exposed pads are 1.1 to 1.7 mm apart. The original Gerber has the same spacing.

## Mounting holes

| Hole | Nearest mains copper | Nearest 5 V side copper | Note |
|---|---|---|---|
| (36, −18) mm | 4.6 mm (L1 fill) | GND pour beside it | A metal screw or standoff would bridge mains and 5 V. **Use a nylon screw.** |
| (78, −41) mm | 2.0 mm (N fill) | — | A metal screw would sit near neutral. Use nylon, or do not ground it to the chassis. |
| (4, −4) mm | 30 mm | GND | Fine. |

## Fixes (1–3 applied on 2026-12-22; 4–5 are still up to you)

1. Pull the GND pour edge back from x = 33.47 mm to about 30.9 mm. That gives 5.0 mm from U1-4 and U1-6. Remove the GND stitching vias at x = 30.7 mm or move them left.
2. Move the $1N129 track and Q2 about 1.5 mm further left (to x ≤ 30.8 mm), or add a milled slot between Q2 and U1.
3. Add a 1 mm milled slot under the MOC3083 between its two pin rows. This is common practice and raises creepage across the body.
4. Use nylon screws in the mounting holes at (36, −18) and (78, −41).
5. If the 5 V side is never touchable (sealed enclosure, nothing on the 5 V side brought out), basic insulation of 2.5 mm is the minimum. The board meets that today.
