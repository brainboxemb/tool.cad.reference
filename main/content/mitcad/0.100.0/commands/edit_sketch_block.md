{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_sketch_block.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_sketch_block.json)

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
| `edit_sketch_block` | `block`, `sketch` and `instance` (in place) | Edit Block: opens it; result with the `sketch` it is open in and the `instance` |

### Sketch commands > Sketch blocks

A sketch block is sketch geometry saved as a named block of the design;
instances of it go into any sketch of the design, each a rigid copy
placed and turned by the sketch's constraints and dimensions, and an
edit of the block remakes every instance. The commands (`add_sketch_block`,
`rename_sketch_block`, `remove_sketch_block`, `edit_sketch_block`,
`finish_sketch_block`, `sketch.insert_block`, `sketch.explode_block`) and
the `sketch_blocks` query: their rows above and in [Sketch
queries](#sketch-queries); each command is one undo step.

- **Edit Block** (`edit_sketch_block`) opens the block: in place
  (`sketch` and `instance`), its geometry free, the block's constraints
  and dimensions in the sketch (a turned instance has the block's
  horizontals and verticals parallel and perpendicular to its direction
  line; its horizontal and vertical alignments and distances are left
  out, said in a warning), or, without them, in a sketch made for the
  edit ("Block Slot", on XY, the base point at the origin). Everything
  drawn while it is open joins the block (its numbers are never below the
  open instance's `since`, also after the sketch's newest curve or text was
  deleted meanwhile); `finish_sketch_block` takes the
  open geometry, with the constraints and dimensions between it, as the
  block (instances of other blocks among it nest), and every instance
  follows (a text among it is refused: "a text cannot go into a block:
  delete it, or finish the block without it"; so is an airfoil drawn while
  the block is open: "an airfoil cannot go into a block: delete it, or make
  it ordinary geometry first (Convert to Unlinked Sketch Geometry)", which
  is `sketch.convert_projected` with one of its curves; the block stays
  open, and an airfoil that the sketch had before stays the sketch's);
  `cancel` leaves the block as it was. A sketch made for the edit goes when
  it ends. One block is open at a time.
