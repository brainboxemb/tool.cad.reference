{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.drive",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.drive.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.drive.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.drive.json)

## Input JSON Schema

Set a joint's values by hand, as far as its limits, contact sets and closed loops allow; the other joints of a closed loop follow, and the motion stops where the loop can no longer close. A value driven drops the expression joint.create gave it. Give \`value\` or \`values\`, or \`index\` with \`value\` to drive one coordinate while the others follow.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | [` JointKey `](#input-json-schema-type-jointkey) | Yes | The joint, by id or name. A rigid joint does not move. |  |
| ` continuous ` | ` boolean \| null ` | No | A frame of a drag: the reply says \`continuous\`, and the app's command line doesn't echo it. Default: false. | default: ` null ` |
| ` index ` | ` integer ` | No | Drive only this coordinate, counted from zero (0 for a revolute joint's angle); the others follow. Goes with \`value\`, not \`values\`. | minimum: ` 0 `; format: ` "uint64" ` |
| ` keep ` | [` JointKeyList `](#input-json-schema-type-jointkeylist) | No | Joints that keep the values they have now while the rest of a closed loop follows: the second axis of a universal joint, say, while the first is driven. The drive stops where the loop cannot close with them there. Not the driven joint, nor one a motion link sets. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |
| ` stop_at_budget ` | ` boolean \| null ` | No | Where a contact check runs past its sample or work budget: false fails the drive; true stops it at the last placement checked clear (\`stopped\_by\_budget\`). Default: false. | default: ` null ` |
| ` value ` | [` JointValue `](#input-json-schema-type-jointvalue) | No | One value: the joint's first coordinate, or with \`index\` the one that \`index\` names. Used when \`values\` is not a list; ignored (and not checked) when it is. |  |
| ` values ` | [` JointValues `](#input-json-schema-type-jointvalues) \| ` null ` | No | The values to drive to: one per coordinate (angles in degrees, distances in mm, or expressions worked out once). A value not given keeps its own. Not with \`index\`. |  |


### Structure: ` values `

- ` anyOf 1 ` — [` JointValues `](#input-json-schema-type-jointvalues)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


#### Input JSON Schema type JointKeyList

` array ` of ([` JointKey `](#input-json-schema-type-jointkey))

A list of joints, each by id or name. maxItems: ` 1000 `

- ` Array item ` — [` JointKey `](#input-json-schema-type-jointkey)

#### Input JSON Schema type JointValue

` number ` \| ` string `

A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as "width / 2" or "30 deg".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type JointValues

` array ` of ([` JointValue `](#input-json-schema-type-jointvalue))

A list of values, one for each of the joint's coordinates in order (the angle first for a cylindrical joint). Angles in degrees, distances in mm, or expressions.

- ` Array item ` — [` JointValue `](#input-json-schema-type-jointvalue)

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
    "JointValue": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "type": "string"
        }
      ],
      "description": "A number (degrees for an angle, mm for a distance; below 1e9 in size), or an expression (text) over the design's parameters, such as \"width / 2\" or \"30 deg\"."
    },
    "JointValues": {
      "description": "A list of values, one for each of the joint's coordinates in order (the angle first for a cylindrical joint). Angles in degrees, distances in mm, or expressions.",
      "items": {
        "$ref": "#/$defs/JointValue"
      },
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "value"
      ]
    },
    {
      "required": [
        "values"
      ]
    }
  ],
  "description": "Set a joint's values by hand, as far as its limits, contact sets and closed loops allow; the\nother joints of a closed loop follow, and the motion stops where the loop can no longer close.\nA value driven drops the expression joint.create gave it. Give `value` or `values`, or `index`\nwith `value` to drive one coordinate while the others follow.",
  "not": {
    "required": [
      "index",
      "values"
    ]
  },
  "properties": {
    "continuous": {
      "default": null,
      "description": "A frame of a drag: the reply says `continuous`, and the app's command line doesn't echo it.\nDefault: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "index": {
      "description": "Drive only this coordinate, counted from zero (0 for a revolute joint's angle); the others\nfollow. Goes with `value`, not `values`.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "joint": {
      "$ref": "#/$defs/JointKey",
      "description": "The joint, by id or name. A rigid joint does not move."
    },
    "keep": {
      "$ref": "#/$defs/JointKeyList",
      "description": "Joints that keep the values they have now while the rest of a closed loop follows: the\nsecond axis of a universal joint, say, while the first is driven. The drive stops where the\nloop cannot close with them there. Not the driven joint, nor one a motion link sets."
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "stop_at_budget": {
      "default": null,
      "description": "Where a contact check runs past its sample or work budget: false fails the drive; true\nstops it at the last placement checked clear (`stopped_by_budget`). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "value": {
      "$ref": "#/$defs/JointValue",
      "description": "One value: the joint's first coordinate, or with `index` the one that `index` names. Used\nwhen `values` is not a list; ignored (and not checked) when it is."
    },
    "values": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointValues"
        },
        {
          "type": "null"
        }
      ],
      "description": "The values to drive to: one per coordinate (angles in degrees, distances in mm, or\nexpressions worked out once). A value not given keeps its own. Not with `index`."
    }
  },
  "required": [
    "joint"
  ],
  "title": "DriveJointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.drive\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conflicts ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that disagree with the placement found through others. |  |
| ` errors ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | Yes | The joints that could not be applied (a lost origin, an expression that no longer works). |  |
| ` joint ` | ` integer ` | Yes | The joint driven, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` moved ` | ` boolean ` | Yes | Whether any occurrence moved. |  |
| ` stopped_by_contact ` | [` ContactStop `](#output-json-schema-type-contactstop) \| ` null ` | Yes | The bodies that touched, when contact stopped the drive short; \`null\` otherwise. |  |
| ` stopped_by_loop ` | [` LoopStop `](#output-json-schema-type-loopstop) \| ` null ` | Yes | The closed loop that stopped the drive short; \`null\` otherwise. |  |
| ` values ` | ` array \| null ` | Yes | Its values now, as joint.list gives them. |  |
| ` continuous ` | ` boolean \| null ` | No | True for a \`continuous\` call; left out otherwise. |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` followed ` | ` array ` of ([` FollowedValue `](#output-json-schema-type-followedvalue)) | No | The values of other joints the drive changed, because a closed loop joins them to the driven one, at most 100. A value a motion link sets is not listed. Left out when there is none, and for a \`continuous\` call. \`keep\` holds a joint where it is instead. |  |
| ` followed_omitted ` | ` integer \| null ` | No | How many more there are than \`followed\` lists. Left out when it lists them all. | minimum: ` 0 `; format: ` "uint" ` |
| ` held ` | ` array \| null ` | No | Each driven value that ended up elsewhere than asked, and why. Left out when there is none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reason ` | ` string \| null ` | No | Why the joint can move nothing: it is suppressed, its origins are lost, an import's rigid group holds both its parts (\`component.unlock\` releases them), its chain joins nothing grounded, the position marker it is held from is rolled back, or, when nothing moved, the first held value's reason. |  |
| ` requested ` | ` array \| null ` | No | The values asked for, in the same form as \`values\`. |  |
| ` stopped_by_budget ` | [` BudgetStop `](#output-json-schema-type-budgetstop) \| ` null ` | No | With \`stop\_at\_budget\`: the budget that stopped the drive short; left out otherwise. |  |
| ` unconnected ` | ` string \| null ` | No | The occurrence joined to nothing grounded, when that is the reason. |  |
| ` warnings ` | ` array ` of (` string `) | No | A value asked for beyond its joint's limits is held at the limit: one warning for each such value, saying how far past which limit it was. Left out when there is none. |  |


### Structure: ` conflicts `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` dof `

- ` Array item ` — [` OccurrenceDof `](#output-json-schema-type-occurrencedof)

### Structure: ` errors `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` fixed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` followed `

- ` Array item ` — [` FollowedValue `](#output-json-schema-type-followedvalue)

### Structure: ` held `

- ` Array item ` — [` HeldValue `](#output-json-schema-type-heldvalue)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` requested `

- ` Array item ` — [` NamedValue `](#output-json-schema-type-namedvalue)

### Structure: ` stopped_by_budget `

- ` anyOf 1 ` — [` BudgetStop `](#output-json-schema-type-budgetstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_contact `

- ` anyOf 1 ` — [` ContactStop `](#output-json-schema-type-contactstop)
- ` anyOf 2 ` — ` null `

### Structure: ` stopped_by_loop `

- ` anyOf 1 ` — [` LoopStop `](#output-json-schema-type-loopstop)
- ` anyOf 2 ` — ` null `

### Structure: ` values `

- ` Array item ` — [` NamedValue `](#output-json-schema-type-namedvalue)

### Structure: ` warnings `

- ` Array item ` — ` string `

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


#### Output JSON Schema type FollowedValue

` object `

Another joint's value that a drive changed: the joint is in a closed loop with the driven one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` from ` | ` number ` | Yes | The value it had before the drive, in \`unit\`. | format: ` "double" ` |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joint_name ` | ` string ` | Yes | The joint's name. |  |
| ` name ` | ` string ` | Yes | The coordinate's name. |  |
| ` to ` | ` number ` | Yes | The value it has now, in \`unit\`. | format: ` "double" ` |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | \`deg\` or \`mm\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type HeldValue

` object `

One driven value that ended up elsewhere than asked.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The coordinate's name. |  |
| ` requested ` | ` number ` | Yes | The value asked for, in \`unit\`. | format: ` "double" ` |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | \`deg\` or \`mm\`. |  |
| ` value ` | ` number ` | Yes | The value it has, in \`unit\`. | format: ` "double" ` |
| ` why ` | ` string ` | Yes | Why: a motion link sets it, a limit holds it, contact or a closed loop stopped it. |  |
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


#### Output JSON Schema type LoopStop

` object `

Where a closed loop stopped a drive.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fraction ` | ` number ` | Yes | How far from the start to the asked-for values the drive got (0 to 1). | format: ` "double" ` |
| ` joint ` | ` string ` | Yes | The joint whose loop opens first, by name. |  |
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
    "FollowedValue": {
      "description": "Another joint's value that a drive changed: the joint is in a closed loop with the driven one.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "from": {
          "description": "The value it had before the drive, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joint_name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "name": {
          "description": "The coordinate's name.",
          "type": "string"
        },
        "to": {
          "description": "The value it has now, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "`deg` or `mm`."
        }
      },
      "required": [
        "joint",
        "joint_name",
        "name",
        "from",
        "to",
        "unit"
      ],
      "type": "object"
    },
    "HeldValue": {
      "description": "One driven value that ended up elsewhere than asked.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The coordinate's name.",
          "type": "string"
        },
        "requested": {
          "description": "The value asked for, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "`deg` or `mm`."
        },
        "value": {
          "description": "The value it has, in `unit`.",
          "format": "double",
          "type": "number"
        },
        "why": {
          "description": "Why: a motion link sets it, a limit holds it, contact or a closed loop stopped it.",
          "type": "string"
        }
      },
      "required": [
        "name",
        "requested",
        "value",
        "unit",
        "why"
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
    "LoopStop": {
      "description": "Where a closed loop stopped a drive.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fraction": {
          "description": "How far from the start to the asked-for values the drive got (0 to 1).",
          "format": "double",
          "type": "number"
        },
        "joint": {
          "description": "The joint whose loop opens first, by name.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "fraction"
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
  "description": "What `joint.drive` returns.",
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
    "followed": {
      "description": "The values of other joints the drive changed, because a closed loop joins them to the driven\none, at most 100. A value a motion link sets is not listed. Left out when there is none, and\nfor a `continuous` call. `keep` holds a joint where it is instead.",
      "items": {
        "$ref": "#/$defs/FollowedValue"
      },
      "type": "array"
    },
    "followed_omitted": {
      "description": "How many more there are than `followed` lists. Left out when it lists them all.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "held": {
      "description": "Each driven value that ended up elsewhere than asked, and why. Left out when there is none.",
      "items": {
        "$ref": "#/$defs/HeldValue"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "joint": {
      "description": "The joint driven, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "moved": {
      "description": "Whether any occurrence moved.",
      "type": "boolean"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reason": {
      "description": "Why the joint can move nothing: it is suppressed, its origins are lost, an import's rigid\ngroup holds both its parts (`component.unlock` releases them), its chain joins nothing\ngrounded, the position marker it is held from is rolled back, or, when nothing moved, the\nfirst held value's reason.",
      "type": [
        "string",
        "null"
      ]
    },
    "requested": {
      "description": "The values asked for, in the same form as `values`.",
      "items": {
        "$ref": "#/$defs/NamedValue"
      },
      "type": [
        "array",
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
      "description": "With `stop_at_budget`: the budget that stopped the drive short; left out otherwise."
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
      "description": "The bodies that touched, when contact stopped the drive short; `null` otherwise."
    },
    "stopped_by_loop": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoopStop"
        },
        {
          "type": "null"
        }
      ],
      "description": "The closed loop that stopped the drive short; `null` otherwise."
    },
    "unconnected": {
      "description": "The occurrence joined to nothing grounded, when that is the reason.",
      "type": [
        "string",
        "null"
      ]
    },
    "values": {
      "description": "Its values now, as joint.list gives them.",
      "items": {
        "$ref": "#/$defs/NamedValue"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "warnings": {
      "description": "A value asked for beyond its joint's limits is held at the limit: one warning for each such\nvalue, saying how far past which limit it was. Left out when there is none.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "conflicts",
    "errors",
    "joint",
    "values",
    "stopped_by_contact",
    "stopped_by_loop",
    "moved"
  ],
  "title": "DriveJointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint: id|name; value | values: [angles in deg or expressions, distances] (values not given keep theirs; a value driven drops the expression joint.create gave it; clamped to the limits; the other joints of a closed loop follow, and the motion stops where the loop can no longer close → stopped_by_loop); keep?: [joints] (they keep the values they have now while the rest of the loop follows); quiet?: bool (leave out dof and fixed) → values: [{name, value, unit: deg|mm, limits}] as joint.list gives them; requested: the values asked for, in the same form; held: [{name, requested, value, unit, why}] for each driven value that ended up elsewhere (a motion link sets it, as a screw's travel follows its turn; a limit; contact; a closed loop); followed?: [{joint, joint_name, name, from, to, unit}] (the other joints' values that a closed loop changed, at most 100; followed_omitted counts the rest); warnings?: [string] (one for each value asked for beyond its limits, which holds it at the limit); moved: whether any occurrence moved; reason: why the joint can move nothing (suppressed: nothing is stored; its origins lost; its chain joined to nothing grounded (nothing is stored) → unconnected: the occurrence named; or, when nothing moved, the first held value's why); index?: zero-based coordinate to drive with value (the other coordinates follow); continuous?: bool (drag frame, suppress UI echo); stop_at_budget?: bool (default false: a contact check past its sample or work budget fails the drive; true: the drive stops at the last placement checked clear → stopped_by_budget {budget: samples|work|intersections, fraction})
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "drive",
  "id": "joint.drive",
  "label": "Drive Joints",
  "panel": "ASSEMBLE",
  "params": "joint: id|name; value | values: [angles in deg or expressions, distances] (values not given keep theirs; a value driven drops the expression joint.create gave it; clamped to the limits; the other joints of a closed loop follow, and the motion stops where the loop can no longer close → stopped_by_loop); keep?: [joints] (they keep the values they have now while the rest of the loop follows); quiet?: bool (leave out dof and fixed) → values: [{name, value, unit: deg|mm, limits}] as joint.list gives them; requested: the values asked for, in the same form; held: [{name, requested, value, unit, why}] for each driven value that ended up elsewhere (a motion link sets it, as a screw's travel follows its turn; a limit; contact; a closed loop); followed?: [{joint, joint_name, name, from, to, unit}] (the other joints' values that a closed loop changed, at most 100; followed_omitted counts the rest); warnings?: [string] (one for each value asked for beyond its limits, which holds it at the limit); moved: whether any occurrence moved; reason: why the joint can move nothing (suppressed: nothing is stored; its origins lost; its chain joined to nothing grounded (nothing is stored) → unconnected: the occurrence named; or, when nothing moved, the first held value's why); index?: zero-based coordinate to drive with value (the other coordinates follow); continuous?: bool (drag frame, suppress UI echo); stop_at_budget?: bool (default false: a contact check past its sample or work budget fails the drive; true: the drive stops at the last placement checked clear → stopped_by_budget {budget: samples|work|intersections, fraction})",
  "ribbon": [
    {
      "group": "Motion",
      "in_menu": false,
      "label": "Drive Joints",
      "tab": "Assemble"
    },
    {
      "group": "Motion",
      "in_menu": false,
      "label": "Drive Joints",
      "tab": "Assemble Mode"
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
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | output: modified |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
