{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "board_options",
  "type": "reference",
  "url": "/mitcad/0.86.0/queries/board_options.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.86.0/queries/board_options.json)

Circuit boards from .kicad\_pcb files

## Native reference text

Circuit boards from .kicad_pcb files

| Query | Fields | Result |
|---|---|---|
| `board_options` | `component` | `component`, `holes`, `copper`, `silkscreen`, `stand_ins`, `bom_excluded`, `path` (the link's), `file` (its name) |

## Circuit boards: stand-ins and parts left out of the BOM

Two options of a linked board ([Circuit boards from .kicad_pcb
files](#circuit-boards-from-kicad_pcb-files-mitcad2648)), so that it shows
the clearance its parts take in an enclosure. `insert_board` and
`set_board_options` take them, the `board_options` query and the
`components` query's `board` give them, and the link keeps them
(`BoardLink`):

| Field | Default | What it does |
|---|---|---|
| `stand_ins` | true | A footprint of the bill of materials without a 3D model that can be read has a stand-in 1 mm high of its outline. false: it does not come in (no component), a line saying so: `H1: it has no 3D model, and stand-ins are off, so it does not come in`. |
| `bom_excluded` | false | The footprints left out of the bill of materials (`exclude_from_bom`, not `board_only`) come in too, with their 3D models; their component's `Bill of Materials / BOM Structure` is `Reference` (source `pcb`), so no quantity counts them. One whose model cannot be read stays out, stand-ins on or not: `C2: its 3D model's file is not found, so this part left out of the bill of materials does not come in`. Footprints only of the board (logos, fiducials) never come in. |

## Replace Component with a STEP, IGES or board file

`replace_component`'s `path` takes, beside a design file, a STEP or IGES
file (`.step`, `.stp`, `.iges`, `.igs`, any case) and a circuit board's
`.kicad_pcb`:

- **Board:** the file is linked as `insert_board` links it, read with the
  replaced component's board options (`board_options`) when it was a
  board, else with `insert_board`'s defaults; the link records the new
  path (relative to `base` as `insert_board` records it), so a board
  whose file moved is linked to it again. `link` left out or true;
  `link: false` is refused ("a circuit board stays linked to its file; it
  cannot come in as a copy").
