{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parts",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parts.hole_size",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parts.hole_size.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parts.hole_size.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parts.hole_size.json)

## Input JSON Schema

The size the hole a pick names was made for, in one family: what \`parts.insert\` makes there when it is given no \`size\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` family ` | ` string ` | Yes | The family, as \`parts.library\` lists it. |  |
| ` picks ` | ` array ` of ([` BorePick `](#input-json-schema-type-borepick)) | No | One face or edge selection on a hole's bore wall or rim (the first pick is answered). | minItems: ` 1 `; maxItems: ` 1000 ` |


### Structure: ` picks `

- ` Array item ` — [` BorePick `](#input-json-schema-type-borepick)

### Referenced types

#### Input JSON Schema type BorePick

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |
| ` type ` | [` BorePickKind `](#input-json-schema-type-borepickkind) | Yes |  |  |


#### Input JSON Schema type BorePickKind

` string `

enum: ` ["edge", "face"] `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BorePick": {
      "properties": {
        "body": {
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
          "$ref": "#/$defs/Point3"
        },
        "type": {
          "$ref": "#/$defs/BorePickKind"
        }
      },
      "required": [
        "type",
        "body",
        "index",
        "point"
      ],
      "type": "object"
    },
    "BorePickKind": {
      "enum": [
        "edge",
        "face"
      ],
      "type": "string"
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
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
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The size the hole a pick names was made for, in one family: what `parts.insert` makes there\nwhen it is given no `size`.",
  "properties": {
    "family": {
      "description": "The family, as `parts.library` lists it.",
      "type": "string"
    },
    "picks": {
      "description": "One face or edge selection on a hole's bore wall or rim (the first pick is answered).",
      "items": {
        "$ref": "#/$defs/BorePick"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "family"
  ],
  "title": "PartsHoleSizeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` diameter ` | ` number \| null ` | No | The hole's diameter (mm). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` size ` | ` string \| null ` | No | The family's size the hole was made for, when one fits it. |  |
| ` thread ` | ` string \| null ` | No | The thread the hole's own feature taps it with, when one does. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "diameter": {
      "description": "The hole's diameter (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "size": {
      "description": "The family's size the hole was made for, when one fits it.",
      "type": [
        "string",
        "null"
      ]
    },
    "thread": {
      "description": "The thread the hole's own feature taps it with, when one does.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "PartsHoleSize",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
family: as parts.library lists it; picks: [{type: face|edge, body, index, point}] on a hole's bore wall or rim (the first is answered) → diameter (mm), size? (the size parts.insert makes for that hole: the screw the hole is tapped for, or the bolt a clearance hole's feature was made for while the hole is ISO 273's for it, else the largest that fits it), thread? (the thread the hole's own feature taps it with)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fastener",
  "id": "parts.hole_size",
  "label": "Size for a Hole",
  "panel": "",
  "params": "family: as parts.library lists it; picks: [{type: face|edge, body, index, point}] on a hole's bore wall or rim (the first is answered) → diameter (mm), size? (the size parts.insert makes for that hole: the screw the hole is tapped for, or the bolt a clearance hole's feature was made for while the hole is ISO 273's for it, else the largest that fits it), thread? (the thread the hole's own feature taps it with)",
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
| 0.76.0 | metadata changed | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
