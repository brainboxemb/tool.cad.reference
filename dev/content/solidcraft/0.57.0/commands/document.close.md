{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "document.close",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/document.close.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/document.close.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/document.close.json)

## Input JSON Schema

Close the active clean design tab without discarding unsaved changes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document_id ` | ` string \| null ` | No | Optional guard: the expected \`document\_id\` of the active design (from \`document.list\` or \`document.revision\`). Refused if another design is active. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Close the active clean design tab without discarding unsaved changes.",
  "properties": {
    "document_id": {
      "description": "Optional guard: the expected `document_id` of the active design (from `document.list` or\n`document.revision`). Refused if another design is active.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "DocumentCloseParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.close\` returns: the closed design's id, the design now active, and how many tabs remain.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` closed_document_id ` | ` string ` | Yes | The \`document\_id\` of the design that was closed. |  |
| ` document_id ` | ` string ` | Yes | The \`document\_id\` of the design now active. |  |
| ` documents ` | ` integer ` | Yes | How many design tabs remain open. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.close` returns: the closed design's id, the design now active, and how many tabs remain.",
  "properties": {
    "closed_document_id": {
      "description": "The `document_id` of the design that was closed.",
      "type": "string"
    },
    "document_id": {
      "description": "The `document_id` of the design now active.",
      "type": "string"
    },
    "documents": {
      "description": "How many design tabs remain open.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    }
  },
  "required": [
    "closed_document_id",
    "document_id",
    "documents"
  ],
  "title": "DocumentCloseResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
document_id?: optional guard naming the expected active design's id (from document.list or document.revision) → closed_document_id, document_id, documents; closes the active clean design tab without discarding unsaved changes, switching to a neighbour tab or a fresh blank design if it was the last tab. Refuses unsaved changes, active file operations or prompts, or a mismatched document_id
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "close",
  "id": "document.close",
  "label": "Close design",
  "panel": "",
  "params": "document_id?: optional guard naming the expected active design's id (from document.list or document.revision) → closed_document_id, document_id, documents; closes the active clean design tab without discarding unsaved changes, switching to a neighbour tab or a fresh blank design if it was the last tab. Refuses unsaved changes, active file operations or prompts, or a mismatched document_id",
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
| [0.61.0](../../0.61.0/commands/document.close.md) | metadata changed | input: modified, output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/document.close.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/document.close.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/document.close.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/document.close.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
