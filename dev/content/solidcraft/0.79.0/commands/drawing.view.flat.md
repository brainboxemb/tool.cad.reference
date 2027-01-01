{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.flat",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.flat.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.flat.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.flat.json)

## Input JSON Schema

What \`drawing.view.flat\` takes: the sheet, the sheet-metal body whose flat pattern it draws, its scale, where its centre goes and how far it is turned.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` align ` | [` FlatAlignment `](#input-json-schema-type-flatalignment) | No | Resolve a current flat bend or its longest straight outer edge once; cannot be combined with turn. |  |
| ` body ` | ` string ` | No | The sheet-metal body, by name (the last one made when not given). |  |
| ` position_mm ` | [` Point2 `](#input-json-schema-type-point2) | No | Where its centre goes, in paper millimetres from the sheet's lower-left corner (when not given, the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset). |  |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) | No | Its scale (when not given, the largest preset at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block); saved either way. |  |
| ` turn ` | [` QuarterTurn `](#input-json-schema-type-quarterturn) | No |  |  |


### Referenced types

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type FlatAlignment

[` FlatEdgeAlignment `](#input-json-schema-type-flatedgealignment) \| [` FlatBendAlignment `](#input-json-schema-type-flatbendalignment)

A flat view's resolve-once alignment. No flat reference is saved.

- ` anyOf 1 ` — [` FlatEdgeAlignment `](#input-json-schema-type-flatedgealignment)
- ` anyOf 2 ` — [` FlatBendAlignment `](#input-json-schema-type-flatbendalignment)

#### Input JSON Schema type FlatAlignmentAxis

` string `

enum: ` ["horizontal", "vertical"] `


#### Input JSON Schema type FlatBendAlignment

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bend ` | ` integer ` | Yes | A current bend number from sheet.flat\_pattern, numbered from 1, not a persistent reference. | minimum: ` 0 `; format: ` "uint" ` |
| ` to ` | [` FlatAlignmentAxis `](#input-json-schema-type-flatalignmentaxis) | Yes |  |  |


#### Input JSON Schema type FlatEdgeAlignment

` string `

enum: ` ["longest_edge"] `


#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type QuarterTurn

` integer `

How far it is turned on the sheet, counter-clockwise, in degrees: 0 (when not given), 90, 180 or 270. enum: ` [0, 90, 180, 270] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "FlatAlignment": {
      "anyOf": [
        {
          "$ref": "#/$defs/FlatEdgeAlignment"
        },
        {
          "$ref": "#/$defs/FlatBendAlignment"
        }
      ],
      "description": "A flat view's resolve-once alignment. No flat reference is saved."
    },
    "FlatAlignmentAxis": {
      "enum": [
        "horizontal",
        "vertical"
      ],
      "type": "string"
    },
    "FlatBendAlignment": {
      "additionalProperties": false,
      "properties": {
        "bend": {
          "description": "A current bend number from sheet.flat_pattern, numbered from 1, not a persistent reference.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "to": {
          "$ref": "#/$defs/FlatAlignmentAxis"
        }
      },
      "required": [
        "bend",
        "to"
      ],
      "type": "object"
    },
    "FlatEdgeAlignment": {
      "enum": [
        "longest_edge"
      ],
      "type": "string"
    },
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    },
    "QuarterTurn": {
      "description": "How far it is turned on the sheet, counter-clockwise, in degrees: 0 (when not given), 90, 180 or 270.",
      "enum": [
        0,
        90,
        180,
        270
      ],
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.flat` takes: the sheet, the sheet-metal body whose flat pattern it draws, its\nscale, where its centre goes and how far it is turned.",
  "properties": {
    "align": {
      "$ref": "#/$defs/FlatAlignment",
      "description": "Resolve a current flat bend or its longest straight outer edge once; cannot be combined with turn."
    },
    "body": {
      "description": "The sheet-metal body, by name (the last one made when not given).",
      "type": "string"
    },
    "position_mm": {
      "$ref": "#/$defs/Point2",
      "description": "Where its centre goes, in paper millimetres from the sheet's lower-left corner (when not given,\nthe sheet's centre; with its scale fitted, the middle of the room above, below or beside the\ntitle block when that holds it at a larger preset)."
    },
    "scale": {
      "$ref": "#/$defs/DrawingScale",
      "description": "Its scale (when not given, the largest preset at which it keeps the room two rows of dimensions\ntake to the sheet's drawing border and title block); saved either way."
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    },
    "turn": {
      "$ref": "#/$defs/QuarterTurn"
    }
  },
  "required": [
    "sheet"
  ],
  "title": "FlatParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.base\`, \`drawing.view.projected\`, \`drawing.view.auxiliary\`, \`drawing.view.flat\` and \`drawing.view.section\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` scale ` | [` ScaleResult `](#output-json-schema-type-scaleresult) | Yes | The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a projected one. |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` view ` | ` string ` | Yes | The new view. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` letter ` | ` string \| null ` | No | The letter it was given, placed apart from its projection place. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | No | It, when its boundary leaves the sheet's drawing space; it isn't moved back in. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` warnings ` | ` array ` of (` string `) | No | A projected view lined up on the other side of its parent than the one asked for, or a flat pattern view whose perforations have more holes than a sheet draws. |  |


### Structure: ` outside `

- ` Array item ` — [` OutsideResult `](#output-json-schema-type-outsideresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type BoxResult

` object `

A box on the sheet, in paper millimetres.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` min ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OutsideResult

` object `

A view whose boundary leaves its sheet's drawing space, and where it sits.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary_mm ` | [` BoxResult `](#output-json-schema-type-boxresult) | Yes |  |  |
| ` view ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unmeasured ` | ` string \| null ` | No | With nothing to measure, why its boundary is the placeholder's, as \`extents.provenance\` names it in \`drawing.view.inspect\`. |  |


#### Output JSON Schema type ScaleResult

` object `

The scale the view was drawn at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fitted ` | ` boolean ` | Yes | Whether the scale was worked out to fit the sheet rather than given. |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoxResult": {
      "description": "A box on the sheet, in paper millimetres.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "max": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "min": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
    },
    "OutsideResult": {
      "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
      "properties": {
        "boundary_mm": {
          "$ref": "#/$defs/BoxResult"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "unmeasured": {
          "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
          "type": [
            "string",
            "null"
          ]
        },
        "view": {
          "type": "string"
        }
      },
      "required": [
        "view",
        "boundary_mm"
      ],
      "type": "object"
    },
    "ScaleResult": {
      "description": "The scale the view was drawn at.",
      "properties": {
        "factor": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fitted": {
          "description": "Whether the scale was worked out to fit the sheet rather than given.",
          "type": "boolean"
        },
        "text": {
          "type": "string"
        }
      },
      "required": [
        "text",
        "factor",
        "fitted"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.base`, `drawing.view.projected`, `drawing.view.auxiliary`, `drawing.view.flat` and\n`drawing.view.section` return.",
  "properties": {
    "boundary_mm": {
      "$ref": "#/$defs/BoxResult"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "letter": {
      "description": "The letter it was given, placed apart from its projection place.",
      "type": [
        "string",
        "null"
      ]
    },
    "outside": {
      "description": "It, when its boundary leaves the sheet's drawing space; it isn't moved back in.",
      "items": {
        "$ref": "#/$defs/OutsideResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "scale": {
      "$ref": "#/$defs/ScaleResult",
      "description": "The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a\nprojected one."
    },
    "sheet": {
      "type": "string"
    },
    "view": {
      "description": "The new view.",
      "type": "string"
    },
    "warnings": {
      "description": "A projected view lined up on the other side of its parent than the one asked for, or a flat pattern\nview whose perforations have more holes than a sheet draws.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "view",
    "sheet",
    "scale",
    "boundary_mm"
  ],
  "title": "CreateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; body?: a sheet-metal body's name (default the last one made); scale?: "paper:model" (default: the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block; saved either way); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); align?: {bend: number, to: horizontal|vertical} or longest_edge: resolve the current numbered bend or longest exact straight outer edge once, choosing the nearest half-turn-equivalent pose; saves ordinary rotation only, and cannot accompany turn; turn?: 0 (default), 90, 180 or 270 degrees counter-clockwise → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?}. The flat pattern as sheet.flat_pattern reports it: its outlines, cut-outs and pockets (engraved text) as visible lines, pockets not in its top face as hidden lines, bends up as chain lines (long dash, dot) and bends down as double-chain lines (long dash, two dots), narrow. Refused as sheet.flat_pattern refuses the body. One undo step; no model is evaluated. Its slits (cuts with no width, such as a tear relief's) are drawn as visible lines, its roll_lines as narrow solid lines, and its beads' centre lines and footprints as narrow dashed lines, whichever side they stand out of. Its perforations' holes are drawn as visible circles too, cut into the solid or not. They join the sheet after everything else on it, 3 records each, view by view from the top of the sheet down: a view whose holes don't all fit in what is left of the sheet's 100000 records leaves out all of its own, and drawing.check and the view's reason in drawing.scene and drawing.export then say how many, as do this reply's warnings when no sheet could take them.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.flat",
  "label": "Flat Pattern View",
  "panel": "",
  "params": "sheet: id or name; body?: a sheet-metal body's name (default the last one made); scale?: \"paper:model\" (default: the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block; saved either way); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); align?: {bend: number, to: horizontal|vertical} or longest_edge: resolve the current numbered bend or longest exact straight outer edge once, choosing the nearest half-turn-equivalent pose; saves ordinary rotation only, and cannot accompany turn; turn?: 0 (default), 90, 180 or 270 degrees counter-clockwise → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?}. The flat pattern as sheet.flat_pattern reports it: its outlines, cut-outs and pockets (engraved text) as visible lines, pockets not in its top face as hidden lines, bends up as chain lines (long dash, dot) and bends down as double-chain lines (long dash, two dots), narrow. Refused as sheet.flat_pattern refuses the body. One undo step; no model is evaluated. Its slits (cuts with no width, such as a tear relief's) are drawn as visible lines, its roll_lines as narrow solid lines, and its beads' centre lines and footprints as narrow dashed lines, whichever side they stand out of. Its perforations' holes are drawn as visible circles too, cut into the solid or not. They join the sheet after everything else on it, 3 records each, view by view from the top of the sheet down: a view whose holes don't all fit in what is left of the sheet's 100000 records leaves out all of its own, and drawing.check and the view's reason in drawing.scene and drawing.export then say how many, as do this reply's warnings when no sheet could take them.",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | metadata changed | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
