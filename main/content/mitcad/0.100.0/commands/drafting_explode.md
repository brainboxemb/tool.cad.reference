{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_explode",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_explode.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_explode.json)

2D drafting \> Blocks \> \`drafting\_explode\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_explode.json)

## Native command JSON Schema

Explodes 2D drafting block references (mitcad#4747) into their blocks' entities, placed where the references show them, every copy of an array, keeping the look: an entity on layer 0 goes onto the reference's layer and by-block properties become the reference's; attribute values become texts. One undo step. Result: drawing, handles (the new entities). Its reference: model\_reference \{"command": "drafting\_explode"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_explode" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The block references | minItems: ` 1 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `: An entity's handle, hexadecimal

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_explode",
    "drawing": "D1",
    "handles": [
      "2C"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Explodes 2D drafting block references (mitcad#4747) into their blocks' entities, placed where the references show them, every copy of an array, keeping the look: an entity on layer 0 goes onto the reference's layer and by-block properties become the reference's; attribute values become texts. One undo step. Result: drawing, handles (the new entities). Its reference: model_reference {\"command\": \"drafting_explode\"}.",
  "examples": [
    {
      "cmd": "drafting_explode",
      "drawing": "D1",
      "handles": [
        "2C"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_explode"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "The block references",
      "items": {
        "description": "An entity's handle, hexadecimal",
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handles"
  ],
  "title": "drafting_explode",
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

#### `drafting_explode`

```json
{"cmd": "drafting_explode", "drawing": "D1", "handles": ["2C"]}
```

- Block references become their blocks' entities, placed where they
  show them, every copy of an array (at most 10 000 copies), in the
  reference's place in the draw order with new handles, keeping the look: an entity on layer
  `0` goes onto the reference's layer, by-block properties become the
  reference's. The attributes' visible values and constant attribute
  definitions become texts; the other attribute definitions are left
  out. A nested reference stays a reference (explode it again).
- Refused for an entity that is no block reference, a reference on a
  locked layer, or one scaled unequally whose block has shapes it
  cannot keep. One undo step. Answer: `drawing`, `handles` (the new
  entities).
