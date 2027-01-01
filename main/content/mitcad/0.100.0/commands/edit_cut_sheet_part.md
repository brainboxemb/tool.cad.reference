{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_cut_sheet_part",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_cut_sheet_part.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_cut_sheet_part.json)

Cut sheets

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_cut_sheet_part.json)

## Native command JSON Schema

Moves, turns or reorients a part; what is given changes. Its reference: model\_reference \{"command": "edit\_cut\_sheet\_part"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_cut_sheet_part" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The cut sheet: its id (D1) or name |  |
| ` part ` | ` integer ` | Yes | The part by its id |  |
| ` face ` | ` string \| null ` | No | A planar face of its body it is seen along, by its topological name; null for the largest |  |
| ` grain ` | ` string \| null ` | No | Its grain when nested: along its longer or its shorter side, or free to turn; null: a BUILD panel's own, else free | enum: ` ["length", "width", "free", null] ` |
| ` marks ` | ` array ` of (` object `) | No | Sketches whose curves and texts are engraved or scored on the part, laid along the face it is seen along |  |
| ` move ` | ` array ` of (` number `) | No | Moved by this: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` place ` | ` array ` of (` number `) | No | Its new place: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` rotation ` | ` number ` | No | Its angle, degrees counter-clockwise |  |
| ` turn ` | ` number ` | No | Turned by this many degrees more (90: a quarter turn left) |  |


### Structure: ` marks `

- ` Array item ` — ` object `
    - ` kind ` — ` string ` (required in this object): Engraved or scored; enum: ` ["engrave", "score"] `
    - ` sketch ` — ` string ` (required in this object): A sketch by its uid (F9)

### Structure: ` move `

- ` Array item ` — ` number `

### Structure: ` place `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "edit_cut_sheet_part",
    "drawing": "D1",
    "part": 2,
    "turn": 90
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves, turns or reorients a part; what is given changes. Its reference: model_reference {\"command\": \"edit_cut_sheet_part\"}.",
  "examples": [
    {
      "cmd": "edit_cut_sheet_part",
      "drawing": "D1",
      "part": 2,
      "turn": 90
    }
  ],
  "properties": {
    "cmd": {
      "const": "edit_cut_sheet_part"
    },
    "drawing": {
      "description": "The cut sheet: its id (D1) or name",
      "type": "string"
    },
    "face": {
      "description": "A planar face of its body it is seen along, by its topological name; null for the largest",
      "type": [
        "string",
        "null"
      ]
    },
    "grain": {
      "description": "Its grain when nested: along its longer or its shorter side, or free to turn; null: a BUILD panel's own, else free",
      "enum": [
        "length",
        "width",
        "free",
        null
      ],
      "type": [
        "string",
        "null"
      ]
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
    },
    "move": {
      "description": "Moved by this: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "part": {
      "description": "The part by its id",
      "type": "integer"
    },
    "place": {
      "description": "Its new place: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "rotation": {
      "description": "Its angle, degrees counter-clockwise",
      "type": "number"
    },
    "turn": {
      "description": "Turned by this many degrees more (90: a quarter turn left)",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "part"
  ],
  "title": "edit_cut_sheet_part",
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
| `edit_cut_sheet_part` | `drawing`, `part`, `place` or `move` (`[dx, dy]`), `rotation` (degrees) or `turn` (degrees more: 90 a quarter turn left, -90 right), `face` (null: the largest), `marks` (in place of the part's), `grain` (`length`, `width` or `free`; null: a BUILD panel's own, else free) | undo step `Move component 3 of CutSheet1`, `Turn component 3 of CutSheet1` or `Edit component 3 of CutSheet1` |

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

## Cut sheets

```json
[{"cmd": "add_cut_sheet", "width": 600, "height": 300,
  "bodies": ["Rib 3", "Spar"], "count": 2},
 {"cmd": "edit_cut_sheet_part", "drawing": "CutSheet1", "part": 2, "turn": 90},
 {"cmd": "export_cut_sheet", "drawing": "CutSheet1", "path": "ribs.dxf", "labels": true}]
```

### Cut sheets > Cut sheet parts

A body in `bodies` is its uid or name (`"F2.b0"`, `"Rib 3"`), or
`{"body", "occurrence", "count", "grain"}` with the occurrence that places
it (a path from the cut sheet's component, `"O2/O5"`; left out, wherever it
is shown), its own count (the command's `count` when left out) and its
grain (as `edit_cut_sheet_part`'s). Refused:
a body without a planar face (`Body1 has no planar face to lie on`), a
face that is not a planar face of its body, a body that shows nothing
along the face's normal, a face with several bodies, a count of 0 or over
1000, a material of no size or over 100 m, a kerf outside 0 to 10 mm
(`the kerf must be from 0 to 10 mm, got 12`), and a cut sheet's views,
sheets, notes, templates or revisions (`CutSheet1 is a cut sheet: it
holds parts only, on one sheet`).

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
