{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_explode_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_explode_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_explode_view.json)

Exploded views \> Explode view commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_explode_view.json)

## Native command JSON Schema

Removes an explode view; the design stays as it is. Its reference: model\_reference \{"command": "remove\_explode\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_explode_view" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The view |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_explode_view",
    "name": "Apart"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes an explode view; the design stays as it is. Its reference: model_reference {\"command\": \"remove_explode_view\"}.",
  "examples": [
    {
      "cmd": "remove_explode_view",
      "name": "Apart"
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_explode_view"
    },
    "name": {
      "description": "The view",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "remove_explode_view",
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

Exploded views > Explode view commands and queries

| Command | Fields | Result |
|---|---|---|
| `remove_explode_view` | `name` | `{}`; the view alone, never the design; undo step `Delete Explode1` |
