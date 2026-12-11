{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "drawing.view.projection_for",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/drawing.view.projection_for.html"
}

[Registry JSON](../../../../solidcraft/0.49.0/commands/drawing.view.projection_for.json) · [Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/drawing.view.projection_for.json)

## Input JSON Schema

What \`drawing.view.projection\_for\` takes: the parent, and a point by its offset from the parent's centre.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` offset_mm ` | ` array ` of (` number `) | Yes | The point, in paper millimetres from the parent's centre: \`\[dx, dy\]\`, each at most 10000 either way. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` parent ` | [` DrawingViewId `](#input-json-schema-type-drawingviewid) | Yes |  |  |


### Structure: ` offset_mm `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type DrawingViewId

` string `

A view's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingViewId": {
      "description": "A view's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.view.projection_for` takes: the parent, and a point by its offset from the\nparent's centre.",
  "properties": {
    "offset_mm": {
      "description": "The point, in paper millimetres from the parent's centre: `[dx, dy]`, each at most 10000\neither way.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "parent": {
      "$ref": "#/$defs/DrawingViewId"
    }
  },
  "required": [
    "parent",
    "offset_mm"
  ],
  "title": "ProjectionForParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.view.projection\_for\` returns: the view \`drawing.view.projected\` would make there.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | ` string ` | Yes | \`orthographic\` (a projected view, lined up), \`pictorial\` (an isometric view, placed apart) or \`none\`. |  |
| ` lined_up ` | ` boolean ` | Yes | Whether it would be lined up with its parent. |  |
| ` projection ` | ` string ` | Yes | The drawing's projection, \`first\` or \`third\`. |  |
| ` direction ` | [` ViewResult `](#output-json-schema-type-viewresult) \| ` null ` | No | Which way it would look, as \`drawing.view.inspect\` gives it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` scale ` | [` ScaleResult `](#output-json-schema-type-scaleresult) \| ` null ` | No | The scale it would draw at: its parent's. |  |
| ` side ` | ` string \| null ` | No | Where it would sit, as \`drawing.view.projected\`'s \`side\` takes it. |  |
| ` why ` | ` string \| null ` | No | For \`none\`: on the parent's centre, or why no view is made from the parent. |  |


### Structure: ` direction `

- ` anyOf 1 ` — [` ViewResult `](#output-json-schema-type-viewresult)
- ` anyOf 2 ` — ` null `

### Structure: ` scale `

- ` anyOf 1 ` — [` ScaleResult `](#output-json-schema-type-scaleresult)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type ScaleResult

` object `

The scale the view was drawn at.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` factor ` | ` number ` | Yes |  | format: ` "double" ` |
| ` fitted ` | ` boolean ` | Yes | Whether the scale was worked out to fit the sheet rather than given. |  |
| ` text ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ViewResult

` object `

The view's basis as resolved: its name when it has one, the line of sight and the paper axes.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` direction ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` y ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` named ` | ` string \| null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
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
    },
    "ViewResult": {
      "description": "The view's basis as resolved: its name when it has one, the line of sight and the paper axes.",
      "properties": {
        "direction": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "named": {
          "type": [
            "string",
            "null"
          ]
        },
        "origin": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "x": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "y": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "direction",
        "x",
        "y",
        "origin"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.view.projection_for` returns: the view `drawing.view.projected` would make there.",
  "properties": {
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/ViewResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which way it would look, as `drawing.view.inspect` gives it."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "kind": {
      "description": "`orthographic` (a projected view, lined up), `pictorial` (an isometric view, placed apart) or\n`none`.",
      "type": "string"
    },
    "lined_up": {
      "description": "Whether it would be lined up with its parent.",
      "type": "boolean"
    },
    "projection": {
      "description": "The drawing's projection, `first` or `third`.",
      "type": "string"
    },
    "scale": {
      "anyOf": [
        {
          "$ref": "#/$defs/ScaleResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "The scale it would draw at: its parent's."
    },
    "side": {
      "description": "Where it would sit, as `drawing.view.projected`'s `side` takes it.",
      "type": [
        "string",
        "null"
      ]
    },
    "why": {
      "description": "For `none`: on the parent's centre, or why no view is made from the parent.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "kind",
    "lined_up",
    "projection"
  ],
  "title": "ProjectionForResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
parent: a saved view's id; offset_mm: [dx, dy], paper mm from the parent's centre, each at most 10000 either way → {kind: orthographic|pictorial|none, side? (as drawing.view.projected takes it), lined_up, direction? (as drawing.view.inspect gives it), scale? (the parent's), projection: first|third, why? (for none: on the parent's centre, or why no view is made from that parent)}: which view drawing.view.projected would make there, the nearest of eight directions (sides within 22.5° of an axis, diagonals between), under the drawing's projection. Read-only; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.view.projection_for",
  "label": "Projected View at Point",
  "panel": "",
  "params": "parent: a saved view's id; offset_mm: [dx, dy], paper mm from the parent's centre, each at most 10000 either way → {kind: orthographic|pictorial|none, side? (as drawing.view.projected takes it), lined_up, direction? (as drawing.view.inspect gives it), scale? (the parent's), projection: first|third, why? (for none: on the parent's centre, or why no view is made from that parent)}: which view drawing.view.projected would make there, the nearest of eight directions (sides within 22.5° of an axis, diagonals between), under the drawing's projection. Read-only; no model is evaluated.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.view.projection_for.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.view.projection_for.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.view.projection_for.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.view.projection_for.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.view.projection_for.md) | metadata changed | input: modified, output: modified |
| [0.52.0](../../0.52.0/commands/drawing.view.projection_for.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.view.projection_for.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.view.projection_for.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.view.projection_for.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
