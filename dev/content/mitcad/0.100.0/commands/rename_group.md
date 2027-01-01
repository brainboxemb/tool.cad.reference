{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_group",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_group.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_group.json)

Commands \> Timeline and parameters

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_group.json)

## Native command JSON Schema

Renames a timeline group. Its reference: model\_reference \{"command": "rename\_group"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_group" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The timeline group by its name | minLength: ` 1 ` |
| ` new_name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_group",
    "name": "Base",
    "new_name": "Housing"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a timeline group. Its reference: model_reference {\"command\": \"rename_group\"}.",
  "examples": [
    {
      "cmd": "rename_group",
      "name": "Base",
      "new_name": "Housing"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_group"
    },
    "name": {
      "description": "The timeline group by its name",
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
  "title": "rename_group",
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
| `rename_group` | `name`, `new_name` | |
