{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_current_layer",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_current_layer.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_current_layer.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_current\_layer\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_current_layer.json)

## Native command JSON Schema

Makes a layer of a drawing's 2D drafting current (mitcad#4743), the layer new entities are drawn on, in one undo step: a layer by name or handle, or the layer of an entity (of sheet's paper space, else the model space). A frozen layer is refused. Result: drawing, layer. Its reference: model\_reference \{"command": "drafting\_current\_layer"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_current_layer" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` entity ` | ` string ` | No | An entity's handle (hexadecimal digits) |  |
| ` layer ` | ` string ` | No | A layer, by name (any case) or handle |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entities of its paper space; left out, of the drawing's model space | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_current_layer",
    "drawing": "D1",
    "layer": "Walls"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes a layer of a drawing's 2D drafting current (mitcad#4743), the layer new entities are drawn on, in one undo step: a layer by name or handle, or the layer of an entity (of sheet's paper space, else the model space). A frozen layer is refused. Result: drawing, layer. Its reference: model_reference {\"command\": \"drafting_current_layer\"}.",
  "examples": [
    {
      "cmd": "drafting_current_layer",
      "drawing": "D1",
      "layer": "Walls"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_current_layer"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "entity": {
      "description": "An entity's handle (hexadecimal digits)",
      "type": "string"
    },
    "layer": {
      "description": "A layer, by name (any case) or handle",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet (from 0): the entities of its paper space; left out, of the drawing's model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_current_layer",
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

#### `drafting_current_layer`

```json
{"cmd": "drafting_current_layer", "drawing": "D1", "layer": "Walls"}
{"cmd": "drafting_current_layer", "drawing": "D1", "entity": "2A", "sheet": 0}
```

- The layer by name or handle, or an entity's layer (Make Layer of
  Selection Current; of `sheet`'s paper space, else the model space).
  Refused for a frozen layer. Answer: `drawing`, `layer`.
