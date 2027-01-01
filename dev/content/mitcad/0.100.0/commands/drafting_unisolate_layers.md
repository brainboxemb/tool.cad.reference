{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_unisolate_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_unisolate_layers.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_unisolate_layers.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_unisolate\_layers\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_unisolate_layers.json)

## Native command JSON Schema

Gives a drawing's layers back the states they had before drafting\_isolate\_layers (mitcad#4743), in one undo step; refused when no layers are isolated. Result: drawing. Its reference: model\_reference \{"command": "drafting\_unisolate\_layers"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_unisolate_layers" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_unisolate_layers",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a drawing's layers back the states they had before drafting_isolate_layers (mitcad#4743), in one undo step; refused when no layers are isolated. Result: drawing. Its reference: model_reference {\"command\": \"drafting_unisolate_layers\"}.",
  "examples": [
    {
      "cmd": "drafting_unisolate_layers",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_unisolate_layers"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_unisolate_layers",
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

#### `drafting_unisolate_layers`

```json
{"cmd": "drafting_unisolate_layers", "drawing": "D1"}
```

- Gives the layers the states they had before the first isolation and the
  current layer back; refused when none are isolated.
