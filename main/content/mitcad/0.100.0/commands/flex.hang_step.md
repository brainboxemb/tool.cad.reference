{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "flex.hang_step",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/flex.hang_step.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/flex.hang_step.json)

Hanging cables \> Hanging cable commands and query

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/flex.hang_step.json)

## Native command JSON Schema

Simulates the hanging item for a time, optionally with a point of it held by the pointer; changes only the session (no undo step). Result: the hanging item (flex, length, segment, at\_rest, time, taut, grabbed, damping, polyline, normals, touching, nodes). model\_reference \{"section": "Hanging cables"\}. Its reference: model\_reference \{"command": "flex.hang\_step"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "flex.hang_step" ` | Yes |  |  |
| ` grab ` | ` object ` | No | A point of the chain held by the pointer: where it took the chain and where the pointer is now; left out, it is let go |  |
| ` seconds ` | ` number ` | No | The seconds to simulate (1/30 when left out, at most 10) | default: ` 0.0333 `; maximum: ` 10 `; exclusiveMinimum: ` 0 ` |


### Structure: ` grab `

- ` point ` — ` array ` of (` number `) (required in this object): Where the pointer took the chain, \[x, y, z\] in mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` target ` — ` array ` of (` number `) (required in this object): Where the pointer is now, \[x, y, z\] in mm; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "flex.hang_step",
    "seconds": 0.5
  },
  {
    "cmd": "flex.hang_step",
    "grab": {
      "point": [
        40,
        0,
        10
      ],
      "target": [
        40,
        20,
        30
      ]
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Simulates the hanging item for a time, optionally with a point of it held by the pointer; changes only the session (no undo step). Result: the hanging item (flex, length, segment, at_rest, time, taut, grabbed, damping, polyline, normals, touching, nodes). model_reference {\"section\": \"Hanging cables\"}. Its reference: model_reference {\"command\": \"flex.hang_step\"}.",
  "examples": [
    {
      "cmd": "flex.hang_step",
      "seconds": 0.5
    },
    {
      "cmd": "flex.hang_step",
      "grab": {
        "point": [
          40,
          0,
          10
        ],
        "target": [
          40,
          20,
          30
        ]
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "flex.hang_step"
    },
    "grab": {
      "additionalProperties": false,
      "description": "A point of the chain held by the pointer: where it took the chain and where the pointer is now; left out, it is let go",
      "properties": {
        "point": {
          "description": "Where the pointer took the chain, [x, y, z] in mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "target": {
          "description": "Where the pointer is now, [x, y, z] in mm",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "point",
        "target"
      ],
      "type": "object"
    },
    "seconds": {
      "default": 0.0333,
      "description": "The seconds to simulate (1/30 when left out, at most 10)",
      "exclusiveMinimum": 0,
      "maximum": 10,
      "type": "number"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "flex.hang_step",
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
| `flex.hang_step` | `seconds` (default 1/30, more than 0 and at most 10), `grab` (optional: `{"point": [x, y, z], "target": [x, y, z]}`, the point of the chain where the pointer took it and where the pointer is, finite numbers) | the hanging item after the step. With `grab`, the chain's point nearest to `point` at the first step that has one is pulled to `target` (no faster than half the resting distance per substep, and not into a body) at this step and every step after that has a `grab`, whatever its `point`; a step without one lets it go. A pinned point that is dragged stays pinned where it is left |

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
