{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.edit_ink",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.edit_ink.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.edit_ink.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.edit_ink.json)

## Input JSON Schema

Set the width, sRGB color, or both on the selected strokes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` strokes ` | ` array ` of ([` InkStroke `](#input-json-schema-type-inkstroke)) | Yes |  | minItems: ` 1 `; maxItems: ` 10000 ` |
| ` color ` | ` array \| null ` | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` diameter ` | ` number \| null ` | No |  | minimum: ` 1e-09 `; maximum: ` 1000000000.0 `; format: ` "double" ` |


### Structure: ` color `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `; format: ` "uint8" `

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
  "description": "Set the width, sRGB color, or both on the selected strokes.",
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
      "type": [
        "number",
        "null"
      ]
    },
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
  "title": "EditInkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` strokes ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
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
strokes: [{sketch: id or name, wire: stroke id}], diameter?: width in mm, color?: sRGB bytes [r,g,b]. Give at least one style change.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "sketch.edit_ink",
  "label": "Edit Stroke",
  "panel": "",
  "params": "strokes: [{sketch: id or name, wire: stroke id}], diameter?: width in mm, color?: sRGB bytes [r,g,b]. Give at least one style change.",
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
| [0.61.0](../../0.61.0/commands/sketch.edit_ink.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.edit_ink.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.edit_ink.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.edit_ink.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
