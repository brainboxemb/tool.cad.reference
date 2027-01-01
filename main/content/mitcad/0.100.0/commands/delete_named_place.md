{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_named_place",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_named_place.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_named_place.json)

Notebook

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_named_place.json)

## Native command JSON Schema

Deletes a Named Place; links to it are broken. Its reference: model\_reference \{"command": "delete\_named\_place"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_named_place" ` | Yes |  |  |
| ` id ` | ` string ` | Yes | The Named Place (P2), as the notebook query lists it | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_named_place",
    "id": "P1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a Named Place; links to it are broken. Its reference: model_reference {\"command\": \"delete_named_place\"}.",
  "examples": [
    {
      "cmd": "delete_named_place",
      "id": "P1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_named_place"
    },
    "id": {
      "description": "The Named Place (P2), as the notebook query lists it",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "id"
  ],
  "title": "delete_named_place",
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

Notebook

| Command | Fields | Result |
|---|---|---|
| `delete_named_place` | `id` | |
