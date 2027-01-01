{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.section",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.section.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.section.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.section.json)

## Input JSON Schema

What \`drawing.view.section\` takes: its parent, the cutting line drawn across the parent, and where it sits.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` parent ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes | An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms. |  |
| ` cut_only ` | [` CutOnly `](#input-json-schema-type-cutonly) | No | Show only the hatched cut faces, with nothing of what lies behind them, for a line of kind \`full\` (when not given, the whole part behind the cut). \`revolved\` turns them into the parent view at the cutting line, and takes no \`place\`; \`removed\` puts them at \`place\`. |  |
| ` line ` | [` CuttingLineParam `](#input-json-schema-type-cuttinglineparam) | No | The cutting line on the parent's plane, in model millimetres from its origin (give this or \`line\_mm\`). |  |
| ` line_mm ` | [` CuttingLineParam `](#input-json-schema-type-cuttinglineparam) | No | The same line as drawn across the parent on its sheet, its points in paper millimetres (give this or \`line\`). |  |
| ` place ` | [` PlaceParam `](#input-json-schema-type-placeparam) | No | Where it sits: a point (when not given, where the projected view looking its way would sit, lined up with its parent, a gap past the parent's boundary). |  |


### Referenced types

#### Input JSON Schema type ArrowSide

` string `

The side of the line, walked from its first point, its arrows point to: the side kept and seen. enum: ` ["left", "right"] `


#### Input JSON Schema type CutOnly

` string `

Where a section that shows its cut faces alone puts them: turned into its parent view at the cutting line, or at a place of its own. enum: ` ["revolved", "removed"] `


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

#### Input JSON Schema type SectionKind

` string `

full: one straight cut; half: a cut to the middle that turns away from its arrows; offset: a stepped cut; aligned is refused as not supported yet. enum: ` ["full", "half", "offset", "aligned"] `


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
    "CutOnly": {
      "description": "Where a section that shows its cut faces alone puts them: turned into its parent view at the cutting line, or at a place of its own.",
      "enum": [
        "revolved",
        "removed"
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
    },
    "SectionKind": {
      "description": "full: one straight cut; half: a cut to the middle that turns away from its arrows; offset: a stepped cut; aligned is refused as not supported yet.",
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
    "cut_only": {
      "$ref": "#/$defs/CutOnly",
      "description": "Show only the hatched cut faces, with nothing of what lies behind them, for a line of kind\n`full` (when not given, the whole part behind the cut). `revolved` turns them into the parent\nview at the cutting line, and takes no `place`; `removed` puts them at `place`."
    },
    "line": {
      "$ref": "#/$defs/CuttingLineParam",
      "description": "The cutting line on the parent's plane, in model millimetres from its origin (give this or\n`line_mm`)."
    },
    "line_mm": {
      "$ref": "#/$defs/CuttingLineParam",
      "description": "The same line as drawn across the parent on its sheet, its points in paper millimetres (give\nthis or `line`)."
    },
    "parent": {
      "$ref": "#/$defs/DrawingViewId",
      "description": "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms."
    },
    "place": {
      "$ref": "#/$defs/PlaceParam",
      "description": "Where it sits: a point (when not given, where the projected view looking its way would sit,\nlined up with its parent, a gap past the parent's boundary)."
    }
  },
  "required": [
    "parent"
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
parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); line: {kind: full|half|offset|aligned, points: 2 to 32 [x, y] on the parent's plane in model mm (full 2, half and aligned 3, offset an even number from 4), arrows: left|right, the side of the line walked from its first point that is kept and seen}, or line_mm: the same line drawn across the parent on its sheet, its points in paper mm (give one); place?: {at: [x, y]} (default: where the projected view looking its way would sit, lined up with its parent, its boundary 20 mm past the parent's: away from the arrows in third angle, towards them in first; where that shares paper with another view on the sheet or leaves its drawing space, moved on along that side, away from the parent and still lined up with it, past the views in its way, 20 mm past each; with no clear place that way it stays at the first, for drawing.check to list); cut_only?: revolved|removed, to show only the hatched cut faces and nothing behind them, for a line of kind full: revolved turns them into the parent view at the line (no letter, no line drawn, no place: they stay at the line as the parent moves and the part changes), removed puts them at place and names them with the line's letter → {view, sheet: its parent's, scale: its parent's, boundary_mm, letter?, outside?}. A view of the parent's model cut along the line, looking the arrows' way; its scale and display settings follow its parent. Full, half and offset sections are supported so far; aligned and shaded section views are refused as "not supported yet". The line is saved with this view, on the parent, so it moves and scales with the parent: this is the way to draw a section line, never a free line, sketch or text on the sheet; drawing.view.edit's set.line moves the cut, checked for kind and shape as a new line is, but kept when it misses the part: the view then shows its placeholder (provenance cut_away, or not_cut for one of its cut faces alone) until the line crosses the part again. One undo step; the design is unchanged.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.section",
  "label": "Section View",
  "panel": "",
  "params": "parent: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); line: {kind: full|half|offset|aligned, points: 2 to 32 [x, y] on the parent's plane in model mm (full 2, half and aligned 3, offset an even number from 4), arrows: left|right, the side of the line walked from its first point that is kept and seen}, or line_mm: the same line drawn across the parent on its sheet, its points in paper mm (give one); place?: {at: [x, y]} (default: where the projected view looking its way would sit, lined up with its parent, its boundary 20 mm past the parent's: away from the arrows in third angle, towards them in first; where that shares paper with another view on the sheet or leaves its drawing space, moved on along that side, away from the parent and still lined up with it, past the views in its way, 20 mm past each; with no clear place that way it stays at the first, for drawing.check to list); cut_only?: revolved|removed, to show only the hatched cut faces and nothing behind them, for a line of kind full: revolved turns them into the parent view at the line (no letter, no line drawn, no place: they stay at the line as the parent moves and the part changes), removed puts them at place and names them with the line's letter → {view, sheet: its parent's, scale: its parent's, boundary_mm, letter?, outside?}. A view of the parent's model cut along the line, looking the arrows' way; its scale and display settings follow its parent. Full, half and offset sections are supported so far; aligned and shaded section views are refused as \"not supported yet\". The line is saved with this view, on the parent, so it moves and scales with the parent: this is the way to draw a section line, never a free line, sketch or text on the sheet; drawing.view.edit's set.line moves the cut, checked for kind and shape as a new line is, but kept when it misses the part: the view then shows its placeholder (provenance cut_away, or not_cut for one of its cut faces alone) until the line crosses the part again. One undo step; the design is unchanged.",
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
| 0.76.0 | metadata changed | input: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
