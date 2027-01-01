{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "rename_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/rename_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/rename_sketch_block.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/rename_sketch_block.json)

## Native command JSON Schema

Renames a sketch block; a name another block has is refused. Its reference: model\_reference \{"command": "rename\_sketch\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` block ` | ` string ` | Yes | The block, by its name or its number |  |
| ` cmd ` | ` "rename_sketch_block" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | Its new name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "block": "Slot",
    "cmd": "rename_sketch_block",
    "name": "Long slot"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames a sketch block; a name another block has is refused. Its reference: model_reference {\"command\": \"rename_sketch_block\"}.",
  "examples": [
    {
      "block": "Slot",
      "cmd": "rename_sketch_block",
      "name": "Long slot"
    }
  ],
  "properties": {
    "block": {
      "description": "The block, by its name or its number",
      "type": "string"
    },
    "cmd": {
      "const": "rename_sketch_block"
    },
    "name": {
      "description": "Its new name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "block",
    "name"
  ],
  "title": "rename_sketch_block",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `rename_sketch_block` | `block` (a name or a number), `name` | a name another block has is refused |

### Sketch commands > Sketch blocks

A sketch block is sketch geometry saved as a named block of the design;
instances of it go into any sketch of the design, each a rigid copy
placed and turned by the sketch's constraints and dimensions, and an
edit of the block remakes every instance. The commands (`add_sketch_block`,
`rename_sketch_block`, `remove_sketch_block`, `edit_sketch_block`,
`finish_sketch_block`, `sketch.insert_block`, `sketch.explode_block`) and
the `sketch_blocks` query: their rows above and in [Sketch
queries](#sketch-queries); each command is one undo step.
