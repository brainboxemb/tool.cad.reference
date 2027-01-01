{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_merge_layers",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_merge_layers.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_merge_layers.json)

2D drafting \> Layer delete, merge and states \> \`drafting\_merge\_layers\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_merge_layers.json)

## Native command JSON Schema

Merges layers of a drawing's 2D drafting into another (mitcad#5224) in one undo step: their entities of every space and block move to into and the layers are deleted; a merged current layer makes into current. Layer 0, Defpoints, a layer an external reference brings and into itself are refused. Result: drawing, layers (the names merged), into, entities, current (into became current), message. Its reference: model\_reference \{"command": "drafting\_merge\_layers"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_merge_layers" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` into ` | ` string ` | Yes | The layer their entities move to, by name or handle |  |
| ` layers ` | ` array ` of (` string `) | Yes | The layers merged away, by name or handle | minItems: ` 1 ` |


### Structure: ` layers `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_merge_layers",
    "drawing": "D1",
    "into": "Walls",
    "layers": [
      "Walls-old",
      "Walls-new"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Merges layers of a drawing's 2D drafting into another (mitcad#5224) in one undo step: their entities of every space and block move to into and the layers are deleted; a merged current layer makes into current. Layer 0, Defpoints, a layer an external reference brings and into itself are refused. Result: drawing, layers (the names merged), into, entities, current (into became current), message. Its reference: model_reference {\"command\": \"drafting_merge_layers\"}.",
  "examples": [
    {
      "cmd": "drafting_merge_layers",
      "drawing": "D1",
      "into": "Walls",
      "layers": [
        "Walls-old",
        "Walls-new"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_merge_layers"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "into": {
      "description": "The layer their entities move to, by name or handle",
      "type": "string"
    },
    "layers": {
      "description": "The layers merged away, by name or handle",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "layers",
    "into"
  ],
  "title": "drafting_merge_layers",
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

#### `drafting_merge_layers`

```json
{"cmd": "drafting_merge_layers", "drawing": "D1",
 "layers": ["Walls-old", "Walls-new"], "into": "Walls"}
```

Moves the entities of `layers` (in every space and block) to the layer
`into` and deletes `layers`, as a delete above forgets them; a merged
current layer makes `into` current (refused when `into` is frozen).
Refused: layer `0`, `Defpoints`, a reference's layer, `into` among
`layers`. Answer: `drawing`, `layers`, `into`, `entities`, `current`
(`into` became current), `message`. Undo label `Merge layers into Walls
of Drawing1`.
