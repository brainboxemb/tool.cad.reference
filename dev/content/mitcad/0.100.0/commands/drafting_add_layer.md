{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_add_layer",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_add_layer.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_add_layer.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_add\_layer\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_add_layer.json)

## Native command JSON Schema

Adds a layer to a drawing's 2D drafting (mitcad#4743), white, continuous, the default line weight, on, thawed, unlocked, plotted, in one undo step. A name is refused when empty, longer than 255 letters, with one of \< \> / \\ " : ; ? \* \| , = \` or another layer's (without case). Result: drawing, layer (its handle), name. Its reference: model\_reference \{"command": "drafting\_add\_layer"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_add_layer" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` current ` | ` boolean ` | No | Make it the current layer |  |
| ` name ` | ` string ` | No | Its name; left out, the next free LayerN |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_add_layer",
    "current": true,
    "drawing": "D1",
    "name": "Walls"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a layer to a drawing's 2D drafting (mitcad#4743), white, continuous, the default line weight, on, thawed, unlocked, plotted, in one undo step. A name is refused when empty, longer than 255 letters, with one of < > / \\ \" : ; ? * | , = ` or another layer's (without case). Result: drawing, layer (its handle), name. Its reference: model_reference {\"command\": \"drafting_add_layer\"}.",
  "examples": [
    {
      "cmd": "drafting_add_layer",
      "current": true,
      "drawing": "D1",
      "name": "Walls"
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_add_layer"
    },
    "current": {
      "description": "Make it the current layer",
      "type": "boolean"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "name": {
      "description": "Its name; left out, the next free LayerN",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_add_layer",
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

#### `drafting_add_layer`

```json
{"cmd": "drafting_add_layer", "drawing": "D1", "name": "Walls", "current": true}
```

- `name` left out: the next free `LayerN`. `current`: make it current.
- One undo step, `Add layer Walls to Drawing1`. Answer: `drawing`,
  `layer` (its handle), `name`.
