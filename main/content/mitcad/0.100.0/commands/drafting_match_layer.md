{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_match_layer",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_match_layer.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_match_layer.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_match\_layer\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_match_layer.json)

## Native command JSON Schema

Layer Match (mitcad#4743): moves entities of a drawing's model space, or with sheet of that sheet's paper space, onto a layer given by name or handle, or onto another entity's layer, in one undo step. Entities on a locked layer are refused. Result: drawing, layer, handles. Its reference: model\_reference \{"command": "drafting\_match\_layer"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_match_layer" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | Entities' handles (hexadecimal digits) | minItems: ` 1 ` |
| ` entity ` | ` string ` | No | An entity's handle (hexadecimal digits) |  |
| ` layer ` | ` string ` | No | A layer, by name (any case) or handle |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entities of its paper space; left out, of the drawing's model space | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_match_layer",
    "drawing": "D1",
    "handles": [
      "2A"
    ],
    "layer": "Walls"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Layer Match (mitcad#4743): moves entities of a drawing's model space, or with sheet of that sheet's paper space, onto a layer given by name or handle, or onto another entity's layer, in one undo step. Entities on a locked layer are refused. Result: drawing, layer, handles. Its reference: model_reference {\"command\": \"drafting_match_layer\"}.",
  "examples": [
    {
      "cmd": "drafting_match_layer",
      "drawing": "D1",
      "handles": [
        "2A"
      ],
      "layer": "Walls"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_match_layer"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "entity": {
      "description": "An entity's handle (hexadecimal digits)",
      "type": "string"
    },
    "handles": {
      "description": "Entities' handles (hexadecimal digits)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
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
    "drawing",
    "handles"
  ],
  "title": "drafting_match_layer",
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

#### `drafting_match_layer`

```json
{"cmd": "drafting_match_layer", "drawing": "D1", "handles": ["2B", "2C"], "entity": "2A"}
```

- Layer Match: the entities onto a `layer` (by name or handle) or onto
  another `entity`'s layer, of `sheet`'s paper space or the model space.
  Answer: `drawing`, `layer`, `handles`.
