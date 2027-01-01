{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "pose_by_move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/pose_by_move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/pose_by_move.json)

Assembly poses and positions \> Assembly Pose

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/pose_by_move.json)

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
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Assembly poses and positions > Assembly Pose

| Command | Fields | Result |
|---|---|---|
| `pose_by_move` | `def` (a `move_occurrence` definition: `occurrences` and `transform`; required), `component` (the component the Move would be in, uid or name; the active one when left out) | `posed` (uids), `names`; Pose Component: the occurrences the definition moves, each posed where its preview puts them (as `pose_occurrence` poses it), without adding the Move; an occurrence the definition does not move is not posed. Its preview (`preview` with this command) is the Move's `add_feature` preview |

### Assembly poses and positions > Assembly Pose

```json
{"cmd": "pose_occurrence", "occurrence": "Arm:1", "by": {"translation": [0, 40, 0]}}
{"cmd": "set_assembly_pose", "occurrence": "Arm:1", "on": true}
{"cmd": "reset_assembly_pose", "occurrence": "Arm:1"}
{"cmd": "pose_by_move", "def": {"type": "move_occurrence", "occurrences": ["O1"], "transform": {"type": "translate_xyz", "x": 0, "y": 40, "z": 0}}}
```

- **Refusals.** `pose_occurrence` and `pose_by_move` refuse a joined
  occurrence (`a component that joints or constraints hold is not posed:
  drag it to move it along them`), a grounded one (`a grounded component
  is not posed: unground it to pose it`), one of a linked design, and a
  `by` that is not a rotation and a translation (`a pose is a rotation
  and a translation`). Every command of this section refuses an
  occurrence a pattern places (`a component that a pattern places moves
  only with its pattern`). `pose_by_move` refuses a definition that is
  not a `move_occurrence` (`Pose Component moves components: pick a
  component, not a body`).

## Movement levels of components

A component placed by the step just before (an insertion or a paste
followed by its placement) is still being placed: its Move or placement
is kept. The poses (`pose_occurrence`, `set_assembly_pose`,
`reset_assembly_pose`, `pose_by_move`, `pose_occurrences`, `undo_pose`,
`redo_pose`) change no design and are never
refused by the movement; the application refuses posing at the `joints`
level itself. Let It Hang writes no placement and is not limited.

## The history of drag poses

- **Only drags.** `pose_occurrence`, `pose_by_move`, `set_assembly_pose` and
  `reset_assembly_pose` record nothing. What they posed otherwise since, and
  what a joint, a grounding or a pattern holds now, a step leaves as it is;
  a step with nothing left to move is passed over.
