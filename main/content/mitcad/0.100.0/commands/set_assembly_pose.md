{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_assembly_pose",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_assembly_pose.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_assembly_pose.json)

Assembly poses and positions \> Assembly Pose

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_assembly_pose.json)

## Native command JSON Schema

Turns an occurrence's Assembly Pose on or off for this session. On, a posed occurrence shows where it is posed and one that joints or constraints hold where they place it; off, it shows where it is built. Not saved, no undo step, no timeline feature; the design is recomputed. A Joint or Constraint added to an occurrence turns it on. Result: occurrence, assembly\_pose \{on, posed, joined\}. Its reference: model\_reference \{"command": "set\_assembly\_pose"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_assembly_pose" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: a path from the root ("O1/O3", "Hinge:1/Arm:1") or a uid or name |  |
| ` on ` | ` boolean ` | Yes | Assembly Pose on |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_assembly_pose",
    "occurrence": "Arm:1",
    "on": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Turns an occurrence's Assembly Pose on or off for this session. On, a posed occurrence shows where it is posed and one that joints or constraints hold where they place it; off, it shows where it is built. Not saved, no undo step, no timeline feature; the design is recomputed. A Joint or Constraint added to an occurrence turns it on. Result: occurrence, assembly_pose {on, posed, joined}. Its reference: model_reference {\"command\": \"set_assembly_pose\"}.",
  "examples": [
    {
      "cmd": "set_assembly_pose",
      "occurrence": "Arm:1",
      "on": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_assembly_pose"
    },
    "occurrence": {
      "description": "The occurrence: a path from the root (\"O1/O3\", \"Hinge:1/Arm:1\") or a uid or name",
      "type": "string"
    },
    "on": {
      "description": "Assembly Pose on",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "occurrence",
    "on"
  ],
  "title": "set_assembly_pose",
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
| `set_assembly_pose` | `occurrence` (a path from the root, `O1/O3` or `Hinge:1/Arm:1`, or a uid or name), `on` (both required) | `occurrence` (its path of names), `assembly_pose` (`on`, `posed`, `joined`); the occurrence's Assembly Pose turned on or off: off, a posed occurrence shows where it is built (its pose kept for the next on), and a joined one where it was before the first joint, constraint set or rigid group placed it (`Recomputed::as_built`); on, its pose or where the joints place it |

### Assembly poses and positions > Assembly Pose

```json
{"cmd": "pose_occurrence", "occurrence": "Arm:1", "by": {"translation": [0, 40, 0]}}
{"cmd": "set_assembly_pose", "occurrence": "Arm:1", "on": true}
{"cmd": "reset_assembly_pose", "occurrence": "Arm:1"}
{"cmd": "pose_by_move", "def": {"type": "move_occurrence", "occurrences": ["O1"], "transform": {"type": "translate_xyz", "x": 0, "y": 40, "z": 0}}}
```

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
