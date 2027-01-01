{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.move_node",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.move_node.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.move_node.json)

Flex items \> Flex commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.move_node.json)

## Native command JSON Schema

Moves a node: a free node to the point, an attached one to the point of its face, edge or point nearest to it (it stays attached). Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model\_reference \{"section": "Flex items"\}. Its reference: model\_reference \{"command": "flex.move\_node"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Where it goes, \[x, y, z\] in mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "flex.move_node" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` node ` | ` string ` | Yes | The node (n\<k\>) | minLength: ` 1 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      30,
      15,
      20
    ],
    "cmd": "flex.move_node",
    "flex": "F7",
    "node": "n2"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves a node: a free node to the point, an attached one to the point of its face, edge or point nearest to it (it stays attached). Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model_reference {\"section\": \"Flex items\"}. Its reference: model_reference {\"command\": \"flex.move_node\"}.",
  "examples": [
    {
      "at": [
        30,
        15,
        20
      ],
      "cmd": "flex.move_node",
      "flex": "F7",
      "node": "n2"
    }
  ],
  "properties": {
    "at": {
      "description": "Where it goes, [x, y, z] in mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "flex.move_node"
    },
    "flex": {
      "description": "The Flex item (the feature's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "node": {
      "description": "The node (n<k>)",
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "flex",
    "node",
    "at"
  ],
  "title": "flex.move_node",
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

Flex items > Flex commands and queries

| Command | Fields | Result |
|---|---|---|
| `flex.move_node` | `flex`, `node`, `at` [x, y, z] | the node put there: a free node at the point, an attached one at the point of its face, edge or point nearest to it (its attachment stays) |

### Flex items > Flex commands and queries

The `flex.*` node and item commands change one thing each, as one undo
step (`Edit Flex1`), and answer with the item as the change leaves it:
`flex` (its uid), `node` (the node made or changed: given by
`flex.add_node`, `flex.move_node`, `flex.attach_node` and
`flex.set_twist`), `nodes` (the ids in order), `length` and `warnings`.
