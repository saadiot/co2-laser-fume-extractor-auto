#!/usr/bin/env python3
"""Check the EasyEDA schematic netlist against the reference schematic.

Reference: SCH_Schematic1_2026-11-22.pdf (Ing Carlos Fuentes, V0.1).

Usage:
    python3 tools/check_netlist.py <netlist-file>

<netlist-file> is either the raw Protel2 netlist text, or the JSON that the
easyeda-gateway tool `eda_check {action: "get_netlist"}` returns (the tool
result is saved to a file when it is large).

Net names are ignored: a net passes when its exact set of pins matches.
Exit code 0 = all nets match, 1 = mismatch.
"""
import json
import re
import sys

# Net name -> pins (designator-pin), read from the reference PDF.
EXPECTED = {
    "5V": "U3-1 U3-3 U3-2 C5-2 R9-1 U4-8 C1-2 R3-2 R8-2 R4-2 U2-8 U2-4 C2-2 "
          "R1-2 R2-2 U5-4 C9-1 C10-2",
    "GND": "C5-1 R10-1 R11-1 C6-1 R9-3 U4-4 C1-1 C7-1 C4-2 U2-1 C8-1 C2-1 "
           "R12-1 Q2-2 C9-2 C10-1 U5-3",
    "HEATER (MQ-2 H -> R10)": "U3-5 R10-2",
    "SENSOR (MQ-2 B -> LM393 IN-)": "U3-4 U3-6 R11-2 C6-2 U4-2",
    "VREF (R9 wiper -> LM393 IN+)": "R9-2 U4-3",
    "COMP_OUT (LM393 OUT -> 555 TR)": "U4-1 LED2-1 R8-1 C7-2 U2-2",
    "LED2 anode": "R3-1 LED2-2",
    "TIMING (555 DC/TH, R4, C4+)": "U2-7 U2-6 R4-3 C4-1",
    "CV": "U2-5 C8-2",
    "555 OUT -> R7": "U2-3 R7-1",
    "Q2 base": "R7-2 R12-2 Q2-1",
    "Q2 collector / opto cathode": "Q2-3 LED1-1 U1-2",
    "LED1 anode": "R1-1 LED1-2",
    "Opto anode": "R2-1 U1-1",
    "Opto MT -> R6": "U1-4 R6-1",
    "GATE": "R6-2 Q1-3",
    "MOTOR (MT2)": "U1-6 Q1-2 R5-2 CN1-2",
    "Snubber R5-C3": "R5-1 C3-2",
    "L1 (MT1, HLK L, fuse in)": "C3-1 Q1-1 U5-1 FH1-1",
    "L (fuse out -> CN2)": "FH2-1 CN2-2",
    "N": "U5-2 CN2-1 CN1-1",
}


def load_netlist(path):
    text = open(path, encoding="utf-8").read()
    try:
        text = json.loads(text)["netlist"]
    except (ValueError, KeyError, TypeError):
        pass
    return text.replace("\r", "")


def parse_nets(netlist):
    nets = {}
    for m in re.finditer(r"\(\n(.*?)\n\)", netlist, re.S):
        lines = m.group(1).split("\n")
        nets[lines[0].strip()] = frozenset(x.split()[0] for x in lines[1:] if x.strip())
    return nets


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    nets = parse_nets(load_netlist(sys.argv[1]))
    got = {pins: name for name, pins in nets.items()}
    ok = True
    for label, pins in EXPECTED.items():
        want = frozenset(pins.split())
        if want in got:
            print(f"PASS  {label:34s} -> {got[want]}")
        else:
            ok = False
            near = [n for n, p in nets.items() if p & want]
            print(f"FAIL  {label:34s} expected {sorted(want)}; pins found in {near}")
    extra = [n for n, p in nets.items() if p not in {frozenset(v.split()) for v in EXPECTED.values()}]
    for n in extra:
        ok = False
        print(f"EXTRA net {n}: {sorted(nets[n])}")
    print(f"\n{len(nets)} nets in design, {len(EXPECTED)} expected -> {'ALL MATCH' if ok else 'MISMATCH'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
