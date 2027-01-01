{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.attach_node",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.attach_node.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.attach_node.json)

Flex items \> Flex commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.attach_node.json)

## Native command JSON Schema

Attaches a node to a face, an edge, a point or a port instead, or makes it free in space where it is; give one of on, port and free. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model\_reference \{"section": "Flex items"\}. Its reference: model\_reference \{"command": "flex.attach\_node"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.attach_node" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` node ` | ` string ` | Yes | The node (n\<k\>) | minLength: ` 1 ` |
| ` at ` | ` array ` of (` number `) | No | Where on the new face or edge; left out: where the node is now, \[x, y, z\] in mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` free ` | ` boolean ` | No | true: the node is free in space where it is | default: ` false ` |
| ` on ` | ` object ` | No | What the node is attached to, a reference: a face (\{"body", "face"\}), an edge, a vertex, a sketch point, a construction point or the origin; with occurrence and context for geometry of another component |  |
| ` port ` | ` object ` | No | The cap face of a Pipe or another Flex item (\{"body", "face"\} with a face \<F\>:start or \<F\>:end; the end\_ports query lists them), at the first or the last node only; with occurrence and context for geometry of another component |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.attach_node",
    "flex": "F7",
    "free": true,
    "node": "n2"
  },
  {
    "cmd": "flex.attach_node",
    "flex": "F7",
    "node": "n3",
    "on": {
      "body": "F3.b0",
      "face": "F3:side1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Attaches a node to a face, an edge, a point or a port instead, or makes it free in space where it is; give one of on, port and free. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model_reference {\"section\": \"Flex items\"}. Its reference: model_reference {\"command\": \"flex.attach_node\"}.",
  "examples": [
    {
      "cmd": "flex.attach_node",
      "flex": "F7",
      "free": true,
      "node": "n2"
    },
    {
      "cmd": "flex.attach_node",
      "flex": "F7",
      "node": "n3",
      "on": {
        "body": "F3.b0",
        "face": "F3:side1"
      }
    }
  ],
  "properties": {
    "at": {
      "description": "Where on the new face or edge; left out: where the node is now, [x, y, z] in mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "flex.attach_node"
    },
    "flex": {
      "description": "The Flex item (the feature's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "free": {
      "default": false,
      "description": "true: the node is free in space where it is",
      "type": "boolean"
    },
    "node": {
      "description": "The node (n<k>)",
      "minLength": 1,
      "type": "string"
    },
    "on": {
      "description": "What the node is attached to, a reference: a face ({\"body\", \"face\"}), an edge, a vertex, a sketch point, a construction point or the origin; with occurrence and context for geometry of another component",
      "type": "object"
    },
    "port": {
      "description": "The cap face of a Pipe or another Flex item ({\"body\", \"face\"} with a face <F>:start or <F>:end; the end_ports query lists them), at the first or the last node only; with occurrence and context for geometry of another component",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "flex",
    "node"
  ],
  "title": "flex.attach_node",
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
| `flex.attach_node` | `flex`, `node`, exactly one of `on` (a reference), `port` (a cap face) or `"free": true` (with `occurrence` and `context` for geometry of another component); `at` (optional: where on the new face or edge; left out, where the node is at present) | the node attached to that instead, or free in space where it is; refused with none or more than one of `on`, `port` and `free` (`flex.attach_node takes one of on, port and free`) |

### Flex items > Flex warnings, not failures

A lost node keeps its last place (`at`) as a free node until it is
attached again (`flex.attach_node`). The `flex` query's `problems` give
agents the detail the messages leave out: each problem's `kind`, the
stretch of the route (`from` and `to`, millimetres along it), the node
(`node`) and what it was attached to (`was`) for a lost one, the body it
passes through (`body`), and its `places`.

### Flex items > Flex commands and queries

The `flex.*` node and item commands change one thing each, as one undo
step (`Edit Flex1`), and answer with the item as the change leaves it:
`flex` (its uid), `node` (the node made or changed: given by
`flex.add_node`, `flex.move_node`, `flex.attach_node` and
`flex.set_twist`), `nodes` (the ids in order), `length` and `warnings`.
