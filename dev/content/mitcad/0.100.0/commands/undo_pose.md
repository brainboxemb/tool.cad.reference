{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "undo_pose",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/undo_pose.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/undo_pose.json)

The history of drag poses

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/undo_pose.json)

## Native command JSON Schema

Takes the newest pose\_occurrences back, unless a step of the design came after it (undo takes that one): each occurrence posed as it was before, or not posed. An occurrence posed otherwise since, or held by a joint now, is left as it is. Result: label, step, occurrences (uids); label and step null when there was nothing to take back. Its reference: model\_reference \{"command": "undo\_pose"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "undo_pose" ` | Yes |  |  |
| ` step ` | ` integer ` | No | The step to take back, also when it is not the newest; it is then not kept for redo\_pose. The newest when left out | minimum: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "undo_pose"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes the newest pose_occurrences back, unless a step of the design came after it (undo takes that one): each occurrence posed as it was before, or not posed. An occurrence posed otherwise since, or held by a joint now, is left as it is. Result: label, step, occurrences (uids); label and step null when there was nothing to take back. Its reference: model_reference {\"command\": \"undo_pose\"}.",
  "examples": [
    {
      "cmd": "undo_pose"
    }
  ],
  "properties": {
    "cmd": {
      "const": "undo_pose"
    },
    "step": {
      "description": "The step to take back, also when it is not the newest; it is then not kept for redo_pose. The newest when left out",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "undo_pose",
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
| `undo_pose` | optional `step` (a step's number) | `label` (`Pose Arm:1, Cover:1`), `step`, `occurrences` (uids): each posed as it was before the drag, or not posed and its Assembly Pose off; all null and empty when there is nothing to take back. With `step` that one, also out of turn: it is then not kept for `redo_pose` |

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

- **Which comes next.** The `document` query has `pose_undo`, the number of
  the drag that comes before the step `undo` would take, only while there is
  one, and `pose_redo` for Redo. While it has it, `undo_pose` is next, else
  `undo`; `undo_pose` does nothing while a step of the design is newer.
