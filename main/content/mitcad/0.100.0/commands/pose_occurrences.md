{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "pose_occurrences",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/pose_occurrences.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/pose_occurrences.json)

The history of drag poses

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/pose_occurrences.json)

## Native command JSON Schema

Moves occurrences that no joint, constraint or rigid group holds together from where they are shown, for this session only: a drag's release, as pose\_occurrence for each, all or none. One step of the poses' history: undo\_pose takes it back, and so does the application's Undo while it is the newest change. No step of the design's undo, not saved. Result: step (its number; null when by moves nothing, and nothing is posed then), occurrences (each with occurrence and assembly\_pose). Its reference: model\_reference \{"command": "pose\_occurrences"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` by ` | ` array ` of (` array ` of (` number `)) \| ` object ` | Yes | The motion in the design's coordinates: 3 or 4 rows of 4 numbers (a rotation and a translation in mm), or \{"translation": \[x, y, z\] (mm, default 0), "rotation": \{"axis": \[x, y, z\], "angle": a number in radians or a text with an angle unit ("90 deg"), right-handed\}\} (the rotation about an axis through the origin, applied first) |  |
| ` cmd ` | ` "pose_occurrences" ` | Yes |  |  |
| ` occurrences ` | ` array ` of (` string `) | Yes | The occurrences moved together | minItems: ` 1 ` |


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

### Structure: ` occurrences `

- ` Array item ` — ` string `: The occurrence: a path from the root ("O1/O3", "Hinge:1/Arm:1") or a uid or name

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
    "cmd": "pose_occurrences",
    "occurrences": [
      "Arm:1",
      "Cover:1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves occurrences that no joint, constraint or rigid group holds together from where they are shown, for this session only: a drag's release, as pose_occurrence for each, all or none. One step of the poses' history: undo_pose takes it back, and so does the application's Undo while it is the newest change. No step of the design's undo, not saved. Result: step (its number; null when by moves nothing, and nothing is posed then), occurrences (each with occurrence and assembly_pose). Its reference: model_reference {\"command\": \"pose_occurrences\"}.",
  "examples": [
    {
      "by": {
        "translation": [
          0,
          40,
          0
        ]
      },
      "cmd": "pose_occurrences",
      "occurrences": [
        "Arm:1",
        "Cover:1"
      ]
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
      "const": "pose_occurrences"
    },
    "occurrences": {
      "description": "The occurrences moved together",
      "items": {
        "description": "The occurrence: a path from the root (\"O1/O3\", \"Hinge:1/Arm:1\") or a uid or name",
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "occurrences",
    "by"
  ],
  "title": "pose_occurrences",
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

The history of drag poses

| Command | Fields | Result |
|---|---|---|
| `pose_occurrences` | `occurrences` (at least one, each as `pose_occurrence`'s), `by` (as `pose_occurrence`'s) (both required) | `step` (the step's number), `occurrences` (each with `occurrence` and `assembly_pose`); each posed as `pose_occurrence` poses it, one recompute, all or none (its refusals). One inside another of them moves with that one. A `by` that moves nothing (under 0.1 µm, 1e-7 in the rotation) poses nothing: `step` null |

## Movement levels of components

A component placed by the step just before (an insertion or a paste
followed by its placement) is still being placed: its Move or placement
is kept. The poses (`pose_occurrence`, `set_assembly_pose`,
`reset_assembly_pose`, `pose_by_move`, `pose_occurrences`, `undo_pose`,
`redo_pose`) change no design and are never
refused by the movement; the application refuses posing at the `joints`
level itself. Let It Hang writes no placement and is not limited.

## The history of drag poses

`pose_occurrences` poses several components by one motion, a drag's release,
and records it: `undo_pose` and `redo_pose` take such drags back and make
them again one by one, as many as there were. The application's Undo and
Redo run them in the order the drags were made in among the design's steps.
It is no step of the design's undo: `undo`, `redo`, `undo_depth`, `modified`
and the timeline do not see it, no file keeps it, and each document has its
own.

```json
{"cmd": "pose_occurrences", "occurrences": ["Arm:1", "Cover:1"], "by": {"translation": [0, 40, 0]}}
{"cmd": "undo_pose"}
{"cmd": "redo_pose"}
```
