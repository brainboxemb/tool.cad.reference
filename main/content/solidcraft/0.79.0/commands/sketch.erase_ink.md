{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.erase_ink",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.erase_ink.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.erase_ink.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.erase_ink.json)

## Input JSON Schema

Strokes to erase in one undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` strokes ` | ` array ` of ([` InkStroke `](#input-json-schema-type-inkstroke)) | Yes |  | minItems: ` 1 `; maxItems: ` 10000 ` |


### Structure: ` strokes `

- ` Array item ` — [` InkStroke `](#input-json-schema-type-inkstroke)

### Referenced types

#### Input JSON Schema type InkStroke

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) | Yes |  |  |
| ` wire ` | ` string ` | Yes |  |  |


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

A sketch's feature id (a number, never a name) or its name.

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `
- ` anyOf 2 ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "InkStroke": {
      "additionalProperties": false,
      "properties": {
        "sketch": {
          "$ref": "#/$defs/SketchTarget"
        },
        "wire": {
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "wire"
      ],
      "type": "object"
    },
    "SketchTarget": {
      "anyOf": [
        {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "A sketch's feature id (a number, never a name) or its name."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Strokes to erase in one undo step.",
  "properties": {
    "strokes": {
      "items": {
        "$ref": "#/$defs/InkStroke"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "strokes"
  ],
  "title": "EraseInkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` strokes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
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
    "strokes": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "strokes"
  ],
  "title": "InkEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
strokes: [{sketch: id or name, wire: stroke id}]. Erases the strokes in one undo step.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eraser",
  "id": "sketch.erase_ink",
  "label": "Erase Stroke",
  "panel": "",
  "params": "strokes: [{sketch: id or name, wire: stroke id}]. Erases the strokes in one undo step.",
  "ribbon": [],
  "shortcut": "Shift+W",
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
