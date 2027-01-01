{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_cut_sheet_parts",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_cut_sheet_parts.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_cut_sheet_parts.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_cut_sheet_parts.json)

## Native command JSON Schema

Adds bodies as parts of a cut sheet, each count times. Result: parts (their ids), warnings. Its reference: model\_reference \{"command": "add\_cut\_sheet\_parts"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string \| object `) | Yes | The bodies: each a body's uid or name, or \{"body", "occurrence", "count", "grain", "coped"\} with the occurrence path that places it, how many of it (the command's count when left out), its grain (length, width or free; a BUILD panel's own, else free, when left out) and, for the template of a coped tube end to wrap round the tube, the end (a or b) |  |
| ` cmd ` | ` "add_cut_sheet_parts" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` at ` | ` array ` of (` number `) | No | Where the first one's middle goes; a free place when left out: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` count ` | ` integer ` | No | How many of each | minimum: ` 1 `; maximum: ` 1000 ` |
| ` face ` | ` string ` | No | The planar face they are seen along, by its topological name (one body only); the largest when left out |  |
| ` flat ` | ` boolean ` | No | Each body's Flat Pattern as its part (its developed blank, outline and bend lines) instead of a face's outline; a sheet-metal body only, and no face | default: ` false ` |
| ` marks ` | ` array ` of (` object `) | No | Sketches whose curves and texts are engraved or scored on the part, laid along the face it is seen along |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` bodies `

- ` Array item ` — ` string \| object `

### Structure: ` marks `

- ` Array item ` — ` object `
    - ` kind ` — ` string ` (required in this object): Engraved or scored; enum: ` ["engrave", "score"] `
    - ` sketch ` — ` string ` (required in this object): A sketch by its uid (F9)

### Upstream examples (not replay-verified)

```json
[
  {
    "bodies": [
      "Side"
    ],
    "cmd": "add_cut_sheet_parts",
    "count": 2,
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds bodies as parts of a cut sheet, each count times. Result: parts (their ids), warnings. Its reference: model_reference {\"command\": \"add_cut_sheet_parts\"}.",
  "examples": [
    {
      "bodies": [
        "Side"
      ],
      "cmd": "add_cut_sheet_parts",
      "count": 2,
      "drawing": "D1"
    }
  ],
  "properties": {
    "at": {
      "description": "Where the first one's middle goes; a free place when left out: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "bodies": {
      "description": "The bodies: each a body's uid or name, or {\"body\", \"occurrence\", \"count\", \"grain\", \"coped\"} with the occurrence path that places it, how many of it (the command's count when left out), its grain (length, width or free; a BUILD panel's own, else free, when left out) and, for the template of a coped tube end to wrap round the tube, the end (a or b)",
      "items": {
        "type": [
          "string",
          "object"
        ]
      },
      "type": "array"
    },
    "cmd": {
      "const": "add_cut_sheet_parts"
    },
    "count": {
      "description": "How many of each",
      "maximum": 1000,
      "minimum": 1,
      "type": "integer"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "face": {
      "description": "The planar face they are seen along, by its topological name (one body only); the largest when left out",
      "type": "string"
    },
    "flat": {
      "default": false,
      "description": "Each body's Flat Pattern as its part (its developed blank, outline and bend lines) instead of a face's outline; a sheet-metal body only, and no face",
      "type": "boolean"
    },
    "marks": {
      "description": "Sketches whose curves and texts are engraved or scored on the part, laid along the face it is seen along",
      "items": {
        "additionalProperties": false,
        "properties": {
          "kind": {
            "description": "Engraved or scored",
            "enum": [
              "engrave",
              "score"
            ],
            "type": "string"
          },
          "sketch": {
            "description": "A sketch by its uid (F9)",
            "type": "string"
          }
        },
        "required": [
          "sketch",
          "kind"
        ],
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "bodies"
  ],
  "title": "add_cut_sheet_parts",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Cut sheets

| Command | Fields | Result |
|---|---|---|
| `add_cut_sheet_parts` | `drawing`, `bodies`, `face` (a planar face of the one body given; its largest when left out), `count` (1 to 1000), `at` (where the first one's middle goes; each in a free place of the sheet when left out, the highest, then leftmost, 5 mm between the cuts, beside the sheet when none is left), `flat`, `marks` | `parts`, `warnings`; undo step `Add component 3 to CutSheet1` or `Add 4 components to CutSheet1` |

### Sheet process profiles > Marks and profile layers

A cut sheet's part takes `marks` (`add_cut_sheet_parts` with the parts,
`edit_cut_sheet_part` in place of the part's):
`[{"sketch":"F9","kind":"engrave"}]`, `kind` `engrave` or `score`. Each
sketch's curves and text outlines (construction curves left out) are laid
on the part along the face it is seen along (on a Flat Pattern part, in its
fixed panel's plane, mirrored for a back view) and placed with it.
`export_cut_sheet` writes them on the part's profile's engrave and score
layers (`ENGRAVE`, `SCORE` for laser sheet and metal; `PRINT`, `SCORE` for
board) and as SVG layers. A Flat Pattern part's bend lines take its
profile's bend layers (`BEND_UP` and `BEND_DOWN` for metal, `CREASE` and
`CREASE_REVERSE` for board, `SCORE` for laser sheet), and a kerf bend's
slits are cut on `CUT_INNER` in place of its line. A part's profile is its
body's sheet rules', else its component's material's, else metal.
`export_die_line` takes `marks` too.

### Insert Sheet Parts > Insert Sheet Parts: Keep Layout

With `keep_layout` the parts are also laid out as the drawing has them, for
the laser and the router; the components stay free to move and join for
assembly:

- A cut sheet in the source sketch's component, as large as the parts' box
  with `layout_margin` round it, each part placed (`add_cut_sheet_parts`'
  `at`) with the middle of its box where the drawing has it: a flat part
  seen along its top face (`sheet_back(0)`, a mirrored copy's
  `sheet_front(0)`), turned back to the drawing's way round when the
  sketch's plane is not seen with the design's X across it; a folded part
  as its blank (`flat`), its Flat Pattern seen from the back, which is the
  blank as drawn.

## Bills of Materials

**Editing a row's owner.** Each `parts_list` row (every view) of one owner
has `owner`: its component's id (`C3`, shared by its occurrences) or, for
a body listed on its own, the body's (`F7.b0`); and `edit`:
`part_number`, `supplier` and, in `properties`, each column's key, each
the `{set, key}` to `set_property` with that owner (the set the owner
stores it in, its own sets first; else the set `Set/Key` names; else the
set the design keeps that key in; else `Identity`), or null for a value
worked out or a library's alone (`Computed`, `Library`, `Mass`,
`Designation`, `Version`…), which stays read-only. A row combining several
owners (Group identical parts, or equal library parts: [The parts
list](linked-designs.md#the-parts-list)) has `owners`, their count, and no
`edit`.
A component's own `Supplier` comes before its library's, which
`Library/Supplier` and `supplier_parts` keep. A body listed on its own has
its own `part_number`, `supplier` and property columns, a standing
`Identity/Part number` in `property_sets`, and a drawing's parts list's
body row reads them. The project's part numbering is in [Part
numbering](documents.md#part-numbering) (`bom_cell_target` in
`document/properties.rs`).
**Flat Pattern parts on cut sheets.** `add_cut_sheet_parts` with `"flat": true`
put the bodies' Flat Patterns on a cut sheet: [Flat Pattern parts, marks and
tears](manufacturing.md#flat-pattern-parts-marks-and-tears).

### Cut sheets > Flat Pattern parts, marks and tears

- **Flat Pattern parts.** `add_cut_sheet` and `add_cut_sheet_parts` take
  `"flat": true`: each body's part is then its Flat Pattern instead of a
  face's silhouette (`flat` in the file's part and in the queries): its
  developed blank from the body's own Flat Pattern settings and side, its
  outline (each region's exterior and holes, pieces of one line or circle
  joined again) as cut edges on `CUT_OUTER` and `CUT_INNER`, and its
  bends' centre lines on `BEND_UP` and `BEND_DOWN` as the Flat Pattern's
  DXF has them (in the SVG, layers of open paths). A flat part takes no
  `face` (refused in `add_cut_sheet_parts` and `edit_cut_sheet_part`).
  Adding a body whose pattern cannot be developed is refused with the
  reason; a flat part whose body is gone or whose pattern cannot be
  developed stays on the sheet with a warning (`component 2 (Body1): ...`), as
  a missing part does. `export_cut_sheet` answers `bends` too. Example:
  [Bill of Materials kinds and the Sheet Metal
  list](drawing-annotations.md#bills-of-materials).

- **Marks.** A part takes `marks` (`add_cut_sheet_parts` with the parts,
  `edit_cut_sheet_part` in place of the part's):
  `[{"sketch":"F9","kind":"engrave"}]`, `kind` `engrave` or `score`. Each
  sketch's curves and text outlines (construction curves left out) are
  laid on the part along the face it is seen along (on a Flat Pattern
  part, in its fixed panel's plane, mirrored for a back view) and placed
  with it; `export_cut_sheet` writes them on the part's profile's engrave
  and score layers and as SVG layers. A Flat Pattern part's bend lines
  take its profile's bend layers, and a kerf bend's slits are cut on
  `CUT_INNER` in place of its line; the layers of each profile are in
  [Marks, profile layers and Flat Pack
  editing](sheet-metal.md#marks-and-profile-layers).
