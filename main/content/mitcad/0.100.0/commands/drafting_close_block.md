{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_close_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_close_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_close_block.json)

2D drafting \> Blocks \> \`drafting\_close\_block\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_close_block.json)

## Native command JSON Schema

Closes the 2D drafting block edited in place (mitcad#4747): saved, its working entities and those drawn since it opened become the block's entities and every reference follows; or discarded. Either way they leave the space. One undo step. Result: drawing, block, saved. Its reference: model\_reference \{"command": "drafting\_close\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_close_block" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` save ` | ` boolean ` | No | Save the changes (the default), or discard them |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_close_block",
    "drawing": "D1",
    "save": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Closes the 2D drafting block edited in place (mitcad#4747): saved, its working entities and those drawn since it opened become the block's entities and every reference follows; or discarded. Either way they leave the space. One undo step. Result: drawing, block, saved. Its reference: model_reference {\"command\": \"drafting_close_block\"}.",
  "examples": [
    {
      "cmd": "drafting_close_block",
      "drawing": "D1",
      "save": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_close_block"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "save": {
      "description": "Save the changes (the default), or discard them",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_close_block",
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

#### `drafting_close_block`

```json
{"cmd": "drafting_close_block", "drawing": "D1", "save": true}
```

- `save` (the default) puts the working entities into the block, mapped
  back, and every reference follows; refused, with the edit still open,
  for a reference of the block itself among them (directly or through
  another block). `"save": false` discards them.
- One undo step. Answer: `drawing`, `block`, `saved`.
