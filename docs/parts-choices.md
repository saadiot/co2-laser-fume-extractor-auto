# Parts choices

The BOM file in this folder (`BOM_Board1_PCB1_2026-06-02.xlsx`) belongs to a **different board**: an ATmega328P / MAX485 / XL1509 design. It was not used. Every part below was chosen to match the reference schematic PDF.

Stock and prices come from the JLCPCB snapshot of 2026-12-21. Parts were re-chosen on 2026-12-22 so every footprint matches `Gerber_PCB1_2026-10-22.zip`. "Basic" means no JLC assembly setup fee.

| Ref | Function | Part | LCSC | JLC class | Stock | Notes |
|---|---|---|---|---|---|---|
| U3 | Smoke/gas sensor | MQ-2 (Winsen) | C99296 | Extended | **not stocked at JLC** | Hand-solder. The heater draws about 150 mA. |
| U4 | Comparator | LM393DR2G (onsemi), SOIC-8 | C7955 | Basic | 123k | Drawn with the LM393D (C8214) triangle symbol, because C8214 is out of stock. |
| U2 | Off-delay timer | NE555DR (TI), SOIC-8 | C7593 | Preferred | 164k | |
| U1 | Zero-cross triac opto | MOC3083S-TA1 (Lite-On), SMD-6 | C115474 | Extended | 40k | Same part as the PDF. |
| Q1 | Power triac | BTB16Q-600BW (Fuxinsemi), TO-263 SMD | C918191 | Extended | 5.0k | Exact PDF part. TO-263 footprint matches the Gerber pads exactly. |
| Q2 | Opto driver | MMBT2222A "1P" (CJ), SOT-23 | C8512 | Basic | 444k | Exact match to the PDF. |
| U5 | 230 VAC to 5 V, 3 W | HLK-PM01 | C209903 | Extended | 8.7k | |
| R4, R9 | Timing and sensitivity trimmers, 10 k | 3362P-1-103 (top adjust, triangle pins) | C48997914 | Extended | 219k | Footprint edited in the project library to match the Gerber exactly (55 mil pads, original silkscreen outline). |
| C3 | Snubber, 10 nF | MPE103J630V0701 630 V film, P = 7.5 mm | C55219029 | Extended | 6.4k | 7.5 mm pitch as in the Gerber. Not X2-rated. |
| C4 | Timing, 470 µF | JVJ35V470M10x10, 35 V, SMD 10×10 | C46550413 | Extended | 129k | Same pad size as the Gerber; pad pitch 8.4 mm vs 9.0 mm in the original. |
| C9 | 5 V bulk, 220 µF | RVT220UF16V, 16 V | C2887273 | Extended | 352k | |
| C1, C2, C5–C8, C10 | 100 nF decoupling | CC0603KRX7R9BB104 | C14663 | Basic | 36M | |
| R10 | MQ-2 heater series, 5.1 Ω | 0603WAF510KT5E, 0603 | C25197 | Basic | 688k | 0603 as in the Gerber. Heater current puts about 0.1 W in it, its full rating. |
| R1, R3, R7, R11 | 1 k | 0603WAF1001T5E | C21190 | Basic | 33M | |
| R8, R12 | 10 k | 0603WAF1002T5E | C25804 | Basic | 46M | |
| R2 | 220 Ω | 0603WAF2200T5E | C22962 | Basic | 2.8M | |
| R5 | 47 Ω snubber | KNP2W 47 Ω 2 W wirewound, axial | C122138 | Extended | 3.7k | 19.5 mm pitch, an exact Gerber match. Rated 300 V. |
| R6 | 120 Ω gate | 1206W4F1200T5E, 1206 | C17909 | Basic | 768k | 1206 as in the Gerber (200 V rating). |
| LED1, LED2 | Red indicators | NCD0805R1, 0805 | C84256 | Basic | 1.4M | |
| CN1, CN2 | Motor and mains terminals | KF128-5.08-2P-AA, 250 V / 24 A | C474952 | Extended | 64k | 5.08 mm pitch as in the Gerber. |
| FH1, FH2 | 5×20 fuse clips | C3130 | C3130 | Extended | 140k | Fuse not included; choose its rating for the motor. |

**Not on the board:** a 5×20 fuse for FH1/FH2. Pick its rating for the extractor motor current (for example, 2 A slow-blow for a small inline fan).
