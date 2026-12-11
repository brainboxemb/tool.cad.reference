{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.pattern.inspect",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.pattern.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.pattern.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.pattern.inspect.json)

Inspect Fill Pattern

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` pattern ` | ` string \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "pattern": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "PatternInspect",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |  |
| ` patterns ` | ` array ` of ([` PatternReading `](#output-json-schema-type-patternreading)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` patterns `

- ` Array item ` — [` PatternReading `](#output-json-schema-type-patternreading)

### Referenced types

#### Output JSON Schema type Family

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes |  | format: ` "double" ` |
| ` dashes ` | ` array ` of (` number `) | Yes |  |  |
| ` delta_x ` | ` number ` | Yes |  | format: ` "double" ` |
| ` delta_y ` | ` number ` | Yes |  | format: ` "double" ` |
| ` origin ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PatternReading

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` description ` | ` string ` | Yes |  |  |
| ` families ` | ` array ` of ([` Family `](#output-json-schema-type-family)) | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Family": {
      "properties": {
        "angle": {
          "format": "double",
          "type": "number"
        },
        "dashes": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "type": "array"
        },
        "delta_x": {
          "format": "double",
          "type": "number"
        },
        "delta_y": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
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
        "angle",
        "origin",
        "delta_x",
        "delta_y",
        "dashes"
      ],
      "type": "object"
    },
    "PatternReading": {
      "properties": {
        "description": {
          "type": "string"
        },
        "families": {
          "items": {
            "$ref": "#/$defs/Family"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "type": "string"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "description",
        "families"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "drawing": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "patterns": {
      "items": {
        "$ref": "#/$defs/PatternReading"
      },
      "type": "array"
    }
  },
  "required": [
    "drawing",
    "patterns"
  ],
  "title": "Patterns",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
pattern?: exact pattern id, else all snapshots in the open drawing. Lengths are paper millimetres; angles are radians; signed gaps and zero dots remain explicit.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.pattern.inspect",
  "label": "Inspect Fill Pattern",
  "panel": "",
  "params": "pattern?: exact pattern id, else all snapshots in the open drawing. Lengths are paper millimetres; angles are radians; signed gaps and zero dots remain explicit.",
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
| [0.57.0](../../0.57.0/commands/drawing.pattern.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.pattern.inspect.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.pattern.inspect.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.pattern.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.pattern.inspect.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.pattern.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.pattern.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.pattern.inspect.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.pattern.inspect.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
