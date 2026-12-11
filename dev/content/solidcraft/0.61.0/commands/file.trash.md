{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.trash",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.trash.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.trash.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.trash.json)

## Input JSON Schema

Move a saved design file to the system Trash, as \`file.trash\` reads its parameters. What is open, and what its components link, is never trashed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The saved design file to move to the system Trash. | minLength: ` 1 `; maxLength: ` 4095 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Move a saved design file to the system Trash, as `file.trash` reads its parameters. What is\nopen, and what its components link, is never trashed.",
  "properties": {
    "path": {
      "description": "The saved design file to move to the system Trash.",
      "maxLength": 4095,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "required": [
    "path"
  ],
  "title": "FileTrashParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`file.trash\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | The design file that was moved to the system Trash. |  |
| ` trashed ` | ` boolean ` | Yes | Always true: the file is in the system Trash, where the operating system can put it back. SolidCraft never deletes a design file for good. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `file.trash` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The design file that was moved to the system Trash.",
      "type": "string"
    },
    "trashed": {
      "description": "Always true: the file is in the system Trash, where the operating system can put it back.\nSolidCraft never deletes a design file for good.",
      "type": "boolean"
    }
  },
  "required": [
    "path",
    "trashed"
  ],
  "title": "FileTrashResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path; refuses the current design or its linked files; system Trash only, never permanent deletion
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "file.trash",
  "label": "Move Design File to Trash",
  "panel": "",
  "params": "path; refuses the current design or its linked files; system Trash only, never permanent deletion",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/file.trash.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.trash.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.trash.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.trash.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.trash.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.trash.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.trash.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.trash.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/file.trash.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
