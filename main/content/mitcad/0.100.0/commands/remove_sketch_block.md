{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "remove_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/remove_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/remove_sketch_block.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/remove_sketch_block.json)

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
| `remove_sketch_block` | `block` | refused in words while it has instances in sketches or blocks |

### Sketch commands > Sketch blocks

A sketch block is sketch geometry saved as a named block of the design;
instances of it go into any sketch of the design, each a rigid copy
placed and turned by the sketch's constraints and dimensions, and an
edit of the block remakes every instance. The commands (`add_sketch_block`,
`rename_sketch_block`, `remove_sketch_block`, `edit_sketch_block`,
`finish_sketch_block`, `sketch.insert_block`, `sketch.explode_block`) and
the `sketch_blocks` query: their rows above and in [Sketch
queries](#sketch-queries); each command is one undo step.

## Optimize Design: unused resources

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.
