{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_delete_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_delete_layers.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_delete_layers.json)

2D drafting \> Layer delete, merge and states \> \`drafting\_delete\_layers\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_delete_layers.json)

## Native command JSON Schema

Deletes layers of a drawing's 2D drafting (mitcad#5224) in one undo step. Layers without entities go at once; layers with entities (in any space or block) only with entities: move (to the layer to, layer 0 when left out) or erase, else refused saying how many entities they have. Layer 0, Defpoints, the current layer and a layer an external reference brings are refused. Saved layer states, viewports, Unisolate and Layer Previous forget a deleted layer. Result: drawing, layers (the names deleted), entities (how many moved or erased), message. Its reference: model\_reference \{"command": "drafting\_delete\_layers"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_delete_layers" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` layers ` | ` array ` of (` string `) | Yes | The layers, by name or handle | minItems: ` 1 ` |
| ` entities ` | ` string ` | No | What becomes of their entities: moved to the layer to, or erased with the layers | enum: ` ["move", "erase"] ` |
| ` to ` | ` string ` | No | With entities move: the layer they move to, by name or handle; left out, layer 0 |  |


### Structure: ` layers `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_delete_layers",
    "drawing": "D1",
    "entities": "move",
    "layers": [
      "Old"
    ],
    "to": "Walls"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes layers of a drawing's 2D drafting (mitcad#5224) in one undo step. Layers without entities go at once; layers with entities (in any space or block) only with entities: move (to the layer to, layer 0 when left out) or erase, else refused saying how many entities they have. Layer 0, Defpoints, the current layer and a layer an external reference brings are refused. Saved layer states, viewports, Unisolate and Layer Previous forget a deleted layer. Result: drawing, layers (the names deleted), entities (how many moved or erased), message. Its reference: model_reference {\"command\": \"drafting_delete_layers\"}.",
  "examples": [
    {
      "cmd": "drafting_delete_layers",
      "drawing": "D1",
      "entities": "move",
      "layers": [
        "Old"
      ],
      "to": "Walls"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_delete_layers"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "entities": {
      "description": "What becomes of their entities: moved to the layer to, or erased with the layers",
      "enum": [
        "move",
        "erase"
      ],
      "type": "string"
    },
    "layers": {
      "description": "The layers, by name or handle",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "to": {
      "description": "With entities move: the layer they move to, by name or handle; left out, layer 0",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "layers"
  ],
  "title": "drafting_delete_layers",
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

#### `drafting_delete_layers`

```json
{"cmd": "drafting_delete_layers", "drawing": "D1", "layers": ["Old"],
 "entities": "move", "to": "Walls"}
```

Deletes `layers`. Layers without entities go at once; layers with
entities (in any space or block) only with `entities`: `move` (to the
layer `to`, layer `0` when left out) or `erase` (erased with them), else
refused in words with their number (`The layer has 2 entities: move them
to another layer or erase them with it.`). Refused too, nothing changed:
layer `0`, `Defpoints`, the current layer, a layer an external reference
brings (`site|Walls`), `to` among the layers deleted. The model space
viewports' frozen layers, Unisolate, Layer Previous and the saved layer
states forget a deleted layer. Answer: `drawing`, `layers` (the names
deleted), `entities` (how many moved or erased), `message` (in words:
`Deleted layer “Old” and moved 2 entities to layer “Walls”.`). Undo
label `Delete layer Old of Drawing1`.
