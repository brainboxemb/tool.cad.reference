{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.delete_node",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.delete_node.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.delete_node.json)

Flex items \> Flex commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.delete_node.json)

## Native command JSON Schema

Deletes a node; the route goes straight from the node before to the node after. Refused when two nodes would not be left. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model\_reference \{"section": "Flex items"\}. Its reference: model\_reference \{"command": "flex.delete\_node"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.delete_node" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` node ` | ` string ` | Yes | The node (n\<k\>) | minLength: ` 1 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.delete_node",
    "flex": "F7",
    "node": "n3"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a node; the route goes straight from the node before to the node after. Refused when two nodes would not be left. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model_reference {\"section\": \"Flex items\"}. Its reference: model_reference {\"command\": \"flex.delete_node\"}.",
  "examples": [
    {
      "cmd": "flex.delete_node",
      "flex": "F7",
      "node": "n3"
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.delete_node"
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
    "node"
  ],
  "title": "flex.delete_node",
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
| `flex.delete_node` | `flex`, `node` | the route goes straight from the node before to the node after; refused when two nodes would not be left (`the item needs at least two nodes; delete the item instead`); no `node` in the answer |
