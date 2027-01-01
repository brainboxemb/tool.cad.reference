{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.detail",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.detail.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.detail.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.detail.json)

## Input JSON Schema

What \`drawing.view.detail\` takes: its parent, the region of the parent it shows (on the parent's plane, or as drawn on the sheet), its scale and where it sits.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` parent ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` boundary ` | [` DetailBoundaryParam `](#input-json-schema-type-detailboundaryparam) | No | The region on the parent's plane, in model millimetres from its origin (give this or \`boundary\_mm\`). |  |
| ` boundary_mm ` | [` DetailBoundaryParam `](#input-json-schema-type-detailboundaryparam) | No | The region as drawn round the parent on its sheet, in paper millimetres (give this or \`boundary\`). |  |
| ` place ` | [` PlaceParam `](#input-json-schema-type-placeparam) | No | Where its centre sits on the sheet (right of its parent, a gap past the parent's boundary, when not given). |  |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) | No | Its scale (twice its parent's when not given). |  |


### Referenced types

#### Input JSON Schema type DetailBoundaryParam

` object ` \| ` object `

A detail's region: a circle or a rectangle with its sides along x and y.

- ` oneOf 1 ` — ` object `
    - ` circle ` — ` object ` (required in this object)
        - ` centre ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
        - ` radius ` — ` number ` (required in this object): format: ` "double" `
- ` oneOf 2 ` — ` object `
    - ` rectangle ` — ` object ` (required in this object)
        - ` max ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)
        - ` min ` — [` Point2 `](#input-json-schema-type-point2) (required in this object)

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


#### Input JSON Schema type PlaceParam

` object ` \| ` object `

Where a saved view's centre sits on its sheet, in paper millimetres.

- ` oneOf 1 ` — ` object `: At this point of the sheet, from its lower-left corner.
    - ` at ` — ` array ` of (` number `) (required in this object): minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
- ` oneOf 2 ` — ` object `: Lined up with its parent, this far along the free axis (a projected view only).
    - ` aligned ` — ` number ` (required in this object): format: ` "double" `

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DetailBoundaryParam": {
      "description": "A detail's region: a circle or a rectangle with its sides along x and y.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "circle": {
              "additionalProperties": false,
              "properties": {
                "centre": {
                  "$ref": "#/$defs/Point2"
                },
                "radius": {
                  "format": "double",
                  "type": "number"
                }
              },
              "required": [
                "centre",
                "radius"
              ],
              "type": "object"
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "rectangle": {
              "additionalProperties": false,
              "properties": {
                "max": {
                  "$ref": "#/$defs/Point2"
                },
                "min": {
                  "$ref": "#/$defs/Point2"
                }
              },
              "required": [
                "min",
                "max"
              ],
              "type": "object"
            }
          },
          "required": [
            "rectangle"
          ],
          "type": "object"
        }
      ]
    },
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    },
    "PlaceParam": {
      "description": "Where a saved view's centre sits on its sheet, in paper millimetres.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "At this point of the sheet, from its lower-left corner.",
          "properties": {
            "at": {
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
            "at"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Lined up with its parent, this far along the free axis (a projected view only).",
          "properties": {
            "aligned": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "aligned"
          ],
          "type": "object"
        }
      ]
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.detail` takes: its parent, the region of the parent it shows (on the parent's\nplane, or as drawn on the sheet), its scale and where it sits.",
  "properties": {
    "boundary": {
      "$ref": "#/$defs/DetailBoundaryParam",
      "description": "The region on the parent's plane, in model millimetres from its origin (give this or\n`boundary_mm`)."
    },
    "boundary_mm": {
      "$ref": "#/$defs/DetailBoundaryParam",
      "description": "The region as drawn round the parent on its sheet, in paper millimetres (give this or\n`boundary`)."
    },
    "parent": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    },
    "place": {
      "$ref": "#/$defs/PlaceParam",
      "description": "Where its centre sits on the sheet (right of its parent, a gap past the parent's boundary,\nwhen not given)."
    },
    "scale": {
      "$ref": "#/$defs/DrawingScale",
      "description": "Its scale (twice its parent's when not given)."
    }
  },
  "required": [
    "parent"
  ],
  "title": "DetailParams",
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
parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); boundary: {circle: {centre: [x, y], radius}} or {rectangle: {min: [x, y], max: [x, y]}}, the region on the parent's plane in model mm, or boundary_mm: the same drawn round the parent on its sheet, in paper mm (give one); scale?: "paper:model" (default twice the parent's); place?: {at: [x, y]} (default right of the parent, a gap past its boundary) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, letter, outside?}. A detail view: the parent's region drawn again at its own scale, its lines cut to the region, labelled DETAIL and its letter; the parent shows the region's outline, thin, and the letter beside it. Its parent's settings except its scale; a view made from it, and a shaded one, are not supported yet. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.detail",
  "label": "Detail View",
  "panel": "",
  "params": "parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); boundary: {circle: {centre: [x, y], radius}} or {rectangle: {min: [x, y], max: [x, y]}}, the region on the parent's plane in model mm, or boundary_mm: the same drawn round the parent on its sheet, in paper mm (give one); scale?: \"paper:model\" (default twice the parent's); place?: {at: [x, y]} (default right of the parent, a gap past its boundary) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, letter, outside?}. A detail view: the parent's region drawn again at its own scale, its lines cut to the region, labelled DETAIL and its letter; the parent shows the region's outline, thin, and the letter beside it. Its parent's settings except its scale; a view made from it, and a shaded one, are not supported yet. One undo step; no model is evaluated.",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | input: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: introduced, output: introduced |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
