{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "gravity.set",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/gravity.set.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/gravity.set.json)

Gravity \> Gravity commands and query

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/gravity.set.json)

## Native command JSON Schema

Sets the design's direction of gravity, which Flex items hang toward: a vector, or a planar face or a plane (gravity pulls against its normal) or an axis (along it). An item that hangs goes on hanging toward the new direction. Result: as the gravity query (direction, source, source\_direction, hanging). model\_reference \{"section": "Gravity"\}. Its reference: model\_reference \{"command": "gravity.set"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "gravity.set" ` | Yes |  |  |
| ` direction ` | ` array ` of (` number `) | No | The direction as \[x, y, z\], any length (not zero); not with geometry | minItems: ` 3 `; maxItems: ` 3 ` |
| ` geometry ` | ` string \| object ` | No | Instead of direction: a reference to a planar face, a plane (xy, xz, yz, a construction plane) or an axis (x, y, z, a construction axis, a straight edge, a sketch line) |  |
| ` occurrence ` | ` string ` | No | With geometry: the occurrence path the geometry was picked at, from the root |  |
| ` reverse ` | ` boolean ` | No | With geometry: the other way | default: ` false ` |


### Structure: ` direction `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "gravity.set",
    "direction": [
      0,
      0,
      -1
    ]
  },
  {
    "cmd": "gravity.set",
    "geometry": "xy",
    "reverse": true
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Sets the design's direction of gravity, which Flex items hang toward: a vector, or a planar face or a plane (gravity pulls against its normal) or an axis (along it). An item that hangs goes on hanging toward the new direction. Result: as the gravity query (direction, source, source_direction, hanging). model_reference {\"section\": \"Gravity\"}. Its reference: model_reference {\"command\": \"gravity.set\"}.",
  "examples": [
    {
      "cmd": "gravity.set",
      "direction": [
        0,
        0,
        -1
      ]
    },
    {
      "cmd": "gravity.set",
      "geometry": "xy",
      "reverse": true
    }
  ],
  "properties": {
    "cmd": {
      "const": "gravity.set"
    },
    "direction": {
      "description": "The direction as [x, y, z], any length (not zero); not with geometry",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "geometry": {
      "description": "Instead of direction: a reference to a planar face, a plane (xy, xz, yz, a construction plane) or an axis (x, y, z, a construction axis, a straight edge, a sketch line)",
      "type": [
        "string",
        "object"
      ]
    },
    "occurrence": {
      "description": "With geometry: the occurrence path the geometry was picked at, from the root",
      "type": "string"
    },
    "reverse": {
      "default": false,
      "description": "With geometry: the other way",
      "type": "boolean"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "gravity.set",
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

Gravity > Gravity commands and query

| Command | Fields | Result |
|---|---|---|
| `gravity.set` | `direction` [x, y, z] (any length, finite and not zero), or `geometry` (a [reference](core.md#references-to-geometry): a planar face, a plane or an axis) with `occurrence` (optional, the path it was picked at, from the root) and `reverse` (default false) | the `gravity` query's answer; undo step `Set Gravity`. Refused: both or neither of `direction` and `geometry` (`gravity.set takes a direction or a geometry`), `occurrence` or `reverse` with a `direction` (`occurrence and reverse go with a geometry, not a direction`), a zero or not finite vector (`the direction of gravity must be a finite vector that is not zero`) |

### Gravity > The direction of gravity

- Recompute reads the vector only: what it was taken from may change
  later without the design changing; the `gravity` query says what that
  gives at the marker (`source_direction`), and `gravity.set` with it
  again takes it.

### Gravity > Gravity commands and query

```json
{"cmd": "gravity.set", "direction": [0, 0, -1]}
{"cmd": "gravity.set", "geometry": "xy", "reverse": true}
```

The app sets and clears the direction in the Let It Hang panel
(`app/COMMANDS.md`, "Hanging cables"); there is no tool of its own.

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
