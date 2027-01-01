{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "pose_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/pose_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/pose_occurrence.json)

Assembly poses and positions \> Assembly Pose

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/pose_occurrence.json)

## Native command JSON Schema

Moves an occurrence that no joint, constraint or rigid group holds from where it is shown, for this session only: its pose. Its Assembly Pose turns on. Not saved, no undo step, no timeline feature; refused for a joined, grounded, patterned or linked occurrence. Result: occurrence, assembly\_pose \{on, posed, joined\}. Its reference: model\_reference \{"command": "pose\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by ` | ` array ` of (` array ` of (` number `)) \| ` object ` | Yes | The motion in the design's coordinates: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": a number in radians or a text with an angle unit ("90 deg"), right-handed\}\} (the rotation about an axis through the origin, applied first) |  |
| ` cmd ` | ` "pose_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: a path from the root ("O1/O3", "Hinge:1/Arm:1") or a uid or name |  |


### Structure: ` by `

- ` oneOf 1 ` — ` array ` of (` array ` of (` number `)): minItems: ` 3 `; maxItems: ` 4 `
    - ` Array item ` — ` array ` of (` number `): minItems: ` 4 `; maxItems: ` 4 `
        - ` Array item ` — ` number `
- ` oneOf 2 ` — ` object `
    - ` rotation ` — ` object `
        - ` angle ` — ` number \| string ` (required in this object): Radians, or a text with an angle unit ("90 deg", "1.5 rad"), read once
        - ` axis ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
            - ` Array item ` — ` number `
    - ` translation ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "by": {
      "translation": [
        0,
        40,
        0
      ]
    },
    "cmd": "pose_occurrence",
    "occurrence": "Arm:1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves an occurrence that no joint, constraint or rigid group holds from where it is shown, for this session only: its pose. Its Assembly Pose turns on. Not saved, no undo step, no timeline feature; refused for a joined, grounded, patterned or linked occurrence. Result: occurrence, assembly_pose {on, posed, joined}. Its reference: model_reference {\"command\": \"pose_occurrence\"}.",
  "examples": [
    {
      "by": {
        "translation": [
          0,
          40,
          0
        ]
      },
      "cmd": "pose_occurrence",
      "occurrence": "Arm:1"
    }
  ],
  "properties": {
    "by": {
      "description": "The motion in the design's coordinates: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or {\"translation\": [x, y, z] (mm, default 0), \"rotation\": {\"axis\": [x, y, z], \"angle\": a number in radians or a text with an angle unit (\"90 deg\"), right-handed}} (the rotation about an axis through the origin, applied first)",
      "oneOf": [
        {
          "items": {
            "items": {
              "type": "number"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "maxItems": 4,
          "minItems": 3,
          "type": "array"
        },
        {
          "additionalProperties": false,
          "properties": {
            "rotation": {
              "additionalProperties": false,
              "properties": {
                "angle": {
                  "description": "Radians, or a text with an angle unit (\"90 deg\", \"1.5 rad\"), read once",
                  "type": [
                    "number",
                    "string"
                  ]
                },
                "axis": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 3,
                  "minItems": 3,
                  "type": "array"
                }
              },
              "required": [
                "axis",
                "angle"
              ],
              "type": "object"
            },
            "translation": {
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "type": "object"
        }
      ]
    },
    "cmd": {
      "const": "pose_occurrence"
    },
    "occurrence": {
      "description": "The occurrence: a path from the root (\"O1/O3\", \"Hinge:1/Arm:1\") or a uid or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence",
    "by"
  ],
  "title": "pose_occurrence",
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
| `pose_occurrence` | `occurrence` (as above), `by` (a transform in the design's coordinates, rows or `{translation, rotation}` as `create_component`'s, an angle with its unit too; a rotation and a translation only) (both required) | `occurrence`, `assembly_pose`; an unjoined occurrence moved by `by` from where it is shown: its pose, its Assembly Pose on |

#### Components and occurrences > Component commands and queries > Occurrences and placements in commands

- A `transform` is 3 or 4 rows of 4 numbers (a 4x4 matrix ends with `[0,
  0, 0, 1]`), or `{"translation": [x, y, z], "rotation": {"axis": [x, y,
  z], "angle": a}}` (both optional; the rotation about the origin comes
  first). The same in `create_component`, `set_occurrence_transform`,
  `copy_occurrence`, `paste_new`, `insert_component`, `insert_board` and
  `pose_occurrence`'s `by`.

- **A placement that cannot be read is refused naming its field** and
  the form it takes, in a command array after its `commands[N]:`:
  `transform: 3 or 4 rows of 4 numbers` (rows of another count or
  length), `transform.translation: 3 numbers in millimeters`,
  `transform.rotation: an object with axis and angle`,
  `transform.rotation.axis: 3 numbers, not all zero`,
  `transform.rotation.angle: a number in radians or an angle with its unit
  ("90 deg")` (after what is wrong with a text: no angle unit, not an
  angle, an unknown name), an unknown field by its name (``transform:
  unknown field `scale`; …``); `pose_occurrence`'s names `by`.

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

| Command | Fields | Result |
|---|---|---|
| `pose_occurrences` | `occurrences` (at least one, each as `pose_occurrence`'s), `by` (as `pose_occurrence`'s) (both required) | `step` (the step's number), `occurrences` (each with `occurrence` and `assembly_pose`); each posed as `pose_occurrence` poses it, one recompute, all or none (its refusals). One inside another of them moves with that one. A `by` that moves nothing (under 0.1 µm, 1e-7 in the rotation) poses nothing: `step` null |
| `undo_pose` | optional `step` (a step's number) | `label` (`Pose Arm:1, Cover:1`), `step`, `occurrences` (uids): each posed as it was before the drag, or not posed and its Assembly Pose off; all null and empty when there is nothing to take back. With `step` that one, also out of turn: it is then not kept for `redo_pose` |
| `redo_pose` | none | as `undo_pose`: the drag taken back last made again |

- **Only drags.** `pose_occurrence`, `pose_by_move`, `set_assembly_pose` and
  `reset_assembly_pose` record nothing. What they posed otherwise since, and
  what a joint, a grounding or a pattern holds now, a step leaves as it is;
  a step with nothing left to move is passed over.
