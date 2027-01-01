{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "duplicate_analysis",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/duplicate_analysis.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/duplicate_analysis.json)

Analyses

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/duplicate_analysis.json)

## Native command JSON Schema

Copies an analysis, right after it and not shown. Result: name. Its reference: model\_reference \{"command": "duplicate\_analysis"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "duplicate_analysis" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The analysis by its name | minLength: ` 1 ` |
| ` new_name ` | ` string ` | No | The copy's name; \<name\> (2), the next free number, when left out |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "duplicate_analysis",
    "name": "ToleranceStack1",
    "new_name": "Coarse"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies an analysis, right after it and not shown. Result: name. Its reference: model_reference {\"command\": \"duplicate_analysis\"}.",
  "examples": [
    {
      "cmd": "duplicate_analysis",
      "name": "ToleranceStack1",
      "new_name": "Coarse"
    }
  ],
  "properties": {
    "cmd": {
      "const": "duplicate_analysis"
    },
    "name": {
      "description": "The analysis by its name",
      "minLength": 1,
      "type": "string"
    },
    "new_name": {
      "description": "The copy's name; <name> (2), the next free number, when left out",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "duplicate_analysis",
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
| `duplicate_analysis` | `name`, `new_name` (`Section1 (2)`, the next free number, when left out) | `name`; undo step `Duplicate Section1`. The copy stands right after it and is not shown; a broken one is copied too |
