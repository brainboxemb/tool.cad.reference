{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "document.close",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/document.close.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/document.close.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/document.close.json)

## Input JSON Schema

Close the active design tab. Unsaved changes are refused unless \`discard\` is \`true\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` discard ` | ` boolean \| null ` | No | \`true\` closes the design even with unsaved changes and throws them away: they cannot be recovered (for example an edited read-only design, or an import never saved). The window's Assistant asks the user first. Default \`false\`: a design with unsaved changes is refused. |  |
| ` document_id ` | ` string \| null ` | No | Optional guard: the expected \`document\_id\` of the active design (from \`document.list\` or \`document.revision\`). Refused if another design is active. |  |
| ` then_activate ` | ` string \| null ` | No | Optional \`document\_id\` of another open design to make active after closing. When omitted, closing the active tab returns to the most recently active remaining tab (falling back to a neighbour). |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Close the active design tab. Unsaved changes are refused unless `discard` is `true`.",
  "properties": {
    "discard": {
      "description": "`true` closes the design even with unsaved changes and throws them away: they cannot be\nrecovered (for example an edited read-only design, or an import never saved). The window's\nAssistant asks the user first. Default `false`: a design with unsaved changes is refused.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "document_id": {
      "description": "Optional guard: the expected `document_id` of the active design (from `document.list` or\n`document.revision`). Refused if another design is active.",
      "type": [
        "string",
        "null"
      ]
    },
    "then_activate": {
      "description": "Optional `document_id` of another open design to make active after closing. When omitted,\nclosing the active tab returns to the most recently active remaining tab (falling back to\na neighbour).",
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
| ` active_document_id ` | ` string ` | Yes | The \`document\_id\` of the design now active (matching \`document.list\`). |  |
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
    "active_document_id": {
      "description": "The `document_id` of the design now active (matching `document.list`).",
      "type": "string"
    },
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
    "active_document_id",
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
document_id?: optional guard naming the expected active design's id (from document.list or document.revision); then_activate?: optional id of another open design to activate after closing; discard?: bool (default false; true closes a design with unsaved changes and throws them away for good, and the window's Assistant asks the user first) → closed_document_id, document_id, active_document_id, documents; closes the design tab, returning to then_activate or the most recently active tab (falling back to a neighbour, or a fresh blank design if it was the last tab). Refuses unsaved changes unless discard is true, active file operations or prompts, a mismatched document_id, or an invalid then_activate
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "close",
  "id": "document.close",
  "label": "Close design",
  "panel": "",
  "params": "document_id?: optional guard naming the expected active design's id (from document.list or document.revision); then_activate?: optional id of another open design to activate after closing; discard?: bool (default false; true closes a design with unsaved changes and throws them away for good, and the window's Assistant asks the user first) → closed_document_id, document_id, active_document_id, documents; closes the design tab, returning to then_activate or the most recently active tab (falling back to a neighbour, or a fresh blank design if it was the last tab). Refuses unsaved changes unless discard is true, active file operations or prompts, a mismatched document_id, or an invalid then_activate",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | metadata changed | input: modified, output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
