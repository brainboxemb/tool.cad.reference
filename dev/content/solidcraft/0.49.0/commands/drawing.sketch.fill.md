{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.49.0",
  "title": "drawing.sketch.fill",
  "type": "reference",
  "url": "/solidcraft/0.49.0/commands/drawing.sketch.fill.html"
}

Fill Sheet Sketch

[Registry JSON](../../../../solidcraft/0.49.0/commands/drawing.sketch.fill.json)

[Exact engine.describe JSON](../../../../solidcraft/0.49.0/describe/drawing.sketch.fill.json)

## Input JSON Schema

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` boundary ` | ` Boundary ` | Yes |  |
| ` paint ` | ` Paint ` | Yes |  |
| ` sketch ` | ` string ` | Yes |  |


### Referenced types

#### ` Boundary `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` holes ` | ` array<array<string>> ` | Yes |  |
| ` outer ` | ` array<string> ` | Yes |  |


#### ` Paint `

` object \| object `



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

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |
| ` fills ` | ` array<Reading> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


### Structure: ` fills `

- ` Array item ` — ` Reading `

### Referenced types

#### ` Boundary `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` holes ` | ` array<array<string>> ` | Yes |  |
| ` outer ` | ` array<string> ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |


#### ` Paint `

` object \| object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "solid" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` kind ` — ` "hatch" ` (required in this object)
    - ` pattern ` — ` string ` (required in this object)
    - ` pen_width_mm ` — ` number ` (required in this object): format: ` "double" `

#### ` Reading `

` object `



| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` boundary ` | ` Boundary ` | Yes |  |
| ` fill ` | ` string ` | Yes |  |
| ` paint ` | ` Paint ` | Yes |  |
| ` sheet ` | ` string ` | Yes |  |
| ` sketch ` | ` string ` | Yes |  |
| ` status ` | ` Status ` | Yes |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` reason ` | ` string \| null ` | No |  |


#### ` Status `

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
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.50.0](../../0.50.0/commands/drawing.sketch.fill.md) | unchanged | unchanged |
| 0.49.0 (current) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.sketch.fill.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.sketch.fill.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
