{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.hang_set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.hang_set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.hang_set.json)

Hanging cables \> Hanging cable commands and query

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.hang_set.json)

## Native command JSON Schema

Changes the hanging item's pins, length or damping, or lets it hang again from its route (one or more of them); changes only the session (no undo step). Result: the hanging item (flex, length, segment, at\_rest, time, taut, grabbed, damping, polyline, normals, touching, nodes). model\_reference \{"section": "Hanging cables"\}. Its reference: model\_reference \{"command": "flex.hang\_set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.hang_set" ` | Yes |  |  |
| ` damping ` | ` number ` | No | How strongly the air holds it back, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` length ` | ` number ` | No | The item's length, mm | exclusiveMinimum: ` 0 ` |
| ` pins ` | ` array ` of (` string `) | No | The nodes pinned; the others are let go |  |
| ` restart ` | ` boolean ` | No | Puts the item back along its route and lets it hang again from there; its pins, length and damping stay unless given | default: ` false ` |


### Structure: ` pins `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.hang_set",
    "length": 320
  },
  {
    "cmd": "flex.hang_set",
    "damping": 0.3,
    "pins": [
      "n1"
    ]
  },
  {
    "cmd": "flex.hang_set",
    "restart": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the hanging item's pins, length or damping, or lets it hang again from its route (one or more of them); changes only the session (no undo step). Result: the hanging item (flex, length, segment, at_rest, time, taut, grabbed, damping, polyline, normals, touching, nodes). model_reference {\"section\": \"Hanging cables\"}. Its reference: model_reference {\"command\": \"flex.hang_set\"}.",
  "examples": [
    {
      "cmd": "flex.hang_set",
      "length": 320
    },
    {
      "cmd": "flex.hang_set",
      "damping": 0.3,
      "pins": [
        "n1"
      ]
    },
    {
      "cmd": "flex.hang_set",
      "restart": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.hang_set"
    },
    "damping": {
      "description": "How strongly the air holds it back, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "length": {
      "description": "The item's length, mm",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "pins": {
      "description": "The nodes pinned; the others are let go",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "restart": {
      "default": false,
      "description": "Puts the item back along its route and lets it hang again from there; its pins, length and damping stay unless given",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "flex.hang_set",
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
| `flex.hang_set` | `restart` (true: let hang again from its route), `pins` (the ids of the nodes pinned; the others let go), `length` (the item's length, mm, greater than zero), `damping` (0 to 1), one or more of them | the hanging item: `restart` puts the chain back along the route it was let hang from, still, each node where it was there, before the others given; its pins, length and damping stay (the panel's Drop Again); a new length spreads the chain evenly along where it is, its pinned points where they are; a new damping holds it back from the next step on. Refused with none of them (`flex.hang_set takes a restart, pins, a length, a damping or more of them`), for a damping outside 0 to 1 (`the damping must be from 0 to 1, got 1.5`) and for a length not greater than zero |

### Hanging cables > How a hanging cable moves

- **The chain.** Its centre line as points at even steps (a segment is
  twice the section's resting distance, at most half its bend radius,
  and there are at most 400 of them), as long as the item's route when
  it is let hang. The length stays as it is unless `flex.hang_set` sets
  it.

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

### Hanging cables > The hanging session

Runtime state of the document, as a preview is: the design does not
change until the lock, and any change of it (an edit, an undo, another
item let hang) ends the session, but `gravity.set`: with a new direction
the item goes on hanging, awake, its gravity the new one and its
obstacles the bodies as they are after the change
(`Document::hang_follow_gravity`), so that a panel can turn gravity
while the item hangs; `gravity.clear` lets it go. No simulation ever
runs in a recompute. `flex.hang_step`, `flex.hang_set` and
`flex.hang_cancel` change only the session: they run without a design
change's work (no undo step, no policy, failures or warnings before and
after, no comments' places, no `recomputed` or `error` in their
answers), so that a step can run many times a second. With no item
hanging, `flex.hang_step`, `flex.hang_set` and `flex.hang_lock` are
refused (`no flex item hangs`; `flex.hang_cancel` answers `cancelled`
false); the first of them after a change of the design that ended the
session is refused with `the design changed since the item was let hang;
let it hang again`.

### Hanging cables > Hanging cable commands and query

```json
{"cmd": "flex.hang", "flex": "F7", "pins": ["n1", "n4"], "damping": 0.6}
{"cmd": "flex.hang_step", "grab": {"point": [40, 0, 10], "target": [40, 20, 30]}}
{"cmd": "flex.hang_set", "length": 320}
{"cmd": "flex.hang_set", "restart": true}
```

The hanging item, points in the item's component's coordinates (as the
`flex` query's):
