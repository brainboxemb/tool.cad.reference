{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.paste_ink",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.paste_ink.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.paste_ink.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.paste_ink.json)

Paste Strokes

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` strokes ` | ` array ` of ([` CopiedInk `](#input-json-schema-type-copiedink)) | Yes |  | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) \| ` null ` | No |  |  |


### Structure: ` sketch `

- ` anyOf 1 ` — [` SketchTarget `](#input-json-schema-type-sketchtarget)
- ` anyOf 2 ` — ` null `

### Structure: ` strokes `

- ` Array item ` — [` CopiedInk `](#input-json-schema-type-copiedink)

### Referenced types

#### Input JSON Schema type CopiedInk

` object `

A copied stroke in world coordinates, independent of its source sketch.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` diameter ` | ` number ` | Yes |  | minimum: ` 1e-09 `; maximum: ` 1000000000.0 `; format: ` "double" ` |
| ` points ` | ` array ` of (` array ` of (` number `)) | Yes |  | minItems: ` 2 `; maxItems: ` 500 ` |
| ` color ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CopiedInk": {
      "additionalProperties": false,
      "description": "A copied stroke in world coordinates, independent of its source sketch.",
      "properties": {
        "color": {
          "items": {
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "diameter": {
          "format": "double",
          "maximum": 1000000000.0,
          "minimum": 1e-09,
          "type": "number"
        },
        "points": {
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 500,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "points",
        "diameter"
      ],
      "type": "object"
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "sketch": {
      "anyOf": [
        {
          "$ref": "#/$defs/SketchTarget"
        },
        {
          "type": "null"
        }
      ]
    },
    "strokes": {
      "items": {
        "$ref": "#/$defs/CopiedInk"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "strokes"
  ],
  "title": "PasteInkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` strokes ` | ` array ` of (` string `) | Yes |  |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Structure: ` strokes `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "strokes": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "sketch",
    "strokes"
  ],
  "title": "PasteInkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
strokes: [{points: world fit points in mm, diameter: width in mm, color?: sRGB bytes}]; sketch?: target (default: active sketch, or a new sketch). Pastes and selects the strokes in one undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "sketch.paste_ink",
  "label": "Paste Strokes",
  "panel": "",
  "params": "strokes: [{points: world fit points in mm, diameter: width in mm, color?: sRGB bytes}]; sketch?: target (default: active sketch, or a new sketch). Pastes and selects the strokes in one undo step.",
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
