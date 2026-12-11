{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "joint.gear",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/joint.gear.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/joint.gear.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/joint.gear.json)

## Input JSON Schema

Gear one turning joint to another: b turns the other way from a by the ratio of the pitch radii (the same way for an internal gear), and keeps where it is, so the teeth mesh at the pose they are in. The ratio follows the radii (an expression or a round face) as the design changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The driving joint, a revolute one, by id or name. |  |
| ` b ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The driven joint, a revolute one, by id or name. Not the same joint as \`a\`. |  |
| ` ra ` | [` CouplingSize `](#input-json-schema-type-couplingsize) | Yes | a's gear: its pitch radius (or tooth count), in mm, an expression, or the round face. |  |
| ` rb ` | [` CouplingSize `](#input-json-schema-type-couplingsize) | Yes | b's gear, as \`ra\`. |  |
| ` internal ` | ` boolean \| null ` | No | One is a ring gear: both turn the same way. Default: false (b turns the other way). | default: ` null ` |
| ` link ` | ` integer ` | No | Replace that motion link (its index in \`joint.list\`'s \`links\`) instead of adding one. | minimum: ` 0 `; format: ` "uint64" ` |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |
| ` reverse ` | ` boolean \| null ` | No | Turn b the other way round. Default: false. | default: ` null ` |


### Referenced types

#### Input JSON Schema type CouplingSize

` number ` \| ` string ` \| ` object `

A length: a number (mm), an expression (text of at most 1000 bytes, kept as typed so it follows the design's parameters), or \{circle: \[x, y, z\], occurrence?\}, the round face there, by its radius, read again whenever the design changes. The circle is a point on the round face (not its centre), or the face's name as model.faces lists it.

- ` anyOf 1 ` — ` number `
- ` anyOf 2 ` — ` string `
- ` anyOf 3 ` — ` object `
    - ` circle ` — [` WorldPoint `](#input-json-schema-type-worldpoint) \| ` string ` (required in this object): A point on the round face, in world coordinates, or its name.
        - ` anyOf 1 ` — [` WorldPoint `](#input-json-schema-type-worldpoint)
        - ` anyOf 2 ` — ` string `: minLength: ` 1 `
    - ` occurrence ` — ` number \| string `: The occurrence the face is on, by id or name. Default: found from the point, or the named face's component.

#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type WorldPoint

` array ` of (` number `) \| ` object `

A point \[x, y, z\] in mm, or \{x, y, z\}, each number below 1e9 in size.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "CouplingSize": {
      "anyOf": [
        {
          "type": "number"
        },
        {
          "type": "string"
        },
        {
          "properties": {
            "circle": {
              "anyOf": [
                {
                  "$ref": "#/$defs/WorldPoint"
                },
                {
                  "minLength": 1,
                  "type": "string"
                }
              ],
              "description": "A point on the round face, in world coordinates, or its name."
            },
            "occurrence": {
              "description": "The occurrence the face is on, by id or name. Default: found from the point, or the named face's component.",
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        }
      ],
      "description": "A length: a number (mm), an expression (text of at most 1000 bytes, kept as typed so it follows the design's parameters), or {circle: [x, y, z], occurrence?}, the round face there, by its radius, read again whenever the design changes. The circle is a point on the round face (not its centre), or the face's name as model.faces lists it."
    },
    "JointKey": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "WorldPoint": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "type": "number"
            },
            "y": {
              "type": "number"
            },
            "z": {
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
      "description": "A point [x, y, z] in mm, or {x, y, z}, each number below 1e9 in size."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gear one turning joint to another: b turns the other way from a by the ratio of the pitch\nradii (the same way for an internal gear), and keeps where it is, so the teeth mesh at the pose\nthey are in. The ratio follows the radii (an expression or a round face) as the design changes.",
  "properties": {
    "a": {
      "$ref": "#/$defs/JointKey",
      "description": "The driving joint, a revolute one, by id or name."
    },
    "b": {
      "$ref": "#/$defs/JointKey",
      "description": "The driven joint, a revolute one, by id or name. Not the same joint as `a`."
    },
    "internal": {
      "default": null,
      "description": "One is a ring gear: both turn the same way. Default: false (b turns the other way).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "link": {
      "description": "Replace that motion link (its index in `joint.list`'s `links`) instead of adding one.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "ra": {
      "$ref": "#/$defs/CouplingSize",
      "description": "a's gear: its pitch radius (or tooth count), in mm, an expression, or the round face."
    },
    "rb": {
      "$ref": "#/$defs/CouplingSize",
      "description": "b's gear, as `ra`."
    },
    "reverse": {
      "default": null,
      "description": "Turn b the other way round. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "a",
    "b",
    "ra",
    "rb"
  ],
  "title": "GearParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the coupling commands return: the solve, then the motion link made and its ratio.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` link ` | ` integer ` | Yes | The motion link made (or replaced), by its index in \`joint.list\`'s \`links\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` ratio ` | ` number ` | Yes | The ratio worked out: b's units per a's, per degree (mm per degree, or degrees per mm). | format: ` "double" ` |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ConflictJoint

` object `

A joint of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictKind

` "both_parts_held" ` \| ` "over_constrained_loop" ` \| ` "loop_cannot_stay_closed" `

What a conflict is.

- ` oneOf 1 ` — ` "both_parts_held" `: The joint joins two held parts (grounded, or the root): nothing can move to close it.
- ` oneOf 2 ` — ` "over_constrained_loop" `: The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.
- ` oneOf 3 ` — ` "loop_cannot_stay_closed" `: The loop meets at the values but would have to come apart on the way to them.

#### Output JSON Schema type ConflictOccurrence

` object `

An occurrence of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name (\`root\` for the root). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictOrigin

` object `

An origin of a conflicting loop's joint, with the persistent names it holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint the origin belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence the origin is on, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_name ` | ` string ` | Yes | That occurrence's name. |  |
| ` references ` | ` array ` of (` string `) | Yes | The faces and edges the origin is made on, by persistent name with the feature that made each: \`Feature (F3:top)\`. |  |
| ` side ` | ` string ` | Yes | The joint's side: \`a\` or \`b\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` array ` of ([` ConflictJoint `](#output-json-schema-type-conflictjoint)) | No | For a conflict: the joints of the loop it closes, around it, the conflicting joint last. |  |
| ` kind ` | [` ConflictKind `](#output-json-schema-type-conflictkind) \| ` null ` | No | For a conflict: what kind it is. Left out for an error, and in quiet replies. |  |
| ` message ` | ` string \| null ` | No | For a conflict: the joint's loop in words with the names of its joints and occurrences, and why it conflicts (\`why\` as before). Left out for an error, and in quiet replies. |  |
| ` occurrences ` | ` array ` of ([` ConflictOccurrence `](#output-json-schema-type-conflictoccurrence)) | No | For a conflict: the occurrences of that loop, around it. |  |
| ` origins ` | ` array ` of ([` ConflictOrigin `](#output-json-schema-type-conflictorigin)) | No | For a conflict: the origins of the loop's joints that hold persistent face or edge names, with the feature that made each. Left out when they hold none. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ConflictJoint": {
      "description": "A joint of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictKind": {
      "description": "What a conflict is.",
      "oneOf": [
        {
          "const": "both_parts_held",
          "description": "The joint joins two held parts (grounded, or the root): nothing can move to close it.",
          "type": "string"
        },
        {
          "const": "over_constrained_loop",
          "description": "The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.",
          "type": "string"
        },
        {
          "const": "loop_cannot_stay_closed",
          "description": "The loop meets at the values but would have to come apart on the way to them.",
          "type": "string"
        }
      ]
    },
    "ConflictOccurrence": {
      "description": "An occurrence of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name (`root` for the root).",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictOrigin": {
      "description": "An origin of a conflicting loop's joint, with the persistent names it holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint the origin belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence_name": {
          "description": "That occurrence's name.",
          "type": "string"
        },
        "references": {
          "description": "The faces and edges the origin is made on, by persistent name with the feature that made\neach: `Feature (F3:top)`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "side": {
          "description": "The joint's side: `a` or `b`.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "side",
        "occurrence",
        "occurrence_name",
        "references"
      ],
      "type": "object"
    },
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.",
          "items": {
            "$ref": "#/$defs/ConflictJoint"
          },
          "type": "array"
        },
        "kind": {
          "anyOf": [
            {
              "$ref": "#/$defs/ConflictKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."
        },
        "message": {
          "description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "occurrences": {
          "description": "For a conflict: the occurrences of that loop, around it.",
          "items": {
            "$ref": "#/$defs/ConflictOccurrence"
          },
          "type": "array"
        },
        "origins": {
          "description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.",
          "items": {
            "$ref": "#/$defs/ConflictOrigin"
          },
          "type": "array"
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
    "OccurrenceDof": {
      "description": "The degrees of freedom one occurrence keeps (6 free, 0 fixed).",
      "properties": {
        "dof": {
          "description": "Its remaining degrees of freedom.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the coupling commands return: the solve, then the motion link made and its ratio.",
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
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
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
    "link": {
      "description": "The motion link made (or replaced), by its index in `joint.list`'s `links`.",
      "format": "uint",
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
    "ratio": {
      "description": "The ratio worked out: b's units per a's, per degree (mm per degree, or degrees per mm).",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "conflicts",
    "errors",
    "link",
    "ratio"
  ],
  "title": "CouplingResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
a, b: joints that turn (revolute), b driven by a; ra, rb: the gears' pitch radii (or tooth counts): mm, an expression, or {circle: [x,y,z], occurrence?}: the round face there, its radius (read again whenever the design changes, so the ratio follows edits); internal?: bool (one is a ring gear: both turn the same way; by default b turns the other way); reverse?: bool; link?: index (replace that motion link; a radius left out then keeps the old gear's, picked round face included) → link, ratio (b's degrees per a's); b keeps where it is, also when the link replaces another (at the current pose)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "joint.gear",
  "label": "Gear",
  "panel": "ASSEMBLE",
  "params": "a, b: joints that turn (revolute), b driven by a; ra, rb: the gears' pitch radii (or tooth counts): mm, an expression, or {circle: [x,y,z], occurrence?}: the round face there, its radius (read again whenever the design changes, so the ratio follows edits); internal?: bool (one is a ring gear: both turn the same way; by default b turns the other way); reverse?: bool; link?: index (replace that motion link; a radius left out then keeps the old gear's, picked round face included) → link, ratio (b's degrees per a's); b keeps where it is, also when the link replaces another (at the current pose)",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/joint.gear.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/joint.gear.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/joint.gear.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/joint.gear.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/joint.gear.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/joint.gear.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/joint.gear.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/joint.gear.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/joint.gear.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/joint.gear.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/joint.gear.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
