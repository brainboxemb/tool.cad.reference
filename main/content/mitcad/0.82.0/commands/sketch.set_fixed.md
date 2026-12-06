{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.82.0",
  "title": "sketch.set_fixed",
  "type": "reference",
  "url": "/mitcad/0.82.0/commands/sketch.set_fixed.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.82.0/commands/sketch.set_fixed.json)

Sketch commands

[Schema-only JSON](../../../../mitcad/0.82.0/schemas/sketch.set_fixed.json)

## Native command JSON Schema

Fixes points and curves where they are, or frees them. Its reference: model\_reference \{"command": "sketch.set\_fixed"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.set_fixed" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | The points and curves (p\<n\>, c\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The sketch (a planar sketch's uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` fixed ` | ` boolean ` | No | Fixed | default: ` true ` |


### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.set_fixed",
    "entities": [
      "p1"
    ],
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fixes points and curves where they are, or frees them. Its reference: model_reference {\"command\": \"sketch.set_fixed\"}.",
  "examples": [
    {
      "cmd": "sketch.set_fixed",
      "entities": [
        "p1"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch.set_fixed"
    },
    "entities": {
      "description": "The points and curves (p<n>, c<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "fixed": {
      "default": true,
      "description": "Fixed",
      "type": "boolean"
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
    "entities"
  ],
  "title": "sketch.set_fixed",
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
| `sketch.set_fixed` | `entities`, `fixed` (default true) | |

## A line's or an arc's midpoint as a constraint's point

GitHub mitcad/Mitcad#1049. A constraint's point may be the midpoint of a
line or an arc, written `c<n>:mid` (`"c4:mid"`), without a point entity
there:

- **Where.** Coincident's `point` and `entity`, Horizontal and Vertical of
  two points (`horizontal_points`, `vertical_points`: `a`, `b`) and
  Symmetry's `a` and `b` (as a point: the other one a point or a midpoint
  too). Nothing else takes it: not Midpoint, Equal Spacing (whose `c4`
  anchor stays a line's midpoint or a circle's or arc's centre), Tangent's
  `at`, dimensions, `sketch.set_fixed`, `sketch.remove` or a selection; a
  plain entity id never reads as one.
