{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_analysis",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_analysis.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_analysis.json)

Analyses

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_analysis.json)

## Native command JSON Schema

Renames an analysis. Its reference: model\_reference \{"command": "rename\_analysis"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_analysis" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The analysis by its name | minLength: ` 1 ` |
| ` new_name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_analysis",
    "name": "Section1",
    "new_name": "Mid section"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames an analysis. Its reference: model_reference {\"command\": \"rename_analysis\"}.",
  "examples": [
    {
      "cmd": "rename_analysis",
      "name": "Section1",
      "new_name": "Mid section"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_analysis"
    },
    "name": {
      "description": "The analysis by its name",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "description": "Its new name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name",
    "new_name"
  ],
  "title": "rename_analysis",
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

Analyses

| Command | Fields | Result |
|---|---|---|
| `rename_analysis` | `name`, `new_name` | undo step `Rename Section1` |
