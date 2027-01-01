{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.add_node",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.add_node.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.add_node.json)

Flex items \> Flex commands and queries

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.add_node.json)

## Native command JSON Schema

Adds a node to a Flex item, at an end or between two nodes. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model\_reference \{"section": "Flex items"\}. Its reference: model\_reference \{"command": "flex.add\_node"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Where the node goes, \[x, y, z\] in mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "flex.add_node" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` on ` | ` object ` | No | What the node is attached to, a reference: a face (\{"body", "face"\}), an edge, a vertex, a sketch point, a construction point or the origin; with occurrence and context for geometry of another component |  |
| ` place ` | ` string ` \| ` object ` | No | Where it goes in the order: "end" (after the last node), "start" (before the first) or \{"after": "\<node\>"\} (between that node and the next) | default: ` "end" ` |
| ` port ` | ` object ` | No | The cap face of a Pipe or another Flex item (\{"body", "face"\} with a face \<F\>:start or \<F\>:end; the end\_ports query lists them), at the first or the last node only; with occurrence and context for geometry of another component |  |
| ` twist ` | ` number ` | No | Radians the section is turned about the route at the node | default: ` 0 ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` place `

- ` oneOf 1 ` — ` string `: enum: ` ["start", "end"] `
- ` oneOf 2 ` — ` object `
    - ` after ` — ` string ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      90,
      40,
      0
    ],
    "cmd": "flex.add_node",
    "flex": "F7"
  },
  {
    "at": [
      30,
      10,
      20
    ],
    "cmd": "flex.add_node",
    "flex": "F7",
    "on": {
      "body": "F3.b0",
      "face": "F3:top"
    },
    "place": {
      "after": "n1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a node to a Flex item, at an end or between two nodes. Result: flex, node (the node made or changed), nodes (the ids in order), length, warnings. model_reference {\"section\": \"Flex items\"}. Its reference: model_reference {\"command\": \"flex.add_node\"}.",
  "examples": [
    {
      "at": [
        90,
        40,
        0
      ],
      "cmd": "flex.add_node",
      "flex": "F7"
    },
    {
      "at": [
        30,
        10,
        20
      ],
      "cmd": "flex.add_node",
      "flex": "F7",
      "on": {
        "body": "F3.b0",
        "face": "F3:top"
      },
      "place": {
        "after": "n1"
      }
    }
  ],
  "properties": {
    "at": {
      "description": "Where the node goes, [x, y, z] in mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "flex.add_node"
    },
    "flex": {
      "description": "The Flex item (the feature's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "on": {
      "description": "What the node is attached to, a reference: a face ({\"body\", \"face\"}), an edge, a vertex, a sketch point, a construction point or the origin; with occurrence and context for geometry of another component",
      "type": "object"
    },
    "place": {
      "default": "end",
      "description": "Where it goes in the order: \"end\" (after the last node), \"start\" (before the first) or {\"after\": \"<node>\"} (between that node and the next)",
      "oneOf": [
        {
          "enum": [
            "start",
            "end"
          ],
          "type": "string"
        },
        {
          "additionalProperties": false,
          "properties": {
            "after": {
              "type": "string"
            }
          },
          "required": [
            "after"
          ],
          "type": "object"
        }
      ]
    },
    "port": {
      "description": "The cap face of a Pipe or another Flex item ({\"body\", \"face\"} with a face <F>:start or <F>:end; the end_ports query lists them), at the first or the last node only; with occurrence and context for geometry of another component",
      "type": "object"
    },
    "twist": {
      "default": 0,
      "description": "Radians the section is turned about the route at the node",
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "flex",
    "at"
  ],
  "title": "flex.add_node",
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
| `flex.add_node` | `flex` (the feature's uid), `at` [x, y, z], `on` or `port` (optional, as a node's; with `occurrence` and `context` for geometry of another component), `twist` (optional, default 0), `place`: `"end"` (default: after the last node, the item grows), `"start"` (before the first) or `{"after": "n2"}` (between that node and the next) | `node` the new id |

### Flex items > Flex commands and queries

The `flex.*` node and item commands change one thing each, as one undo
step (`Edit Flex1`), and answer with the item as the change leaves it:
`flex` (its uid), `node` (the node made or changed: given by
`flex.add_node`, `flex.move_node`, `flex.attach_node` and
`flex.set_twist`), `nodes` (the ids in order), `length` and `warnings`.
