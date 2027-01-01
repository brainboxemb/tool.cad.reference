{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.reach",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.reach.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.reach.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.reach.json)

## Input JSON Schema

Move an occurrence's point to a place in the world by changing the values of the joints on its chain, from where they are to the nearest pose within their limits, through motion links and keeping closed loops closed as joint.drive does. With contact sets on, the joints stop where two parts of a set would pass into each other (\`stopped\_by\_contact\`), and those that leave both parts where they are go on toward the point. With \`z\` the occurrence's axis is turned to point that way too, and a contact stops every joint. Reaches as far as it can: the reply says how close it got and what stopped it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` occurrence ` | [` OccurrenceKey `](#input-json-schema-type-occurrencekey) | Yes | The occurrence to move, by id or name. |  |
| ` point ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | Yes | Where its point goes, in world coordinates (mm). |  |
| ` at ` | [` WorldPoint `](#input-json-schema-type-worldpoint) | No | The occurrence's point, in the world where it is now (mm). Default: the centre of the box around its bodies. |  |
| ` axis ` | [` WorldDirection `](#input-json-schema-type-worlddirection) | No | The occurrence's axis, a direction in the world now, that \`z\` is the way it points. Default: its own z. Goes with \`z\`: refused without it. |  |
| ` continuous ` | ` boolean \| null ` | No | A frame of a drag: the reply says \`continuous\`, and the app's command line doesn't echo it. Default: false. | default: ` null ` |
| ` frame_checks ` | ` integer \| null ` | No | With contact sets on, a frame of a drag: the most positions the step's contact drives sample along the way, all of them together; the check where each drive starts and closing in on a contact found come on top. Where they would sample more, it stops at the last position checked clear, once a drive has one past where it started (\`stopped\_by\_budget\` \{budget: \`frame\`\}), and the next frame goes on from there. Default: no limit. | minimum: ` 1 `; format: ` "uint64" ` |
| ` from ` | [` ReachStarts `](#input-json-schema-type-reachstarts) | No | The values some joints start from instead of the design's (at most 1000): the pose the last frame of a drag showed, so the one reach that applies the drag ends where the view showed it. With contact sets on, refused unless every value is already the design's, as the move to it would not be checked for contact. Default: every joint starts where the design has it. |  |
| ` joints ` | [` JointKeyList `](#input-json-schema-type-jointkeylist) | No | Only these joints move toward the point, each by id or name (at most 1000); the other joints of a closed loop they are in follow. Default: every joint on its chain. |  |
| ` path ` | [` OccurrencePath `](#input-json-schema-type-occurrencepath) \| ` null ` | No | The copy of the occurrence to move: occurrence ids from the top of the assembly down, ending at \`occurrence\`. For an occurrence inside a sub-assembly placed more than once: each occurrence of a linked subassembly has its own copy of what is inside it. Default: the occurrence's first placement. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |
| ` scope ` | [` ReachScopeName `](#input-json-schema-type-reachscopename) \| ` null ` | No | Which joints of its chain may move: \`chain\` (every one, the default), \`subassembly\` (only those with both ends inside the subassembly that places it; at the top of the assembly, the whole chain) or \`joint\` (only its own: the nearest one up its chain that moves). With \`joints\`, only those given of these. |  |
| ` z ` | [` WorldDirection `](#input-json-schema-type-worlddirection) | No | The way the occurrence's axis then points, a direction in the world. Without \`z\` the occurrence is not turned, only moved. |  |


### Structure: ` path `

- ` anyOf 1 ` — [` OccurrencePath `](#input-json-schema-type-occurrencepath)
- ` anyOf 2 ` — ` null `

### Structure: ` scope `

- ` anyOf 1 ` — [` ReachScopeName `](#input-json-schema-type-reachscopename)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointKeyList

` array ` of ([` JointKey `](#input-json-schema-type-jointkey))

A list of joints, each by id or name. maxItems: ` 1000 `

- ` Array item ` — [` JointKey `](#input-json-schema-type-jointkey)

#### Input JSON Schema type OccurrenceKey

` number \| string `

An occurrence by id or name (0 or \`root\`: the root), or the name of a component: its first occurrence.


#### Input JSON Schema type OccurrencePath

` array ` of (` integer `)

An exact placement path: 1 to 64 occurrence ids from the root down. minItems: ` 1 `; maxItems: ` 64 `

- ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 18446744073709551615 `

#### Input JSON Schema type ReachScopeName

` string `

\`joint.reach\`'s \`scope\`: which joints of the occurrence's chain may move. enum: ` ["chain", "subassembly", "joint"] `


#### Input JSON Schema type ReachStarts

` array ` of (` object `)

Joints and the values each starts from, as joint.list gives them (degrees and mm), one value for each of the joint's coordinates. maxItems: ` 1000 `

- ` Array item ` — ` object `
    - ` joint ` — [` JointKey `](#input-json-schema-type-jointkey) (required in this object)
    - ` values ` — ` array ` of (` number `) (required in this object)
        - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type WorldDirection

` array ` of (` number `) \| ` object `

A direction \[x, y, z\] or \{x, y, z\} of numbers below 1e9 in size, not the zero vector.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object)
    - ` y ` — ` number ` (required in this object)
    - ` z ` — ` number ` (required in this object)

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
    "JointKey": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "JointKeyList": {
      "description": "A list of joints, each by id or name.",
      "items": {
        "$ref": "#/$defs/JointKey"
      },
      "maxItems": 1000,
      "type": "array"
    },
    "OccurrenceKey": {
      "description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.",
      "type": [
        "number",
        "string"
      ]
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
    "ReachScopeName": {
      "description": "`joint.reach`'s `scope`: which joints of the occurrence's chain may move.",
      "enum": [
        "chain",
        "subassembly",
        "joint"
      ],
      "type": "string"
    },
    "ReachStarts": {
      "description": "Joints and the values each starts from, as joint.list gives them (degrees and mm), one value for each of the joint's coordinates.",
      "items": {
        "properties": {
          "joint": {
            "$ref": "#/$defs/JointKey"
          },
          "values": {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "type": "array"
          }
        },
        "required": [
          "joint",
          "values"
        ],
        "type": "object"
      },
      "maxItems": 1000,
      "type": "array"
    },
    "WorldDirection": {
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
      "description": "A direction [x, y, z] or {x, y, z} of numbers below 1e9 in size, not the zero vector."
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
  "dependentRequired": {
    "axis": [
      "z"
    ]
  },
  "description": "Move an occurrence's point to a place in the world by changing the values of the joints on its\nchain, from where they are to the nearest pose within their limits, through motion links and\nkeeping closed loops closed as joint.drive does. With contact sets on, the joints stop where\ntwo parts of a set would pass into each other (`stopped_by_contact`), and those that leave both\nparts where they are go on toward the point. With `z` the occurrence's axis is turned to point\nthat way too, and a contact stops every joint. Reaches as far as it can: the reply says how\nclose it got and what stopped it.",
  "properties": {
    "at": {
      "$ref": "#/$defs/WorldPoint",
      "description": "The occurrence's point, in the world where it is now (mm). Default: the centre of the box\naround its bodies."
    },
    "axis": {
      "$ref": "#/$defs/WorldDirection",
      "description": "The occurrence's axis, a direction in the world now, that `z` is the way it points.\nDefault: its own z. Goes with `z`: refused without it."
    },
    "continuous": {
      "default": null,
      "description": "A frame of a drag: the reply says `continuous`, and the app's command line doesn't echo it.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "frame_checks": {
      "description": "With contact sets on, a frame of a drag: the most positions the step's contact drives sample\nalong the way, all of them together; the check where each drive starts and closing in on a\ncontact found come on top. Where they would sample more, it stops at the last position checked\nclear, once a drive has one past where it started (`stopped_by_budget` {budget: `frame`}), and\nthe next frame goes on from there. Default: no limit.",
      "format": "uint64",
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "from": {
      "$ref": "#/$defs/ReachStarts",
      "description": "The values some joints start from instead of the design's (at most 1000): the pose the last\nframe of a drag showed, so the one reach that applies the drag ends where the view showed\nit. With contact sets on, refused unless every value is already the design's, as the move\nto it would not be checked for contact. Default: every joint starts where the design has it."
    },
    "joints": {
      "$ref": "#/$defs/JointKeyList",
      "description": "Only these joints move toward the point, each by id or name (at most 1000); the other joints\nof a closed loop they are in follow. Default: every joint on its chain."
    },
    "occurrence": {
      "$ref": "#/$defs/OccurrenceKey",
      "description": "The occurrence to move, by id or name."
    },
    "path": {
      "anyOf": [
        {
          "$ref": "#/$defs/OccurrencePath"
        },
        {
          "type": "null"
        }
      ],
      "description": "The copy of the occurrence to move: occurrence ids from the top of the assembly down,\nending at `occurrence`. For an occurrence inside a sub-assembly placed more than once:\neach occurrence of a linked subassembly has its own copy of what is inside it. Default:\nthe occurrence's first placement."
    },
    "point": {
      "$ref": "#/$defs/WorldPoint",
      "description": "Where its point goes, in world coordinates (mm)."
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "scope": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReachScopeName"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which joints of its chain may move: `chain` (every one, the default), `subassembly` (only\nthose with both ends inside the subassembly that places it; at the top of the assembly,\nthe whole chain) or `joint` (only its own: the nearest one up its chain that moves). With\n`joints`, only those given of these."
    },
    "z": {
      "$ref": "#/$defs/WorldDirection",
      "description": "The way the occurrence's axis then points, a direction in the world. Without `z` the\noccurrence is not turned, only moved."
    }
  },
  "required": [
    "occurrence",
    "point"
  ],
  "title": "ReachParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.reach\` returns: the solve, then how close the occurrence's point got.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` error_mm ` | ` number ` | Yes | How far that is from the target, in mm. | format: ` "double" ` |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` moved ` | ` boolean ` | Yes | Whether any occurrence moved. |  |
| ` occurrence ` | ` string ` | Yes | The occurrence moved, by name. |  |
| ` point ` | ` array ` of (` number `) | Yes | Where its point is now, in world coordinates (mm). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` reached ` | ` boolean ` | Yes | Whether the point (and the axis, with \`z\`) is at the target, within tolerance. |  |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | With contact sets on: the pair of a set that stopped it where they touch, as \`joint.drive\` says (joints that leave both where they are went on from there); \`null\` when none. |  |
| ` stopped_by_limit ` | ` array \| null ` | Yes | The limits it rests on short of the point; \`null\` when none. |  |
| ` stopped_by_loop ` | [` ReachLoopStop `](#output-json-schema-type-reachloopstop) \| ` null ` | Yes | The closed loop that stopped it (its chain alone gets closer); \`null\` when none. |  |
| ` values ` | ` array ` of ([` ReachedJoint `](#output-json-schema-type-reachedjoint)) | Yes | The joints that moved, with their values now. |  |
| ` continuous ` | ` boolean \| null ` | No | True for a \`continuous\` call; left out otherwise. |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` error_deg ` | ` number \| null ` | No | With \`z\`: how far the axis points from where it was asked to, in degrees. Left out without. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reason ` | ` string \| null ` | No | Why nothing can move. Left out when the reach worked. |  |
| ` stopped_by_budget ` | [` BudgetStop `](#output-json-schema-type-budgetstop) \| ` null ` | No | With contact sets on: the contact check's budget that stopped this step short (a far point in one step needs more checks than one drive may make); it goes as far as the checks allow and the next reach goes on from there. Left out when none did. |  |
| ` stopped_by_expression ` | ` array ` of ([` ExpressionStop `](#output-json-schema-type-expressionstop)) | No | The values on its way that expressions set, short of the point: a reach doesn't move them (\`joint.drive\` does, and drops the expression). Left out when there are none. |  |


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

### Structure: ` point `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` stopped_by_budget `

- ` anyOf 1 ` — [` BudgetStop `](#output-json-schema-type-budgetstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_expression `

- ` Array item ` — [` ExpressionStop `](#output-json-schema-type-expressionstop)

### Structure: ` stopped_by_limit `

- ` Array item ` — [` LimitStop `](#output-json-schema-type-limitstop)

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` ReachLoopStop `](#output-json-schema-type-reachloopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` values `

- ` Array item ` — [` ReachedJoint `](#output-json-schema-type-reachedjoint)

### Referenced types

#### Output JSON Schema type BudgetStop

` object `

Where a contact check's budget stopped a drive (\`stop\_at\_budget\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` budget ` | ` string ` | Yes | Which budget ran out: \`samples\`, \`work\` or \`intersections\`; or \`frame\`, a reach's \`frame\_checks\`. |  |
| ` fraction ` | ` number ` | Yes | How far from the start to the asked-for values the drive got (0 to 1). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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


#### Output JSON Schema type ContactStop

` object `

Where contact stopped a drive.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | One of the bodies that touch. |  |
| ` b ` | ` string ` | Yes | The other. |  |
| ` fraction ` | ` number ` | Yes | How far from the start to the asked-for values the drive got (0 to 1). | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ExpressionStop

` object `

A value a reach would have moved, which an expression keeps where it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expression ` | ` string ` | Yes | The expression, as it was typed. |  |
| ` joint ` | ` string ` | Yes | The joint, by name. |  |
| ` value ` | ` string \| null ` | Yes | The coordinate the expression sets (angle, distance, …), by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointDriveResult

` object `

A position drive as \`joint.dynamics\` and \`joint.list\` return it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` damping ` | ` number ` | Yes | N m s/rad or N s/m. | format: ` "double" ` |
| ` stiffness ` | ` number ` | Yes | N m/rad or N/m. | format: ` "double" ` |
| ` target ` | ` number ` | Yes | rad or m. | format: ` "double" ` |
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


#### Output JSON Schema type LimitSide

` "min" ` \| ` "max" `

Which limit of a value a reach rests on.

- ` oneOf 1 ` — ` "min" `: The lowest the value goes.
- ` oneOf 2 ` — ` "max" `: The highest.

#### Output JSON Schema type LimitStop

` object `

A limit a reach came to rest on, short of the point.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint, by name. |  |
| ` limit ` | [` LimitSide `](#output-json-schema-type-limitside) | Yes | Which limit. |  |
| ` value ` | ` string \| null ` | Yes | The coordinate that rests on its limit (angle, distance, …), by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NamedValue

` object `

One of a joint's values, as \`joint.list\` gives it (rounded for reading).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dynamics ` | [` ValueDynamics `](#output-json-schema-type-valuedynamics) \| ` null ` | Yes | What a simulator reads for it (\`joint.dynamics\`), or \`null\` for none saved. |  |
| ` limits ` | ` array \| null ` | Yes | Its limits \[min, max\] in \`unit\`, or \`null\` for none. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` name ` | ` string ` | Yes | The coordinate's name (angle, distance, slide, …). |  |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | \`deg\` for an angle, \`mm\` for a distance. |  |
| ` value ` | ` number ` | Yes | Its value, in \`unit\`. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type OccurrenceDof

` object `

The degrees of freedom one occurrence keeps (6 free, 0 fixed).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof ` | ` integer ` | Yes | Its remaining degrees of freedom. | minimum: ` 0 `; format: ` "uint" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReachLoopStop

` object `

The closed loop that stopped a reach.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` string ` | Yes | The joint that closes the loop, by name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReachedJoint

` object `

A joint a reach moved.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` values ` | ` array ` of ([` NamedValue `](#output-json-schema-type-namedvalue)) | Yes | Its values now, as joint.list gives them. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ValueDynamics

` object `

A joint value's saved dynamics, in SI (\`joint.dynamics\`); each \`null\` when not set.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` armature ` | ` number \| null ` | Yes | The rotor inertia a motor adds at the joint, in kg m² or kg. | format: ` "double" ` |
| ` damping ` | ` number \| null ` | Yes | Damping, in N s/m or N m s/rad. | format: ` "double" ` |
| ` drive ` | [` JointDriveResult `](#output-json-schema-type-jointdriveresult) \| ` null ` | Yes | The position drive, \`null\` when there is none. |  |
| ` effort ` | ` number \| null ` | Yes | The most force or torque, in N or N m. | format: ` "double" ` |
| ` friction ` | ` number \| null ` | Yes | Friction, in N or N m. | format: ` "double" ` |
| ` velocity ` | ` number \| null ` | Yes | The highest speed, in m/s or rad/s. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ValueUnit

` "deg" ` \| ` "mm" `

The unit of a joint value.

- ` oneOf 1 ` — ` "deg" `: Degrees: an angle.
- ` oneOf 2 ` — ` "mm" `: Millimetres: a distance.

### Exact Output JSON Schema

```json
{
  "$defs": {
    "BudgetStop": {
      "description": "Where a contact check's budget stopped a drive (`stop_at_budget`).",
      "properties": {
        "budget": {
          "description": "Which budget ran out: `samples`, `work` or `intersections`; or `frame`, a reach's `frame_checks`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far from the start to the asked-for values the drive got (0 to 1).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "budget",
        "fraction"
      ],
      "type": "object"
    },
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
    "ContactStop": {
      "description": "Where contact stopped a drive.",
      "properties": {
        "a": {
          "description": "One of the bodies that touch.",
          "type": "string"
        },
        "b": {
          "description": "The other.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far from the start to the asked-for values the drive got (0 to 1).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "a",
        "b",
        "fraction"
      ],
      "type": "object"
    },
    "ExpressionStop": {
      "description": "A value a reach would have moved, which an expression keeps where it is.",
      "properties": {
        "expression": {
          "description": "The expression, as it was typed.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by name.",
          "type": "string"
        },
        "value": {
          "description": "The coordinate the expression sets (angle, distance, …), by name.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "joint",
        "value",
        "expression"
      ],
      "type": "object"
    },
    "JointDriveResult": {
      "description": "A position drive as `joint.dynamics` and `joint.list` return it.",
      "properties": {
        "damping": {
          "description": "N m s/rad or N s/m.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "stiffness": {
          "description": "N m/rad or N/m.",
          "format": "double",
          "type": "number"
        },
        "target": {
          "description": "rad or m.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "stiffness",
        "damping",
        "target"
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
    "LimitSide": {
      "description": "Which limit of a value a reach rests on.",
      "oneOf": [
        {
          "const": "min",
          "description": "The lowest the value goes.",
          "type": "string"
        },
        {
          "const": "max",
          "description": "The highest.",
          "type": "string"
        }
      ]
    },
    "LimitStop": {
      "description": "A limit a reach came to rest on, short of the point.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by name.",
          "type": "string"
        },
        "limit": {
          "$ref": "#/$defs/LimitSide",
          "description": "Which limit."
        },
        "value": {
          "description": "The coordinate that rests on its limit (angle, distance, …), by name.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "joint",
        "value",
        "limit"
      ],
      "type": "object"
    },
    "NamedValue": {
      "description": "One of a joint's values, as `joint.list` gives it (rounded for reading).",
      "properties": {
        "dynamics": {
          "anyOf": [
            {
              "$ref": "#/$defs/ValueDynamics"
            },
            {
              "type": "null"
            }
          ],
          "description": "What a simulator reads for it (`joint.dynamics`), or `null` for none saved."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
        "limits",
        "dynamics"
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
    },
    "ReachLoopStop": {
      "description": "The closed loop that stopped a reach.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint that closes the loop, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint"
      ],
      "type": "object"
    },
    "ReachedJoint": {
      "description": "A joint a reach moved.",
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
        "name": {
          "description": "Its name.",
          "type": "string"
        },
        "values": {
          "description": "Its values now, as joint.list gives them.",
          "items": {
            "$ref": "#/$defs/NamedValue"
          },
          "type": "array"
        }
      },
      "required": [
        "joint",
        "name",
        "values"
      ],
      "type": "object"
    },
    "ValueDynamics": {
      "description": "A joint value's saved dynamics, in SI (`joint.dynamics`); each `null` when not set.",
      "properties": {
        "armature": {
          "description": "The rotor inertia a motor adds at the joint, in kg m² or kg.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "damping": {
          "description": "Damping, in N s/m or N m s/rad.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "drive": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointDriveResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The position drive, `null` when there is none."
        },
        "effort": {
          "description": "The most force or torque, in N or N m.",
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
        "friction": {
          "description": "Friction, in N or N m.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "velocity": {
          "description": "The highest speed, in m/s or rad/s.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "required": [
        "effort",
        "velocity",
        "damping",
        "friction",
        "armature",
        "drive"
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
  "description": "What `joint.reach` returns: the solve, then how close the occurrence's point got.",
  "properties": {
    "conflicts": {
      "description": "The joints that disagree with the placement found through others.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "continuous": {
      "description": "True for a `continuous` call; left out otherwise.",
      "type": [
        "boolean",
        "null"
      ]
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
    "error_deg": {
      "description": "With `z`: how far the axis points from where it was asked to, in degrees. Left out without.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "error_mm": {
      "description": "How far that is from the target, in mm.",
      "format": "double",
      "type": "number"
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
    "moved": {
      "description": "Whether any occurrence moved.",
      "type": "boolean"
    },
    "occurrence": {
      "description": "The occurrence moved, by name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "point": {
      "description": "Where its point is now, in world coordinates (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "reached": {
      "description": "Whether the point (and the axis, with `z`) is at the target, within tolerance.",
      "type": "boolean"
    },
    "reason": {
      "description": "Why nothing can move. Left out when the reach worked.",
      "type": [
        "string",
        "null"
      ]
    },
    "stopped_by_budget": {
      "anyOf": [
        {
          "$ref": "#/$defs/BudgetStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "With contact sets on: the contact check's budget that stopped this step short (a far point\nin one step needs more checks than one drive may make); it goes as far as the checks allow\nand the next reach goes on from there. Left out when none did."
    },
    "stopped_by_contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/ContactStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "With contact sets on: the pair of a set that stopped it where they touch, as `joint.drive`\nsays (joints that leave both where they are went on from there); `null` when none."
    },
    "stopped_by_expression": {
      "description": "The values on its way that expressions set, short of the point: a reach doesn't move them\n(`joint.drive` does, and drops the expression). Left out when there are none.",
      "items": {
        "$ref": "#/$defs/ExpressionStop"
      },
      "type": "array"
    },
    "stopped_by_limit": {
      "description": "The limits it rests on short of the point; `null` when none.",
      "items": {
        "$ref": "#/$defs/LimitStop"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "stopped_by_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/ReachLoopStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "The closed loop that stopped it (its chain alone gets closer); `null` when none."
    },
    "values": {
      "description": "The joints that moved, with their values now.",
      "items": {
        "$ref": "#/$defs/ReachedJoint"
      },
      "type": "array"
    }
  },
  "required": [
    "conflicts",
    "errors",
    "occurrence",
    "point",
    "error_mm",
    "reached",
    "values",
    "moved",
    "stopped_by_limit",
    "stopped_by_loop",
    "stopped_by_contact"
  ],
  "title": "ReachResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
occurrence: id|name; path?: [occurrence ids from the top of the assembly down to occurrence] (which copy of it, when it is inside a sub-assembly placed more than once: each occurrence of a linked subassembly has its own copy of what is inside it); point: [x,y,z] (where its point goes, world); at?: [x,y,z] (its point, in the world where it is now; default: the centre of its bodies' box); z?: [x,y,z] (the way its axis then points); axis?: [x,y,z] (that axis, in the world now; default: its own z); joints?: [ids or names] (only these move toward the point; the other joints of a closed loop they are in follow); scope?: chain|subassembly|joint (default chain: every joint on its chain; subassembly: only those with both ends inside the subassembly that places it; joint: only its own, the nearest one up its chain that moves; with joints, only those given of these); quiet?: bool; continuous?: bool (a frame of a drag: the answer says continuous, and the app's command line doesn't echo it); frame_checks?: int >= 1 (with contact sets on, a frame of a drag: the most positions the step's contact drives sample along the way, all together, once a drive has one clear past its start; the check where each drive starts and closing in on a contact found come on top; it stops at the last one checked clear where they would sample more, stopped_by_budget {budget: frame}). Moves the values of the joints on its chain from where they are to the nearest pose, within their limits, through motion links, keeping closed loops closed as joint.drive does; with contact sets on, they stop where two parts of a set would pass into each other, and the joints of the chain that leave both of those parts where they are go on toward the point (not with z); from?: [{joint, values}] (the values those joints start from instead of the design's, as joint.list gives them: the pose a drag's last frame showed; with contact sets on, refused unless every value is already the design's) → reached; error_mm (and error_deg with z): how close it got; point: where its point is; values: [{joint, name, values}] of the joints that moved, as joint.list gives them; moved; stopped_by_limit: [{joint, value, limit: min|max}]: the limits it rests on short of the point; stopped_by_loop: {joint}: the closed loop that stopped it (its chain alone gets closer); stopped_by_expression: [{joint, value, expression}]: short of the point, the values expressions set, which it leaves alone (joint.drive moves one and drops its expression); stopped_by_contact: the pair of a contact set that stopped it, as joint.drive says; stopped_by_budget: {budget: samples|work|intersections|frame, fraction}: with contact sets on, a step whose checks need more than one drive may make, or more than frame_checks, goes as far as they allow (reach again to go on); reason: why nothing can move
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reach",
  "id": "joint.reach",
  "label": "Reach Point",
  "panel": "",
  "params": "occurrence: id|name; path?: [occurrence ids from the top of the assembly down to occurrence] (which copy of it, when it is inside a sub-assembly placed more than once: each occurrence of a linked subassembly has its own copy of what is inside it); point: [x,y,z] (where its point goes, world); at?: [x,y,z] (its point, in the world where it is now; default: the centre of its bodies' box); z?: [x,y,z] (the way its axis then points); axis?: [x,y,z] (that axis, in the world now; default: its own z); joints?: [ids or names] (only these move toward the point; the other joints of a closed loop they are in follow); scope?: chain|subassembly|joint (default chain: every joint on its chain; subassembly: only those with both ends inside the subassembly that places it; joint: only its own, the nearest one up its chain that moves; with joints, only those given of these); quiet?: bool; continuous?: bool (a frame of a drag: the answer says continuous, and the app's command line doesn't echo it); frame_checks?: int >= 1 (with contact sets on, a frame of a drag: the most positions the step's contact drives sample along the way, all together, once a drive has one clear past its start; the check where each drive starts and closing in on a contact found come on top; it stops at the last one checked clear where they would sample more, stopped_by_budget {budget: frame}). Moves the values of the joints on its chain from where they are to the nearest pose, within their limits, through motion links, keeping closed loops closed as joint.drive does; with contact sets on, they stop where two parts of a set would pass into each other, and the joints of the chain that leave both of those parts where they are go on toward the point (not with z); from?: [{joint, values}] (the values those joints start from instead of the design's, as joint.list gives them: the pose a drag's last frame showed; with contact sets on, refused unless every value is already the design's) → reached; error_mm (and error_deg with z): how close it got; point: where its point is; values: [{joint, name, values}] of the joints that moved, as joint.list gives them; moved; stopped_by_limit: [{joint, value, limit: min|max}]: the limits it rests on short of the point; stopped_by_loop: {joint}: the closed loop that stopped it (its chain alone gets closer); stopped_by_expression: [{joint, value, expression}]: short of the point, the values expressions set, which it leaves alone (joint.drive moves one and drops its expression); stopped_by_contact: the pair of a contact set that stopped it, as joint.drive says; stopped_by_budget: {budget: samples|work|intersections|frame, fraction}: with contact sets on, a step whose checks need more than one drive may make, or more than frame_checks, goes as far as they allow (reach again to go on); reason: why nothing can move",
  "ribbon": [
    {
      "group": "Joints",
      "in_menu": true,
      "label": "Reach Point",
      "tab": "Assemble"
    }
  ],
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
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | output: modified |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | input: modified, output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
