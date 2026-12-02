{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "ground_occurrence",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/ground_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/ground_occurrence.json)

Components and occurrences \> Component commands and queries

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/ground_occurrence.json)

## Native command JSON Schema

Grounds an occurrence where it is (joints and drags do not move it), or frees it. Its reference: model\_reference \{"command": "ground\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "ground_occurrence" ` | Yes |  |  |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` grounded ` | ` boolean ` | No | true grounds it, false frees it | default: ` true ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "ground_occurrence",
    "occurrence": "O1"
  },
  {
    "cmd": "ground_occurrence",
    "grounded": false,
    "occurrence": "Bracket:1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Grounds an occurrence where it is (joints and drags do not move it), or frees it. Its reference: model_reference {\"command\": \"ground_occurrence\"}.",
  "examples": [
    {
      "cmd": "ground_occurrence",
      "occurrence": "O1"
    },
    {
      "cmd": "ground_occurrence",
      "grounded": false,
      "occurrence": "Bracket:1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "ground_occurrence"
    },
    "grounded": {
      "default": true,
      "description": "true grounds it, false frees it",
      "type": "boolean"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "occurrence"
  ],
  "title": "ground_occurrence",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Components and occurrences > Component commands and queries

| Command | Fields | Result |
|---|---|---|
| `ground_occurrence` | `occurrence`, `grounded` (default true) | |
