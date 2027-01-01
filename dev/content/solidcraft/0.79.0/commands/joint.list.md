{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.list.json)

## Input JSON Schema

List the joints, motion links and joint origins, with the solve. With no filter every joint is listed, as always; the filters keep a joint only when it passes all of them, and \`omitted\` then counts what they left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dof_free_only ` | ` boolean \| null ` | No | In \`dof\`, list only the occurrences that can still move (dof above 0); \`omitted.dof\` counts the others. Default: false. | default: ` null ` |
| ` exclude_rigid ` | ` boolean \| null ` | No | Leave out every rigid joint. Default: false. | default: ` null ` |
| ` exclude_rigid_groups ` | ` boolean \| null ` | No | Leave out the rigid joints that hold a component's contents together (an imported assembly's placements: both ends inside the same component other than the root, as \`component.unlock\` removes them). Rigid joints between top-level parts stay. Default: false. | default: ` null ` |
| ` kinds ` | ` array \| null ` | No | Keep only joints of these types (as the reply's \`type\` names them). Default: every type. |  |
| ` moving_only ` | ` boolean \| null ` | No | Keep only joints that let something move: leave out rigid joints, suppressed joints and \`inactive\` ones (they place nothing). Default: false. | default: ` null ` |
| ` occurrences ` | ` array \| null ` | No | Keep only joints with an end at one of these occurrences (by id or name) or at an occurrence placed inside one, at any depth (a component placed twice shares its contents, so they count for both); \`dof\` then lists only those occurrences. The root (0) matches only joints on the root itself. Default: every joint. |  |
| ` quiet ` | ` boolean \| null ` | No | Leave out \`dof\` and \`fixed\` in the reply. Default: false. | default: ` null ` |
| ` summary ` | ` boolean \| null ` | No | Add \`summary\`: every joint counted by type, the suppressed ones, and the rigid joints that hold components' contents, one row per component. Default: false. | default: ` null ` |


### Structure: ` kinds `

- ` Array item ` — [` JointType `](#input-json-schema-type-jointtype)

### Structure: ` occurrences `

- ` Array item ` — [` OccurrenceKey `](#input-json-schema-type-occurrencekey)

### Referenced types

#### Input JSON Schema type JointType

` string `

A joint's type: rigid, revolute (turns), slider (slides), cylindrical (both), pin\_slot, planar or ball; or a relation that ties only some directions or points, made where the parts are: parallel, perpendicular, angle, point\_on\_plane, point\_on\_line or line\_on\_plane. Case, spaces, \`\_\` and \`-\` are ignored, and rotate, slide, square, point\_on\_face, point\_on\_axis and line\_on\_face are also taken.


#### Input JSON Schema type OccurrenceKey

` number \| string `

An occurrence by id or name (0 or \`root\`: the root), or the name of a component: its first occurrence.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "JointType": {
      "description": "A joint's type: rigid, revolute (turns), slider (slides), cylindrical (both), pin_slot, planar or ball; or a relation that ties only some directions or points, made where the parts are: parallel, perpendicular, angle, point_on_plane, point_on_line or line_on_plane. Case, spaces, `_` and `-` are ignored, and rotate, slide, square, point_on_face, point_on_axis and line_on_face are also taken.",
      "examples": [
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
        "line_on_plane",
        "rotate",
        "slide",
        "square",
        "point_on_face",
        "point_on_axis",
        "line_on_face"
      ],
      "type": "string"
    },
    "OccurrenceKey": {
      "description": "An occurrence by id or name (0 or `root`: the root), or the name of a component: its first occurrence.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "List the joints, motion links and joint origins, with the solve. With no filter every joint is\nlisted, as always; the filters keep a joint only when it passes all of them, and `omitted` then\ncounts what they left out.",
  "properties": {
    "dof_free_only": {
      "default": null,
      "description": "In `dof`, list only the occurrences that can still move (dof above 0); `omitted.dof`\ncounts the others. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exclude_rigid": {
      "default": null,
      "description": "Leave out every rigid joint. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exclude_rigid_groups": {
      "default": null,
      "description": "Leave out the rigid joints that hold a component's contents together (an imported\nassembly's placements: both ends inside the same component other than the root, as\n`component.unlock` removes them). Rigid joints between top-level parts stay. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "kinds": {
      "description": "Keep only joints of these types (as the reply's `type` names them). Default: every type.",
      "items": {
        "$ref": "#/$defs/JointType"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "moving_only": {
      "default": null,
      "description": "Keep only joints that let something move: leave out rigid joints, suppressed joints and\n`inactive` ones (they place nothing). Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrences": {
      "description": "Keep only joints with an end at one of these occurrences (by id or name) or at an\noccurrence placed inside one, at any depth (a component placed twice shares its contents,\nso they count for both); `dof` then lists only those occurrences. The root (0) matches\nonly joints on the root itself. Default: every joint.",
      "items": {
        "$ref": "#/$defs/OccurrenceKey"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "quiet": {
      "default": null,
      "description": "Leave out `dof` and `fixed` in the reply. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "summary": {
      "default": null,
      "description": "Add `summary`: every joint counted by type, the suppressed ones, and the rigid joints that\nhold components' contents, one row per component. Default: false.",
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
| ` floating ` | ` array ` of ([` FloatingChain `](#output-json-schema-type-floatingchain)) | Yes | Joint chains joined to nothing grounded (with a joint filter, only the chains holding a joint it keeps). |  |
| ` joints ` | ` array ` of ([` ListedJoint `](#output-json-schema-type-listedjoint)) | Yes | Every joint. |  |
| ` links ` | ` array ` of ([` LinkInfo `](#output-json-schema-type-linkinfo)) | Yes | Every motion link, by its index. |  |
| ` origins ` | ` array ` of ([` ListedOrigin `](#output-json-schema-type-listedorigin)) | Yes | Every named joint origin. |  |
| ` dof ` | ` array \| null ` | No | Each occurrence's remaining degrees of freedom (6 free, 0 fixed). Left out with \`quiet\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fixed ` | ` array \| null ` | No | The occurrences fixed in place (grounded, or the root), by id. Left out with \`quiet\`. |  |
| ` omitted ` | [` Omitted `](#output-json-schema-type-omitted) \| ` null ` | No | What the filters left out. Left out when nothing was. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` rigid_groups ` | ` array ` of ([` ListedRigidGroup `](#output-json-schema-type-listedrigidgroup)) | No | Every rigid group: the parts an import placed, held where they are in their parents, one row however many parts it holds. Absent when there are none. |  |
| ` summary ` | [` JointSummary `](#output-json-schema-type-jointsummary) \| ` null ` | No | Every joint in a few numbers, with \`summary\`. |  |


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

### Structure: ` omitted `

- ` anyOf 1 ` — [` Omitted `](#output-json-schema-type-omitted)
- ` anyOf 2 ` — ` null `

### Structure: ` origins `

- ` Array item ` — [` ListedOrigin `](#output-json-schema-type-listedorigin)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` rigid_groups `

- ` Array item ` — [` ListedRigidGroup `](#output-json-schema-type-listedrigidgroup)

### Structure: ` summary `

- ` anyOf 1 ` — [` JointSummary `](#output-json-schema-type-jointsummary)
- ` anyOf 2 ` — ` null `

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


#### Output JSON Schema type Coupling

` object `

What the link's ratio is worked out from: \`type\` is gear (ra, rb, internal?, reverse?), rack\_pinion (radius, reverse?), screw (pitch, reverse?) or cam (profile, follower, tip?, reverse?), with the keys that type holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` type ` | ` enum ` | Yes |  | enum: ` ["gear", "rack_pinion", "screw", "cam"] ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FloatingChain

` object `

Joints joined to nothing grounded, which the solver holds afloat: it keeps one of their parts where the design has it and places the rest, so driving them moves nothing.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array ` of (` string `) | Yes | Its joints, by name. Driving them moves nothing. |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | The chain's occurrences, by name. |  |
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


#### Output JSON Schema type JointExpressions

` object `

The expressions a joint's numbers follow, over the design's parameters.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` string \| null ` | No | The angle's expression. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` limits ` | ` array ` of (` array ` of (` string \| null `)) | No | The expressions of each value's limits by index, as \`\[minimum, maximum\]\`, \`null\` for an end that is a number. |  |
| ` offset ` | ` string \| null ` | No | The offset's expression. |  |
| ` offset_x ` | ` string \| null ` | No | The lateral x offset's expression. |  |
| ` offset_y ` | ` string \| null ` | No | The lateral y offset's expression. |  |
| ` values ` | ` array ` of (` string \| null `) | No | The expression of each value by index, \`null\` for a value that is a number. |  |


#### Output JSON Schema type JointFrame

` object `

A joint origin's frame in the world.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes | The origin \[x, y, z\], in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes | The z axis \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` array ` of ([` ConflictJoint `](#output-json-schema-type-conflictjoint)) | No | For a conflict: the joints of the loop it closes, around it, the conflicting joint last. |  |
| ` kind ` | [` ConflictKind `](#output-json-schema-type-conflictkind) \| ` null ` | No | For a conflict: what kind it is. Left out for an error, and in quiet replies. |  |
| ` message ` | ` string \| null ` | No | For a conflict: the joint's loop in words with the names of its joints and occurrences, and why it conflicts (\`why\` as before). Left out for an error, and in quiet replies. |  |
| ` occurrences ` | ` array ` of ([` ConflictOccurrence `](#output-json-schema-type-conflictoccurrence)) | No | For a conflict: the occurrences of that loop, around it. |  |
| ` origins ` | ` array ` of ([` ConflictOrigin `](#output-json-schema-type-conflictorigin)) | No | For a conflict: the origins of the loop's joints that hold persistent face or edge names, with the feature that made each. Left out when they hold none. |  |


#### Output JSON Schema type JointSummary

` object `

Every joint in a few numbers, for an assembly too large to read row by row.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_type ` | ` object ` | Yes | How many of each type (as \`type\` names them). |  |
| ` joints ` | ` integer ` | Yes | How many joints there are. | minimum: ` 0 `; format: ` "uint" ` |
| ` rigid_groups ` | ` array ` of ([` RigidGroupSummary `](#output-json-schema-type-rigidgroupsummary)) | Yes | The rigid joints that hold components' contents together (an imported assembly's placements), one row per component: the innermost component holding both ends of each. The largest first, at most 20. |  |
| ` suppressed ` | ` integer ` | Yes | How many are suppressed. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` more_rigid_groups ` | [` MoreRigidGroups `](#output-json-schema-type-morerigidgroups) \| ` null ` | No | The components past the first 20 in \`rigid\_groups\`, counted. Left out when there are none. |  |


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
| ` carried_cam ` | ` boolean ` | No | The link is a cam of a linked design, between the joints a flexible occurrence of it has here. It follows the travel that design worked out, has a \`lift\` and no \`coupling\`, and can't be changed here: change the cam in the linked design, then update the link. |  |
| ` coupling ` | [` Coupling `](#output-json-schema-type-coupling) | No | What the ratio is worked out from, for a gear, a rack and pinion, a screw or a cam. |  |
| ` error ` | ` string \| null ` | No | Why the coupling, or the offset's expression, can't be worked out now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lift ` | [` CamLift `](#output-json-schema-type-camlift) \| ` null ` | No | A cam's follower travel: \`null\` when its table is not whole (a hand-edited file). Only for a cam. |  |
| ` offset_expr ` | ` string \| null ` | No | The expression the offset follows, as typed (over the design's parameters, in b's units), when it was given as one: a parameter change moves the offset to what it gives. |  |
| ` ratio ` | ` number \| null ` | No | b's units per a's, per degree: b = ratio · a + offset. A cam has a \`lift\` instead. | format: ` "double" ` |


#### Output JSON Schema type ListedJoint

` object `

A joint as \`joint.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` integer ` | Yes | Side a's occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` angle ` | ` number ` | Yes | The fixed turn from a's frame to b's about z, in degrees, before the joint's motion: the values turn b on from there. An angle relation's tilt from mated. | format: ` "double" ` |
| ` b ` | ` integer ` | Yes | Side b's occurrence, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` flip ` | ` boolean ` | Yes | Whether b's z lies along a's. |  |
| ` frame_a ` | [` JointFrame `](#output-json-schema-type-jointframe) \| ` null ` | Yes | Side a's frame in the world, \`null\` when its origin is lost. |  |
| ` frame_b ` | [` JointFrame `](#output-json-schema-type-jointframe) \| ` null ` | Yes | Side b's frame in the world, \`null\` when its origin is lost. |  |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` offset ` | ` number ` | Yes | The distance from a's frame to b's along z, in mm. | format: ` "double" ` |
| ` offset_axis_world ` | ` array \| null ` | Yes | The direction in the world along which \`offset\` is measured (a's frame z), \`null\` when a's origin is lost: a positive \`offset\` puts b that far along it (#24112). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` offset_xy ` | ` array ` of (` number `) | Yes | The offsets along a's frame x and y, in mm, before the joint's motion. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` suppressed ` | ` boolean ` | Yes | Whether the joint is suppressed (it places nothing). |  |
| ` type ` | [` JointKindName `](#output-json-schema-type-jointkindname) | Yes | Its type. |  |
| ` values ` | ` array ` of ([` NamedValue `](#output-json-schema-type-namedvalue)) | Yes | Its values as the solver places them (after motion links), with their limits. |  |
| ` visible ` | ` boolean ` | Yes | Whether the joint is shown in the viewport. |  |
| ` a_inside ` | ` array ` of (` integer `) | No | The occurrences inside \`a\`, by id, down to the one side a is on: that copy of it. Left out for a side on \`a\` itself. |  |
| ` b_inside ` | ` array ` of (` integer `) | No | The occurrences inside \`b\`, by id, down to the one side b is on. Left out for a side on \`b\` itself. |  |
| ` constraint ` | ` string \| null ` | No | The assembly constraint the joint was made as (mate, flush…). Left out for a joint made as a joint. |  |
| ` expressions ` | [` JointExpressions `](#output-json-schema-type-jointexpressions) | No | The expressions the joint follows. Left out when it has none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inactive ` | ` boolean ` | No | Whether the joint places nothing now though it isn't suppressed itself: a part it joins is not placed (the active configuration suppresses it, the pattern that placed it is suppressed or rolled back, or nothing places the component it is in), or the position marker it is held from is rolled back. Left out when it isn't. |  |
| ` reverse ` | ` boolean ` | No | Whether larger values of a revolute joint turn b clockwise about a's z. Left out when not. |  |


#### Output JSON Schema type ListedOrigin

` object `

A named joint origin.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence it is on, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ListedRigidGroup

` object `

A rigid group as \`joint.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The import's component; \`component.unlock\` on it releases the parts. | minimum: ` 0 `; format: ` "uint64" ` |
| ` id ` | ` integer ` | Yes | Its id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` members ` | ` integer ` | Yes | How many occurrences it holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | Its name: the component's when it was made. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type MoreRigidGroups

` object `

The smaller rigid groups a summary counts instead of listing.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` groups ` | ` integer ` | Yes | How many components. | minimum: ` 0 `; format: ` "uint" ` |
| ` joints ` | ` integer ` | Yes | How many rigid joints they hold between them. | minimum: ` 0 `; format: ` "uint" ` |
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


#### Output JSON Schema type Omitted

` object `

The rows a filter left out of a reply, counted so that a caller knows they are there.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by_type ` | ` object ` | No | Those joints by type (as \`type\` names them). |  |
| ` dof ` | ` integer ` | No | How many occurrences were left out of \`dof\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` floating ` | ` integer ` | No | How many floating chains were left out. | minimum: ` 0 `; format: ` "uint" ` |
| ` joints ` | ` integer ` | No | How many joints were left out. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type RigidGroupSummary

` object `

The rigid joints holding one component's contents together.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` joints ` | ` integer ` | Yes | How many rigid joints hold its contents. | minimum: ` 0 `; format: ` "uint" ` |
| ` members ` | ` integer ` | Yes | How many occurrences they tie together. | minimum: ` 0 `; format: ` "uint" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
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
    "CamLift": {
      "description": "A cam's follower travel over one turn of the cam.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
    "Coupling": {
      "description": "What the link's ratio is worked out from: `type` is gear (ra, rb, internal?, reverse?), rack_pinion (radius, reverse?), screw (pitch, reverse?) or cam (profile, follower, tip?, reverse?), with the keys that type holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
      "description": "Joints joined to nothing grounded, which the solver holds afloat: it keeps one of their parts\nwhere the design has it and places the rest, so driving them moves nothing.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "limits": {
          "description": "The expressions of each value's limits by index, as `[minimum, maximum]`, `null` for an\nend that is a number.",
          "items": {
            "items": {
              "type": [
                "string",
                "null"
              ]
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "type": "array"
        },
        "offset": {
          "description": "The offset's expression.",
          "type": [
            "string",
            "null"
          ]
        },
        "offset_x": {
          "description": "The lateral x offset's expression.",
          "type": [
            "string",
            "null"
          ]
        },
        "offset_y": {
          "description": "The lateral y offset's expression.",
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
    "JointSummary": {
      "description": "Every joint in a few numbers, for an assembly too large to read row by row.",
      "properties": {
        "by_type": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "How many of each type (as `type` names them).",
          "type": "object"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "How many joints there are.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "more_rigid_groups": {
          "anyOf": [
            {
              "$ref": "#/$defs/MoreRigidGroups"
            },
            {
              "type": "null"
            }
          ],
          "description": "The components past the first 20 in `rigid_groups`, counted. Left out when there are none."
        },
        "rigid_groups": {
          "description": "The rigid joints that hold components' contents together (an imported assembly's\nplacements), one row per component: the innermost component holding both ends of each.\nThe largest first, at most 20.",
          "items": {
            "$ref": "#/$defs/RigidGroupSummary"
          },
          "type": "array"
        },
        "suppressed": {
          "description": "How many are suppressed.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "joints",
        "by_type",
        "suppressed",
        "rigid_groups"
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
        "carried_cam": {
          "description": "The link is a cam of a linked design, between the joints a flexible occurrence of it has\nhere. It follows the travel that design worked out, has a `lift` and no `coupling`, and\ncan't be changed here: change the cam in the linked design, then update the link.",
          "type": "boolean"
        },
        "coupling": {
          "$ref": "#/$defs/Coupling",
          "description": "What the ratio is worked out from, for a gear, a rack and pinion, a screw or a cam."
        },
        "error": {
          "description": "Why the coupling, or the offset's expression, can't be worked out now.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
        "offset_expr": {
          "description": "The expression the offset follows, as typed (over the design's parameters, in b's units),\nwhen it was given as one: a parameter change moves the offset to what it gives.",
          "type": [
            "string",
            "null"
          ]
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
        "a_inside": {
          "description": "The occurrences inside `a`, by id, down to the one side a is on: that copy of it. Left\nout for a side on `a` itself.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "angle": {
          "description": "The fixed turn from a's frame to b's about z, in degrees, before the joint's motion: the\nvalues turn b on from there. An angle relation's tilt from mated.",
          "format": "double",
          "type": "number"
        },
        "b": {
          "description": "Side b's occurrence, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "b_inside": {
          "description": "The occurrences inside `b`, by id, down to the one side b is on. Left out for a side on\n`b` itself.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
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
        "inactive": {
          "description": "Whether the joint places nothing now though it isn't suppressed itself: a part it joins is\nnot placed (the active configuration suppresses it, the pattern that placed it is\nsuppressed or rolled back, or nothing places the component it is in), or the position marker it is held from is rolled back. Left\nout when it isn't.",
          "type": "boolean"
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
        "offset_axis_world": {
          "description": "The direction in the world along which `offset` is measured (a's frame z), `null` when a's\norigin is lost: a positive `offset` puts b that far along it (#24112).",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "offset_xy": {
          "description": "The offsets along a's frame x and y, in mm, before the joint's motion.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "reverse": {
          "description": "Whether larger values of a revolute joint turn b clockwise about a's z. Left out when not.",
          "type": "boolean"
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
        "offset_xy",
        "angle",
        "suppressed",
        "visible",
        "offset_axis_world",
        "frame_a",
        "frame_b"
      ],
      "type": "object"
    },
    "ListedOrigin": {
      "description": "A named joint origin.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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
    "ListedRigidGroup": {
      "additionalProperties": false,
      "description": "A rigid group as `joint.list` gives it.",
      "properties": {
        "component": {
          "description": "The import's component; `component.unlock` on it releases the parts.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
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
        "members": {
          "description": "How many occurrences it holds.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name: the component's when it was made.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name",
        "component",
        "members"
      ],
      "type": "object"
    },
    "MoreRigidGroups": {
      "description": "The smaller rigid groups a summary counts instead of listing.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "groups": {
          "description": "How many components.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "How many rigid joints they hold between them.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "groups",
        "joints"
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
    "Omitted": {
      "description": "The rows a filter left out of a reply, counted so that a caller knows they are there.",
      "properties": {
        "by_type": {
          "additionalProperties": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "description": "Those joints by type (as `type` names them).",
          "type": "object"
        },
        "dof": {
          "description": "How many occurrences were left out of `dof`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "floating": {
          "description": "How many floating chains were left out.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "How many joints were left out.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "type": "object"
    },
    "RigidGroupSummary": {
      "description": "The rigid joints holding one component's contents together.",
      "properties": {
        "component": {
          "description": "The component, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints": {
          "description": "How many rigid joints hold its contents.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "members": {
          "description": "How many occurrences they tie together.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "component",
        "name",
        "joints",
        "members"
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
    "floating": {
      "description": "Joint chains joined to nothing grounded (with a joint filter, only the chains holding a\njoint it keeps).",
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
    "omitted": {
      "anyOf": [
        {
          "$ref": "#/$defs/Omitted"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the filters left out. Left out when nothing was."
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
    },
    "rigid_groups": {
      "description": "Every rigid group: the parts an import placed, held where they are in their parents, one\nrow however many parts it holds. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/ListedRigidGroup"
      },
      "type": "array"
    },
    "summary": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointSummary"
        },
        {
          "type": "null"
        }
      ],
      "description": "Every joint in a few numbers, with `summary`."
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
quiet?, filters (a joint is kept when it passes every one given): kinds?: [types], exclude_rigid?, exclude_rigid_groups? (the rigid joints holding a component's contents together, as an imported assembly's placements), moving_only? (no rigid, suppressed or inactive joints), occurrences?: [id|name] (an end at one of them or inside one; dof narrowed to them too); dof_free_only? (dof lists only occurrences that can still move); summary? → joints (type, occurrences, values, limits, offset_xy: [x,y] in mm, angle: the fixed turn in deg that `values` start from, offset_axis_world: [x,y,z] (the world direction a positive offset is measured along); inactive?: true (it places nothing now, though suppressed is false: a part it joins is not placed, as when the active configuration suppresses it); expressions: {offset_x?, offset_y?, offset?, angle?, values?} when they were typed as expressions), origins, links, degrees of freedom, conflicts, floating: [{occurrences, joints}] (joint chains joined to nothing grounded: the solver holds one of each where the design has it, so driving them moves nothing), omitted?: {joints, by_type, floating, dof} (what the filters left out), summary?: {joints, by_type, suppressed, rigid_groups: [{component, name, joints, members}] (the 20 largest), more_rigid_groups?: {groups, joints}}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "joint.list",
  "label": "List Joints",
  "panel": "",
  "params": "quiet?, filters (a joint is kept when it passes every one given): kinds?: [types], exclude_rigid?, exclude_rigid_groups? (the rigid joints holding a component's contents together, as an imported assembly's placements), moving_only? (no rigid, suppressed or inactive joints), occurrences?: [id|name] (an end at one of them or inside one; dof narrowed to them too); dof_free_only? (dof lists only occurrences that can still move); summary? → joints (type, occurrences, values, limits, offset_xy: [x,y] in mm, angle: the fixed turn in deg that `values` start from, offset_axis_world: [x,y,z] (the world direction a positive offset is measured along); inactive?: true (it places nothing now, though suppressed is false: a part it joins is not placed, as when the active configuration suppresses it); expressions: {offset_x?, offset_y?, offset?, angle?, values?} when they were typed as expressions), origins, links, degrees of freedom, conflicts, floating: [{occurrences, joints}] (joint chains joined to nothing grounded: the solver holds one of each where the design has it, so driving them moves nothing), omitted?: {joints, by_type, floating, dof} (what the filters left out), summary?: {joints, by_type, suppressed, rigid_groups: [{component, name, joints, members}] (the 20 largest), more_rigid_groups?: {groups, joints}}",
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
| 0.74.0 | unchanged | output: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | metadata changed | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
