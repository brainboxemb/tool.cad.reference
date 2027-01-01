{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.set_twist",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.set_twist.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.set_twist.json)

Flex items \> Flex commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.set_twist.json)

## Native command JSON Schema

Sets a node's twist: radians the section is turned about the route there, right hand about the route's direction (a half turn of a flat cable is pi). Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model\_reference \{"section": "Flex items"\}. Its reference: model\_reference \{"command": "flex.set\_twist"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.set_twist" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` node ` | ` string ` | Yes | The node (n\<k\>) | minLength: ` 1 ` |
| ` twist ` | ` number ` | Yes | The twist, radians |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.set_twist",
    "flex": "F7",
    "node": "n2",
    "twist": 1.5
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets a node's twist: radians the section is turned about the route there, right hand about the route's direction (a half turn of a flat cable is pi). Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model_reference {\"section\": \"Flex items\"}. Its reference: model_reference {\"command\": \"flex.set_twist\"}.",
  "examples": [
    {
      "cmd": "flex.set_twist",
      "flex": "F7",
      "node": "n2",
      "twist": 1.5
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.set_twist"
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
    },
    "twist": {
      "description": "The twist, radians",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "flex",
    "node",
    "twist"
  ],
  "title": "flex.set_twist",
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
| `flex.set_twist` | `flex`, `node`, `twist` (radians, a finite number) | |

### Flex items > Flex commands and queries

The `flex.*` node and item commands change one thing each, as one undo
step (`Edit Flex1`), and answer with the item as the change leaves it:
`flex` (its uid), `node` (the node made or changed: given by
`flex.add_node`, `flex.move_node`, `flex.attach_node` and
`flex.set_twist`), `nodes` (the ids in order), `length` and `warnings`.
