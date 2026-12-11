{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "document.revision",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/document.revision.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/document.revision.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/document.revision.json)

## Input JSON Schema

The design's id and the revision its contents were last seen under (\`document.revision\`): the command reads no keys.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The design's id and the revision its contents were last seen under (`document.revision`):\nthe command reads no keys.",
  "title": "DocumentRevisionParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.revision\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string ` | Yes | The design's persistent identity, kept through saving and reopening. |  |
| ` revision ` | ` integer ` | Yes | What the design was last seen under: a new number whenever the design, what is hidden or a component's uncaptured position changes, never on a selection or a view; from one counter for the whole run, so it never repeats. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.revision` returns.",
  "properties": {
    "document_id": {
      "description": "The design's persistent identity, kept through saving and reopening.",
      "type": "string"
    },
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
    "revision": {
      "description": "What the design was last seen under: a new number whenever the design, what is hidden or a\ncomponent's uncaptured position changes, never on a selection or a view; from one counter\nfor the whole run, so it never repeats.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "document_id",
    "revision"
  ],
  "title": "RevisionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ document_id (the open design's identity, new on opening or starting a design), revision (moves whenever the design, what is hidden or a component's uncaptured position changes, never on a selection or a view; from one counter for the whole run, so it never repeats). Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "document.revision",
  "label": "Design Revision",
  "panel": "",
  "params": "→ document_id (the open design's identity, new on opening or starting a design), revision (moves whenever the design, what is hidden or a component's uncaptured position changes, never on a selection or a view; from one counter for the whole run, so it never repeats). Read-only",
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
| [0.61.0](../../0.61.0/commands/document.revision.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/document.revision.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/document.revision.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/document.revision.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/document.revision.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/document.revision.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/document.revision.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/document.revision.md) | metadata changed | output: modified |
| [0.45.0](../../0.45.0/commands/document.revision.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/document.revision.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/document.revision.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
