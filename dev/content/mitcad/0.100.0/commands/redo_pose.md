{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "redo_pose",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/redo_pose.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/redo_pose.json)

The history of drag poses

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/redo_pose.json)

## Native command JSON Schema

Makes the pose that undo\_pose took back last again, unless a step of the design comes first (redo). Result: as undo\_pose. Its reference: model\_reference \{"command": "redo\_pose"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "redo_pose" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "redo_pose"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes the pose that undo_pose took back last again, unless a step of the design comes first (redo). Result: as undo_pose. Its reference: model_reference {\"command\": \"redo_pose\"}.",
  "examples": [
    {
      "cmd": "redo_pose"
    }
  ],
  "properties": {
    "cmd": {
      "const": "redo_pose"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "redo_pose",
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
| `redo_pose` | none | as `undo_pose`: the drag taken back last made again |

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

- **New steps.** A drag drops the drags `redo_pose` would make again and
  leaves the design's Redo; a step of the design drops both.
