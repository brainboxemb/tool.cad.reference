{
  "referenceBackend": "solidcraft",
  "referenceCategory": "occurrence",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "occurrence.drag",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/occurrence.drag.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/occurrence.drag.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/occurrence.drag.json)

## Input JSON Schema

Drag a placement by \`point - at\`, in world coordinates, and capture its position: the grabbed point \`at\` goes to \`point\`. Any chain of joints it is in that is joined to nothing grounded moves with it; other pending moves stay pending; shared definitions move in all their placements. Grounded parts and parts that joints hold to something fixed are refused (\`joint.reach\` moves those).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` Point3 `](#input-json-schema-type-point3) | No | The grabbed point on the placement, in world coordinates (mm). |  |
| ` continuous ` | ` boolean \| null ` | No | Reply \`continuous\`, for a drag that goes on over several calls (the viewport's). It changes nothing else. Default: \`false\`. | default: ` null ` |
| ` occurrence ` | [` OccurrenceRef `](#input-json-schema-type-occurrenceref) | No | The placement, by id or name. Without it, \`path\` names the placement. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) | No | The placement's exact path, as occurrence ids from the top of the design (1 to 64); with \`occurrence\` it must end in it. |  |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) | No | Where that point goes, in world coordinates (mm). |  |
| ` rotate ` | [` DragRotate `](#input-json-schema-type-dragrotate) | No | Turn the placement instead of moving it by \`point - at\` (Assemble mode's Alt + left drag): by \`angle\` radians about the world line through \`origin\` along \`axis\`. Not with \`at\` and \`point\`. |  |


### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type DragRotate

` object `

\`occurrence.drag\`'s \`rotate\`: a turn about a world line.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | How far to turn, in radians (right-handed about \`axis\`). | format: ` "double" ` |
| ` axis ` | [` Direction3 `](#input-json-schema-type-direction3) | Yes | The line's direction, in world coordinates; its largest component above 1e-9 and below 1e150. |  |
| ` origin ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point on the line turned about, in world coordinates (mm). |  |


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type OccurrenceRef

` number \| string `

An occurrence's id (a number) or its name.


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
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "DragRotate": {
      "additionalProperties": false,
      "description": "`occurrence.drag`'s `rotate`: a turn about a world line.",
      "properties": {
        "angle": {
          "description": "How far to turn, in radians (right-handed about `axis`).",
          "format": "double",
          "type": "number"
        },
        "axis": {
          "$ref": "#/$defs/Direction3",
          "description": "The line's direction, in world coordinates; its largest component above 1e-9 and below 1e150."
        },
        "origin": {
          "$ref": "#/$defs/Point3",
          "description": "A point on the line turned about, in world coordinates (mm)."
        }
      },
      "required": [
        "origin",
        "axis",
        "angle"
      ],
      "type": "object"
    },
    "OccurrencePath": {
      "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
      "items": {
        "maximum": 18446744073709551615,
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 64,
      "minItems": 1,
      "type": "array"
    },
    "OccurrenceRef": {
      "description": "An occurrence's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
  "allOf": [
    {
      "anyOf": [
        {
          "required": [
            "at",
            "point"
          ]
        },
        {
          "required": [
            "rotate"
          ]
        }
      ]
    },
    {
      "not": {
        "required": [
          "rotate",
          "at"
        ]
      }
    },
    {
      "not": {
        "required": [
          "rotate",
          "point"
        ]
      }
    }
  ],
  "anyOf": [
    {
      "required": [
        "occurrence"
      ]
    },
    {
      "required": [
        "path"
      ]
    }
  ],
  "description": "Drag a placement by `point - at`, in world coordinates, and capture its position: the grabbed\npoint `at` goes to `point`. Any chain of joints it is in that is joined to nothing grounded\nmoves with it; other pending moves stay pending; shared definitions move in all their\nplacements. Grounded parts and parts that joints hold to something fixed are refused\n(`joint.reach` moves those).",
  "properties": {
    "at": {
      "$ref": "#/$defs/Point3",
      "description": "The grabbed point on the placement, in world coordinates (mm)."
    },
    "continuous": {
      "default": null,
      "description": "Reply `continuous`, for a drag that goes on over several calls (the viewport's). It\nchanges nothing else. Default: `false`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceRef",
      "description": "The placement, by id or name. Without it, `path` names the placement."
    },
    "path": {
      "$ref": "#/$defs/OccurrencePath",
      "description": "The placement's exact path, as occurrence ids from the top of the design (1 to 64); with\n`occurrence` it must end in it."
    },
    "point": {
      "$ref": "#/$defs/Point3",
      "description": "Where that point goes, in world coordinates (mm)."
    },
    "rotate": {
      "$ref": "#/$defs/DragRotate",
      "description": "Turn the placement instead of moving it by `point - at` (Assemble mode's Alt + left\ndrag): by `angle` radians about the world line through `origin` along `axis`. Not with\n`at` and `point`."
    }
  },
  "title": "DragParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`occurrence.drag\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` continuous ` | ` boolean ` | Yes | What the call gave as \`continuous\`. |  |
| ` moved ` | ` array ` of (` integer `) | Yes | The occurrences moved: it first, then those a chain of joints carries with it. |  |
| ` occurrence ` | ` integer ` | Yes | The placement dragged, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` path ` | ` array ` of (` integer `) | Yes | Its exact path. |  |
| ` translate ` | ` array ` of (` number `) | Yes | How far they moved, \`point - at\` (mm); zero for a turn. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` rotate ` | [` DragTurned `](#output-json-schema-type-dragturned) \| ` null ` | No | The turn given as \`rotate\`, when the call turned the placement. |  |


### Structure: ` moved `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` path `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` rotate `

- ` anyOf 1 ` — [` DragTurned `](#output-json-schema-type-dragturned)
- ` anyOf 2 ` — ` null `

### Structure: ` translate `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Output JSON Schema type DragTurned

` object `

The turn a drag made, as its reply gives it back.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number ` | Yes | How far it turned, in radians (right-handed about \`axis\`). | format: ` "double" ` |
| ` axis ` | ` array ` of (` number `) | Yes | The line's direction, in world coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` origin ` | ` array ` of (` number `) | Yes | A point on the line turned about, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "DragTurned": {
      "description": "The turn a drag made, as its reply gives it back.",
      "properties": {
        "angle": {
          "description": "How far it turned, in radians (right-handed about `axis`).",
          "format": "double",
          "type": "number"
        },
        "axis": {
          "description": "The line's direction, in world coordinates.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "description": "A point on the line turned about, in world coordinates (mm).",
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
        "origin",
        "axis",
        "angle"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `occurrence.drag` returns.",
  "properties": {
    "continuous": {
      "description": "What the call gave as `continuous`.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "moved": {
      "description": "The occurrences moved: it first, then those a chain of joints carries with it.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "occurrence": {
      "description": "The placement dragged, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "Its exact path.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "rotate": {
      "anyOf": [
        {
          "$ref": "#/$defs/DragTurned"
        },
        {
          "type": "null"
        }
      ],
      "description": "The turn given as `rotate`, when the call turned the placement."
    },
    "translate": {
      "description": "How far they moved, `point - at` (mm); zero for a turn.",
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
    "occurrence",
    "path",
    "moved",
    "translate",
    "continuous"
  ],
  "title": "DragResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence or path: exact placement; at: [x,y,z] world point on it; point: [x,y,z] where it goes; or instead of at/point rotate: {origin: [x,y,z], axis: [x,y,z], angle: radians}, a turn about that world line. Moves the placement by point - at, or turns it, (with any chain of joints it is in that is joined to nothing grounded) and captures its position; other pending moves stay pending. Shared definitions move in all placements. Grounded parts and parts joints hold to something fixed are refused (joint.reach moves those)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "move",
  "id": "occurrence.drag",
  "label": "Drag Occurrence",
  "panel": "",
  "params": "occurrence or path: exact placement; at: [x,y,z] world point on it; point: [x,y,z] where it goes; or instead of at/point rotate: {origin: [x,y,z], axis: [x,y,z], angle: radians}, a turn about that world line. Moves the placement by point - at, or turns it, (with any chain of joints it is in that is joined to nothing grounded) and captures its position; other pending moves stay pending. Shared definitions move in all placements. Grounded parts and parts joints hold to something fixed are refused (joint.reach moves those)",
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
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/occurrence.drag.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/occurrence.drag.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/occurrence.drag.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/occurrence.drag.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
