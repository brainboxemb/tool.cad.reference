{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.view.section",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.view.section.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.view.section.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.view.section.json)

## Input JSON Schema

What \`drawing.view.section\` takes: its parent, the cutting line drawn across the parent, and where it sits.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` line ` | [` CuttingLineParam `](#input-json-schema-type-cuttinglineparam) | Yes |  |  |
| ` parent ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |
| ` place ` | [` PlaceParam `](#input-json-schema-type-placeparam) | No | Where it sits: a point (when not given, where the projected view looking its way would sit, lined up with its parent, a gap past the parent's boundary). |  |


### Referenced types

#### Input JSON Schema type ArrowSide

` string `

The side of the line, walked from its first point, its arrows point to: the side kept and seen. enum: ` ["left", "right"] `


#### Input JSON Schema type CuttingLineParam

` object `

A section view's cutting line, as the drawing saves it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | [` ArrowSide `](#input-json-schema-type-arrowside) | Yes |  |  |
| ` kind ` | [` SectionKind `](#input-json-schema-type-sectionkind) | Yes |  |  |
| ` points ` | ` array ` of ([` Point2 `](#input-json-schema-type-point2)) | Yes | 2 to 32 points on the parent view's plane, in model millimetres from its origin: full 2, half and aligned 3, offset an even number from 4. | minItems: ` 2 `; maxItems: ` 32 ` |


#### Input JSON Schema type DrawingViewId

` string `

A view's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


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

#### Input JSON Schema type SectionKind

` string `

full: one straight cut (the only kind supported so far); half, offset and aligned are refused as not supported yet. enum: ` ["full", "half", "offset", "aligned"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ArrowSide": {
      "description": "The side of the line, walked from its first point, its arrows point to: the side kept and seen.",
      "enum": [
        "left",
        "right"
      ],
      "type": "string"
    },
    "CuttingLineParam": {
      "additionalProperties": false,
      "description": "A section view's cutting line, as the drawing saves it.",
      "properties": {
        "arrows": {
          "$ref": "#/$defs/ArrowSide"
        },
        "kind": {
          "$ref": "#/$defs/SectionKind"
        },
        "points": {
          "description": "2 to 32 points on the parent view's plane, in model millimetres from its origin: full 2, half\nand aligned 3, offset an even number from 4.",
          "items": {
            "$ref": "#/$defs/Point2"
          },
          "maxItems": 32,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "kind",
        "points",
        "arrows"
      ],
      "type": "object"
    },
    "DrawingViewId": {
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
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
    },
    "SectionKind": {
      "description": "full: one straight cut (the only kind supported so far); half, offset and aligned are refused as not supported yet.",
      "enum": [
        "full",
        "half",
        "offset",
        "aligned"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.section` takes: its parent, the cutting line drawn across the parent, and\nwhere it sits.",
  "properties": {
    "line": {
      "$ref": "#/$defs/CuttingLineParam"
    },
    "parent": {
      "$ref": "#/$defs/DrawingViewId"
    },
    "place": {
      "$ref": "#/$defs/PlaceParam",
      "description": "Where it sits: a point (when not given, where the projected view looking its way would sit,\nlined up with its parent, a gap past the parent's boundary)."
    }
  },
  "required": [
    "parent",
    "line"
  ],
  "title": "SectionParams",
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


### Structure: ` outside `

- ` Array item ` — [` OutsideResult `](#output-json-schema-type-outsideresult)

### Structure: ` param_warnings `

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
parent: a saved view's id; line: {kind: full|half|offset|aligned, points: 2 to 32 [x, y] on the parent's plane in model mm (full 2, half and aligned 3, offset an even number from 4), arrows: left|right, the side of the line walked from its first point that is kept and seen}; place?: {at: [x, y]} (default: where the projected view looking its way would sit, lined up with its parent, its boundary 20 mm past the parent's: away from the arrows in third angle, towards them in first; where that shares paper with another view on the sheet or leaves its drawing space, moved on along that side, away from the parent and still lined up with it, past the views in its way, 20 mm past each; with no clear place that way it stays at the first, for drawing.check to list) → {view, sheet: its parent's, scale: its parent's, boundary_mm, letter, outside?}. A view of the parent's model cut along the line, looking the arrows' way; its scale and display settings follow its parent. Only full sections are supported so far; half, offset, aligned and shaded section views are refused as "not supported yet". The line is saved with this view, on the parent, so it moves and scales with the parent: this is the way to draw a section line, never a free line, sketch or text on the sheet; there is no command yet to move the cut, so a changed cut is a new section view (delete the old one). One undo step; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.section",
  "label": "Section View",
  "panel": "",
  "params": "parent: a saved view's id; line: {kind: full|half|offset|aligned, points: 2 to 32 [x, y] on the parent's plane in model mm (full 2, half and aligned 3, offset an even number from 4), arrows: left|right, the side of the line walked from its first point that is kept and seen}; place?: {at: [x, y]} (default: where the projected view looking its way would sit, lined up with its parent, its boundary 20 mm past the parent's: away from the arrows in third angle, towards them in first; where that shares paper with another view on the sheet or leaves its drawing space, moved on along that side, away from the parent and still lined up with it, past the views in its way, 20 mm past each; with no clear place that way it stays at the first, for drawing.check to list) → {view, sheet: its parent's, scale: its parent's, boundary_mm, letter, outside?}. A view of the parent's model cut along the line, looking the arrows' way; its scale and display settings follow its parent. Only full sections are supported so far; half, offset, aligned and shaded section views are refused as \"not supported yet\". The line is saved with this view, on the parent, so it moves and scales with the parent: this is the way to draw a section line, never a free line, sketch or text on the sheet; there is no command yet to move the cut, so a changed cut is a new section view (delete the old one). One undo step; the design is unchanged.",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.view.section.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.view.section.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.view.section.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.view.section.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.view.section.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/drawing.view.section.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.view.section.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.view.section.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.view.section.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
