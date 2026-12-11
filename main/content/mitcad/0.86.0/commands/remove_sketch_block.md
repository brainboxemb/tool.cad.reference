{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "remove_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/remove_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/remove_sketch_block.json)

Sketch blocks

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/remove_sketch_block.json)

## Native command JSON Schema

Deletes a sketch block; refused while it has instances in sketches or in other blocks. Its reference: model\_reference \{"command": "remove\_sketch\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` block ` | ` string ` | Yes | The block, by its name or its number |  |
| ` cmd ` | ` "remove_sketch_block" ` | Yes |  |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "block": "Slot",
    "cmd": "remove_sketch_block"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a sketch block; refused while it has instances in sketches or in other blocks. Its reference: model_reference {\"command\": \"remove_sketch_block\"}.",
  "examples": [
    {
      "block": "Slot",
      "cmd": "remove_sketch_block"
    }
  ],
  "properties": {
    "block": {
      "description": "The block, by its name or its number",
      "type": "string"
    },
    "cmd": {
      "const": "remove_sketch_block"
    }
  },
  "required": [
    "cmd",
    "block"
  ],
  "title": "remove_sketch_block",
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

Sketch blocks

| Command | Fields | Notes |
|---|---|---|
| `remove_sketch_block` | `block` | refused in words while it has instances in sketches or blocks |
