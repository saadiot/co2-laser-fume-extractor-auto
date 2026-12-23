# Connection check: EasyEDA schematic vs reference PDF

**Date:** 2026-12-22
**Reference:** `SCH_Schematic1_2026-11-22.pdf` ("Sensor de Humo para Extrator", Ing Carlos Fuentes, V0.1)
**Checked design:** EasyEDA Pro project *AUTOMATICALLY activates my CO₂ LASER fume extractor*, Board1 → Schematic1 → page P1

**Result:** **PASS**. 21 of 21 nets match pin for pin. There are no extra nets and no unconnected pins (except the intentional no-connects listed below). Schematic DRC has 0 errors.

## Method

1. Each net was read from the PDF, rendered at 5000 px wide, by zooming into four regions: the sensor and comparator, the 555, the opto and triac, and the mains input.
2. The netlist was exported from EasyEDA (Protel2) and compared with `tools/check_netlist.py`. A net passes only when its set of pins is exactly the same. Net names are ignored.
3. Wire crossings without a junction dot in the PDF were checked to stay unconnected in EasyEDA:
   - the sensor line crossing R9;
   - the 555 OUT line crossing R4;
   - the CV line crossing the TR line.
4. Polarities and pin functions were checked: LED anodes, the C4 and C9 "+" pins, the triac terminals, and the LM393 inputs.

## Net table

| # | Net (function) | Pins | PDF | EasyEDA |
|---|---|---|---|---|
| 1 | 5V | U3-1, U3-2, U3-3, C5-2, R9-1, U4-8, C1-2, R3-2, R8-2, R4-2 (wiper), U2-8, U2-4, C2-2, R1-2, R2-2, U5-4 (+VO), C9-1 (+), C10-2 | ✓ | PASS |
| 2 | GND | C5-1, R10-1, R11-1, C6-1, R9-3, U4-4, C1-1, C7-1, C4-2, U2-1, C8-1, C2-1, R12-1, Q2-2 (E), C9-2, C10-1, U5-3 (−VO) | ✓ | PASS |
| 3 | MQ-2 heater | U3-5, R10-2 | ✓ | PASS |
| 4 | Sensor signal | U3-4, U3-6, R11-2, C6-2, U4-2 (IN−) | ✓ | PASS |
| 5 | Sensitivity reference | R9-2 (wiper), U4-3 (IN+) | ✓ | PASS |
| 6 | Comparator output / trigger | U4-1, LED2-1 (K), R8-1, C7-2, U2-2 (TR) | ✓ | PASS |
| 7 | LED2 anode | R3-1, LED2-2 | ✓ | PASS |
| 8 | 555 timing | U2-7 (DC), U2-6 (TH), R4-3, C4-1 (+) | ✓ | PASS |
| 9 | 555 CV | U2-5, C8-2 | ✓ | PASS |
| 10 | 555 output | U2-3, R7-1 | ✓ | PASS |
| 11 | Q2 base | R7-2, R12-2, Q2-1 | ✓ | PASS |
| 12 | Q2 collector | Q2-3, LED1-1 (K), U1-2 (opto K) | ✓ | PASS |
| 13 | LED1 anode | R1-1, LED1-2 | ✓ | PASS |
| 14 | Opto anode | R2-1, U1-1 | ✓ | PASS |
| 15 | Opto MT (pin 4) | U1-4, R6-1 | ✓ | PASS |
| 16 | Triac gate | R6-2, Q1-3 (G) | ✓ | PASS |
| 17 | MOTOR | U1-6, Q1-2 (T2/MT2), R5-2, CN1-2 | ✓ | PASS |
| 18 | Snubber midpoint | R5-1, C3-2 | ✓ | PASS |
| 19 | L1 (after fuse) | C3-1, Q1-1 (T1/MT1), U5-1 (AC L), FH1-1 | ✓ | PASS |
| 20 | L (mains in) | FH2-1, CN2-2 | ✓ | PASS |
| 21 | N (neutral) | U5-2 (AC N), CN2-1, CN1-1 | ✓ | PASS |

**Intentional no-connects** (marked with an X in both drawings): R4 pin 1 (unused end of the trimmer), and U1 pins 3 and 5 (MOC3083 NC and substrate).

## Differences that do not change connectivity

| Item | PDF | EasyEDA | Effect |
|---|---|---|---|
| Fuse clips FH1/FH2 | 2-pin symbol, both pins tied | 1-pin LCSC C3130 symbol | None. The clip is one piece of metal. The fuse between FH1 and FH2 is mechanical, so L and L1 are separate nets in both drawings. |
| U4 symbol | LM393DR2G, part U4.1 | LM393D triangle symbol (C8214) with part number LM393DR2G / C7955 | Same SOIC-8 footprint and pinout (1 OUT, 2 IN−, 3 IN+, 4 GND, 8 VCC). Gives one DRC warning (ATTRMATCHCODE). |
| Comparator B (U4 pins 5–7) | Not drawn | Not placed | Same as the PDF. The unused inputs float; see design notes. |
| NE555 and HLK-PM01 symbols | Pins arranged differently | EasyEDA library pin arrangement | Wire routes differ around these parts; the connections are the same. |
| N net | Wired from U5 to CN2, plus an "N" port at CN1 | "N" net labels at U5, CN2 and CN1 | Same net. |

## Remaining DRC warnings (40, all non-blocking)

- 39 × `NETOBJECTONGRID`: several LCSC library symbols have pins 1–2 units off the 5-unit grid. This is cosmetic.
- 1 × `ATTRMATCHCODE`: the U4 symbol and part-number pairing described above.

## How to re-run

1. In Claude Code, call `eda_check {action: "get_netlist"}` and note the file the result is saved to.
2. Run `python3 tools/check_netlist.py <that file>`.

The script prints PASS or FAIL for every net and exits with 1 on any mismatch.
