{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "drawing.sketch.inspect",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/drawing.sketch.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/drawing.sketch.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/drawing.sketch.inspect.json)

Inspect Sheet Sketch

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | ` string \| null ` | No |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "sketch": {
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "Inspect",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` constraints ` | ` array ` of (` string `) | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes |  |  |
| ` dof ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` drawing ` | ` string ` | Yes |  |  |
| ` editing ` | ` boolean ` | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
| ` points ` | ` array ` of ([` Point `](#output-json-schema-type-point)) | Yes |  |  |
| ` sheet ` | ` string ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes |  |  |
| ` solved ` | ` boolean ` | Yes |  |  |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — [` Point `](#output-json-schema-type-point)

### Referenced types

#### Output JSON Schema type Point

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` fixed ` | ` boolean ` | Yes |  |  |
| ` id ` | ` string ` | Yes |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Point": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "fixed": {
          "type": "boolean"
        },
        "id": {
          "type": "string"
        }
      },
      "required": [
        "id",
        "at",
        "fixed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "constraints": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "curves": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "dof": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "drawing": {
      "type": "string"
    },
    "editing": {
      "type": "boolean"
    },
    "name": {
      "type": "string"
    },
    "points": {
      "items": {
        "$ref": "#/$defs/Point"
      },
      "type": "array"
    },
    "sheet": {
      "type": "string"
    },
    "sketch": {
      "type": "string"
    },
    "solved": {
      "type": "boolean"
    }
  },
  "required": [
    "drawing",
    "sheet",
    "sketch",
    "name",
    "editing",
    "solved",
    "dof",
    "points",
    "curves",
    "constraints"
  ],
  "title": "Reading",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: exact encoded id, else the active sheet sketch. Reports resolved paper-mm points and local entity ids without adopting the solution.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.sketch.inspect",
  "label": "Inspect Sheet Sketch",
  "panel": "",
  "params": "sketch?: exact encoded id, else the active sheet sketch. Reports resolved paper-mm points and local entity ids without adopting the solution.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.sketch.inspect.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.sketch.inspect.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.sketch.inspect.md) | metadata changed | output: modified |
| 0.45.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
