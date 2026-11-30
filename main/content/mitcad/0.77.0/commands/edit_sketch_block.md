{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "edit_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/edit_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/edit_sketch_block.json)

Sketch blocks

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/edit_sketch_block.json)

## Native command JSON Schema

Edit Block: opens a block for an edit, in place at an instance (sketch and instance: its geometry free with the block's constraints and dimensions) or, without them, in a sketch made for the edit (its base point at the origin). What the sketch editing commands make there joins the block; finish\_sketch\_block ends the edit. One block is open at a time. Result: sketch, instance. Its reference: model\_reference \{"command": "edit\_sketch\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` block ` | ` string ` | Yes | The block, by its name or its number |  |
| ` cmd ` | ` "edit_sketch_block" ` | Yes |  |  |
| ` instance ` | ` string ` | No | The instance (k\<n\>) | pattern: ` "^k[0-9]+$" ` |
| ` sketch ` | ` string ` | No | The sketch of the instance to edit it at | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "block": "Slot",
    "cmd": "edit_sketch_block",
    "instance": "k6",
    "sketch": "F1"
  },
  {
    "block": "Slot",
    "cmd": "edit_sketch_block"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edit Block: opens a block for an edit, in place at an instance (sketch and instance: its geometry free with the block's constraints and dimensions) or, without them, in a sketch made for the edit (its base point at the origin). What the sketch editing commands make there joins the block; finish_sketch_block ends the edit. One block is open at a time. Result: sketch, instance. Its reference: model_reference {\"command\": \"edit_sketch_block\"}.",
  "examples": [
    {
      "block": "Slot",
      "cmd": "edit_sketch_block",
      "instance": "k6",
      "sketch": "F1"
    },
    {
      "block": "Slot",
      "cmd": "edit_sketch_block"
    }
  ],
  "properties": {
    "block": {
      "description": "The block, by its name or its number",
      "type": "string"
    },
    "cmd": {
      "const": "edit_sketch_block"
    },
    "instance": {
      "description": "The instance (k<n>)",
      "pattern": "^k[0-9]+$",
      "type": "string"
    },
    "sketch": {
      "description": "The sketch of the instance to edit it at",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "block"
  ],
  "title": "edit_sketch_block",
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
| `edit_sketch_block` | `block`, `sketch` and `instance` (in place) | Edit Block: opens it; result with the `sketch` it is open in and the `instance` |
