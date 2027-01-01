{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_delete_constraints",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_delete_constraints.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_delete_constraints.json)

2D drafting \> Drafting constraints \> \`drafting\_delete\_constraints\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_delete_constraints.json)

## Native command JSON Schema

Deletes constraints of a drawing's 2D drafting (mitcad#4753), one undo step: those named, and every constraint on the entities given; the entities stay. Result: drawing, removed (how many). Its reference: model\_reference \{"command": "drafting\_delete\_constraints"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_delete_constraints" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` constraints ` | ` array ` of (` string `) | No | Constraints, by handle or name |  |
| ` entities ` | ` array ` of (` string `) | No | Entities whose every constraint goes, by handle |  |
| ` sheet ` | ` integer ` | No | A sheet (from 0): its paper space; left out, the model space | minimum: ` 0 ` |


### Structure: ` constraints `

- ` Array item ` — ` string `

### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "drafting_delete_constraints",
    "drawing": "D1",
    "entities": [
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
  "description": "Deletes constraints of a drawing's 2D drafting (mitcad#4753), one undo step: those named, and every constraint on the entities given; the entities stay. Result: drawing, removed (how many). Its reference: model_reference {\"command\": \"drafting_delete_constraints\"}.",
  "examples": [
    {
      "cmd": "drafting_delete_constraints",
      "drawing": "D1",
      "entities": [
        "2A"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "drafting_delete_constraints"
    },
    "constraints": {
      "description": "Constraints, by handle or name",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "entities": {
      "description": "Entities whose every constraint goes, by handle",
      "items": {
        "type": "string"
      },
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
    "drawing"
  ],
  "title": "drafting_delete_constraints",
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

#### `drafting_delete_constraints`

```json
{"cmd": "drafting_delete_constraints", "drawing": "D1", "entities": ["2A"]}
```

- `constraints` by handle or name, and every constraint on the
  `entities`; the entities stay. Answer: `removed` (how many).
