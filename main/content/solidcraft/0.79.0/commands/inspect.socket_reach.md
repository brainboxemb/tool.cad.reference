{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.socket_reach",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.socket_reach.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.socket_reach.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.socket_reach.json)

## Input JSON Schema

\`inspect.socket\_reach\`: whether a socket can reach a fastener along its axis.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` diameter ` | ` number ` | Yes | The socket's outside diameter, in mm. | maximum: ` 10000.0 `; exclusiveMinimum: ` 0 ` |
| ` edge ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point on a circular edge (a hole's rim, a bolt head's or a nut's top edge): the socket turns about its axis and starts in its plane. |  |
| ` length ` | ` number ` | Yes | How far along the axis to check, from the edge's plane, in mm. | maximum: ` 10000.0 `; exclusiveMinimum: ` 0 ` |
| ` flip ` | ` boolean \| null ` | No | Approach from the other side. Default: from the side the edge has no material on. | default: ` null ` |
| ` ignore ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Bodies the socket may overlap, such as the fastener itself. |  |


### Structure: ` ignore `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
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
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.socket_reach`: whether a socket can reach a fastener along its axis.",
  "properties": {
    "diameter": {
      "description": "The socket's outside diameter, in mm.",
      "exclusiveMinimum": 0,
      "maximum": 10000.0,
      "type": "number"
    },
    "edge": {
      "$ref": "#/$defs/Point3",
      "description": "A point on a circular edge (a hole's rim, a bolt head's or a nut's top edge): the socket\nturns about its axis and starts in its plane."
    },
    "flip": {
      "default": null,
      "description": "Approach from the other side. Default: from the side the edge has no material on.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ignore": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies the socket may overlap, such as the fastener itself."
    },
    "length": {
      "description": "How far along the axis to check, from the edge's plane, in mm.",
      "exclusiveMinimum": 0,
      "maximum": 10000.0,
      "type": "number"
    }
  },
  "required": [
    "edge",
    "diameter",
    "length"
  ],
  "title": "SocketReachParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.socket\_reach\`'s reply: the space the socket needs and what is in it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` blocked ` | ` array ` of ([` Blocker `](#output-json-schema-type-blocker)) | Yes | The bodies in the socket's space, the largest overlap first. |  |
| ` clear ` | ` boolean ` | Yes | Whether nothing blocks the socket and no body that may reach into it went unchecked. |  |
| ` diameter_mm ` | ` number ` | Yes | The socket's outside diameter, in mm. | format: ` "double" ` |
| ` direction ` | ` array ` of (` number `) | Yes | The unit direction the socket's space runs from the edge's plane. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` length_mm ` | ` number ` | Yes | The length checked, in mm. | format: ` "double" ` |
| ` origin ` | ` array ` of (` number `) | Yes | The centre of the circular edge: where the socket's space starts. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` unchecked ` | ` array ` of ([` Unchecked `](#output-json-schema-type-unchecked)) | Yes | Bodies not checked, with why (a mesh body, an overlap the kernel could not work out). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` blocked `

- ` Array item ` — [` Blocker `](#output-json-schema-type-blocker)

### Structure: ` direction `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` origin `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` unchecked `

- ` Array item ` — [` Unchecked `](#output-json-schema-type-unchecked)

### Referenced types

#### Output JSON Schema type Blocker

` object `

A body in the socket's space.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bbox ` | ` array ` of (` array ` of (` number `)) | Yes | The box around the overlap: \`\[min, max\]\`. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` from_mm ` | ` number ` | Yes | How far along the axis from the edge's plane the body first enters the space, in mm. | format: ` "double" ` |
| ` volume_mm3 ` | ` number ` | Yes | The volume it takes from the socket's space, in mm³. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Unchecked

` object `

A body that could not be checked.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` reason ` | ` string ` | Yes | Why. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Blocker": {
      "description": "A body in the socket's space.",
      "properties": {
        "bbox": {
          "description": "The box around the overlap: `[min, max]`.",
          "items": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from_mm": {
          "description": "How far along the axis from the edge's plane the body first enters the space, in mm.",
          "format": "double",
          "type": "number"
        },
        "volume_mm3": {
          "description": "The volume it takes from the socket's space, in mm³.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "body",
        "volume_mm3",
        "from_mm",
        "bbox"
      ],
      "type": "object"
    },
    "Unchecked": {
      "description": "A body that could not be checked.",
      "properties": {
        "body": {
          "description": "The body's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "reason": {
          "description": "Why.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "`inspect.socket_reach`'s reply: the space the socket needs and what is in it.",
  "properties": {
    "blocked": {
      "description": "The bodies in the socket's space, the largest overlap first.",
      "items": {
        "$ref": "#/$defs/Blocker"
      },
      "type": "array"
    },
    "clear": {
      "description": "Whether nothing blocks the socket and no body that may reach into it went unchecked.",
      "type": "boolean"
    },
    "diameter_mm": {
      "description": "The socket's outside diameter, in mm.",
      "format": "double",
      "type": "number"
    },
    "direction": {
      "description": "The unit direction the socket's space runs from the edge's plane.",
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
    "length_mm": {
      "description": "The length checked, in mm.",
      "format": "double",
      "type": "number"
    },
    "origin": {
      "description": "The centre of the circular edge: where the socket's space starts.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "unchecked": {
      "description": "Bodies not checked, with why (a mesh body, an overlap the kernel could not work out).",
      "items": {
        "$ref": "#/$defs/Unchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "origin",
    "direction",
    "diameter_mm",
    "length_mm",
    "clear",
    "blocked",
    "unchecked"
  ],
  "title": "SocketReach",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
edge: [x,y,z] (a point on a circular edge: a hole's rim, a bolt head's or a nut's top edge); diameter: mm (the socket's outside diameter); length: mm (how far along the axis to check, from the edge's plane); flip?: bool (approach from the other side; default: the side the edge has no material on); ignore?: [bodies] (bodies the socket may overlap, such as the fastener) → origin (the edge's centre), direction (unit, the way the socket's space runs), diameter_mm, length_mm, clear: bool (nothing blocks it and no body that may reach into it went unchecked), blocked: [{body, volume_mm3, from_mm (along the axis from the edge's plane), bbox}] (largest first), unchecked: [{body, reason}] (mesh bodies near the socket, overlaps that failed). Overlaps are measured on the exact faces; nothing is added to the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.socket_reach",
  "label": "Socket Reach",
  "panel": "INSPECT",
  "params": "edge: [x,y,z] (a point on a circular edge: a hole's rim, a bolt head's or a nut's top edge); diameter: mm (the socket's outside diameter); length: mm (how far along the axis to check, from the edge's plane); flip?: bool (approach from the other side; default: the side the edge has no material on); ignore?: [bodies] (bodies the socket may overlap, such as the fastener) → origin (the edge's centre), direction (unit, the way the socket's space runs), diameter_mm, length_mm, clear: bool (nothing blocks it and no body that may reach into it went unchecked), blocked: [{body, volume_mm3, from_mm (along the axis from the edge's plane), bbox}] (largest first), unchecked: [{body, reason}] (mesh bodies near the socket, overlaps that failed). Overlaps are measured on the exact faces; nothing is added to the design",
  "ribbon": [
    {
      "group": "Check",
      "in_menu": true,
      "label": "Socket Reach",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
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
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
