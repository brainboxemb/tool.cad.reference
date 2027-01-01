{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.standard",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.view.standard.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.view.standard.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.view.standard.json)

## Input JSON Schema

What \`drawing.view.standard\` takes: the sheet, and how its standard views are drawn and spaced.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sheet ` | ` string ` | Yes | The sheet, by id or name. |  |
| ` gap_mm ` | ` number ` | No | The least paper gap from each view to the sheet's border and title block, 0 to 1000 mm (when not given, the room one row of dimensions takes, with the main view at most a third of the sheet's width, down to two thirds of the scale at which they fit 20 mm apart; else 20 mm between the views and none to the border); the views keep twice it between them. | format: ` "double" ` |
| ` iso ` | ` boolean ` | No | Whether an isometric view goes in the fourth corner (true when not given). |  |
| ` scale ` | [` DrawingScale `](#input-json-schema-type-drawingscale) | No | The scale they are all drawn at (when not given, the largest preset at which they keep \`gap\_mm\` to the sheet's border and title block and twice it between them); saved either way. |  |
| ` view ` | [` DrawingView `](#input-json-schema-type-drawingview) | No | Which way the main view looks (front when not given); the other two are projected from it. |  |


### Referenced types

#### Input JSON Schema type DrawingScale

` string `

The scale as paper:model text, such as "1:2" or "5:1", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block. pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `


#### Input JSON Schema type DrawingView

` string ` \| ` object ` \| ` object `

Which way the view looks: a named view (front when not given; iso is iso\_front\_right), or \{direction, up, origin?\}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or \{saved\}: the way the design's named view of that name looks now, without its zoom or perspective.

- ` anyOf 1 ` — ` string `: enum: ` ["front", "back", "top", "bottom", "left", "right", "iso_front_right", "iso_front_left", "iso_back_right", "iso_back_left", "iso"] `
- ` anyOf 2 ` — ` object `
    - ` direction ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` origin ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` up ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
- ` anyOf 3 ` — ` object `
    - ` saved ` — ` string ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingScale": {
      "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1; spaces round each number are ignored. When not given, the largest preset scale at which the view keeps the room two rows of dimensions take to the sheet's drawing border and title block.",
      "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*:[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[0-9]+(\\.[0-9]+)?[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
      "type": "string"
    },
    "DrawingView": {
      "anyOf": [
        {
          "enum": [
            "front",
            "back",
            "top",
            "bottom",
            "left",
            "right",
            "iso_front_right",
            "iso_front_left",
            "iso_back_right",
            "iso_back_left",
            "iso"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "direction": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "origin": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "up": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "direction",
            "up"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "saved": {
              "type": "string"
            }
          },
          "required": [
            "saved"
          ],
          "type": "object"
        }
      ],
      "description": "Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given); or {saved}: the way the design's named view of that name looks now, without its zoom or perspective."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.standard` takes: the sheet, and how its standard views are drawn and spaced.",
  "properties": {
    "gap_mm": {
      "description": "The least paper gap from each view to the sheet's border and title block, 0 to 1000 mm (when not given,\nthe room one row of dimensions takes, with the main view at most a third of the sheet's width, down to two\nthirds of the scale at which they fit 20 mm apart; else 20 mm between the views and none to the border); the\nviews keep twice it between them.",
      "format": "double",
      "type": "number"
    },
    "iso": {
      "description": "Whether an isometric view goes in the fourth corner (true when not given).",
      "type": "boolean"
    },
    "scale": {
      "$ref": "#/$defs/DrawingScale",
      "description": "The scale they are all drawn at (when not given, the largest preset at which they keep `gap_mm` to the\nsheet's border and title block and twice it between them); saved either way."
    },
    "sheet": {
      "description": "The sheet, by id or name.",
      "type": "string"
    },
    "view": {
      "$ref": "#/$defs/DrawingView",
      "description": "Which way the main view looks (front when not given); the other two are projected from it."
    }
  },
  "required": [
    "sheet"
  ],
  "title": "StandardParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.standard\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` right ` | ` string ` | Yes | The view beside it, lined up with it: its right view in the drawing's projection. |  |
| ` scale ` | [` ScaleResult `](#output-json-schema-type-scaleresult) | Yes | The scale they all draw at. |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` top ` | ` string ` | Yes | The view above or below it, lined up with it: its top view in the drawing's projection. |  |
| ` view ` | ` string ` | Yes | The main view, a base view. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` iso ` | ` string \| null ` | No | The isometric view, a base view of its own, when one was asked for. |  |
| ` outside ` | ` array ` of ([` OutsideResult `](#output-json-schema-type-outsideresult)) | No | Those whose boundary leaves the sheet's drawing space or lies over its title block, at a given scale that doesn't fit; none is moved back in. |  |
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
  "description": "What `drawing.view.standard` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "iso": {
      "description": "The isometric view, a base view of its own, when one was asked for.",
      "type": [
        "string",
        "null"
      ]
    },
    "outside": {
      "description": "Those whose boundary leaves the sheet's drawing space or lies over its title block, at a\ngiven scale that doesn't fit; none is moved back in.",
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
    "right": {
      "description": "The view beside it, lined up with it: its right view in the drawing's projection.",
      "type": "string"
    },
    "scale": {
      "$ref": "#/$defs/ScaleResult",
      "description": "The scale they all draw at."
    },
    "sheet": {
      "type": "string"
    },
    "top": {
      "description": "The view above or below it, lined up with it: its top view in the drawing's projection.",
      "type": "string"
    },
    "view": {
      "description": "The main view, a base view.",
      "type": "string"
    }
  },
  "required": [
    "view",
    "top",
    "right",
    "sheet",
    "scale"
  ],
  "title": "StandardResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sheet: id or name; view?: the main view's direction, as drawing.view.base takes it (front by default); scale?: "paper:model" for all of them (default: the largest preset scale at which they keep gap_mm to the sheet's border and title block and twice it between them); gap_mm?: the least paper gap from each view to the border and the title block, 0 to 1000 (default: the room one row of dimensions takes, at the largest preset at which the main view is at most a third of the sheet's width, down to two thirds of the scale at which they fit 20 mm apart; else 20 mm apart, centred, with no room round them); views keep twice it between them, and spare room is shared out evenly; iso?: an isometric view in the fourth corner (default true) → {view, top, right, iso?, sheet, scale: {text, factor, fitted}, outside?: [those that leave the sheet's drawing space or lie over its title block at a given scale]}. The main view as a base view, its top and right views projected from it and lined up with it on the sides the drawing's projection puts them (above and right in third angle, below and left in first), and an isometric view projected from the main view in the corner between them, so it follows the main view's orientation. Laid out together. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.view.standard",
  "label": "Standard Views",
  "panel": "",
  "params": "sheet: id or name; view?: the main view's direction, as drawing.view.base takes it (front by default); scale?: \"paper:model\" for all of them (default: the largest preset scale at which they keep gap_mm to the sheet's border and title block and twice it between them); gap_mm?: the least paper gap from each view to the border and the title block, 0 to 1000 (default: the room one row of dimensions takes, at the largest preset at which the main view is at most a third of the sheet's width, down to two thirds of the scale at which they fit 20 mm apart; else 20 mm apart, centred, with no room round them); views keep twice it between them, and spare room is shared out evenly; iso?: an isometric view in the fourth corner (default true) → {view, top, right, iso?, sheet, scale: {text, factor, fitted}, outside?: [those that leave the sheet's drawing space or lie over its title block at a given scale]}. The main view as a base view, its top and right views projected from it and lined up with it on the sides the drawing's projection puts them (above and right in third angle, below and left in first), and an isometric view projected from the main view in the corner between them, so it follows the main view's orientation. Laid out together. One undo step; no model is evaluated.",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | metadata changed | unchanged |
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
