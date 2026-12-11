{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.holes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.holes.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.holes.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.holes.json)

## Input JSON Schema

\`inspect.holes\`: the holes of the final bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_tolerance_deg ` | ` number \| null ` | No | How far a hole's axis may lean from its face's normal and still be square to it, in degrees from 0 to 90 (default 0.001). | default: ` null `; minimum: ` 0 `; maximum: ` 90.0 ` |
| ` body ` | ` string \| null ` | No | The body to inspect (default: every solid body). | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`inspect.holes`: the holes of the final bodies.",
  "properties": {
    "angle_tolerance_deg": {
      "default": null,
      "description": "How far a hole's axis may lean from its face's normal and still be square to it, in\ndegrees from 0 to 90 (default 0.001).",
      "maximum": 90.0,
      "minimum": 0,
      "type": [
        "number",
        "null"
      ]
    },
    "body": {
      "default": null,
      "description": "The body to inspect (default: every solid body).",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "HolesParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

\`inspect.holes\`'s reply: the holes, and the holes grouped by specification.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_tolerance_deg ` | ` number ` | Yes | The tolerance \`off\_normal\` was judged with, in degrees. | format: ` "double" ` |
| ` groups ` | ` array ` of ([` HoleGroup `](#output-json-schema-type-holegroup)) | Yes | The holes grouped by identical specification, ready for a hole table. |  |
| ` holes ` | ` array ` of ([` Hole `](#output-json-schema-type-hole)) | Yes | The holes, body by body, each body's in coordinate order. |  |
| ` unchecked ` | ` array ` of ([` Unchecked `](#output-json-schema-type-unchecked)) | Yes | Bodies that could not be inspected, with why (a mesh body, a body the kernel refuses). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` groups `

- ` Array item ` — [` HoleGroup `](#output-json-schema-type-holegroup)

### Structure: ` holes `

- ` Array item ` — [` Hole `](#output-json-schema-type-hole)

### Structure: ` unchecked `

- ` Array item ` — [` Unchecked `](#output-json-schema-type-unchecked)

### Referenced types

#### Output JSON Schema type Counterbore

` object `

A counterbore.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` depth ` | ` number ` | Yes | Its depth from the entry, in mm. | format: ` "double" ` |
| ` diameter ` | ` number ` | Yes | Its diameter, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Countersink

` object `

A countersink or chamfer.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes | Its included angle, in degrees. | format: ` "double" ` |
| ` diameter ` | ` number ` | Yes | Its diameter at the entry, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Hole

` object `

One hole, read from the exact faces of the final body.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axis ` | ` array ` of (` number `) | Yes | The unit axis, from the entry point into the material. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` body ` | ` string ` | Yes | The body the hole is in. |  |
| ` center ` | ` array ` of (` number `) | Yes | The entry point: the centre of the hole where it starts, in world coordinates. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` depth ` | ` number ` | Yes | The depth from the entry point, in mm: the full run of the walls, a counterbore or countersink included, a drill point's cone not. | format: ` "double" ` |
| ` diameter ` | ` number ` | Yes | The hole's diameter, in mm (its narrowest part: a counterbore's or countersink's is its own). | format: ` "double" ` |
| ` off_normal ` | ` boolean ` | Yes | Whether the axis leans more than \`angle\_tolerance\_deg\` from the face's normal. |  |
| ` through ` | ` boolean ` | Yes | Whether the hole runs through (open at both ends). |  |
| ` counterbore ` | [` Counterbore `](#output-json-schema-type-counterbore) \| ` null ` | No | The counterbore at the entry. |  |
| ` countersink ` | [` Countersink `](#output-json-schema-type-countersink) \| ` null ` | No | The countersink (or chamfer) at the entry, or at the floor of the counterbore there (a countersink's head clearance). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` normal_deviation_deg ` | ` number \| null ` | No | The angle between the hole's axis and the inward normal of the planar face it starts on, in degrees; absent when it starts on no planar face. | format: ` "double" ` |
| ` source_feature ` | [` SourceFeature `](#output-json-schema-type-sourcefeature) \| ` null ` | No | The feature that made the hole's wall, when its face name traces to one. |  |
| ` thread ` | [` HoleThread `](#output-json-schema-type-holethread) \| ` null ` | No | The thread, when the feature that made the hole tapped it. |  |


#### Output JSON Schema type HoleGroup

` object `

Holes of one specification.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` depth ` | ` number ` | Yes | The depth, in mm. | format: ` "double" ` |
| ` diameter ` | ` number ` | Yes | The diameter, in mm. | format: ` "double" ` |
| ` holes ` | ` array ` of (` integer `) | Yes | The members, as indices into \`holes\`. |  |
| ` quantity ` | ` integer ` | Yes | How many holes have this specification. | minimum: ` 0 `; format: ` "uint" ` |
| ` through ` | ` boolean ` | Yes | Whether the holes run through. |  |
| ` counterbore ` | [` Counterbore `](#output-json-schema-type-counterbore) \| ` null ` | No | The counterbore, when there is one. |  |
| ` countersink ` | [` Countersink `](#output-json-schema-type-countersink) \| ` null ` | No | The countersink, when there is one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` thread ` | ` string \| null ` | No | The thread designation, when tapped. |  |


#### Output JSON Schema type HoleThread

` object `

A tapped hole's thread, as its feature records it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` designation ` | ` string ` | Yes | The designation as written (\`M6\`, \`1/4-20 UNC\`); one given as a text parameter or expression, the size it comes to now. |  |
| ` hand ` | ` string ` | Yes | \`right\`, \`left\` or \`both\`; \`left\` for a designation that ends in \`LH\`. |  |
| ` modeled ` | ` boolean ` | Yes | Whether the thread is cut into the wall (otherwise it is listed only). |  |
| ` class ` | ` string \| null ` | No | The tolerance class, when one was given. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SourceFeature

` object `

The feature a hole traces to.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Its id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Unchecked

` object `

A body that could not be inspected.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body's name. |  |
| ` reason ` | ` string ` | Yes | Why not. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Counterbore": {
      "description": "A counterbore.",
      "properties": {
        "depth": {
          "description": "Its depth from the entry, in mm.",
          "format": "double",
          "type": "number"
        },
        "diameter": {
          "description": "Its diameter, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "diameter",
        "depth"
      ],
      "type": "object"
    },
    "Countersink": {
      "description": "A countersink or chamfer.",
      "properties": {
        "angle_deg": {
          "description": "Its included angle, in degrees.",
          "format": "double",
          "type": "number"
        },
        "diameter": {
          "description": "Its diameter at the entry, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "diameter",
        "angle_deg"
      ],
      "type": "object"
    },
    "Hole": {
      "description": "One hole, read from the exact faces of the final body.",
      "properties": {
        "axis": {
          "description": "The unit axis, from the entry point into the material.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body the hole is in.",
          "type": "string"
        },
        "center": {
          "description": "The entry point: the centre of the hole where it starts, in world coordinates.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "counterbore": {
          "anyOf": [
            {
              "$ref": "#/$defs/Counterbore"
            },
            {
              "type": "null"
            }
          ],
          "description": "The counterbore at the entry."
        },
        "countersink": {
          "anyOf": [
            {
              "$ref": "#/$defs/Countersink"
            },
            {
              "type": "null"
            }
          ],
          "description": "The countersink (or chamfer) at the entry, or at the floor of the counterbore there (a\ncountersink's head clearance)."
        },
        "depth": {
          "description": "The depth from the entry point, in mm: the full run of the walls, a counterbore or\ncountersink included, a drill point's cone not.",
          "format": "double",
          "type": "number"
        },
        "diameter": {
          "description": "The hole's diameter, in mm (its narrowest part: a counterbore's or countersink's is its own).",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "normal_deviation_deg": {
          "description": "The angle between the hole's axis and the inward normal of the planar face it starts on,\nin degrees; absent when it starts on no planar face.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "off_normal": {
          "description": "Whether the axis leans more than `angle_tolerance_deg` from the face's normal.",
          "type": "boolean"
        },
        "source_feature": {
          "anyOf": [
            {
              "$ref": "#/$defs/SourceFeature"
            },
            {
              "type": "null"
            }
          ],
          "description": "The feature that made the hole's wall, when its face name traces to one."
        },
        "thread": {
          "anyOf": [
            {
              "$ref": "#/$defs/HoleThread"
            },
            {
              "type": "null"
            }
          ],
          "description": "The thread, when the feature that made the hole tapped it."
        },
        "through": {
          "description": "Whether the hole runs through (open at both ends).",
          "type": "boolean"
        }
      },
      "required": [
        "body",
        "center",
        "axis",
        "diameter",
        "depth",
        "through",
        "off_normal"
      ],
      "type": "object"
    },
    "HoleGroup": {
      "description": "Holes of one specification.",
      "properties": {
        "counterbore": {
          "anyOf": [
            {
              "$ref": "#/$defs/Counterbore"
            },
            {
              "type": "null"
            }
          ],
          "description": "The counterbore, when there is one."
        },
        "countersink": {
          "anyOf": [
            {
              "$ref": "#/$defs/Countersink"
            },
            {
              "type": "null"
            }
          ],
          "description": "The countersink, when there is one."
        },
        "depth": {
          "description": "The depth, in mm.",
          "format": "double",
          "type": "number"
        },
        "diameter": {
          "description": "The diameter, in mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "holes": {
          "description": "The members, as indices into `holes`.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "quantity": {
          "description": "How many holes have this specification.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "thread": {
          "description": "The thread designation, when tapped.",
          "type": [
            "string",
            "null"
          ]
        },
        "through": {
          "description": "Whether the holes run through.",
          "type": "boolean"
        }
      },
      "required": [
        "diameter",
        "depth",
        "through",
        "quantity",
        "holes"
      ],
      "type": "object"
    },
    "HoleThread": {
      "description": "A tapped hole's thread, as its feature records it.",
      "properties": {
        "class": {
          "description": "The tolerance class, when one was given.",
          "type": [
            "string",
            "null"
          ]
        },
        "designation": {
          "description": "The designation as written (`M6`, `1/4-20 UNC`); one given as a text parameter or\nexpression, the size it comes to now.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hand": {
          "description": "`right`, `left` or `both`; `left` for a designation that ends in `LH`.",
          "type": "string"
        },
        "modeled": {
          "description": "Whether the thread is cut into the wall (otherwise it is listed only).",
          "type": "boolean"
        }
      },
      "required": [
        "designation",
        "hand",
        "modeled"
      ],
      "type": "object"
    },
    "SourceFeature": {
      "description": "The feature a hole traces to.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "Its id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "Unchecked": {
      "description": "A body that could not be inspected.",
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
          "description": "Why not.",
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
  "description": "`inspect.holes`'s reply: the holes, and the holes grouped by specification.",
  "properties": {
    "angle_tolerance_deg": {
      "description": "The tolerance `off_normal` was judged with, in degrees.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "groups": {
      "description": "The holes grouped by identical specification, ready for a hole table.",
      "items": {
        "$ref": "#/$defs/HoleGroup"
      },
      "type": "array"
    },
    "holes": {
      "description": "The holes, body by body, each body's in coordinate order.",
      "items": {
        "$ref": "#/$defs/Hole"
      },
      "type": "array"
    },
    "unchecked": {
      "description": "Bodies that could not be inspected, with why (a mesh body, a body the kernel refuses).",
      "items": {
        "$ref": "#/$defs/Unchecked"
      },
      "type": "array"
    }
  },
  "required": [
    "holes",
    "groups",
    "angle_tolerance_deg",
    "unchecked"
  ],
  "title": "Holes",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: name (default every solid body); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from the hole feature), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, counterbore?, countersink?, quantity, holes: [indices into holes]}] (identical specifications, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.holes",
  "label": "Inspect Holes",
  "panel": "",
  "params": "body?: name (default every solid body); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from the hole feature), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, counterbore?, countersink?, quantity, holes: [indices into holes]}] (identical specifications, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/inspect.holes.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.holes.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.holes.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
