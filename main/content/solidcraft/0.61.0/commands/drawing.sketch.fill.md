{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.sketch.fill",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.sketch.fill.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.sketch.fill.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.sketch.fill.json)

Fill Sheet Sketch

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary ` | [` Boundary `](#input-json-schema-type-boundary) | Yes |  |  |
| ` paint ` | [` Paint `](#input-json-schema-type-paint) | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |


### Referenced types

#### Input JSON Schema type Boundary

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` holes ` | ` array ` of (` array ` of (` string `)) | Yes |  |  |
| ` outer ` | ` array ` of (` string `) | Yes |  |  |


#### Input JSON Schema type Paint

` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` kind ` — ` "solid" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` kind ` — ` "hatch" ` (required in this object)
    - ` pattern ` — ` string ` (required in this object)
    - ` pen_width_mm ` — ` number ` (required in this object): format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Boundary": {
      "additionalProperties": false,
      "properties": {
        "holes": {
          "items": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "type": "array"
        },
        "outer": {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "outer",
        "holes"
      ],
      "type": "object"
    },
    "Paint": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "solid",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "const": "hatch",
              "type": "string"
            },
            "pattern": {
              "type": "string"
            },
            "pen_width_mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "pattern",
            "pen_width_mm"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "boundary": {
      "$ref": "#/$defs/Boundary"
    },
    "paint": {
      "$ref": "#/$defs/Paint"
    },
    "sketch": {
      "type": "string"
    }
  },
  "required": [
    "sketch",
    "boundary",
    "paint"
  ],
  "title": "Create",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |  |
| ` fills ` | ` array ` of ([` Reading `](#output-json-schema-type-reading)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` fills `

- ` Array item ` — [` Reading `](#output-json-schema-type-reading)

### Referenced types

#### Output JSON Schema type Boundary

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` holes ` | ` array ` of (` array ` of (` string `)) | Yes |  |  |
| ` outer ` | ` array ` of (` string `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Paint

` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "solid" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "hatch" ` (required in this object)
    - ` pattern ` — ` string ` (required in this object)
    - ` pen_width_mm ` — ` number ` (required in this object): format: ` "double" `

#### Output JSON Schema type Reading

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` boundary ` | [` Boundary `](#output-json-schema-type-boundary) | Yes |  |  |
| ` fill ` | ` string ` | Yes |  |  |
| ` paint ` | [` Paint `](#output-json-schema-type-paint) | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` status ` | [` Status `](#output-json-schema-type-status) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` reason ` | ` string \| null ` | No |  |  |


#### Output JSON Schema type Status

` string `

enum: ` ["current", "lost_boundary", "failed"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Boundary": {
      "additionalProperties": false,
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "holes": {
          "items": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "type": "array"
        },
        "outer": {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "outer",
        "holes"
      ],
      "type": "object"
    },
    "Paint": {
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "solid",
              "type": "string"
            }
          },
          "required": [
            "kind"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "kind": {
              "const": "hatch",
              "type": "string"
            },
            "pattern": {
              "type": "string"
            },
            "pen_width_mm": {
              "format": "double",
              "type": "number"
            }
          },
          "required": [
            "kind",
            "pattern",
            "pen_width_mm"
          ],
          "type": "object"
        }
      ]
    },
    "Reading": {
      "properties": {
        "boundary": {
          "$ref": "#/$defs/Boundary"
        },
        "fill": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "paint": {
          "$ref": "#/$defs/Paint"
        },
        "reason": {
          "type": [
            "string",
            "null"
          ]
        },
        "sheet": {
          "type": "string"
        },
        "sketch": {
          "type": "string"
        },
        "status": {
          "$ref": "#/$defs/Status"
        }
      },
      "required": [
        "fill",
        "sheet",
        "sketch",
        "boundary",
        "paint",
        "status"
      ],
      "type": "object"
    },
    "Status": {
      "enum": [
        "current",
        "lost_boundary",
        "failed"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "drawing": {
      "type": "string"
    },
    "fills": {
      "items": {
        "$ref": "#/$defs/Reading"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "drawing",
    "fills"
  ],
  "title": "Readings",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch: exact sheet-sketch id; boundary: complete canonical outer and holes curve identities; paint: {kind: solid} or {kind: hatch, pattern: exact pattern id, pen_width_mm}. Saves one fill in paper millimetres, in one drawing undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "sketch",
  "id": "drawing.sketch.fill",
  "label": "Fill Sheet Sketch",
  "panel": "",
  "params": "sketch: exact sheet-sketch id; boundary: complete canonical outer and holes curve identities; paint: {kind: solid} or {kind: hatch, pattern: exact pattern id, pen_width_mm}. Saves one fill in paper millimetres, in one drawing undo step.",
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
| [0.57.0](../../0.57.0/commands/drawing.sketch.fill.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.sketch.fill.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.sketch.fill.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
