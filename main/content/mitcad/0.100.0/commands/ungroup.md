{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "ungroup",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/ungroup.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/ungroup.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/ungroup.json)

## Native command JSON Schema

Takes a timeline group away; its features stay. Its reference: model\_reference \{"command": "ungroup"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "ungroup" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The timeline group by its name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "ungroup",
    "name": "Base"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Takes a timeline group away; its features stay. Its reference: model_reference {\"command\": \"ungroup\"}.",
  "examples": [
    {
      "cmd": "ungroup",
      "name": "Base"
    }
  ],
  "properties": {
    "cmd": {
      "const": "ungroup"
    },
    "name": {
      "description": "The timeline group by its name",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "ungroup",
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

Commands > Timeline and parameters

| Command | Fields | Result |
|---|---|---|
| `ungroup` | `name` | the features stay |
