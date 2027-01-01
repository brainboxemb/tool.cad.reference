{
  "referenceBackend": "solidcraft",
  "referenceCategory": "joint",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "joint.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/joint.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/joint.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/joint.inspect.json)

## Input JSON Schema

Say what a joint is defined by and attached to: its two origins (the snap as saved, and the feature, face, edge or sketch curve each name refers to), whether each is found today and why not, its type, offset, angle, flip, values, expressions and motion links. Reads only: nothing changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exclude_rigid ` | ` boolean \| null ` | No | As \`joint.list\`'s: leave out every rigid joint. Not used with \`joint\`. | default: ` null ` |
| ` exclude_rigid_groups ` | ` boolean \| null ` | No | As \`joint.list\`'s: leave out the rigid joints that hold a component's contents together. Not used with \`joint\`. | default: ` null ` |
| ` joint ` | [` JointKey `](#input-json-schema-type-jointkey) \| ` null ` | No | The joint, by id or name. Default: every joint the filters keep. |  |
| ` kinds ` | ` array \| null ` | No | As \`joint.list\`'s: only joints of these types. Not used with \`joint\`. |  |
| ` moving_only ` | ` boolean \| null ` | No | As \`joint.list\`'s: leave out rigid, suppressed and inactive joints. Not used with \`joint\`. | default: ` null ` |
| ` occurrences ` | ` array \| null ` | No | As \`joint.list\`'s: only joints with an end at (or inside) one of these occurrences. Not used with \`joint\`. |  |


### Structure: ` joint `

- ` anyOf 1 ` — [` JointKey `](#input-json-schema-type-jointkey)
- ` anyOf 2 ` — ` null `

### Structure: ` kinds `

- ` Array item ` — [` JointType `](#input-json-schema-type-jointtype)

### Structure: ` occurrences `

- ` Array item ` — [` OccurrenceKey `](#input-json-schema-type-occurrencekey)

### Referenced types

#### Input JSON Schema type JointKey

` number \| string `

A joint's id (a number) or its name.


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
    "JointKey": {
      "description": "A joint's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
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
  "description": "Say what a joint is defined by and attached to: its two origins (the snap as saved, and the\nfeature, face, edge or sketch curve each name refers to), whether each is found today and why\nnot, its type, offset, angle, flip, values, expressions and motion links. Reads only: nothing\nchanges.",
  "properties": {
    "exclude_rigid": {
      "default": null,
      "description": "As `joint.list`'s: leave out every rigid joint. Not used with `joint`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "exclude_rigid_groups": {
      "default": null,
      "description": "As `joint.list`'s: leave out the rigid joints that hold a component's contents together.\nNot used with `joint`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "joint": {
      "anyOf": [
        {
          "$ref": "#/$defs/JointKey"
        },
        {
          "type": "null"
        }
      ],
      "description": "The joint, by id or name. Default: every joint the filters keep."
    },
    "kinds": {
      "description": "As `joint.list`'s: only joints of these types. Not used with `joint`.",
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
      "description": "As `joint.list`'s: leave out rigid, suppressed and inactive joints. Not used with `joint`.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "occurrences": {
      "description": "As `joint.list`'s: only joints with an end at (or inside) one of these occurrences. Not\nused with `joint`.",
      "items": {
        "$ref": "#/$defs/OccurrenceKey"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "InspectJointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`joint.inspect\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joints ` | ` array ` of ([` InspectedJoint `](#output-json-schema-type-inspectedjoint)) | Yes | The joint asked for, or every joint the filters keep. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` omitted ` | [` Omitted `](#output-json-schema-type-omitted) \| ` null ` | No | What the filters left out. Left out when nothing was. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` joints `

- ` Array item ` — [` InspectedJoint `](#output-json-schema-type-inspectedjoint)

### Structure: ` omitted `

- ` anyOf 1 ` — [` Omitted `](#output-json-schema-type-omitted)
- ` anyOf 2 ` — ` null `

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


#### Output JSON Schema type EdgeReference

` object `

What an edge's persistent name refers to: its two faces.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` faces ` | ` array ` of ([` FaceReference `](#output-json-schema-type-facereference)) | Yes | What each of the edge's faces refers to. |  |
| ` name ` | ` string ` | Yes | The persistent name, as saved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` unverified ` | ` boolean \| null ` | No | A name saved before exact names. |  |


#### Output JSON Schema type FaceReference

` object `

What a face's persistent name refers to.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The persistent name, as saved. |  |
| ` feature ` | [` MadeBy `](#output-json-schema-type-madeby) \| ` null ` | No | The feature that made the face. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` role_in_feature ` | ` string \| null ` | No | What the face is in the feature that made it (top, side:c1, …). |  |
| ` sketch ` | [` SweptFrom `](#output-json-schema-type-sweptfrom) \| ` null ` | No | The sketch curve a side face was swept from. |  |
| ` unverified ` | ` boolean \| null ` | No | A name saved before exact names, so it may not be found again. |  |


#### Output JSON Schema type InspectedJoint

` object `

A joint as \`joint.inspect\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` JointSide `](#output-json-schema-type-jointside) | Yes | Side a. |  |
| ` angle ` | ` number ` | Yes | The turn about that distance, in degrees. | format: ` "double" ` |
| ` b ` | [` JointSide `](#output-json-schema-type-jointside) | Yes | Side b. |  |
| ` conflicts ` | ` array ` of (` string `) | Yes | Where it disagrees with the placement found through other joints. |  |
| ` dofs ` | ` array ` of (` string `) | Yes | The names of its coordinates. |  |
| ` errors ` | ` array ` of (` string `) | Yes | Why the solve could not apply it. |  |
| ` flip ` | ` boolean ` | Yes | Whether b's z lies along a's. |  |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` links ` | ` array ` of ([` JointLink `](#output-json-schema-type-jointlink)) | Yes | The motion links it takes part in. |  |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` offset ` | ` number ` | Yes | The distance from a's frame to b's along z, in mm. | format: ` "double" ` |
| ` offset_axis_world ` | ` array \| null ` | Yes | The direction in the world along which \`offset\` is measured (a's frame z), \`null\` when a's origin is lost (#24112). | minItems: ` 3 `; maxItems: ` 3 ` |
| ` offset_xy ` | ` array ` of (` number `) | Yes | The offsets along a's frame x and y, in mm, before the joint's motion. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` suppressed ` | ` boolean ` | Yes | Whether the joint is suppressed. |  |
| ` type ` | [` JointKindName `](#output-json-schema-type-jointkindname) | Yes | Its type. |  |
| ` values ` | ` array ` of ([` NamedValue `](#output-json-schema-type-namedvalue)) | Yes | Its values as the solver places them, as joint.list gives them. |  |
| ` visible ` | ` boolean ` | Yes | Whether the joint is shown in the viewport. |  |
| ` conflict_details ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | No | The loop behind each of its conflicts: the joints and occurrences around it and the origins that close it, by name. Left out when it has no conflict. |  |
| ` constraint ` | ` string \| null ` | No | The assembly constraint it was made as (mate, flush…). Left out for a joint made as a joint. |  |
| ` expressions ` | [` JointExpressions `](#output-json-schema-type-jointexpressions) | No | The expressions it follows. Left out when it has none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` inactive ` | ` boolean ` | No | As in \`joint.list\`: the joint places nothing now though it isn't suppressed itself. Left out when it isn't so. |  |
| ` reverse ` | ` boolean ` | No | Whether larger values of a revolute joint turn b clockwise about a's z. Left out when not. |  |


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


#### Output JSON Schema type JointKindName

` string `

A joint's type as the replies name it. enum: ` ["rigid", "revolute", "slider", "cylindrical", "pin_slot", "planar", "ball", "parallel", "perpendicular", "angle", "point_on_plane", "point_on_line", "line_on_plane"] `


#### Output JSON Schema type JointLink

` object `

A motion link a joint takes part in.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` integer ` | Yes | The driving joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` b ` | ` integer ` | Yes | The driven joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ia ` | ` integer ` | Yes | The driving value's index. | minimum: ` 0 `; format: ` "uint" ` |
| ` ib ` | ` integer ` | Yes | The driven value's index. | minimum: ` 0 `; format: ` "uint" ` |
| ` index ` | ` integer ` | Yes | The link's index. | minimum: ` 0 `; format: ` "uint" ` |
| ` offset ` | ` number ` | Yes | In b's units (\`unit\`). | format: ` "double" ` |
| ` role ` | [` LinkRole `](#output-json-schema-type-linkrole) | Yes | Whether the joint drives it or is driven by it. |  |
| ` unit ` | [` ValueUnit `](#output-json-schema-type-valueunit) | Yes | b's unit. |  |
| ` carried_cam ` | ` boolean ` | No | The link is a cam of a linked design, between the joints a flexible occurrence of it has here. It follows the travel that design worked out, has a \`lift\` and no \`coupling\`, and can't be changed here: change the cam in the linked design, then update the link. |  |
| ` coupling ` | [` Coupling `](#output-json-schema-type-coupling) | No | What the ratio is worked out from, for a gear, a rack and pinion, a screw or a cam. |  |
| ` error ` | ` string \| null ` | No | Why the coupling, or the offset's expression, can't be worked out now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lift ` | [` CamLift `](#output-json-schema-type-camlift) \| ` null ` | No | A cam's follower travel: \`null\` when its table is not whole (a hand-edited file). Only for a cam. |  |
| ` offset_expr ` | ` string \| null ` | No | The expression the offset follows, as typed (over the design's parameters, in b's units), when it was given as one: a parameter change moves the offset to what it gives. |  |
| ` ratio ` | ` number \| null ` | No | b's units per a's, per degree: b = ratio · a + offset. A cam has a \`lift\` instead. | format: ` "double" ` |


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


#### Output JSON Schema type JointSide

` object `

One of a joint's origins.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component it places, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` component_name ` | ` string ` | Yes | The component's name (\`root\` for the root). |  |
| ` occurrence ` | ` integer ` | Yes | The occurrence the origin is on, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_name ` | ` string ` | Yes | Its name (\`root\` for the root). |  |
| ` path ` | ` string ` | Yes | The occurrence names from the top of the assembly down, with \`/\` between. |  |
| ` references ` | ` array ` of ([` Reference `](#output-json-schema-type-reference)) | Yes | The persistent names the snap holds. |  |
| ` resolves ` | ` boolean ` | Yes | Whether the origin is found now. |  |
| ` snap ` | [` Snap `](#output-json-schema-type-snap) | Yes | The snap as saved, in the component's coordinates. |  |
| ` error ` | ` string \| null ` | No | Why the origin is lost. Left out when it is found. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frame ` | [` WorldFrame `](#output-json-schema-type-worldframe) \| ` null ` | No | Where it is in the world. Left out when it is not found. |  |
| ` inside ` | ` array ` of (` integer `) | No | The occurrences inside it down to the part the snap is on, by id: set for an origin on a part in a later copy of a sub-assembly. Left out when there are none. |  |


#### Output JSON Schema type LinkRole

` "driver" ` \| ` "driven" `

Which end of a motion link a joint is.

- ` oneOf 1 ` — ` "driver" `: The joint drives the link.
- ` oneOf 2 ` — ` "driven" `: The joint is driven by it.

#### Output JSON Schema type MadeBy

` object ` \| ` object `

What a face reference says about the feature that made the face.

- ` anyOf 1 ` — ` object `: The feature.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` id ` — ` integer ` (required in this object): Its id. minimum: ` 0 `; format: ` "uint64" `
    - ` name ` — ` string ` (required in this object): Its name.
    - ` type ` — ` string ` (required in this object): Its type.
- ` anyOf 2 ` — ` object `: The feature is gone.
    - ` error ` — ` string ` (required in this object): Why there is none.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` id ` — ` integer ` (required in this object): The id the name refers to. minimum: ` 0 `; format: ` "uint64" `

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


#### Output JSON Schema type Reference

[` FaceReference `](#output-json-schema-type-facereference) \| [` EdgeReference `](#output-json-schema-type-edgereference) \| [` SketchPointReference `](#output-json-schema-type-sketchpointreference)

A persistent name a joint origin holds, with what it refers to.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | [` ReferenceRole `](#output-json-schema-type-referencerole) | Yes | The part of the snap that holds the name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReferenceRole

` "face" ` \| ` "end" ` \| ` "x" ` \| ` "edge" ` \| ` "corner" ` \| ` "sketch_point" `

What part of the snap a reference is.

- ` oneOf 1 ` — ` "face" `: The face the origin is on.
- ` oneOf 2 ` — ` "end" `: A round origin's end face.
- ` oneOf 3 ` — ` "x" `: The face its x axis is taken from.
- ` oneOf 4 ` — ` "edge" `: The edge an edge origin is on.
- ` oneOf 5 ` — ` "corner" `: The edge that gives an edge origin's corner.
- ` oneOf 6 ` — ` "sketch_point" `: The sketch point the origin is on.

#### Output JSON Schema type SketchPointReference

` object `

A persistent sketch-point reference held by a joint origin (\`Snap::SketchPoint\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` point ` | ` string ` | Yes | The point reference within the sketch (e.g. \`c1.center\`, \`p1\`, \`origin\`). |  |
| ` sketch ` | ` integer ` | Yes | The sketch feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketch_name ` | ` string ` | Yes | The sketch feature name (empty if the sketch is gone). |  |
| ` error ` | ` string \| null ` | No | Why the sketch is missing, when it is gone. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Snap

` object `

Where a joint origin sits on its component's geometry, as saved. For between\_faces, a and b each hold a pick and a persistent face name, and optional snap holds the inner snap projected onto their midplane. For sketch\_point, sketch is the sketch feature id and point is the point reference string. Points and directions are \[x, y, z\].

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` type ` | ` enum ` | Yes |  | enum: ` ["frame", "face_center", "circle_center", "edge", "point", "plane", "between_faces", "axis", "sketch_point"] ` |
| ` a ` | ` object ` | No |  |  |
| ` axis ` | ` object ` | No |  |  |
| ` b ` | ` object ` | No |  |  |
| ` corner ` | ` string ` | No |  |  |
| ` edge ` | ` string ` | No |  |  |
| ` end ` | ` string ` | No |  |  |
| ` face ` | ` string ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` origin ` | ` array ` of (` number `) | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` past_chamfer ` | ` boolean ` | No | Reach the flat end over widening internal cones from the cylindrical wall. | default: ` false ` |
| ` pick ` | ` array ` of (` number `) | No |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` point ` | ` array ` of (` number `) \| ` string ` | No |  |  |
| ` sketch ` | ` integer ` | No |  | minimum: ` 0 ` |
| ` slot_faces ` | ` array ` of (` string `) | No | With point, follow the middle of one straight slot. Name the face around the opening, then both round walls. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` snap ` | ` object ` | No |  |  |
| ` x ` | ` not specified ` | No | A direction \[x, y, z\], or \{face, pick?\}: a face the turn is taken from. |  |
| ` z ` | ` array ` of (` number `) | No |  | minItems: ` 3 `; maxItems: ` 3 ` |


#### Output JSON Schema type SweptFrom

` object ` \| ` object `

The sketch curve a face was swept from.

- ` anyOf 1 ` — ` object `: The curve, in a sketch the feature takes.
    - ` curve ` — ` string ` (required in this object): The curve's id in the sketch.
    - ` curve_type ` — ` string \| null ` (required in this object): The curve's type (line, arc, circle, …).
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` id ` — ` integer ` (required in this object): The sketch feature's id. minimum: ` 0 `; format: ` "uint64" `
    - ` name ` — ` string ` (required in this object): Its name.
- ` anyOf 2 ` — ` object `: No sketch of the feature has the curve.
    - ` curve ` — ` string ` (required in this object): The curve's id.
    - ` error ` — ` string ` (required in this object): Why there is no such curve.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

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

#### Output JSON Schema type WorldFrame

` object `

A joint origin's frame in the world.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` origin ` | ` array ` of (` number `) | Yes | The origin \[x, y, z\], in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` x ` | ` array ` of (` number `) | Yes | The x axis \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` z ` | ` array ` of (` number `) | Yes | The z axis \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "EdgeReference": {
      "description": "What an edge's persistent name refers to: its two faces.",
      "properties": {
        "faces": {
          "description": "What each of the edge's faces refers to.",
          "items": {
            "$ref": "#/$defs/FaceReference"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The persistent name, as saved.",
          "type": "string"
        },
        "unverified": {
          "description": "A name saved before exact names.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "name",
        "faces"
      ],
      "type": "object"
    },
    "FaceReference": {
      "description": "What a face's persistent name refers to.",
      "properties": {
        "feature": {
          "anyOf": [
            {
              "$ref": "#/$defs/MadeBy"
            },
            {
              "type": "null"
            }
          ],
          "description": "The feature that made the face."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The persistent name, as saved.",
          "type": "string"
        },
        "role_in_feature": {
          "description": "What the face is in the feature that made it (top, side:c1, …).",
          "type": [
            "string",
            "null"
          ]
        },
        "sketch": {
          "anyOf": [
            {
              "$ref": "#/$defs/SweptFrom"
            },
            {
              "type": "null"
            }
          ],
          "description": "The sketch curve a side face was swept from."
        },
        "unverified": {
          "description": "A name saved before exact names, so it may not be found again.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
    "InspectedJoint": {
      "description": "A joint as `joint.inspect` gives it.",
      "properties": {
        "a": {
          "$ref": "#/$defs/JointSide",
          "description": "Side a."
        },
        "angle": {
          "description": "The turn about that distance, in degrees.",
          "format": "double",
          "type": "number"
        },
        "b": {
          "$ref": "#/$defs/JointSide",
          "description": "Side b."
        },
        "conflict_details": {
          "description": "The loop behind each of its conflicts: the joints and occurrences around it and the origins\nthat close it, by name. Left out when it has no conflict.",
          "items": {
            "$ref": "#/$defs/JointProblem"
          },
          "type": "array"
        },
        "conflicts": {
          "description": "Where it disagrees with the placement found through other joints.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "constraint": {
          "description": "The assembly constraint it was made as (mate, flush…). Left out for a joint made as a joint.",
          "type": [
            "string",
            "null"
          ]
        },
        "dofs": {
          "description": "The names of its coordinates.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "errors": {
          "description": "Why the solve could not apply it.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "expressions": {
          "$ref": "#/$defs/JointExpressions",
          "description": "The expressions it follows. Left out when it has none."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "flip": {
          "description": "Whether b's z lies along a's.",
          "type": "boolean"
        },
        "id": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "inactive": {
          "description": "As in `joint.list`: the joint places nothing now though it isn't suppressed itself. Left\nout when it isn't so.",
          "type": "boolean"
        },
        "links": {
          "description": "The motion links it takes part in.",
          "items": {
            "$ref": "#/$defs/JointLink"
          },
          "type": "array"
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
          "description": "The direction in the world along which `offset` is measured (a's frame z), `null` when a's\norigin is lost (#24112).",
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
          "description": "Whether the joint is suppressed.",
          "type": "boolean"
        },
        "type": {
          "$ref": "#/$defs/JointKindName",
          "description": "Its type."
        },
        "values": {
          "description": "Its values as the solver places them, as joint.list gives them.",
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
        "suppressed",
        "visible",
        "flip",
        "offset",
        "offset_xy",
        "offset_axis_world",
        "angle",
        "values",
        "dofs",
        "a",
        "b",
        "links",
        "errors",
        "conflicts"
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
    "JointLink": {
      "description": "A motion link a joint takes part in.",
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
        "index": {
          "description": "The link's index.",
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
        "role": {
          "$ref": "#/$defs/LinkRole",
          "description": "Whether the joint drives it or is driven by it."
        },
        "unit": {
          "$ref": "#/$defs/ValueUnit",
          "description": "b's unit."
        }
      },
      "required": [
        "index",
        "role",
        "a",
        "ia",
        "b",
        "ib",
        "offset",
        "unit"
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
    "JointSide": {
      "description": "One of a joint's origins.",
      "properties": {
        "component": {
          "description": "The component it places, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "component_name": {
          "description": "The component's name (`root` for the root).",
          "type": "string"
        },
        "error": {
          "description": "Why the origin is lost. Left out when it is found.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frame": {
          "anyOf": [
            {
              "$ref": "#/$defs/WorldFrame"
            },
            {
              "type": "null"
            }
          ],
          "description": "Where it is in the world. Left out when it is not found."
        },
        "inside": {
          "description": "The occurrences inside it down to the part the snap is on, by id: set for an origin on a\npart in a later copy of a sub-assembly. Left out when there are none.",
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence_name": {
          "description": "Its name (`root` for the root).",
          "type": "string"
        },
        "path": {
          "description": "The occurrence names from the top of the assembly down, with `/` between.",
          "type": "string"
        },
        "references": {
          "description": "The persistent names the snap holds.",
          "items": {
            "$ref": "#/$defs/Reference"
          },
          "type": "array"
        },
        "resolves": {
          "description": "Whether the origin is found now.",
          "type": "boolean"
        },
        "snap": {
          "$ref": "#/$defs/Snap",
          "description": "The snap as saved, in the component's coordinates."
        }
      },
      "required": [
        "occurrence",
        "occurrence_name",
        "component",
        "component_name",
        "path",
        "snap",
        "references",
        "resolves"
      ],
      "type": "object"
    },
    "LinkRole": {
      "description": "Which end of a motion link a joint is.",
      "oneOf": [
        {
          "const": "driver",
          "description": "The joint drives the link.",
          "type": "string"
        },
        {
          "const": "driven",
          "description": "The joint is driven by it.",
          "type": "string"
        }
      ]
    },
    "MadeBy": {
      "anyOf": [
        {
          "description": "The feature.",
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
            },
            "type": {
              "description": "Its type.",
              "type": "string"
            }
          },
          "required": [
            "id",
            "name",
            "type"
          ],
          "type": "object"
        },
        {
          "description": "The feature is gone.",
          "properties": {
            "error": {
              "description": "Why there is none.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "id": {
              "description": "The id the name refers to.",
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "id",
            "error"
          ],
          "type": "object"
        }
      ],
      "description": "What a face reference says about the feature that made the face."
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
    "Reference": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceReference",
          "description": "A face."
        },
        {
          "$ref": "#/$defs/EdgeReference",
          "description": "An edge."
        },
        {
          "$ref": "#/$defs/SketchPointReference",
          "description": "A sketch point."
        }
      ],
      "description": "A persistent name a joint origin holds, with what it refers to.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "role": {
          "$ref": "#/$defs/ReferenceRole",
          "description": "The part of the snap that holds the name."
        }
      },
      "required": [
        "role"
      ],
      "type": "object"
    },
    "ReferenceRole": {
      "description": "What part of the snap a reference is.",
      "oneOf": [
        {
          "const": "face",
          "description": "The face the origin is on.",
          "type": "string"
        },
        {
          "const": "end",
          "description": "A round origin's end face.",
          "type": "string"
        },
        {
          "const": "x",
          "description": "The face its x axis is taken from.",
          "type": "string"
        },
        {
          "const": "edge",
          "description": "The edge an edge origin is on.",
          "type": "string"
        },
        {
          "const": "corner",
          "description": "The edge that gives an edge origin's corner.",
          "type": "string"
        },
        {
          "const": "sketch_point",
          "description": "The sketch point the origin is on.",
          "type": "string"
        }
      ]
    },
    "SketchPointReference": {
      "description": "A persistent sketch-point reference held by a joint origin (`Snap::SketchPoint`).",
      "properties": {
        "error": {
          "description": "Why the sketch is missing, when it is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "The point reference within the sketch (e.g. `c1.center`, `p1`, `origin`).",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch feature id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "sketch_name": {
          "description": "The sketch feature name (empty if the sketch is gone).",
          "type": "string"
        }
      },
      "required": [
        "sketch",
        "sketch_name",
        "point"
      ],
      "type": "object"
    },
    "Snap": {
      "description": "Where a joint origin sits on its component's geometry, as saved. For between_faces, a and b each hold a pick and a persistent face name, and optional snap holds the inner snap projected onto their midplane. For sketch_point, sketch is the sketch feature id and point is the point reference string. Points and directions are [x, y, z].",
      "properties": {
        "a": {
          "properties": {
            "face": {
              "type": "string"
            },
            "pick": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "pick",
            "face"
          ],
          "type": "object"
        },
        "axis": {
          "type": "object"
        },
        "b": {
          "properties": {
            "face": {
              "type": "string"
            },
            "pick": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "pick",
            "face"
          ],
          "type": "object"
        },
        "corner": {
          "type": "string"
        },
        "edge": {
          "type": "string"
        },
        "end": {
          "type": "string"
        },
        "face": {
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "origin": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "past_chamfer": {
          "default": false,
          "description": "Reach the flat end over widening internal cones from the cylindrical wall.",
          "type": "boolean"
        },
        "pick": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "point": {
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
              "type": "string"
            }
          ]
        },
        "sketch": {
          "minimum": 0,
          "type": "integer"
        },
        "slot_faces": {
          "description": "With point, follow the middle of one straight slot. Name the face around the opening, then both round walls.",
          "items": {
            "maxLength": 16384,
            "minLength": 1,
            "type": "string"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "snap": {
          "properties": {
            "type": {
              "enum": [
                "frame",
                "face_center",
                "circle_center",
                "edge",
                "point",
                "plane",
                "axis",
                "sketch_point"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        "type": {
          "enum": [
            "frame",
            "face_center",
            "circle_center",
            "edge",
            "point",
            "plane",
            "between_faces",
            "axis",
            "sketch_point"
          ]
        },
        "x": {
          "description": "A direction [x, y, z], or {face, pick?}: a face the turn is taken from."
        },
        "z": {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    },
    "SweptFrom": {
      "anyOf": [
        {
          "description": "The curve, in a sketch the feature takes.",
          "properties": {
            "curve": {
              "description": "The curve's id in the sketch.",
              "type": "string"
            },
            "curve_type": {
              "description": "The curve's type (line, arc, circle, …).",
              "type": [
                "string",
                "null"
              ]
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "id": {
              "description": "The sketch feature's id.",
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
            "name",
            "curve",
            "curve_type"
          ],
          "type": "object"
        },
        {
          "description": "No sketch of the feature has the curve.",
          "properties": {
            "curve": {
              "description": "The curve's id.",
              "type": "string"
            },
            "error": {
              "description": "Why there is no such curve.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "curve",
            "error"
          ],
          "type": "object"
        }
      ],
      "description": "The sketch curve a face was swept from."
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
    },
    "WorldFrame": {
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
        "x": {
          "description": "The x axis [x, y, z].",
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
        "z",
        "x"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `joint.inspect` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "joints": {
      "description": "The joint asked for, or every joint the filters keep.",
      "items": {
        "$ref": "#/$defs/InspectedJoint"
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "joints"
  ],
  "title": "InspectJointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
joint?: id|name (default: every joint, narrowed by the filters joint.list takes: kinds?, exclude_rigid?, exclude_rigid_groups?, moving_only?, occurrences?; omitted?: what they left out) → joints: [{id, name, type, suppressed, visible, flip, offset (mm), offset_xy: [x,y] (mm), angle (deg), values: as joint.list gives them, dofs, expressions?: {offset?, angle?, values?}, a, b: {occurrence, occurrence_name, component, component_name, path (occurrence names from the top, `/` between), snap (as saved: type, pick, face, end, edge, corner, x, point, z, in the component's coordinates), references: [{role: face|end|x|edge|corner, name, role_in_feature?: (top, side:c1…), feature?: {id, name, type} (the feature that made the face; error when it is gone), sketch?: {id, name, curve, curve_type} (a face swept from a sketch curve), faces?: [an edge's two faces], unverified?: a name saved before exact names}], resolves, frame?: {origin, z, x} in the world, error?: why the origin is lost}, links: [{index, role: driver|driven, …as joint.list}], errors, conflicts, conflict_details?: [{joint, name, why, kind, message, joints: [{id, name}], occurrences: [{id, name}], origins: [{joint, side, occurrence, occurrence_name, references}]}] (the loop behind a conflict)}] (reads only: nothing changes)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "joint.inspect",
  "label": "Inspect Joint",
  "panel": "",
  "params": "joint?: id|name (default: every joint, narrowed by the filters joint.list takes: kinds?, exclude_rigid?, exclude_rigid_groups?, moving_only?, occurrences?; omitted?: what they left out) → joints: [{id, name, type, suppressed, visible, flip, offset (mm), offset_xy: [x,y] (mm), angle (deg), values: as joint.list gives them, dofs, expressions?: {offset?, angle?, values?}, a, b: {occurrence, occurrence_name, component, component_name, path (occurrence names from the top, `/` between), snap (as saved: type, pick, face, end, edge, corner, x, point, z, in the component's coordinates), references: [{role: face|end|x|edge|corner, name, role_in_feature?: (top, side:c1…), feature?: {id, name, type} (the feature that made the face; error when it is gone), sketch?: {id, name, curve, curve_type} (a face swept from a sketch curve), faces?: [an edge's two faces], unverified?: a name saved before exact names}], resolves, frame?: {origin, z, x} in the world, error?: why the origin is lost}, links: [{index, role: driver|driven, …as joint.list}], errors, conflicts, conflict_details?: [{joint, name, why, kind, message, joints: [{id, name}], occurrences: [{id, name}], origins: [{joint, side, occurrence, occurrence_name, references}]}] (the loop behind a conflict)}] (reads only: nothing changes)",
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
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified, output: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
