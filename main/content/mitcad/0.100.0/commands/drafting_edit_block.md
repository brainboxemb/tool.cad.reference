{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_edit_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_edit_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_edit_block.json)

2D drafting \> Blocks \> \`drafting\_edit\_block\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_edit_block.json)

## Native command JSON Schema

Opens a 2D drafting block for editing in place (mitcad#4747): its entities are copied into the space where a reference shows them (reference), or at the block's own coordinates (block), to edit with every drafting command; the reference is hidden and the rest of the space faded until drafting\_close\_block. One block at a time. One undo step. Result: drawing, editing. Its reference: model\_reference \{"command": "drafting\_edit\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_edit_block" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` block ` | ` string ` | No | The block, by name or handle, instead of a reference |  |
| ` reference ` | ` string ` | No | An entity's handle, hexadecimal |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_edit_block",
    "drawing": "D1",
    "reference": "2C"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Opens a 2D drafting block for editing in place (mitcad#4747): its entities are copied into the space where a reference shows them (reference), or at the block's own coordinates (block), to edit with every drafting command; the reference is hidden and the rest of the space faded until drafting_close_block. One block at a time. One undo step. Result: drawing, editing. Its reference: model_reference {\"command\": \"drafting_edit_block\"}.",
  "examples": [
    {
      "cmd": "drafting_edit_block",
      "drawing": "D1",
      "reference": "2C"
    }
  ],
  "properties": {
    "block": {
      "description": "The block, by name or handle, instead of a reference",
      "type": "string"
    },
    "cmd": {
      "const": "drafting_edit_block"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "reference": {
      "description": "An entity's handle, hexadecimal",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_edit_block",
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

#### `drafting_edit_block`

```json
{"cmd": "drafting_edit_block", "drawing": "D1", "reference": "2C"}
```

- `reference`: a block reference of the space, its block opened where
  it shows it; or `block` (by name or handle), opened at the block's own
  coordinates. Refused while another block is being edited.
- One undo step, `Edit the block Door in place`. Answer: `drawing`,
  `editing` (`block`, `paper`, `reference`, `placement` as `[a, b, c, d,
  e, f]` (x' = a x + c y + e, y' = b x + d y + f), `working`: the
  copies' handles, `first_new`: entities from this handle on drawn since
  belong to the block).
