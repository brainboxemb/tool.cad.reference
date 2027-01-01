{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_modify",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_modify.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_modify.json)

2D drafting \> Model space and paper spaces \> \`drafting\_modify\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_modify.json)

## Native command JSON Schema

Replaces entities of a drawing's model space, or with sheet of that sheet's paper space, in one undo step: each whole, named by its handle, its layer kept when left out. Refused for a handle the space lacks. Result: drawing, handles. Its reference: model\_reference \{"command": "drafting\_modify"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_modify" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` entities ` | ` array ` of (` object `) | Yes | The entities, each with its handle | minItems: ` 1 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the drawing's model space | minimum: ` 0 ` |


### Structure: ` entities `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_modify",
    "drawing": "D1",
    "entities": [
      {
        "end": [
          50,
          0
        ],
        "handle": "2A",
        "start": [
          0,
          0
        ],
        "type": "LINE"
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replaces entities of a drawing's model space, or with sheet of that sheet's paper space, in one undo step: each whole, named by its handle, its layer kept when left out. Refused for a handle the space lacks. Result: drawing, handles. Its reference: model_reference {\"command\": \"drafting_modify\"}.",
  "examples": [
    {
      "cmd": "drafting_modify",
      "drawing": "D1",
      "entities": [
        {
          "end": [
            50,
            0
          ],
          "handle": "2A",
          "start": [
            0,
            0
          ],
          "type": "LINE"
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_modify"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "entities": {
      "description": "The entities, each with its handle",
      "items": {
        "required": [
          "handle"
        ],
        "type": "object"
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
    "entities"
  ],
  "title": "drafting_modify",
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

#### `drafting_modify`

```json
{"cmd": "drafting_modify", "drawing": "D1",
 "entities": [{"handle": "2A", "type": "LINE", "start": [0, 0], "end": [50, 0]}]}
```

- Each entity replaces the one with its `handle` whole (its layer kept
  when left out), in its place in the draw order. One undo step; refused,
  with nothing changed, for a handle the space lacks.
- Answer: `drawing`, `handles`.
