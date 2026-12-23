# PCB1: rebuilt from the original Gerber

Source: `Gerber_PCB1_2026-10-22.zip`, made with EasyEDA Pro 3.2. Its designators and nets match this circuit. Its `FlyingProbeTesting.json` gives every pad position and net.

## What was copied

| Item | Original | PCB1 |
|---|---|---|
| Board | 82 × 45 mm, 2 mm corner radius, 2 layers | Same |
| Isolation slot | Polygon cutout at 39.1–48.9 mm, −15.6 to −41.5 mm | Same, as a closed outline on the board-outline layer |
| Mounting holes | 3 × NPTH 3.2 mm at (4, −4), (36, −18), (78, −41) mm | Same |
| Component placement | From the pad positions | All 35 parts fitted to the original pads (worst offset 0.3 mm, on C4) |
| Tracks | Top 110, bottom 17 (widths 0.254–2.54 mm) | Same geometry and widths, nets assigned by connectivity |
| Vias | 39 (0.61/0.305 mm and 0.762/0.381 mm) | Same, plus 2 for the U4 fix (see below) |
| Through-hole stitching pads | 60 × 1.0 mm pad / 0.5 mm hole on L1 and MOTOR | Same |
| Copper | GND pour on the left (x up to 33.5 mm), top and bottom; 4 solid mains fills per layer (L, L1, N, MOTOR) | Same |
| Top silkscreen | Part outlines, LED marks, R4/R9 text, boxed "N", "L", "N" labels, "Fuse 250V/1A" | Copied from the Gerber geometry (see item 4); no bottom silkscreen in either |

To match the footprints, these schematic parts were swapped (the netlist is still 21/21 against the PDF): Q1, R4, R5, R6, R9, R10, C3, C4, CN1 and CN2. See `parts-choices.md`.

## Differences from the original

1. **U4 inputs follow the PDF, not the Gerber.** The original board had VREF on U4 pin 2 and the sensor on pin 3, which is the reverse of the schematic. That version would not trigger the 555 on smoke. PCB1 swaps them:
   - The sensor runs on top into pin 2.
   - VREF drops through a via at (348.6, −1008.6) mil, runs on the bottom layer, and comes back up at (560, −1075) mil into pin 3.
2. **Teardrops are copied from the Gerber.** 93 of the original 94 teardrop shapes were added as copper fills on their nets: 85 on top, 8 on the bottom. The one left out was at U4 pin 3, where the track was re-routed. Because they are fills, EasyEDA's teardrop tool does not manage them: if you move a part, delete and redo them there.
3. **R4/R9 footprint (fixed 2026-12-22).** The project copy of `RES-ADJ-TH_3362P` was edited to match the Gerber exactly: 1.4 mm (55.1 mil) round pads with 0.76 mm holes, and only the original 6.9 × 4.8 mm silkscreen box with the two small corner feet. The library version had 1.52 mm pads, a screw symbol, a pin-1 dot and a taller notched outline that ran into the silkscreen and tracks above R4. Its silkscreen was later replaced by the Gerber copy (item 4), so the R4 text now uses the original font too.
4. **Top silkscreen is drawn from the Gerber (2026-12-23).** The silkscreen polylines and fills were removed from all 17 project footprints, and every silkscreen line, arc and filled shape of `Gerber_TopSilkscreenLayer.GTO` was redrawn on PCB1 as free primitives on the top silkscreen layer: 215 polylines and 13 fills. This includes the R4/R9 text and the boxed N/L/N labels, so the R4/R9 designators are hidden. The other 33 designators were turned on at the user's request (2026-12-23); the original board did not print them. They are upright, size 50 with a 6 mil stroke (about 0.9 mm tall), and placed automatically clear of pads, vias, silkscreen lines and each other, each nearest its own part. Exceptions: R1 is size 40, LED2 is vertical, and LED1 is vertical at size 30 because its corner is tight. Two exceptions:
   - The Q2 outline is shifted by (−20, −80) mil to follow Q2's creepage move (item 7).
   - The logo is left out (item 5).

   The silkscreen no longer moves with its part. If you move or swap a part, redraw its outline by hand. Arcs of the terminal-block outlines run past the right board edge, exactly as in the original; the board house trims them.
5. **The original's logo was not copied.** It is a third-party brand logo.
6. **Some footprints differ slightly**, because the original library parts were not identical:
   - C4 pad pitch is 8.4 mm instead of 9.0 mm.
   - C9 pads are slightly longer.
   - CN1/CN2 pads are 2.4 mm instead of 3.0 mm.
   - The U2 and U4 SOIC rows are about 0.2 mm closer together.
   - All of these still pass DRC.
7. **Creepage fixes around U1 (MOC3083), applied 2026-12-22.** These make the board differ from the Gerber on purpose:
   - The top GND pour now ends at x = 1215 mil (30.9 mm) instead of 1317.9 mil. The bottom pour is unchanged.
   - Q2 moved 80 mil down and 20 mil left, to (1210, −585) mil.
   - The $1N129 track from U1-2 now runs right to x = 1200 mil, then down to Q2-3, then on to the LED1 track at (1269.4, −605) mil.
   - The $1N128 track now runs from R7-2 diagonally to Q2-1.
   - Three GND stitching vias next to U1 were removed: (1207, −207), (1207, −407) and (1207, −607) mil.
   - A 1.0 mm milled slot (board-outline layer, rounded ends) now runs under U1 between its pin rows, at x = 1295 mil, from y −110 to −440 mil.
   - The Q2 teardrops were redone: one at Q2-3 was moved; three on the old tracks were removed.

## Checks (2026-12-22)

- Schematic: `tools/check_netlist.py` reports ALL MATCH (21/21). Schematic DRC: 0 errors.
- PCB DRC: 0 errors, 0 warnings. Unrouted connections: 0 (re-checked after the creepage fixes).
- PCB pad nets were compared pin by pin with the schematic netlist: all match.
- Creepage: see `creepage-check.md`. After the fixes, mains to the 5 V side is at least 5.11 mm everywhere on the top layer (reinforced: 5.0 mm).
