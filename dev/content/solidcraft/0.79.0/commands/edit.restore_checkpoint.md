{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "edit.restore_checkpoint",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/edit.restore_checkpoint.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/edit.restore_checkpoint.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/edit.restore_checkpoint.json)

## Input JSON Schema

Go back to a checkpoint, undo history included; or, with \`forget\`, drop it without going back. Going back uses it up and every later checkpoint with it: take a new one to go back again, or give \`keep\`. Forgetting drops only this one.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` checkpoint ` | [` CheckpointId `](#input-json-schema-type-checkpointid) | Yes | The checkpoint, by the id \`edit.checkpoint\` returned. |  |
| ` expected_revision ` | ` integer \| null ` | No | If given, refuse the restore (without modifying the design) unless the active design's current \`document.revision\` equals this value. Not with \`forget\`. | default: ` null `; minimum: ` 0 `; format: ` "uint64" ` |
| ` forget ` | ` boolean \| null ` | No | True to drop the checkpoint without going back; later checkpoints stay. Default: false. | default: ` null ` |
| ` keep ` | ` boolean \| null ` | No | True to keep the checkpoint and the later ones when going back, so each can be restored again (build one alternative, go back, build another, restore the better one). Not with \`forget\`. Default: false. | default: ` null ` |


### Referenced types

#### Input JSON Schema type CheckpointId

` integer `

A checkpoint's id, from edit.checkpoint. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CheckpointId": {
      "description": "A checkpoint's id, from edit.checkpoint.",
      "minimum": 0,
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Go back to a checkpoint, undo history included; or, with `forget`, drop it without going\nback. Going back uses it up and every later checkpoint with it: take a new one to go back\nagain, or give `keep`. Forgetting drops only this one.",
  "properties": {
    "checkpoint": {
      "$ref": "#/$defs/CheckpointId",
      "description": "The checkpoint, by the id `edit.checkpoint` returned."
    },
    "expected_revision": {
      "default": null,
      "description": "If given, refuse the restore (without modifying the design) unless the active design's\ncurrent `document.revision` equals this value. Not with `forget`.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "forget": {
      "default": null,
      "description": "True to drop the checkpoint without going back; later checkpoints stay. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "keep": {
      "default": null,
      "description": "True to keep the checkpoint and the later ones when going back, so each can be restored\nagain (build one alternative, go back, build another, restore the better one). Not with\n`forget`. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "checkpoint"
  ],
  "title": "RestoreCheckpointParams",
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
checkpoint: id; forget?: bool (true = drop it without going back); keep?: bool (true = it and the later checkpoints stay, to go back to again); expected_revision?: integer (refuse the restore if document.revision moved). Goes back to it, undo history included. Without keep, restoring uses it and every later checkpoint up: take a new one to go back again. Forgetting drops only it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "restore",
  "id": "edit.restore_checkpoint",
  "label": "Restore Checkpoint",
  "panel": "",
  "params": "checkpoint: id; forget?: bool (true = drop it without going back); keep?: bool (true = it and the later checkpoints stay, to go back to again); expected_revision?: integer (refuse the restore if document.revision moved). Goes back to it, undo history included. Without keep, restoring uses it and every later checkpoint up: take a new one to go back again. Forgetting drops only it",
  "ribbon": [
    {
      "group": "Design",
      "in_menu": true,
      "label": "Restore Checkpoint",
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
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
