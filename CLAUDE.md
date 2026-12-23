# CLAUDE.md: CO₂ laser fume extractor auto-switch

An MQ-2 smoke sensor drives an LM393 comparator, which starts an NE555 off-delay timer. The timer drives Q2, which switches a MOC3083 zero-cross opto that fires a BTB16 triac to run the extractor motor. Power comes from an HLK-PM01 (230 VAC to 5 V). The design was rebuilt in EasyEDA Pro from the reference PDF.

## Files

| Path | What it is |
|---|---|
| `SCH_Schematic1_2026-11-22.pdf` | **Reference schematic. This is the source of truth for every connection.** |
| `BOM_Board1_PCB1_2026-06-02.xlsx` | **Wrong board** (ATmega328P/MAX485). Do not use it. |
| `Gerber_PCB1_2026-10-22.zip` | **Original Gerber of this board.** The PCB was rebuilt from it (see `docs/pcb-notes.md`). |
| `docs/connection-check.md` | Net-by-net check against the PDF (currently 21/21 PASS). |
| `docs/parts-choices.md` | Chosen LCSC parts, stock and notes. |
| `docs/creepage-check.md` | Mains/5 V creepage measurements and suggested fixes. |
| `docs/pcb-notes.md` | How PCB1 was rebuilt from the Gerber, and the remaining differences. |
| `docs/design-notes.md` | How the circuit works and open review findings (mains-rated resistors, R4 DISCH short, and so on). |
| `tools/check_netlist.py` | Compares an exported netlist with the expected nets. |

## EasyEDA project (the only one to edit)

- Client: EasyEDA Pro desktop 4.1.128 (half-offline), reached through the `easyeda-gateway` MCP.
- Project: "AUTOMATICALLY activates my CO₂ LASER fume extractor". Internal name `CO2-Laser-Fume-Extractor-Auto`, UUID `2b9d25cb807fa0ffe687759d46ca7cea2e4b3207ef2f02ce130ce28d9a93a982`.
- Board1, Schematic1 (`8ea479c3017577da`), page P1 (`fa3d845890fcda58`), PCB1 (`cfed2af3bee41896`).
- Before editing, run `eda_project get_status` and confirm this project is open. Do not touch other projects.

## Rules

- The connections must stay identical to the PDF. After any wiring change:
  1. Run `eda_check get_netlist`.
  2. Run `python3 tools/check_netlist.py <saved result file>`; it must print ALL MATCH.
  3. Run `eda_check run_drc target=schematic`; it must report 0 errors.
- Keep it looking like the PDF: 5 V rail along the top, GND symbols in a row at the bottom, signal flowing left to right, and no net-name text on wires. Only 5V, GND and N are named (flags and labels).
- Every part keeps its LCSC number (see `docs/parts-choices.md`). U4 deliberately uses the LM393D symbol with part number LM393DR2G / C7955.
- Leave the review findings in `docs/design-notes.md` unfixed unless the user asks. The schematic is meant to match the PDF exactly.

## EasyEDA API lessons (from building this sheet)

- Coordinates are in units of 10 mil, and **Y points up**. The A4 sheet spans x 0–1170 and y 0–827.
- **Draw wires with `eda.sch_PrimitiveWire.create([...])` via `eda_script`, not `eda_schematic add_wires`.** The add_wires (source API) path does not join T-junctions, so nets stay connected only through explicit wire net names, and those names print on the sheet. The canvas `create` call splits and joins wires at endpoints automatically.
- Draw one segment per call, so that junction points become segment endpoints. A crossing without a shared endpoint stays unconnected; that is intended.
- Net labels (`add_net_label`) must sit exactly on a wire endpoint. Redrawing a wire detaches an existing label, so re-add it.
- No-connect: `pin.setState_NoConnected(true)` on objects from `getAllPinsByPrimitiveId`.
- Text attributes (designator, name, value): `eda.sch_PrimitiveAttribute.getAll(componentId)`, then `.modify(id, {x, y, fontSize, valueVisible})`.
- Previews: EasyEDA can only write image files to `~/Downloads`, which Claude cannot read, and it fails on paths containing "₂". Instead, use `eda_script` with `eda.sch_Document.renderRegion({projectId, schematicName:'Schematic1', pageName:'P1', region, width:2200, format:'png'})` and return base64. The large result is saved to a file; decode it with Python into the scratchpad and Read the PNG.
- `lib_Device.getByLcscIds('Cxxxx')` and then `sch_PrimitiveComponent.create(dev, x, y, undefined, rot, mirror, true, true)` places a part. Read its pins back afterwards, because rotation and mirroring change where they land.

## PCB lessons

- PCB units are mil, Y up. The Gerber/FlyingProbe origin is the board's top-left corner with Y negative downward, so probe coordinates (mil) can be used directly.
- Vias created after the tracks they join may not register as connections. Nudge each via (modify x by +0.5 and back), then re-check `eda_check get_unrouted`.
- A board cutout cannot be a Fill on layer 11. Use a closed `pcb_PrimitivePolyline` on layer 11.
- The top silkscreen is free primitives copied from the Gerber; the footprints carry no silkscreen (see `docs/pcb-notes.md`, item 4). If a part moves, its outline does not follow, so redraw it.
- Silkscreen cannot be drawn with `pcb_PrimitiveLine` (create fails on layer 3). Use `pcb_PrimitivePolyline.create('', 3, polygon, width)` and `pcb_PrimitiveFill.create(3, polygon, '')`.
- To edit a project footprint, open it with `lib_Footprint.openInEditor`, change it with the `pcb_Primitive*` APIs, then `pcb_Document.save(footprintUuid)`. `lib_Footprint.updateDocumentSource` returns false and changes nothing.
- After any PCB edit: rebuild the pours, save, and run `eda_check run_drc target=pcb` (it must report 0 errors) and `get_unrouted` (it must report 0).
