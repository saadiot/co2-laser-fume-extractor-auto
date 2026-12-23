# CO₂ laser fume extractor auto-switch

This board switches a fume-extractor motor on automatically when a CO₂ laser cutter makes smoke. It keeps the motor running for a set time after the smoke clears.

- An MQ-2 smoke sensor feeds an LM393 comparator; R9 sets the sensitivity.
- The comparator starts an NE555 timer; R4 sets the run time.
- The timer drives Q2, which fires a MOC3083 zero-cross opto. The opto triggers a BTB16 triac that switches the motor.
- An HLK-PM01 module makes 5 V from 230 VAC.

> **Mains voltage.** Parts of this board carry 230 VAC. Read `docs/creepage-check.md` and `docs/design-notes.md` before you build or power it.

## Contents

| Path | What it is |
|---|---|
| `easyeda/` | EasyEDA Pro project: schematic, PCB and panel. Open the `.eprj3` file in EasyEDA Pro 4.1 or later. |
| `SCH_Schematic1_2026-11-22.pdf` | Reference schematic. Every connection follows it. |
| `Gerber_PCB1_2026-10-22/` | The original board's Gerber files, which the PCB was rebuilt from. |
| `docs/connection-check.md` | Net-by-net check of the schematic against the PDF (21/21 pass). |
| `docs/pcb-notes.md` | How the PCB was rebuilt from the Gerber, and where it differs on purpose. |
| `docs/creepage-check.md` | Mains-to-5 V creepage measurements and the fixes made. |
| `docs/design-notes.md` | How the circuit works, and open review findings. |
| `docs/parts-choices.md` | LCSC part numbers, stock and notes. |
| `tools/check_netlist.py` | Compares an exported netlist with the expected nets. |
| `BOM_Board1_PCB1_2026-06-02.xlsx` | **Not for this board** (it is for an ATmega328P/MAX485 design). Use `docs/parts-choices.md` instead. |

## Differences from the original board

The PCB follows the original Gerber, with these deliberate changes (details in `docs/pcb-notes.md`):

- U4's inputs are swapped to match the schematic. The original was reversed and would not trigger on smoke.
- Around the MOC3083 (U1), a slot was added, the ground pour pulled back and Q2 moved, so mains-to-5 V creepage is at least 5.1 mm.
- Every part's designator is printed. The original printed only R4 and R9.
- The original's third-party logo is not included.

## Checks

- Schematic: `tools/check_netlist.py` reports ALL MATCH (21/21 nets); schematic DRC reports 0 errors.
- PCB: DRC reports 0 errors and 0 warnings; there are 0 unrouted connections.

Before ordering boards, fix or accept the open findings in `docs/design-notes.md`. In particular, check the resistor voltage ratings on the mains side.
