{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_isolate_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_isolate_layers.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_isolate_layers.json)

2D drafting \> Layers, line types and the Properties palette \> \`drafting\_isolate\_layers\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_isolate_layers.json)

## Native command JSON Schema

Isolates layers of a drawing's 2D drafting (mitcad#4743) in one undo step: the layers given and those of the entities given on and thawed, every other layer off; the current layer becomes the first of them unless it is one. The states before the first isolation are kept for drafting\_unisolate\_layers. Result: drawing, layers (their handles). Its reference: model\_reference \{"command": "drafting\_isolate\_layers"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_isolate_layers" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | No | And the layers of these entities |  |
| ` layers ` | ` array ` of (` string `) | No | Layers to keep on, by name or handle |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): the entities of its paper space; left out, of the drawing's model space | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `

### Structure: ` layers `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_isolate_layers",
    "drawing": "D1",
    "layers": [
      "Walls"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Isolates layers of a drawing's 2D drafting (mitcad#4743) in one undo step: the layers given and those of the entities given on and thawed, every other layer off; the current layer becomes the first of them unless it is one. The states before the first isolation are kept for drafting_unisolate_layers. Result: drawing, layers (their handles). Its reference: model_reference {\"command\": \"drafting_isolate_layers\"}.",
  "examples": [
    {
      "cmd": "drafting_isolate_layers",
      "drawing": "D1",
      "layers": [
        "Walls"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_isolate_layers"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "And the layers of these entities",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "layers": {
      "description": "Layers to keep on, by name or handle",
      "items": {
        "type": "string"
      },
      "type": "array"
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
  "title": "drafting_isolate_layers",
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

#### `drafting_isolate_layers`

```json
{"cmd": "drafting_isolate_layers", "drawing": "D1", "layers": ["Walls"], "handles": ["2A"]}
```

- The layers given and those of the entities given are turned on and
  thawed, every other layer off; the current layer becomes the first of
  them unless it is one. A second isolation keeps the first one's states.
  Answer: `drawing`, `layers` (handles).
