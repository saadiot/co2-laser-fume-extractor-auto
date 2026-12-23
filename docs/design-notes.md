# Design notes: CO₂ laser fume extractor auto-switch

## What the board does

The board runs the fume extractor whenever the MQ-2 sensor detects smoke. After the smoke clears, it keeps the extractor running for an adjustable time.

```
230 VAC ─ fuse (FH1/FH2) ─┬─ HLK-PM01 ─ 5 V
                          └─ BTB16 triac (Q1) ─ MOTOR (CN1)
MQ-2 ─ LM393 (U4) ─ NE555 off-delay (U2) ─ Q2 ─ MOC3083 (U1) ─ triac gate
```

1. **Sensor (U3, MQ-2):** The heater (pins 2 and 5) is fed from 5 V through R10 (5.1 Ω). The sensing element (A pins to 5 V, B pins to R11 1 k) forms a divider. The signal rises when smoke is present. C6 filters it.
2. **Comparator (U4):** The sensor signal goes to IN− (pin 2). The R9 trimmer sets a reference on IN+ (pin 3); this is the "Sensivilidad del sensor" adjustment (spelled as in the PDF). When the signal rises above the reference, the open-collector output pulls low. LED2 (through R3) lights as the "smoke detected" indicator. R8 pulls the output up, and C7 filters it.
3. **Timer (U2, NE555, monostable):** A low output from the comparator drives TR low, so OUT goes high. OUT stays high while TR is held low. The timing period t ≈ 1.1 × R4 × C4 starts **when the smoke is first detected**, not when it clears; see finding 9. With R4 = 10 k and C4 = 470 µF the longest period is about **5.2 s**. So the motor runs for at least 5.2 s, or for as long as smoke is detected if that is longer. R4 is the "Variar tiempo de encendido" adjustment.
4. **Driver (Q2):** 555 OUT drives Q2 through R7 (R12 holds the base low). Q2 sinks current through the MOC3083 LED (via R2) and through LED1 (via R1). LED1 is the "motor on" indicator.
5. **Mains switch (U1 + Q1):** The zero-cross MOC3083 fires the BTB16 gate through R6 from MT2. R5 and C3 form the snubber. The motor connects between MOTOR (CN1-2) and N (CN1-1). L enters at CN2 and passes through the fuse to L1.

## Review findings (not changed, to keep the drawing identical to the PDF)

| # | Severity | Finding | Recommendation |
|---|---|---|---|
| 1 | ~~High: mains safety~~ Mostly resolved | R5 and R6 carry mains voltage. Swapping to the Gerber footprints made R5 a 2 W / 300 V wirewound and R6 a 1206 (200 V). | R6 is still below 325 V peak. A 1206 HV part (for example, 500 V) would be better. |
| 2 | Medium | With the R4 wiper turned fully to the pin-3 end, 5 V connects straight to the 555 DISCH pin (7). When the 555 discharges, pin 7 then shorts the rail with no current limit. | Add about 1 k in series between the R4 wiper and 5 V, or between R4 and DC. This also sets a minimum delay. |
| 3 | Medium | The longest off-delay is only about 5 s, which is short for clearing laser fumes. | Use a 100 k trimmer for R4 (about 52 s) or increase C4. |
| 4 | Low | The second LM393 comparator (pins 5, 6, 7) is unused and its inputs float. | Tie pin 5 to GND and pin 6 to 5 V (or the reverse) to stop it oscillating. |
| 5 | Low | There is no MOV or surge protection on the mains input. | Add a 275 VAC MOV (for example, a 10D471K) across L1 and N after the fuse. |
| 6 | Info | The MQ-2 is not stocked at JLC. Q1 is now C918191 (TO-263, about 5k in stock). | Hand-solder the MQ-2. |
| 7 | ~~High: mains safety~~ Mostly resolved | Creepage was checked (see `creepage-check.md`). Mains to the 5 V side was 2.5 mm around U1. Fixed on 2026-12-22 (pour pulled back, Q2 moved, slot under U1); it is now at least 5.11 mm. | Still open: L/N spacing of 0.87–1.2 mm (under solder mask), and nylon screws for the mounting holes at (36, −18) and (78, −41) mm. |
| 8 | **Gerber vs PDF** | On the original Gerber board, U4 pin 2 (IN−) went to VREF and pin 3 (IN+) to the sensor. That is the reverse of the PDF and would never trigger the 555 (output goes high on smoke). | The new PCB follows the PDF. Two short tracks at U4 were re-routed with one via crossover (vias at 8.85/−25.62 mm and 14.22/−27.31 mm). |
| 9 | Medium (in the PDF design) | The 555 is a plain monostable, so its period starts at the trigger. While TR is held low, OUT stays high and C4 keeps charging. If smoke lasts longer than t ≈ 1.1·R4·C4, C4 is already above 2/3 Vcc when the smoke clears, so OUT drops at once. There is then no extra run time after the smoke clears, although the PDF note ("Variar tiempo de encendido despues de que el sensor deje de detectar") says there should be. | For a true off-delay, hold C4 discharged while smoke is present, for example a diode or transistor from the comparator output that discharges C4, so the timing starts when TR is released. A retriggerable circuit is another option. |
| 10 | Low/Medium | The C4 charge current at the 2/3 Vcc threshold is only (5 − 3.33) V / R4 ≈ 167 µA at R4 = 10 k. A typical aluminium electrolytic leakage limit (0.01·C·V) for 470 µF / 35 V is about 165 µA (this part's datasheet was not checked). A leaky C4 could then keep the timer from ever ending, so the motor would stay on. The risk grows with a larger R4 (finding 3). | Use a low-leakage capacitor, or a smaller C4 with a larger R4 only if the leakage stays well below the charge current. Test the worst-case timing on the bench. |

## Related files

- `connection-check.md`: the net-by-net comparison against the PDF.
- `parts-choices.md`: the LCSC parts list.
- `../tools/check_netlist.py`: re-runs the connection check.
