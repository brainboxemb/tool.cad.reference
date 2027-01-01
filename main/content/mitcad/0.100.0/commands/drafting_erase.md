{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_erase",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_erase.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_erase.json)

2D drafting \> Model space and paper spaces \> \`drafting\_erase\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_erase.json)

## Native command JSON Schema

Erases entities of a drawing's model space, or with sheet of that sheet's paper space, by their handles, in one undo step. Refused for a handle the space lacks. Result: drawing, erased. Its reference: model\_reference \{"command": "drafting\_erase"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_erase" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` handles ` | ` array ` of (` string `) | Yes | The entities' handles (hexadecimal digits) | minItems: ` 1 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the drawing's model space | minimum: ` 0 ` |


### Structure: ` handles `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_erase",
    "drawing": "D1",
    "handles": [
      "2A"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Erases entities of a drawing's model space, or with sheet of that sheet's paper space, by their handles, in one undo step. Refused for a handle the space lacks. Result: drawing, erased. Its reference: model_reference {\"command\": \"drafting_erase\"}.",
  "examples": [
    {
      "cmd": "drafting_erase",
      "drawing": "D1",
      "handles": [
        "2A"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_erase"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "handles": {
      "description": "The entities' handles (hexadecimal digits)",
      "items": {
        "type": "string"
      },
      "minItems": 1,
      "type": "array"
    },
    "sheet": {
      "description": "A sheet (from 0): its paper space; left out, the drawing's model space",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "handles"
  ],
  "title": "drafting_erase",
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

#### `drafting_erase`

```json
{"cmd": "drafting_erase", "drawing": "D1", "sheet": 0, "handles": ["2A", "2B"]}
```

- One undo step; refused, with nothing erased, for a handle the space
  lacks. Answer: `drawing`, `erased`.
