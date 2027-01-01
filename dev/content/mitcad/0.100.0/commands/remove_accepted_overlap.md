{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_accepted_overlap",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_accepted_overlap.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_accepted_overlap.json)

Accepted overlaps

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_accepted_overlap.json)

## Native command JSON Schema

Accepts overlaps no more: the interference query lists them under pairs again. Those accepted in a linked design are changed there. One undo step. Its reference: model\_reference \{"command": "remove\_accepted\_overlap"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "remove_accepted_overlap" ` | Yes |  |  |
| ` ids ` | ` array ` of (` integer `) | Yes | Their ids in the interference query's accepted | minItems: ` 1 ` |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "remove_accepted_overlap",
    "ids": [
      1
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Accepts overlaps no more: the interference query lists them under pairs again. Those accepted in a linked design are changed there. One undo step. Its reference: model_reference {\"command\": \"remove_accepted_overlap\"}.",
  "examples": [
    {
      "cmd": "remove_accepted_overlap",
      "ids": [
        1
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "remove_accepted_overlap"
    },
    "ids": {
      "description": "Their ids in the interference query's accepted",
      "items": {
        "minimum": 1,
        "type": "integer"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "ids"
  ],
  "title": "remove_accepted_overlap",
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

Accepted overlaps

| Command | Fields | Result |
|---|---|---|
| `remove_accepted_overlap` | `ids` | none; undo step `Stop Accepting Overlap` / `Stop Accepting 3 Overlaps` |
