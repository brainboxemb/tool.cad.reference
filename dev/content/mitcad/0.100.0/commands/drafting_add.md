{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_add",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_add.json)

2D drafting \> Model space and paper spaces \> \`drafting\_add\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_add.json)

## Native command JSON Schema

Adds 2D drafting entities to a drawing's model space, or with sheet to that sheet's paper space, in one undo step. Each entity is written as the design file keeps it: type (LINE, CIRCLE, ARC, LWPOLYLINE, TEXT, HATCH and the others of the drafting\_query result) with its fields, its layer by name or handle (the current layer when left out); its handle is given. Result: drawing, handles. Its reference: model\_reference \{"command": "drafting\_add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_add" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` entities ` | ` array ` of (` object `) | Yes | The entities, without handles | minItems: ` 1 ` |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the drawing's model space | minimum: ` 0 ` |


### Structure: ` entities `

- ` Array item ` — ` object `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_add",
    "drawing": "D1",
    "entities": [
      {
        "end": [
          100,
          0
        ],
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
  "description": "Adds 2D drafting entities to a drawing's model space, or with sheet to that sheet's paper space, in one undo step. Each entity is written as the design file keeps it: type (LINE, CIRCLE, ARC, LWPOLYLINE, TEXT, HATCH and the others of the drafting_query result) with its fields, its layer by name or handle (the current layer when left out); its handle is given. Result: drawing, handles. Its reference: model_reference {\"command\": \"drafting_add\"}.",
  "examples": [
    {
      "cmd": "drafting_add",
      "drawing": "D1",
      "entities": [
        {
          "end": [
            100,
            0
          ],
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
      "const": "drafting_add"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "entities": {
      "description": "The entities, without handles",
      "items": {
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
  "title": "drafting_add",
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

#### `drafting_add`

```json
{"cmd": "drafting_add", "drawing": "D1",
 "entities": [{"type": "LINE", "start": [0, 0], "end": [100, 0]},
              {"type": "CIRCLE", "layer": "0", "center": [50, 20], "radius": 10}]}
```

- `drawing`: by id or name. `sheet` (from 0): that sheet's paper space;
  left out, the model space.
- `entities`: each as the design file keeps it, without `handle`;
  `layer` by name or handle (left out: the current layer); `linetype`
  one of the tables'.
- One undo step, `Add 2 entities to the model space of Drawing1`.
- Answer: `drawing`, `handles` (in the order given).
