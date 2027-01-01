{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "board_options",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/board_options.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/board_options.json)

Circuit boards

## Upstream example (not replay-verified)

```json
{
  "component": "C2",
  "query": "board_options"
}
```

## Native reference text

Circuit boards

| Query | Fields | Result |
|---|---|---|
| `board_options` | `component` | `component`, `holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`, `path` (the link's), `file` (its name). Refused for a component that is not a linked board (`<name> is not a linked circuit board`) |

## Replace Component

- **The replacement.** A design file or library part is inserted as
  `insert_component` inserts it (a library part in its `config` row, with
  `parameters` an open table's options), its features moved before the
  old component's first feature, so that what joins to it comes after it.
  Another component of the design is used as it is, and must be made
  before the features that join to the old one (`New is made after Joint1
  on the timeline; move it before Joint1 first`).
  - **A STEP or IGES file** comes in as `import_file` with `wrap` brings
    it in (Import's New Component): a copy in a new component named after
    the file, placed in the active component, then put in the old one's
    places as a design is. `structure` says how a STEP assembly comes in.
    A STEP or IGES file is never linked: `link` left out or false; `link:
    true` is refused ("a STEP or IGES file comes in as a copy; it cannot
    be linked"). A changed file is not followed: replace the component
    again.
  - **A board** (`.kicad_pcb`) is linked as `insert_board` links it, read
    with the replaced component's board options (`board_options`) when it
    was a board, else with `insert_board`'s defaults; the link records the
    new path (relative to `base` as `insert_board` records it), so a board
    whose file moved is linked to it again. `link` left out or true;
    `link: false` is refused ("a circuit board stays linked to its file;
    it cannot come in as a copy").
  - What used the old component's geometry is re-pointed as for a design
    file (the old base feature read as the new one's, its faces by their
    names, else by place, else marked), with the same answer.

### Circuit boards > Board stand-ins and the BOM

Two options of a linked board, so that it shows the clearance its parts
take in an enclosure. `insert_board` and `set_board_options` take them,
the `board_options` query and the `components` query's `board` give
them, and the link keeps them (`BoardLink`):

| Field | Default | What it does |
|---|---|---|
| `stand_ins` | true | A footprint of the bill of materials without a 3D model that can be read has a stand-in 1 mm high of its outline. false: it does not come in (no component), a line saying so: `H1: it has no 3D model, and stand-ins are off, so it does not come in`. |
| `bom_excluded` | false | The footprints left out of the bill of materials (`exclude_from_bom`, not `board_only`) come in too, with their 3D models; their component's `Bill of Materials / BOM Structure` is `Reference` (source `pcb`), so no quantity counts them. One whose model cannot be read stays out, stand-ins on or not: `C2: its 3D model's file is not found, so this part left out of the bill of materials does not come in`. Footprints only of the board (logos, fiducials) never come in. |
