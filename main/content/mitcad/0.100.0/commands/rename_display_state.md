{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_display_state",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_display_state.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_display_state.json)

Display States

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_display_state.json)

## Native command JSON Schema

Renames a Display State; the named views that bring it follow. Its reference: model\_reference \{"command": "rename\_display\_state"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "rename_display_state" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The Display State by its name | minLength: ` 1 ` |
| ` new_name ` | ` string ` | Yes | Its new name | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "rename_display_state",
    "name": "Review",
    "new_name": "Customer"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a Display State; the named views that bring it follow. Its reference: model_reference {\"command\": \"rename_display_state\"}.",
  "examples": [
    {
      "cmd": "rename_display_state",
      "name": "Review",
      "new_name": "Customer"
    }
  ],
  "properties": {
    "cmd": {
      "const": "rename_display_state"
    },
    "name": {
      "description": "The Display State by its name",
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
  "title": "rename_display_state",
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

Display States

| Command | Fields | Result |
|---|---|---|
| `rename_display_state` | `name`, `new_name` | undo step `Rename Display State Review`; the named views that bring it, and the render shots and drawing views that show by it, follow |
