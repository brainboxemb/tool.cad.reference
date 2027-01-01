{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "canvas.check_dimensions",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/canvas.check_dimensions.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/canvas.check_dimensions.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/canvas.check_dimensions.json)

## Input JSON Schema

Compare consecutive readings with the overall reading on the same image.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | ` integer ` | Yes | Numeric id returned by canvas.insert. | minimum: ` 0 `; format: ` "uint64" ` |
| ` chain ` | ` array ` of ([` TracedLength `](#input-json-schema-type-tracedlength)) | Yes | Two to 256 readings, with each starting on the preceding one's end line. |  |
| ` overall ` | [` TracedLength `](#input-json-schema-type-tracedlength) | Yes | From the first line to the last. |  |
| ` sketch ` | ` integer ` | Yes | Id of the model sketch on the canvas plane. | minimum: ` 0 `; format: ` "uint64" ` |


### Structure: ` chain `

- ` Array item ` — [` TracedLength `](#input-json-schema-type-tracedlength)

### Referenced types

#### Input JSON Schema type TracedLength

` object `

A length the reviewer read between two traced lines. No length is inferred from pixels.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` confirmed ` | ` boolean ` | Yes | Must be true for each reading, including the overall length. |  |
| ` from ` | ` string ` | Yes | Sketch line ids in station order. |  |
| ` mm ` | ` number ` | Yes | Positive length in millimetres. | format: ` "double" ` |
| ` pixel ` | ` array ` of (` integer `) | Yes | Position of the value in the upright source image, from the top left, before canvas flips. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` to ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "TracedLength": {
      "additionalProperties": false,
      "description": "A length the reviewer read between two traced lines. No length is inferred from pixels.",
      "properties": {
        "confirmed": {
          "description": "Must be true for each reading, including the overall length.",
          "type": "boolean"
        },
        "from": {
          "description": "Sketch line ids in station order.",
          "type": "string"
        },
        "mm": {
          "description": "Positive length in millimetres.",
          "format": "double",
          "type": "number"
        },
        "pixel": {
          "description": "Position of the value in the upright source image, from the top left, before canvas flips.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "to": {
          "type": "string"
        }
      },
      "required": [
        "from",
        "to",
        "pixel",
        "mm",
        "confirmed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Compare consecutive readings with the overall reading on the same image.",
  "properties": {
    "canvas": {
      "description": "Numeric id returned by canvas.insert.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "chain": {
      "description": "Two to 256 readings, with each starting on the preceding one's end line.",
      "items": {
        "$ref": "#/$defs/TracedLength"
      },
      "type": "array"
    },
    "overall": {
      "$ref": "#/$defs/TracedLength",
      "description": "From the first line to the last."
    },
    "sketch": {
      "description": "Id of the model sketch on the canvas plane.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "canvas",
    "sketch",
    "chain",
    "overall"
  ],
  "title": "TracedDimensions",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` readings ` | [` TracedDimensions `](#output-json-schema-type-traceddimensions) | Yes | The original readings and sources, ready to check again. |  |
| ` sum_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` mismatch ` | ` string \| null ` | No | Only present when the sum disagrees with the overall length. |  |


### Referenced types

#### Output JSON Schema type TracedDimensions

` object `

Compare consecutive readings with the overall reading on the same image.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | ` integer ` | Yes | Numeric id returned by canvas.insert. | minimum: ` 0 `; format: ` "uint64" ` |
| ` chain ` | ` array ` of ([` TracedLength `](#output-json-schema-type-tracedlength)) | Yes | Two to 256 readings, with each starting on the preceding one's end line. |  |
| ` overall ` | [` TracedLength `](#output-json-schema-type-tracedlength) | Yes | From the first line to the last. |  |
| ` sketch ` | ` integer ` | Yes | Id of the model sketch on the canvas plane. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type TracedLength

` object `

A length the reviewer read between two traced lines. No length is inferred from pixels.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` confirmed ` | ` boolean ` | Yes | Must be true for each reading, including the overall length. |  |
| ` from ` | ` string ` | Yes | Sketch line ids in station order. |  |
| ` mm ` | ` number ` | Yes | Positive length in millimetres. | format: ` "double" ` |
| ` pixel ` | ` array ` of (` integer `) | Yes | Position of the value in the upright source image, from the top left, before canvas flips. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` to ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "TracedDimensions": {
      "additionalProperties": false,
      "description": "Compare consecutive readings with the overall reading on the same image.",
      "properties": {
        "canvas": {
          "description": "Numeric id returned by canvas.insert.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "chain": {
          "description": "Two to 256 readings, with each starting on the preceding one's end line.",
          "items": {
            "$ref": "#/$defs/TracedLength"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "overall": {
          "$ref": "#/$defs/TracedLength",
          "description": "From the first line to the last."
        },
        "sketch": {
          "description": "Id of the model sketch on the canvas plane.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "canvas",
        "sketch",
        "chain",
        "overall"
      ],
      "type": "object"
    },
    "TracedLength": {
      "additionalProperties": false,
      "description": "A length the reviewer read between two traced lines. No length is inferred from pixels.",
      "properties": {
        "confirmed": {
          "description": "Must be true for each reading, including the overall length.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "Sketch line ids in station order.",
          "type": "string"
        },
        "mm": {
          "description": "Positive length in millimetres.",
          "format": "double",
          "type": "number"
        },
        "pixel": {
          "description": "Position of the value in the upright source image, from the top left, before canvas flips.",
          "items": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "to": {
          "type": "string"
        }
      },
      "required": [
        "from",
        "to",
        "pixel",
        "mm",
        "confirmed"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "mismatch": {
      "description": "Only present when the sum disagrees with the overall length.",
      "type": [
        "string",
        "null"
      ]
    },
    "readings": {
      "$ref": "#/$defs/TracedDimensions",
      "description": "The original readings and sources, ready to check again."
    },
    "sum_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "readings",
    "sum_mm"
  ],
  "title": "DimensionCheck",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas, sketch: ids; chain: 2 to 256 consecutive lengths; overall: length across the same stations. Each is {from, to: traced line ids, pixel: [x,y] from the top left of the upright source image, mm: positive number, confirmed: true}. Returns readings, sum_mm and any mismatch. Checks the entered numbers only and changes nothing.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "canvas.check_dimensions",
  "label": "Check Traced Dimensions",
  "panel": "",
  "params": "canvas, sketch: ids; chain: 2 to 256 consecutive lengths; overall: length across the same stations. Each is {from, to: traced line ids, pixel: [x,y] from the top left of the upright source image, mm: positive number, confirmed: true}. Returns readings, sum_mm and any mismatch. Checks the entered numbers only and changes nothing.",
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
| 0.79.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
