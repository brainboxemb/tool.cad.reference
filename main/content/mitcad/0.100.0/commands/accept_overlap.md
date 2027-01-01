{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "accept_overlap",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/accept_overlap.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/accept_overlap.json)

Accepted overlaps

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/accept_overlap.json)

## Native command JSON Schema

Accepts overlaps that are meant (a press fit, a squeezed seal): the interference query then lists them under accepted, not under pairs, until they get larger or deeper than the limits or move to another place on the bodies. Each overlap is measured when the command runs. Accept only what the design intends, never to make a check pass. One undo step, saved with the design. Result: accepted (id, note, volume, depth, limits, every, names). Its reference: model\_reference \{"command": "accept\_overlap"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "accept_overlap" ` | Yes |  |  |
| ` note ` | ` string ` | Yes | Why the overlap is meant (H7/p6 press fit); an agent must give one | minLength: ` 1 ` |
| ` pairs ` | ` array ` of (` object `) | Yes | The pairs of bodies, as the interference query gives them (a and b with their occurrences) | minItems: ` 1 ` |
| ` depth_limit ` | ` number ` | No | How much deeper it may get, mm (default 0.01) | minimum: ` 0 ` |
| ` every ` | ` boolean ` | No | Every placement of both bodies, also those added later, each with the same limits; else the two placements given | default: ` false ` |
| ` threads ` | ` boolean ` | No | Take off what matching threads share by design first, as the interference query does | default: ` true ` |
| ` volume_limit ` | ` number ` | No | How much larger the overlap may get before the check tells it again, percent of the accepted volume (default 10) | minimum: ` 0 ` |


### Structure: ` pairs `

- ` Array item ` — ` object `
    - ` a ` — ` string ` \| ` object ` (required in this object)
        - ` oneOf 1 ` — ` string `: A body uid (F2.b0): its component's only placement, or every placement with every
        - ` oneOf 2 ` — ` object `: The body where that occurrence places it in the design
            - ` body ` — ` string ` (required in this object): The body's uid
            - ` occurrence ` — ` string `: The occurrence path from the root, by ids (O1/O4) or names
    - ` b ` — ` string ` \| ` object ` (required in this object)
        - ` oneOf 1 ` — ` string `: A body uid (F2.b0): its component's only placement, or every placement with every
        - ` oneOf 2 ` — ` object `: The body where that occurrence places it in the design
            - ` body ` — ` string ` (required in this object): The body's uid
            - ` occurrence ` — ` string `: The occurrence path from the root, by ids (O1/O4) or names

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "accept_overlap",
    "note": "H7/p6 press fit",
    "pairs": [
      {
        "a": "F2.b0",
        "b": "F4.b0"
      }
    ]
  },
  {
    "cmd": "accept_overlap",
    "depth_limit": 0.02,
    "every": true,
    "note": "Dowel pins",
    "pairs": [
      {
        "a": {
          "body": "F2.b0",
          "occurrence": "O1"
        },
        "b": {
          "body": "F4.b0",
          "occurrence": "O2"
        }
      }
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Accepts overlaps that are meant (a press fit, a squeezed seal): the interference query then lists them under accepted, not under pairs, until they get larger or deeper than the limits or move to another place on the bodies. Each overlap is measured when the command runs. Accept only what the design intends, never to make a check pass. One undo step, saved with the design. Result: accepted (id, note, volume, depth, limits, every, names). Its reference: model_reference {\"command\": \"accept_overlap\"}.",
  "examples": [
    {
      "cmd": "accept_overlap",
      "note": "H7/p6 press fit",
      "pairs": [
        {
          "a": "F2.b0",
          "b": "F4.b0"
        }
      ]
    },
    {
      "cmd": "accept_overlap",
      "depth_limit": 0.02,
      "every": true,
      "note": "Dowel pins",
      "pairs": [
        {
          "a": {
            "body": "F2.b0",
            "occurrence": "O1"
          },
          "b": {
            "body": "F4.b0",
            "occurrence": "O2"
          }
        }
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "accept_overlap"
    },
    "depth_limit": {
      "description": "How much deeper it may get, mm (default 0.01)",
      "minimum": 0,
      "type": "number"
    },
    "every": {
      "default": false,
      "description": "Every placement of both bodies, also those added later, each with the same limits; else the two placements given",
      "type": "boolean"
    },
    "note": {
      "description": "Why the overlap is meant (H7/p6 press fit); an agent must give one",
      "minLength": 1,
      "type": "string"
    },
    "pairs": {
      "description": "The pairs of bodies, as the interference query gives them (a and b with their occurrences)",
      "items": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "oneOf": [
              {
                "description": "A body uid (F2.b0): its component's only placement, or every placement with every",
                "type": "string"
              },
              {
                "additionalProperties": false,
                "description": "The body where that occurrence places it in the design",
                "properties": {
                  "body": {
                    "description": "The body's uid",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence path from the root, by ids (O1/O4) or names",
                    "type": "string"
                  }
                },
                "required": [
                  "body"
                ],
                "type": "object"
              }
            ]
          },
          "b": {
            "oneOf": [
              {
                "description": "A body uid (F2.b0): its component's only placement, or every placement with every",
                "type": "string"
              },
              {
                "additionalProperties": false,
                "description": "The body where that occurrence places it in the design",
                "properties": {
                  "body": {
                    "description": "The body's uid",
                    "type": "string"
                  },
                  "occurrence": {
                    "description": "The occurrence path from the root, by ids (O1/O4) or names",
                    "type": "string"
                  }
                },
                "required": [
                  "body"
                ],
                "type": "object"
              }
            ]
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "threads": {
      "default": true,
      "description": "Take off what matching threads share by design first, as the interference query does",
      "type": "boolean"
    },
    "volume_limit": {
      "description": "How much larger the overlap may get before the check tells it again, percent of the accepted volume (default 10)",
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd",
    "pairs",
    "note"
  ],
  "title": "accept_overlap",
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

Accepted overlaps

| Command | Fields | Result |
|---|---|---|
| `accept_overlap` | `pairs`: `a` and `b` of each, a body as the `interference` query takes it (a uid or `{"body", "occurrence"}`); `note` (why it is meant; may be `""`, but an agent must give one); `every` (default false: the two placements given; true: every placement of both bodies); `volume_limit` (percent, default 10), `depth_limit` (mm, default 0.01); `threads` (default true, as the query's) | `accepted`: each overlap accepted, `id`, `names`, `note`, `volume`, `depth`, `volume_limit`, `depth_limit`, `every`; undo step `Accept Overlap` / `Accept 3 Overlaps` |

## Accepted overlaps

```json
{"cmd": "accept_overlap", "pairs": [{"a": "F2.b0", "b": "F4.b0"}], "note": "H7/p6 press fit"}
{"accepted": [{"id": 1, "names": ["Plate", "Pin"], "note": "H7/p6 press fit",
  "volume": 3.141, "depth": 0.02, "volume_limit": 10, "depth_limit": 0.01, "every": false}]}

{"query": "interference"}
{"bodies": 2, "pairs": [], "accepted": [{"a": "F2.b0", "b": "F4.b0", "names": ["Plate", "Pin"],
  "volume": 3.141, "excused_volume": 0, "remaining_volume": 3.141, "kind": "solid",
  "state": "accepted", "depth": 0.02,
  "accepted": {"id": 1, "note": "H7/p6 press fit", "volume": 3.141, "depth": 0.02,
    "volume_limit": 10, "depth_limit": 0.01, "every": false}}]}
```
