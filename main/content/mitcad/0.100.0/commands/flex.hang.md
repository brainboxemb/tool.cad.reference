{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.hang",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.hang.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.hang.json)

Hanging cables \> Hanging cable commands and query

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.hang.json)

## Native command JSON Schema

Lets a Flex item hang toward the design's direction of gravity: a session that changes nothing in the design until flex.hang\_lock. Refused without a direction of gravity, or for an item without a route. Result: the hanging item (flex, length, segment, at\_rest, time, taut, grabbed, damping, polyline, normals, touching, nodes). model\_reference \{"section": "Hanging cables"\}. Its reference: model\_reference \{"command": "flex.hang"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.hang" ` | Yes |  |  |
| ` flex ` | ` string ` | Yes | The Flex item (the feature's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` damping ` | ` number ` | No | How strongly the air holds it back, 0 to 1 (0.5 when left out) | minimum: ` 0 `; maximum: ` 1 ` |
| ` pins ` | ` array ` of (` string `) | No | The nodes that stay where they are; left out: both ends and every node attached to a face, an edge, a point or a port |  |


### Structure: ` pins `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.hang",
    "flex": "F7"
  },
  {
    "cmd": "flex.hang",
    "damping": 0.6,
    "flex": "F7",
    "pins": [
      "n1",
      "n4"
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Lets a Flex item hang toward the design's direction of gravity: a session that changes nothing in the design until flex.hang_lock. Refused without a direction of gravity, or for an item without a route. Result: the hanging item (flex, length, segment, at_rest, time, taut, grabbed, damping, polyline, normals, touching, nodes). model_reference {\"section\": \"Hanging cables\"}. Its reference: model_reference {\"command\": \"flex.hang\"}.",
  "examples": [
    {
      "cmd": "flex.hang",
      "flex": "F7"
    },
    {
      "cmd": "flex.hang",
      "damping": 0.6,
      "flex": "F7",
      "pins": [
        "n1",
        "n4"
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.hang"
    },
    "damping": {
      "description": "How strongly the air holds it back, 0 to 1 (0.5 when left out)",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "flex": {
      "description": "The Flex item (the feature's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "pins": {
      "description": "The nodes that stay where they are; left out: both ends and every node attached to a face, an edge, a point or a port",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "flex"
  ],
  "title": "flex.hang",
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

Hanging cables > Hanging cable commands and query

| Command | Fields | Result |
|---|---|---|
| `flex.hang` | `flex` (the item's uid), `pins` (optional: the ids of the nodes that stay where they are; when left out, both ends and every node attached to a face, an edge, a point or a port: *Pins* in [How a hanging cable moves](#how-a-hanging-cable-moves)), `damping` (optional: 0 to 1, 0.5 when left out; *Damping* there) | the hanging item (below); an item that hung before is put back first. Refused without a direction of gravity (`set the direction of gravity first`), for a feature that is not a Flex item, an item not made (`the item has not been made; it can hang once it has a route`) or without a route (`the item has no route to hang from`), a section with no thickness, a pin that is no node of the item (`the item has no node n9`) and a damping outside 0 to 1 |

### Hanging cables > How a hanging cable moves

- **Pins.** Each node is a point of the chain (its ends the chain's
  ends). By default (`flex.hang` without `pins`) both ends are pinned,
  and so is every node attached to a face, an edge, a point or a port (a
  clip: it stays attached to what it is attached to; one whose
  attachment is lost stays where it was); only the nodes placed freely
  in space are let go. Given `pins` replace the default; any node can be
  pinned or let go (an end hangs free) with `flex.hang_set`. An end
  pinned on a port also holds the next point, so the item leaves along
  the port. Every other point is free.

- **Damping.** It settles as a real hose does, with a slight swing: the
  air holds every point back, as strongly as the session's `damping`
  says (0 to 1, 0.5 by default; given with `flex.hang`, changed with
  `flex.hang_set`, for a panel to set): its velocity falls by
  e^-(damping × 12) each second while it swings, and by up to
  e^-(damping × 48) as the whole chain slows below 30 times its rest
  speed (below) while nothing holds it, so that its last small swings
  die out (the default: 6 per second, a slight overshoot; it rests
  within about two seconds). 0 is no air at all: it swings on. Besides,
  whatever the damping, the item's own material damps its short wiggles
  (the rate of each joint's change of bend, by e^-60 a second; nothing
  of the chain's swing as a whole), and a push off an obstacle gives it
  no speed away from it (it does not bounce). The bending's constraint
  is the joint's vector x0 + x2 - 2 x1 with a vector of multipliers, so
  that a nearly straight joint puts no energy into the chain.

### Hanging cables > Hanging cable commands and query

```json
{"cmd": "flex.hang", "flex": "F7", "pins": ["n1", "n4"], "damping": 0.6}
{"cmd": "flex.hang_step", "grab": {"point": [40, 0, 10], "target": [40, 20, 30]}}
{"cmd": "flex.hang_set", "length": 320}
{"cmd": "flex.hang_set", "restart": true}
```

The hanging item, points in the item's component's coordinates (as the
`flex` query's):
