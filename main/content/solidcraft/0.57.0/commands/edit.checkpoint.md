{
  "referenceBackend": "solidcraft",
  "referenceCategory": "edit",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "edit.checkpoint",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/edit.checkpoint.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/edit.checkpoint.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/edit.checkpoint.json)

## Input JSON Schema

\`edit.checkpoint\` takes no parameters: it remembers the design, the active sketch and the undo history, to go back to with \`edit.restore\_checkpoint\`. The last 16 are kept, the oldest dropped first.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`edit.checkpoint` takes no parameters: it remembers the design, the active sketch and the\nundo history, to go back to with `edit.restore_checkpoint`. The last 16 are kept, the oldest\ndropped first.",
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
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` form_restored ` | ` boolean \| null ` | No | True when restoring reattaches or removes a transient Form editor. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` restored ` | ` boolean \| null ` | No | \`edit.restore\_checkpoint\` only: true when the design went back to it, false when it was dropped (\`forget\`). |  |


### Structure: ` param_warnings `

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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
→ {checkpoint: id}: remember the design, active editors and undo history (restore with edit.restore_checkpoint; the last 16 are kept, the oldest dropped first)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "checkpoint",
  "id": "edit.checkpoint",
  "label": "Checkpoint",
  "panel": "",
  "params": "→ {checkpoint: id}: remember the design, active editors and undo history (restore with edit.restore_checkpoint; the last 16 are kept, the oldest dropped first)",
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
| [0.61.0](../../0.61.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/edit.checkpoint.md) | metadata changed | output: modified |
| [0.50.0](../../0.50.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/edit.checkpoint.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/edit.checkpoint.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/edit.checkpoint.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
