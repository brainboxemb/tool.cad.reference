{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "sketch.extend_to_meet",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/sketch.extend_to_meet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/sketch.extend_to_meet.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/sketch.extend_to_meet.json)

## Native command JSON Schema

Extend to Meet: two curves (line + line, line + arc, arc + arc) extended or shortened to a point where their whole lines and circles meet, the two ends becoming one shared point. Each curve keeps the part around its pick; of the meeting points the one nearest the picks is taken (result 0), and result counts round through the others (an arc can reach a point in its gap either way round). Constraints and dimensions on the curves stay: a length or an arc length takes the new value. Refused in words for parallel or collinear lines, circles that do not meet or share a centre, and projected curves. Result: joined (the shared point), results (how many there are), result (the one taken). Its reference: model\_reference \{"command": "sketch.extend\_to\_meet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | ` string ` | Yes | The first curve (c\<n\>), a line or an arc |  |
| ` at_a ` | ` array ` of (` number `) | Yes | The pick on the first curve: the part that stays: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` at_b ` | ` array ` of (` number `) | Yes | The pick on the second curve: the part that stays: \[x, y\] in mm, sketch coordinates (numbers only) | minItems: ` 2 `; maxItems: ` 2 ` |
| ` b ` | ` string ` | Yes | The second curve (c\<n\>) |  |
| ` cmd ` | ` "sketch.extend_to_meet" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` result ` | ` integer ` | No | Which result, nearest the picks first (0, the default), counted round | minimum: ` 0 ` |


### Structure: ` at_a `

- ` Array item ` — ` number `

### Structure: ` at_b `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "a": "c3",
    "at_a": [
      2,
      0
    ],
    "at_b": [
      20,
      8
    ],
    "b": "c4",
    "cmd": "sketch.extend_to_meet",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Extend to Meet: two curves (line + line, line + arc, arc + arc) extended or shortened to a point where their whole lines and circles meet, the two ends becoming one shared point. Each curve keeps the part around its pick; of the meeting points the one nearest the picks is taken (result 0), and result counts round through the others (an arc can reach a point in its gap either way round). Constraints and dimensions on the curves stay: a length or an arc length takes the new value. Refused in words for parallel or collinear lines, circles that do not meet or share a centre, and projected curves. Result: joined (the shared point), results (how many there are), result (the one taken). Its reference: model_reference {\"command\": \"sketch.extend_to_meet\"}.",
  "examples": [
    {
      "a": "c3",
      "at_a": [
        2,
        0
      ],
      "at_b": [
        20,
        8
      ],
      "b": "c4",
      "cmd": "sketch.extend_to_meet",
      "sketch": "F1"
    }
  ],
  "properties": {
    "a": {
      "description": "The first curve (c<n>), a line or an arc",
      "type": "string"
    },
    "at_a": {
      "description": "The pick on the first curve: the part that stays: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "at_b": {
      "description": "The pick on the second curve: the part that stays: [x, y] in mm, sketch coordinates (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "b": {
      "description": "The second curve (c<n>)",
      "type": "string"
    },
    "cmd": {
      "const": "sketch.extend_to_meet"
    },
    "result": {
      "description": "Which result, nearest the picks first (0, the default), counted round",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "a",
    "b",
    "at_a",
    "at_b"
  ],
  "title": "sketch.extend_to_meet",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Sketch commands

| Command | Fields | Notes |
|---|---|---|
| `sketch.extend_to_meet` | `a`, `at_a` [x, y], `b`, `at_b` [x, y] (lines and arcs, each picked on the part that stays), `result` (which result, nearest the picks first: 0, the default; counted round) | extends or shortens both curves to a point where their whole lines and circles meet, the two ends becoming one point; constraints and dimensions on the curves keep their meaning (a length or an arc length takes the new value); refused in words where they never meet; result `joined` (the shared point), `results`, `result`; see [Extend to Meet](#extend-to-meet-in-a-sketch-mitcad2178) (mitcad#2178) |

Extend to Meet in a sketch

| command | fields | result |
|---|---|---|
| `sketch.extend_to_meet` | `sketch`; `a`, `at_a` [x, y]; `b`, `at_b` [x, y]; `result` (a number, 0 by default) | the editing commands' fields, `joined` (the shared point), `results` (how many results there were), `result` (the one taken) |

## Extend to Meet in a sketch

`sketch.extend_to_meet` (`core/sketch/src/modify/meet.rs`) extends or
shortens two curves to a point where they meet, so that they end in one
shared corner point: two lines, a line and an arc, or two arcs. One undo
step, `Extend to Meet in <sketch>`; the work step's kind is
`extend_to_meet`, with both curves as `changed`.

```json
{"cmd": "sketch.extend_to_meet", "sketch": "F1", "a": "c3", "at_a": [2, 0],
 "b": "c4", "at_b": [20, 12]}
```

## Extend to Meet starts from the sketch as shown

`sketch.extend_to_meet` first stores the positions of the sketch as it
solves now (as shown) in its definition, as `sketch.trim`,
`sketch.extend` and `sketch.break` do (mitcad#2788): the ends it moves go
to the meeting point as solved, and the solve after the edit starts with
every other point where it is shown, not where the definition kept it
before a parameter change outside the sketch. The positions are stored
once the picks are taken: curves that never meet, or ends that already
meet there, are refused before it.
