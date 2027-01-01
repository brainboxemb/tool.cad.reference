{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.holes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.holes.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.holes.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.holes.json)

## Input JSON Schema

\`inspect.holes\`: the holes of the final bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_tolerance_deg ` | ` number \| null ` | No | How far a hole's axis may lean from its face's normal and still be square to it, in degrees from 0 to 90 (default 0.001). | default: ` null `; minimum: ` 0 `; maximum: ` 90.0 ` |
| ` body ` | ` string \| null ` | No | The body to inspect (default: every solid body). | default: ` null ` |
| ` within ` | [` MeasureRegion `](#input-json-schema-type-measureregion) | No | Only the holes whose entry point lies in this world-coordinate box (mm), its boundary included, as \`inspect.measure\`'s \`within\` writes it: \`\{min: \[x, y, z\], max: \[x, y, z\]\}\`. \`groups\` and \`quantity\` then count those holes only. Default: every hole. |  |


### Referenced types

#### Input JSON Schema type MeasureRegion

` object `

The world-coordinate box used to filter measured bodies.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |
| ` min ` | [` Point3 `](#input-json-schema-type-point3) | Yes |  |  |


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
    "MeasureRegion": {
      "additionalProperties": false,
      "description": "The world-coordinate box used to filter measured bodies.",
      "properties": {
        "max": {
          "$ref": "#/$defs/Point3"
        },
        "min": {
          "$ref": "#/$defs/Point3"
        }
      },
      "required": [
        "min",
        "max"
      ],
      "type": "object"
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
    },
    "within": {
      "$ref": "#/$defs/MeasureRegion",
      "description": "Only the holes whose entry point lies in this world-coordinate box (mm), its boundary\nincluded, as `inspect.measure`'s `within` writes it: `{min: [x, y, z], max: [x, y, z]}`.\n`groups` and `quantity` then count those holes only. Default: every hole."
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
| ` outside_within ` | ` integer \| null ` | No | With \`within\`: how many holes lie outside the box, so are not in \`holes\`. Absent without it. | minimum: ` 0 `; format: ` "uint" ` |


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
| ` allowance ` | ` number \| null ` | No | The print allowance the hole's feature drills it with, in mm (#36051): \`diameter\` has it already, and so has a counterbore or countersink sized to the screw's head. | format: ` "double" ` |
| ` clearance ` | [` HoleBolt `](#output-json-schema-type-holebolt) \| ` null ` | No | The bolt a clearance hole's feature was made for (#36051), its standard as the hole keeps it. |  |
| ` counterbore ` | [` Counterbore `](#output-json-schema-type-counterbore) \| ` null ` | No | The counterbore at the entry. |  |
| ` countersink ` | [` Countersink `](#output-json-schema-type-countersink) \| ` null ` | No | The countersink (or chamfer) at the entry, or at the floor of the counterbore there (a countersink's head clearance). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` normal_deviation_deg ` | ` number \| null ` | No | The angle between the hole's axis and the inward normal of the planar face it starts on, in degrees; absent when it starts on no planar face. | format: ` "double" ` |
| ` source_feature ` | [` SourceFeature `](#output-json-schema-type-sourcefeature) \| ` null ` | No | The feature that made the hole's wall, when its face name traces to one. |  |
| ` stages ` | ` array ` of ([` HoleStage `](#output-json-schema-type-holestage)) | No | The whole axial profile, from the entry on: listed only when \`diameter\`, \`counterbore\` and \`countersink\` don't describe all of it (a further step, a chamfer at the far end). |  |
| ` thread ` | [` HoleThread `](#output-json-schema-type-holethread) \| ` null ` | No | The thread from a tapped hole or a modeled thread cut into its wall. |  |
| ` thread_depth ` | ` number \| null ` | No | How much of \`depth\` the thread covers, in mm: a counterbore above it and an unthreaded length are not counted. Absent without a thread. | format: ` "double" ` |


#### Output JSON Schema type HoleBolt

` object `

The bolt a clearance hole was made for (#36051), as its feature records it, while the hole is ISO 273's for it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fit ` | ` string ` | Yes | The ISO 273 fit: \`close\`, \`normal\` or \`loose\`. |  |
| ` size ` | ` string ` | Yes | The bolt size (\`M4\`); one given as a text parameter, the size it comes to now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
| ` stages ` | ` array ` of ([` HoleStage `](#output-json-schema-type-holestage)) | No | The whole axial profile, as the first member's \`stages\`; absent when the fields above describe all of it. |  |
| ` thread ` | ` string \| null ` | No | The thread designation, when tapped. |  |
| ` thread_depth ` | ` number \| null ` | No | How much of the depth the thread covers, in mm, when tapped. | format: ` "double" ` |


#### Output JSON Schema type HoleStage

` object `

One stage of a hole's axial profile.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` diameter ` | ` number ` | Yes | Its diameter at \`from\`, in mm. | format: ` "double" ` |
| ` from ` | ` number ` | Yes | The depth from the entry where it starts, in mm. | format: ` "double" ` |
| ` kind ` | ` string ` | Yes | \`cylinder\` or \`cone\`. |  |
| ` to ` | ` number ` | Yes | The depth from the entry where it ends, in mm. | format: ` "double" ` |
| ` angle_deg ` | ` number \| null ` | No | A cone's included angle, in degrees. | format: ` "double" ` |
| ` end_diameter ` | ` number \| null ` | No | A cone's diameter at \`to\`, in mm. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type HoleThread

` object `

A tapped hole's thread: its designation, class and whether it is modelled as its feature records them, its hand as the thread turns in the model (see \`hand\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` designation ` | ` string ` | Yes | The designation as written (\`M6\`, \`1/4-20 UNC\`); one given as a text parameter or expression, the size it comes to now. A body mirror's copy keeps it as written, \`-LH\` included, though its \`hand\` is the other one. |  |
| ` hand ` | ` string ` | Yes | \`right\`, \`left\` or \`both\`: the hand the thread turns in the model. \`left\` for a designation that ends in \`LH\`, except on a body mirror's copy, which turns the other way (the copy of an \`M6-LH\` hole is right-hand, as \`model.threads\` records it). |  |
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
        "allowance": {
          "description": "The print allowance the hole's feature drills it with, in mm (#36051): `diameter` has it\nalready, and so has a counterbore or countersink sized to the screw's head.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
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
        "clearance": {
          "anyOf": [
            {
              "$ref": "#/$defs/HoleBolt"
            },
            {
              "type": "null"
            }
          ],
          "description": "The bolt a clearance hole's feature was made for (#36051), its standard as the hole keeps it."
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
        "stages": {
          "description": "The whole axial profile, from the entry on: listed only when `diameter`, `counterbore`\nand `countersink` don't describe all of it (a further step, a chamfer at the far end).",
          "items": {
            "$ref": "#/$defs/HoleStage"
          },
          "type": "array"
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
          "description": "The thread from a tapped hole or a modeled thread cut into its wall."
        },
        "thread_depth": {
          "description": "How much of `depth` the thread covers, in mm: a counterbore above it and an unthreaded\nlength are not counted. Absent without a thread.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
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
    "HoleBolt": {
      "description": "The bolt a clearance hole was made for (#36051), as its feature records it, while the hole is\nISO 273's for it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fit": {
          "description": "The ISO 273 fit: `close`, `normal` or `loose`.",
          "type": "string"
        },
        "size": {
          "description": "The bolt size (`M4`); one given as a text parameter, the size it comes to now.",
          "type": "string"
        }
      },
      "required": [
        "size",
        "fit"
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
        "stages": {
          "description": "The whole axial profile, as the first member's `stages`; absent when the fields above\ndescribe all of it.",
          "items": {
            "$ref": "#/$defs/HoleStage"
          },
          "type": "array"
        },
        "thread": {
          "description": "The thread designation, when tapped.",
          "type": [
            "string",
            "null"
          ]
        },
        "thread_depth": {
          "description": "How much of the depth the thread covers, in mm, when tapped.",
          "format": "double",
          "type": [
            "number",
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
    "HoleStage": {
      "description": "One stage of a hole's axial profile.",
      "properties": {
        "angle_deg": {
          "description": "A cone's included angle, in degrees.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "diameter": {
          "description": "Its diameter at `from`, in mm.",
          "format": "double",
          "type": "number"
        },
        "end_diameter": {
          "description": "A cone's diameter at `to`, in mm.",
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
        "from": {
          "description": "The depth from the entry where it starts, in mm.",
          "format": "double",
          "type": "number"
        },
        "kind": {
          "description": "`cylinder` or `cone`.",
          "type": "string"
        },
        "to": {
          "description": "The depth from the entry where it ends, in mm.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "kind",
        "from",
        "to",
        "diameter"
      ],
      "type": "object"
    },
    "HoleThread": {
      "description": "A tapped hole's thread: its designation, class and whether it is modelled as its feature\nrecords them, its hand as the thread turns in the model (see `hand`).",
      "properties": {
        "class": {
          "description": "The tolerance class, when one was given.",
          "type": [
            "string",
            "null"
          ]
        },
        "designation": {
          "description": "The designation as written (`M6`, `1/4-20 UNC`); one given as a text parameter or\nexpression, the size it comes to now. A body mirror's copy keeps it as written, `-LH`\nincluded, though its `hand` is the other one.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "hand": {
          "description": "`right`, `left` or `both`: the hand the thread turns in the model. `left` for a designation\nthat ends in `LH`, except on a body mirror's copy, which turns the other way (the copy of\nan `M6-LH` hole is right-hand, as `model.threads` records it).",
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
    "outside_within": {
      "description": "With `within`: how many holes lie outside the box, so are not in `holes`. Absent without it.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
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
body?: name (default every solid body); within?: {min:[x,y,z], max:[x,y,z]} (world mm, as inspect.measure: only the holes whose entry point lies in the box, its boundary included; groups and quantity count those only; outside_within says how many were left out); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from a tapped hole or a modeled thread), thread_depth? (mm of the hole's depth the thread covers: a `thread_depth` past the wall counts as the whole wall), clearance?: {size, fit} (the bolt a clearance hole was made for), allowance? (mm, the print allowance its diameter has), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, stages?: [{kind: cylinder|cone, from, to (depths from the entry), diameter (at from), end_diameter? and angle_deg? (a cone's)}] (the whole profile, only when diameter, counterbore and countersink don't describe all of it), source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, thread_depth?, counterbore?, countersink?, stages?, quantity, holes: [indices into holes]}] (identical specifications and profiles, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.holes",
  "label": "Inspect Holes",
  "panel": "",
  "params": "body?: name (default every solid body); within?: {min:[x,y,z], max:[x,y,z]} (world mm, as inspect.measure: only the holes whose entry point lies in the box, its boundary included; groups and quantity count those only; outside_within says how many were left out); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from a tapped hole or a modeled thread), thread_depth? (mm of the hole's depth the thread covers: a `thread_depth` past the wall counts as the whole wall), clearance?: {size, fit} (the bolt a clearance hole was made for), allowance? (mm, the print allowance its diameter has), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, stages?: [{kind: cylinder|cone, from, to (depths from the entry), diameter (at from), end_diameter? and angle_deg? (a cone's)}] (the whole profile, only when diameter, counterbore and countersink don't describe all of it), source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, thread_depth?, counterbore?, countersink?, stages?, quantity, holes: [indices into holes]}] (identical specifications and profiles, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed",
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
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
