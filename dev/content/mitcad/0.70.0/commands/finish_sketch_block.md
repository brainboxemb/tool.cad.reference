{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.70.0",
  "title": "finish_sketch_block",
  "type": "reference",
  "url": "/mitcad/0.70.0/commands/finish_sketch_block.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.70.0/commands/finish_sketch_block.json)

Sketch blocks

[Schema-only JSON](../../../../mitcad/0.70.0/schemas/finish_sketch_block.json)

## Native command JSON Schema

Finish Block: the open block's geometry becomes the block and every instance follows (constraints on removed geometry are reported in warnings), or with cancel the block stays as it was. A sketch made for the edit goes. Its reference: model\_reference \{"command": "finish\_sketch\_block"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "finish_sketch_block" ` | Yes |  |  |
| ` cancel ` | ` boolean ` | No | Leave the block as it was | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "finish_sketch_block"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Finish Block: the open block's geometry becomes the block and every instance follows (constraints on removed geometry are reported in warnings), or with cancel the block stays as it was. A sketch made for the edit goes. Its reference: model_reference {\"command\": \"finish_sketch_block\"}.",
  "examples": [
    {
      "cmd": "finish_sketch_block"
    }
  ],
  "properties": {
    "cancel": {
      "default": false,
      "description": "Leave the block as it was",
      "type": "boolean"
    },
    "cmd": {
      "const": "finish_sketch_block"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "finish_sketch_block",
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
| `finish_sketch_block` | `cancel` (default false) | Finish Block: the open block taken (every instance follows; `warnings` count lost constraints) or left as it was |

## Sketch blocks

- **Edit Block** opens the block: in place (`sketch` and `instance`), its
  geometry free, the block's constraints and dimensions in the sketch (a
  turned instance has the block's horizontals and verticals parallel and
  perpendicular to its direction line; its horizontal and vertical
  alignments and distances are left out, said in a warning), or, without
  them, in a sketch made for the edit ("Block Slot", on XY, the base point
  at the origin). Everything drawn while it is open joins the block;
  `finish_sketch_block` takes the open geometry, with the constraints and
  dimensions between it, as the block (instances of other blocks among it
  nest), and every instance follows; `cancel` leaves the block as it was.
  A sketch made for the edit goes when it ends. One block is open at a
  time.
