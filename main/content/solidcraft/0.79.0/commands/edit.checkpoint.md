{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit.checkpoint",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/edit.checkpoint.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/edit.checkpoint.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/edit.checkpoint.json)

## Input JSON Schema

\`edit.checkpoint\`: remembers the design, the active sketch and the undo history, to go back to with \`edit.restore\_checkpoint\`. Ordinary user checkpoints keep the last 16 (oldest dropped first); \`internal: true\` takes a temporary internal checkpoint that does not count toward or evict the 16 user slots. \`held: true\` is for a tool that goes back to it itself: no other checkpoint pushes it out, and it pushes out none.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` held ` | ` boolean \| null ` | No | True to take the checkpoint a tool itself goes back to while it runs: an internal one that takes no place of the others, ordinary or internal, and that none of them pushes out. Drop it at the end (\`edit.restore\_checkpoint\` with \`forget\`): the last 16 held are kept. Default: false. | default: ` null ` |
| ` internal ` | ` boolean \| null ` | No | True to take an internal temporary checkpoint that does not count toward or evict the user's 16 milestone slots. Default: false. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`edit.checkpoint`: remembers the design, the active sketch and the undo history, to go back\nto with `edit.restore_checkpoint`. Ordinary user checkpoints keep the last 16 (oldest dropped\nfirst); `internal: true` takes a temporary internal checkpoint that does not count toward or\nevict the 16 user slots. `held: true` is for a tool that goes back to it itself: no other\ncheckpoint pushes it out, and it pushes out none.",
  "properties": {
    "held": {
      "default": null,
      "description": "True to take the checkpoint a tool itself goes back to while it runs: an internal one that\ntakes no place of the others, ordinary or internal, and that none of them pushes out. Drop\nit at the end (`edit.restore_checkpoint` with `forget`): the last 16 held are kept. Default:\nfalse.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "internal": {
      "default": null,
      "description": "True to take an internal temporary checkpoint that does not count toward or evict the\nuser's 16 milestone slots. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "CheckpointParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`edit.checkpoint\` and \`edit.restore\_checkpoint\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checkpoint ` | ` integer ` | Yes | The checkpoint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` document_id ` | ` string \| null ` | No | The id of the design gone back to, when another one had taken its place since the checkpoint (a new design, a revert). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` form_restored ` | ` boolean \| null ` | No | True when restoring reattaches or removes a transient Form editor. |  |
| ` held ` | ` boolean \| null ` | No | \`edit.checkpoint\` with \`held\` only: true, as the checkpoint is held. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` recovery_kept ` | ` array ` of (` string `) | No | With \`forget\`: the recovery copies the steps since discarded that are still there, each with why. |  |
| ` restored ` | ` boolean \| null ` | No | \`edit.restore\_checkpoint\` only: true when the design went back to it, false when it was dropped (\`forget\`). |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` recovery_kept `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `edit.checkpoint` and `edit.restore_checkpoint` return.",
  "properties": {
    "checkpoint": {
      "description": "The checkpoint's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "document_id": {
      "description": "The id of the design gone back to, when another one had taken its place since the checkpoint\n(a new design, a revert).",
      "type": [
        "string",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "form_restored": {
      "description": "True when restoring reattaches or removes a transient Form editor.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "held": {
      "description": "`edit.checkpoint` with `held` only: true, as the checkpoint is held.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "recovery_kept": {
      "description": "With `forget`: the recovery copies the steps since discarded that are still there, each with why.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "restored": {
      "description": "`edit.restore_checkpoint` only: true when the design went back to it, false when it was\ndropped (`forget`).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "checkpoint"
  ],
  "title": "CheckpointResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
internal?: bool (true = temporary internal checkpoint that does not count toward or evict the 16 user slots); held?: bool (true = the one a tool goes back to itself: internal, pushed out by no other and pushing out none; forget it at the end) → {checkpoint: id, held?}: remember the design, active editors and undo history (restore with edit.restore_checkpoint; the last 16 user checkpoints are kept, the oldest dropped first)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "checkpoint",
  "id": "edit.checkpoint",
  "label": "Checkpoint",
  "panel": "",
  "params": "internal?: bool (true = temporary internal checkpoint that does not count toward or evict the 16 user slots); held?: bool (true = the one a tool goes back to itself: internal, pushed out by no other and pushing out none; forget it at the end) → {checkpoint: id, held?}: remember the design, active editors and undo history (restore with edit.restore_checkpoint; the last 16 user checkpoints are kept, the oldest dropped first)",
  "ribbon": [
    {
      "group": "Design",
      "in_menu": true,
      "label": "Checkpoint",
      "tab": "Manage"
    }
  ],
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
| 0.77.0 | unchanged | output: modified |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified, output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
