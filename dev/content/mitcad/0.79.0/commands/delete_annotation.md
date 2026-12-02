{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "delete_annotation",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/delete_annotation.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/delete_annotation.json)

Annotations

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/delete_annotation.json)

## Native command JSON Schema

Deletes an annotation (name) or several (names). Its reference: model\_reference \{"command": "delete\_annotation"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_annotation" ` | Yes |  |  |
| ` name ` | ` string ` | No | The annotation (measurement) by its name (Distance1) | minLength: ` 1 ` |
| ` names ` | ` array ` of (` string `) | No | Several annotations by their names |  |


### Structure: ` names `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_annotation",
    "name": "Distance1"
  },
  {
    "cmd": "delete_annotation",
    "names": [
      "Distance1",
      "Note1"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes an annotation (name) or several (names). Its reference: model_reference {\"command\": \"delete_annotation\"}.",
  "examples": [
    {
      "cmd": "delete_annotation",
      "name": "Distance1"
    },
    {
      "cmd": "delete_annotation",
      "names": [
        "Distance1",
        "Note1"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_annotation"
    },
    "name": {
      "description": "The annotation (measurement) by its name (Distance1)",
      "minLength": 1,
      "type": "string"
    },
    "names": {
      "description": "Several annotations by their names",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "delete_annotation",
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

Annotations

| Command | Fields | Result |
|---|---|---|
| `delete_annotation` | `name`, or `names` of several | one undo step `Delete Distance1` / `Delete 3 annotations` |
