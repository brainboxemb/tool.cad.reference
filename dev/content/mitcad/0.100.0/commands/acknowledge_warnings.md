{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "acknowledge_warnings",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/acknowledge_warnings.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/acknowledge_warnings.json)

Acknowledged warnings

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/acknowledge_warnings.json)

## Native command JSON Schema

Marks features' warnings as seen (the timeline's acknowledged), or shows them again; lapses when a warning changes. Failed features are refused. Its reference: model\_reference \{"command": "acknowledge\_warnings"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "acknowledge_warnings" ` | Yes |  |  |
| ` uids ` | ` array ` of (` string `) | Yes | The features with warnings (uids) |  |
| ` acknowledged ` | ` boolean ` | No | Acknowledged; false shows them again | default: ` true ` |


### Structure: ` uids `

- ` Array item ` — ` string `: pattern: ` "^F(0\|[1-9][0-9]*)$" `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "acknowledge_warnings",
    "uids": [
      "F4"
    ]
  },
  {
    "acknowledged": false,
    "cmd": "acknowledge_warnings",
    "uids": [
      "F4"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Marks features' warnings as seen (the timeline's acknowledged), or shows them again; lapses when a warning changes. Failed features are refused. Its reference: model_reference {\"command\": \"acknowledge_warnings\"}.",
  "examples": [
    {
      "cmd": "acknowledge_warnings",
      "uids": [
        "F4"
      ]
    },
    {
      "acknowledged": false,
      "cmd": "acknowledge_warnings",
      "uids": [
        "F4"
      ]
    }
  ],
  "properties": {
    "acknowledged": {
      "default": true,
      "description": "Acknowledged; false shows them again",
      "type": "boolean"
    },
    "cmd": {
      "const": "acknowledge_warnings"
    },
    "uids": {
      "description": "The features with warnings (uids)",
      "items": {
        "pattern": "^F(0|[1-9][0-9]*)$",
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "uids"
  ],
  "title": "acknowledge_warnings",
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

Acknowledged warnings

| Command | Fields | Result |
|---|---|---|
| `acknowledge_warnings` | `uids` (features that built with warnings; a sketch for its own warnings too), `acknowledged` (default true; false shows them again) | undo step `Acknowledge Fillet1` / `Acknowledge 3 Warnings` (`Unacknowledge …` when shown again) unless nothing changes; nothing recomputed |

#### Sketch queries > The sketch query > A sketch's own warnings

`acknowledge_warnings` with the sketch's uid acknowledges them together
or shows them again ([Acknowledged
warnings](app-and-agents.md#acknowledged-warnings)): one undo
step, nothing recomputed; refused for a sketch that fails or has no
warning of its own. A sketch edit after which they read otherwise lapses
the acknowledgement. The query's own warnings are never acknowledged.
