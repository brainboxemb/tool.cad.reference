{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "joint.list",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/joint.list.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/joint.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/joint.list.json)

## Input JSON Schema

List the joints, motion links and joint origins, with the solve.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the joints, motion links and joint origins, with the solve.",
  "properties": {
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "ListJointsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.list\` returns: the solve, then every joint, motion link and joint origin.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` floating ` | ` array ` of ([` FloatingChain `](#output-json-schema-type-floatingchain)) | Yes | Joint chains joined to nothing grounded. |  |
| ` joints ` | ` array ` of ([` ListedJoint `](#output-json-schema-type-listedjoint)) | Yes | Every joint. |  |
| ` links ` | ` array ` of ([` LinkInfo `](#output-json-schema-type-linkinfo)) | Yes | Every motion link, by its index. |  |
| ` origins ` | ` array ` of ([` ListedOrigin `](#output-json-schema-type-listedorigin)) | Yes | Every named joint origin. |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` floating `

- ` Array item ` — [` FloatingChain `](#output-json-schema-type-floatingchain)

### Structure: ` joints `

- ` Array item ` — [` ListedJoint `](#output-json-schema-type-listedjoint)

### Structure: ` links `

- ` Array item ` — [` LinkInfo `](#output-json-schema-type-linkinfo)

### Structure: ` origins `

- ` Array item ` — [` ListedOrigin `](#output-json-schema-type-listedorigin)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CamLift

` object `

A cam's follower travel over one turn of the cam.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` max ` | ` number ` | Yes | Its highest value. | format: ` "double" ` |
| ` min ` | ` number ` | Yes | The follower's lowest value, in \`unit\`. | format: ` "double" ` |
| ` rise ` | ` number ` | Yes | \`max\` less \`min\`. | format: ` "double" ` |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | \`deg\` for an oscillating follower, \`mm\` for a translating one. |  |


#### Output JSON Schema type Coupling

` object `

What the link's ratio is worked out from: \`type\` is gear (ra, rb, internal?, reverse?), rack\_pinion (radius, reverse?), screw (pitch, reverse?) or cam (profile, follower, tip?, reverse?), with the keys that type holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` type ` | ` enum ` | Yes |  | enum: ` ["gear", "rack_pinion", "screw", "cam"] ` |


#### Output JSON Schema type FloatingChain

` object `

Joints joined to nothing grounded, which the solver places none of.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array ` of (` string `) | Yes | Its joints, by name. Driving them moves nothing. |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | The chain's occurrences, by name. |  |


#### Output JSON Schema type JointExpressions

` object `

The expressions a joint's numbers follow, over the design's parameters.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` string \| null ` | No | The angle's expression. |  |
| ` offset ` | ` string \| null ` | No | The offset's expression. |  |
| ` values ` | ` array ` of (` string \| null `) | No | The expression of each value by index, \`null\` for a value that is a number. |  |


#### Output JSON Schema type JointFrame

` object `

A joint origin's frame in the world.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes | The origin \[x, y, z\], in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes | The z axis \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |


#### Output JSON Schema type JointKindName

` string `

A joint's type as the replies name it. enum: ` ["rigid", "revolute", "slider", "cylindrical", "pin_slot", "planar", "ball", "parallel", "perpendicular", "angle", "point_on_plane", "point_on_line", "line_on_plane"] `


#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |


#### Output JSON Schema type LinkInfo

` object `

A motion link, as \`joint.list\` and \`joint.inspect\` give it: b's value follows a's.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` integer ` | Yes | The driving joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` b ` | ` integer ` | Yes | The driven joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ia ` | ` integer ` | Yes | The driving value's index. | minimum: ` 0 `; format: ` "uint" ` |
| ` ib ` | ` integer ` | Yes | The driven value's index. | minimum: ` 0 `; format: ` "uint" ` |
| ` offset ` | ` number ` | Yes | In b's units (\`unit\`). | format: ` "double" ` |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | b's unit. |  |
| ` coupling ` | [` Coupling `](#output-json-schema-type-coupling) | No | What the ratio is worked out from, for a gear, a rack and pinion, a screw or a cam. |  |
| ` error ` | ` string \| null ` | No | Why the coupling can't be worked out now. |  |
| ` lift ` | [` CamLift `](#output-json-schema-type-camlift) \| ` null ` | No | A cam's follower travel: \`null\` when its table is not whole (a hand-edited file). Only for a cam. |  |
| ` ratio ` | ` number \| null ` | No | b's units per a's, per degree: b = ratio · a + offset. A cam has a \`lift\` instead. | format: ` "double" ` |


#### Output JSON Schema type ListedJoint

` object `

A joint as \`joint.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` integer ` | Yes | Side a's occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` b ` | ` integer ` | Yes | Side b's occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` flip ` | ` boolean ` | Yes | Whether b's z lies along a's. |  |
| ` frame_a ` | [` JointFrame `](#output-json-schema-type-jointframe) \| ` null ` | Yes | Side a's frame in the world, \`null\` when its origin is lost. |  |
| ` frame_b ` | [` JointFrame `](#output-json-schema-type-jointframe) \| ` null ` | Yes | Side b's frame in the world, \`null\` when its origin is lost. |  |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` offset ` | ` number ` | Yes | The distance from a's frame to b's along z, in mm. | format: ` "double" ` |
| ` suppressed ` | ` boolean ` | Yes | Whether the joint is suppressed (it places nothing). |  |
| ` type ` | [` JointKindName `](#output-json-schema-type-jointkindname) | Yes | Its type. |  |
| ` values ` | ` array ` of ([` NamedValue `](#output-json-schema-type-namedvalue)) | Yes | Its values as the solver places them (after motion links), with their limits. |  |
| ` visible ` | ` boolean ` | Yes | Whether the joint is shown in the viewport. |  |
| ` constraint ` | ` string \| null ` | No | The assembly constraint the joint was made as (mate, flush…). Left out for a joint made as a joint. |  |
| ` expressions ` | [` JointExpressions `](#output-json-schema-type-jointexpressions) | No | The expressions the joint follows. Left out when it has none. |  |


#### Output JSON Schema type ListedOrigin

` object `

A named joint origin.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence it is on, by id. | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type NamedValue

` object `

One of a joint's values, as \`joint.list\` gives it (rounded for reading).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` limits ` | ` array \| null ` | Yes | Its limits \[min, max\] in \`unit\`, or \`null\` for none. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string ` | Yes | The coordinate's name (angle, distance, slide, …). |  |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | \`deg\` for an angle, \`mm\` for a distance. |  |
| ` value ` | ` number ` | Yes | Its value, in \`unit\`. | format: ` "double" ` |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |


#### Output JSON Schema type ValueUnit

` "deg" ` \| ` "mm" `

The unit of a joint value.

- ` oneOf 1 ` — ` "deg" `: Degrees: an angle.
- ` oneOf 2 ` — ` "mm" `: Millimetres: a distance.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "CamLift": {
      "description": "A cam's follower travel over one turn of the cam.",
      "properties": {
        "max": {
          "description": "Its highest value.",
          "format": "double",
          "type": "number"
        },
        "min": {
          "description": "The follower's lowest value, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "rise": {
          "description": "`max` less `min`.",
          "format": "double",
          "type": "number"
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "`deg` for an oscillating follower, `mm` for a translating one."
        }
      },
      "required": [
        "min",
        "max",
        "rise",
        "unit"
      ],
      "type": "object"
    },
    "Coupling": {
      "description": "What the link's ratio is worked out from: `type` is gear (ra, rb, internal?, reverse?), rack_pinion (radius, reverse?), screw (pitch, reverse?) or cam (profile, follower, tip?, reverse?), with the keys that type holds.",
      "properties": {
        "type": {
          "enum": [
            "gear",
            "rack_pinion",
            "screw",
            "cam"
          ]
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "FloatingChain": {
      "description": "Joints joined to nothing grounded, which the solver places none of.",
      "properties": {
        "joints": {
          "description": "Its joints, by name. Driving them moves nothing.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "occurrences": {
          "description": "The chain's occurrences, by name.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "occurrences",
        "joints"
      ],
      "type": "object"
    },
    "JointExpressions": {
      "description": "The expressions a joint's numbers follow, over the design's parameters.",
      "properties": {
        "angle": {
          "description": "The angle's expression.",
          "type": [
            "string",
            "null"
          ]
        },
        "offset": {
          "description": "The offset's expression.",
          "type": [
            "string",
            "null"
          ]
        },
        "values": {
          "description": "The expression of each value by index, `null` for a value that is a number.",
          "items": {
            "type": [
              "string",
              "null"
            ]
          },
          "type": "array"
        }
      },
      "type": "object"
    },
    "JointFrame": {
      "description": "A joint origin's frame in the world.",
      "properties": {
        "origin": {
          "description": "The origin [x, y, z], in mm.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "z": {
          "description": "The z axis [x, y, z].",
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
        "z"
      ],
      "type": "object"
    },
    "JointKindName": {
      "description": "A joint's type as the replies name it.",
      "enum": [
        "rigid",
        "revolute",
        "slider",
        "cylindrical",
        "pin_slot",
        "planar",
        "ball",
        "parallel",
        "perpendicular",
        "angle",
        "point_on_plane",
        "point_on_line",
        "line_on_plane"
      ],
      "type": "string"
    },
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "LinkInfo": {
      "description": "A motion link, as `joint.list` and `joint.inspect` give it: b's value follows a's.",
      "properties": {
        "a": {
          "description": "The driving joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "b": {
          "description": "The driven joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "coupling": {
          "$ref": "#/$defs/Coupling",
          "description": "What the ratio is worked out from, for a gear, a rack and pinion, a screw or a cam."
        },
        "error": {
          "description": "Why the coupling can't be worked out now.",
          "type": [
            "string",
            "null"
          ]
        },
        "ia": {
          "description": "The driving value's index.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "ib": {
          "description": "The driven value's index.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "lift": {
          "anyOf": [
            {
              "$ref": "#/$defs/CamLift"
            },
            {
              "type": "null"
            }
          ],
          "description": "A cam's follower travel: `null` when its table is not whole (a hand-edited file). Only for\na cam."
        },
        "offset": {
          "description": "In b's units (`unit`).",
          "format": "double",
          "type": "number"
        },
        "ratio": {
          "description": "b's units per a's, per degree: b = ratio · a + offset. A cam has a `lift` instead.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "b's unit."
        }
      },
      "required": [
        "a",
        "ia",
        "b",
        "ib",
        "offset",
        "unit"
      ],
      "type": "object"
    },
    "ListedJoint": {
      "description": "A joint as `joint.list` gives it.",
      "properties": {
        "a": {
          "description": "Side a's occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "b": {
          "description": "Side b's occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "constraint": {
          "description": "The assembly constraint the joint was made as (mate, flush…). Left out for a joint made\nas a joint.",
          "type": [
            "string",
            "null"
          ]
        },
        "expressions": {
          "$ref": "#/$defs/JointExpressions",
          "description": "The expressions the joint follows. Left out when it has none."
        },
        "flip": {
          "description": "Whether b's z lies along a's.",
          "type": "boolean"
        },
        "frame_a": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointFrame"
            },
            {
              "type": "null"
            }
          ],
          "description": "Side a's frame in the world, `null` when its origin is lost."
        },
        "frame_b": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointFrame"
            },
            {
              "type": "null"
            }
          ],
          "description": "Side b's frame in the world, `null` when its origin is lost."
        },
        "id": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        },
        "offset": {
          "description": "The distance from a's frame to b's along z, in mm.",
          "format": "double",
          "type": "number"
        },
        "suppressed": {
          "description": "Whether the joint is suppressed (it places nothing).",
          "type": "boolean"
        },
        "type": {
          "$ref": "#/$defs/JointKindName",
          "description": "Its type."
        },
        "values": {
          "description": "Its values as the solver places them (after motion links), with their limits.",
          "items": {
            "$ref": "#/$defs/NamedValue"
          },
          "type": "array"
        },
        "visible": {
          "description": "Whether the joint is shown in the viewport.",
          "type": "boolean"
        }
      },
      "required": [
        "id",
        "name",
        "type",
        "a",
        "b",
        "values",
        "flip",
        "offset",
        "suppressed",
        "visible",
        "frame_a",
        "frame_b"
      ],
      "type": "object"
    },
    "ListedOrigin": {
      "description": "A named joint origin.",
      "properties": {
        "name": {
          "description": "Its name.",
          "type": "string"
        },
        "occurrence": {
          "description": "The occurrence it is on, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "name",
        "occurrence"
      ],
      "type": "object"
    },
    "NamedValue": {
      "description": "One of a joint's values, as `joint.list` gives it (rounded for reading).",
      "properties": {
        "limits": {
          "description": "Its limits [min, max] in `unit`, or `null` for none.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": [
            "array",
            "null"
          ]
        },
        "name": {
          "description": "The coordinate's name (angle, distance, slide, …).",
          "type": "string"
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "`deg` for an angle, `mm` for a distance."
        },
        "value": {
          "description": "Its value, in `unit`.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "name",
        "value",
        "unit",
        "limits"
      ],
      "type": "object"
    },
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "occurrence",
        "dof"
      ],
      "type": "object"
    },
    "ValueUnit": {
      "description": "The unit of a joint value.",
      "oneOf": [
        {
          "const": "deg",
          "description": "Degrees: an angle.",
          "type": "string"
        },
        {
          "const": "mm",
          "description": "Millimetres: a distance.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.list` returns: the solve, then every joint, motion link and joint origin.",
  "properties": {
    "conflicts": {
      "description": "The joints that disagree with the placement found through others.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "dof": {
      "description": "Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with `quiet`.",
      "items": {
        "$ref": "#/$defs/OccurrenceDof"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "errors": {
      "description": "The joints that could not be applied (a lost origin, an expression that no longer works).",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "fixed": {
      "description": "The occurrences fixed in place (grounded, or the root), by id. Left out with `quiet`.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "floating": {
      "description": "Joint chains joined to nothing grounded.",
      "items": {
        "$ref": "#/$defs/FloatingChain"
      },
      "type": "array"
    },
    "joints": {
      "description": "Every joint.",
      "items": {
        "$ref": "#/$defs/ListedJoint"
      },
      "type": "array"
    },
    "links": {
      "description": "Every motion link, by its index.",
      "items": {
        "$ref": "#/$defs/LinkInfo"
      },
      "type": "array"
    },
    "origins": {
      "description": "Every named joint origin.",
      "items": {
        "$ref": "#/$defs/ListedOrigin"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "conflicts",
    "errors",
    "joints",
    "links",
    "origins",
    "floating"
  ],
  "title": "ListJointsResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ joints (type, occurrences, values, limits; expressions: {offset?, angle?, values?} when they were typed as expressions), origins, links, degrees of freedom, conflicts, floating: [{occurrences, joints}] (joint chains joined to nothing grounded: the solver places none of them, so driving them moves nothing)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "joint.list",
  "label": "List Joints",
  "panel": "",
  "params": "→ joints (type, occurrences, values, limits; expressions: {offset?, angle?, values?} when they were typed as expressions), origins, links, degrees of freedom, conflicts, floating: [{occurrences, joints}] (joint chains joined to nothing grounded: the solver places none of them, so driving them moves nothing)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/joint.list.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.list.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/joint.list.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.list.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.list.md) | metadata changed | output: modified |
| [0.52.0](../../0.52.0/commands/joint.list.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.list.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.list.md) | unchanged | output: modified |
| [0.48.1](../../0.48.1/commands/joint.list.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/joint.list.md) | metadata changed | input: modified, output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.list.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
