{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_scale_list",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/drafting_scale_list.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/drafting_scale_list.json)

2D drafting \> Annotation scaling \> \`drafting\_scale\_list\`

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/drafting_scale_list.json)

## Native command JSON Schema

Edits a drawing's scale list (mitcad#4901) in one undo step: the standard list of its measurement back first (reset), then scales added (typed 1:25 or 3/8" = 1'-0") and taken out by name. The current annotation scale is not taken out; objects keep their representations. Result: drawing, scales, current, own\_list. Its reference: model\_reference \{"command": "drafting\_scale\_list"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "drafting_scale_list" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing, by id (D1) or name |  |
| ` add ` | ` array ` of (` string `) | No |  |  |
| ` remove ` | ` array ` of (` string `) | No |  |  |
| ` reset ` | ` boolean ` | No | The standard list of the drawing's measurement back first |  |


### Structure: ` add `

- ` Array item ` — ` string `

### Structure: ` remove `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "add": [
      "1:25"
    ],
    "cmd": "drafting_scale_list",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Edits a drawing's scale list (mitcad#4901) in one undo step: the standard list of its measurement back first (reset), then scales added (typed 1:25 or 3/8\" = 1'-0\") and taken out by name. The current annotation scale is not taken out; objects keep their representations. Result: drawing, scales, current, own_list. Its reference: model_reference {\"command\": \"drafting_scale_list\"}.",
  "examples": [
    {
      "add": [
        "1:25"
      ],
      "cmd": "drafting_scale_list",
      "drawing": "D1"
    }
  ],
  "properties": {
    "add": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cmd": {
      "const": "drafting_scale_list"
    },
    "drawing": {
      "description": "The drawing, by id (D1) or name",
      "type": "string"
    },
    "remove": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reset": {
      "description": "The standard list of the drawing's measurement back first",
      "type": "boolean"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "drafting_scale_list",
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

#### `drafting_scale_list`

```json
{"cmd": "drafting_scale_list", "drawing": "D1", "add": ["1:25"], "remove": ["1:20"]}
```

- `reset`: the standard list of the drawing's measurement back first (a
  file's scale of the same name keeps its `SCALE` object; the others'
  go); `add`: scales typed `1:25` or `3/8" = 1'-0"`, refused for a name
  the list has; `remove`: scales by name, refused for the current scale
  and the last one. Objects keep their representations of a scale
  taken out. One undo step. Answer as `drafting_annotation_scale`.
