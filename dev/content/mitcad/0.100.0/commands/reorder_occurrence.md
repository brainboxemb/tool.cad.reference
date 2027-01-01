{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "reorder_occurrence",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/reorder_occurrence.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/reorder_occurrence.json)

Folders and order of occurrences \> The order of sibling occurrences

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/reorder_occurrence.json)

## Native command JSON Schema

Moves an occurrence (with \`with\`, several of the same parent, in that order) to a place among the occurrences of its parent: the order the browser and the queries list them in, kept in the design. Nothing is recomputed; placements, joints and the timeline stay. Refused: an index past the end, a parent linked from another file. Result: index. Its reference: model\_reference \{"command": "reorder\_occurrence"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "reorder_occurrence" ` | Yes |  |  |
| ` index ` | ` integer ` | Yes | Its new place among its parent's occurrences, counted without those moved (0: first) | minimum: ` 0 ` |
| ` occurrence ` | ` string ` | Yes | The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4) |  |
| ` with ` | ` array ` of (` string `) | No | Other occurrences of the same parent that go after it, in this order | default: ` [] ` |


### Structure: ` with `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "reorder_occurrence",
    "index": 0,
    "occurrence": "Arm:2"
  },
  {
    "cmd": "reorder_occurrence",
    "index": 1,
    "occurrence": "O3",
    "with": [
      "O4"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves an occurrence (with `with`, several of the same parent, in that order) to a place among the occurrences of its parent: the order the browser and the queries list them in, kept in the design. Nothing is recomputed; placements, joints and the timeline stay. Refused: an index past the end, a parent linked from another file. Result: index. Its reference: model_reference {\"command\": \"reorder_occurrence\"}.",
  "examples": [
    {
      "cmd": "reorder_occurrence",
      "index": 0,
      "occurrence": "Arm:2"
    },
    {
      "cmd": "reorder_occurrence",
      "index": 1,
      "occurrence": "O3",
      "with": [
        "O4"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "reorder_occurrence"
    },
    "index": {
      "description": "Its new place among its parent's occurrences, counted without those moved (0: first)",
      "minimum": 0,
      "type": "integer"
    },
    "occurrence": {
      "description": "The occurrence: its uid (O3), name (Bracket:1) or path from the root (O1/O4)",
      "type": "string"
    },
    "with": {
      "default": [],
      "description": "Other occurrences of the same parent that go after it, in this order",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "occurrence",
    "index"
  ],
  "title": "reorder_occurrence",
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

Folders and order of occurrences > The order of sibling occurrences

| Command | Fields | Result |
|---|---|---|
| `reorder_occurrence` | `occurrence` (uid, name or path), `index` (its new place among the occurrences of its parent, counted without those moved; 0: first), `with` (other occurrences of the same parent that follow it, in this order; default none) | `index` (its place after the move); undo step `Reorder Arm:2` (several: `Reorder 3 Components`) unless the order does not change; nothing recomputed |
