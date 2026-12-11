{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "pose_by_move",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/pose_by_move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/pose_by_move.json)

Assembly Pose

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/pose_by_move.json)

## Native command JSON Schema

Poses the occurrences a move\_occurrence definition moves where it would put them, for this session, without adding the Move (Pose Component). Its preview is the Move's. Result: posed (uids), names. Its reference: model\_reference \{"command": "pose\_by\_move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "pose_by_move" ` | Yes |  |  |
| ` def ` | ` object ` | Yes | A move\_occurrence feature definition: occurrences and transform |  |
| ` component ` | ` string ` | No | The component the Move would be in (uid or name); the active one when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "pose_by_move",
    "def": {
      "occurrences": [
        "O1"
      ],
      "transform": {
        "type": "translate_xyz",
        "x": 0,
        "y": 40,
        "z": 0
      },
      "type": "move_occurrence"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Poses the occurrences a move_occurrence definition moves where it would put them, for this session, without adding the Move (Pose Component). Its preview is the Move's. Result: posed (uids), names. Its reference: model_reference {\"command\": \"pose_by_move\"}.",
  "examples": [
    {
      "cmd": "pose_by_move",
      "def": {
        "occurrences": [
          "O1"
        ],
        "transform": {
          "type": "translate_xyz",
          "x": 0,
          "y": 40,
          "z": 0
        },
        "type": "move_occurrence"
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "pose_by_move"
    },
    "component": {
      "description": "The component the Move would be in (uid or name); the active one when left out",
      "type": "string"
    },
    "def": {
      "description": "A move_occurrence feature definition: occurrences and transform",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "def"
  ],
  "title": "pose_by_move",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

## Assembly Pose

GitHub mitcad/Mitcad#1184. Components are posed for the session, apart
from the design: to see and pick what one hides, or to stage it before a
Joint or Constraint, without a Move in the timeline. Code:
`core/model/src/assembly_pose.rs` (the data),
`core/model/src/document/assembly_poses.rs` (the commands) and
`core/model-api/src/assembly_poses.rs`.

- **An occurrence's Assembly Pose** is on or off for the session. An
  occurrence that no joint, constraint row or rigid group holds
  (unjoined) has it off by default and shows where it is built: its own
  placement, moved by the timeline's features. One they hold (joined) has
  it on by default and shows where they place it. A Joint or Constraint
  added to an occurrence turns its Assembly Pose on (one more joint, row
  or group holds it). The `components` query's tree gives each occurrence
  whose state is not an unjoined one's default `assembly_pose`: `{"on",
  "posed", "joined"}`.
- `set_assembly_pose` `{occurrence, on}`: turned on or off. Off, a posed
  occurrence shows where it is built (its pose kept for the next on), and
  a joined one where it was before the first joint, constraint set or rigid
  group placed it (`Recomputed::as_built`); on, its pose or where the
  joints place it. Answer: `occurrence` (its path of names) and
  `assembly_pose`.
- `pose_occurrence` `{occurrence, by}`: an unjoined occurrence moved by
  `by` (a transform in the design's coordinates, rows or `{translation,
  rotation}` as `create_component`'s) from where it is shown: its pose,
  its Assembly Pose on. The pose is where a recompute starts it, in place
  of its own placement: a Move of it in the timeline moves it on from
  there. Refused for a joined occurrence (`a component that joints or
  constraints hold is not posed: drag it to move it along them`), a
  grounded one, one a pattern places and one of a linked design.
- `reset_assembly_pose` `{occurrence}`: the pose taken away, its Assembly
  Pose still on; `reset` false when it had none.
- `pose_by_move` `{def, component?}` (Pose Component): the occurrences a
  `move_occurrence` definition moves, posed where its preview puts them,
  without adding the Move. Its preview (`preview` with this command) is
  the Move's `add_feature` preview. Answer: `posed` (uids) and `names`.
  A definition that is not a `move_occurrence` is refused (`Pose Component
  moves components: pick a component, not a body`).
- **Not the design:** a pose is no undo step and no timeline feature, no
  file keeps it, and the design stays saved (`modified` false). Undo and
  Redo keep the poses as they are. The occurrence's own placement
  (`transform`, what the file keeps) stays. Each command recomputes the
  design from the start with the poses and gives it a new revision.
- **Joints and constraints take precedence:** a pose is only where a
  recompute starts an occurrence. A joint or constraint placed on it moves
  it as always, its free motions staying where the pose put them (the
  solver's start); its limits hold. A drag of a joined occurrence
  (`drag_occurrence`) keeps where it leaves it as its own placement and
  takes its pose away.
- Tests: the unit tests of `assembly_pose.rs` and
  `core/model-tests/joints/src/assembly_pose_3494_tests.rs` (the reported
  case: two unjoined occurrences and one on a slider; a pose, off and on,
  a turn, an undo, Reset; joined and grounded refused; the slider's
  occurrence as built while off; a slider added to a posed occurrence
  starting from the pose and dragged along it; Pose Component without a
  Move).
