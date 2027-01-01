{
  "referenceBackend": "solidcraft",
  "referenceCategory": "parts",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "parts.seats",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/parts.seats.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/parts.seats.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/parts.seats.json)

## Input JSON Schema

Resolve bore picks before placing custom hardware. Each pick names its world body.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` picks ` | ` array ` of ([` BorePick `](#input-json-schema-type-borepick)) | Yes |  | minItems: ` 1 `; maxItems: ` 1000 ` |
| ` countersunk_shank_diameter ` | ` number \| null ` | No | Major shank diameter in mm for a 90-degree countersunk head. | default: ` null `; format: ` "double" ` |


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
  "description": "Resolve bore picks before placing custom hardware. Each pick names its world body.",
  "properties": {
    "countersunk_shank_diameter": {
      "default": null,
      "description": "Major shank diameter in mm for a 90-degree countersunk head.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "picks": {
      "items": {
        "$ref": "#/$defs/BorePick"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "picks"
  ],
  "title": "PartsSeatsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` seats ` | ` array ` of ([` BoreSeat `](#output-json-schema-type-boreseat)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` seats `

- ` Array item ` — [` BoreSeat `](#output-json-schema-type-boreseat)

### Referenced types

#### Output JSON Schema type BoreOrigin

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` circle ` | ` string ` | Yes |  |  |
| ` end ` | ` string ` | Yes |  |  |
| ` occurrence ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` past_chamfer ` | ` boolean ` | No | The flat end is reached over widening internal cones from the cylindrical wall. |  |
| ` path ` | ` array ` of (` integer `) | No |  |  |


#### Output JSON Schema type BoreSeat

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` normal ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | [` BoreOrigin `](#output-json-schema-type-boreorigin) | Yes | Use as the host side of joint.create. |  |
| ` pick_index ` | ` integer ` | Yes | Index of the first pick of this hole. | minimum: ` 0 `; format: ` "uint" ` |
| ` point ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` shank_offset ` | ` number ` | Yes | From the bore end to the shank/head junction along the outward normal, in mm. | format: ` "double" ` |
| ` x_dir ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BoreOrigin": {
      "properties": {
        "body": {
          "type": "string"
        },
        "circle": {
          "type": "string"
        },
        "end": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "occurrence": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "past_chamfer": {
          "description": "The flat end is reached over widening internal cones from the cylindrical wall.",
          "type": "boolean"
        },
        "path": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "body",
        "occurrence",
        "circle",
        "end"
      ],
      "type": "object"
    },
    "BoreSeat": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "origin": {
          "$ref": "#/$defs/BoreOrigin",
          "description": "Use as the host side of joint.create."
        },
        "pick_index": {
          "description": "Index of the first pick of this hole.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "point": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "shank_offset": {
          "description": "From the bore end to the shank/head junction along the outward normal, in mm.",
          "format": "double",
          "type": "number"
        },
        "x_dir": {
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
        "pick_index",
        "origin",
        "point",
        "normal",
        "x_dir",
        "shank_offset"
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
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "seats": {
      "items": {
        "$ref": "#/$defs/BoreSeat"
      },
      "type": "array"
    }
  },
  "required": [
    "seats"
  ],
  "title": "PartsSeats",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
picks: face or edge selections on bore walls, countersinks or their rims; countersunk_shank_diameter?: mm for a 90-degree countersink → one named joint origin, world point and axes and signed shank offset per distinct hole
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fastener",
  "id": "parts.seats",
  "label": "Resolve Fastener Seats",
  "panel": "",
  "params": "picks: face or edge selections on bore walls, countersinks or their rims; countersunk_shank_diameter?: mm for a 90-degree countersink → one named joint origin, world point and axes and signed shank offset per distinct hole",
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
