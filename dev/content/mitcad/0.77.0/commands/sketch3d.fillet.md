{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sketch3d.fillet",
  "type": "reference",
  "url": "/mitcad/0.77.0/commands/sketch3d.fillet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.77.0/commands/sketch3d.fillet.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\` \> Fillet of 3D sketches

[Schema-only JSON](../../../../mitcad/0.77.0/schemas/sketch3d.fillet.json)

## Native command JSON Schema

Rounds corners between lines. Its reference: model\_reference \{"command": "sketch3d.fillet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.fillet" ` | Yes |  |  |
| ` radius ` | ` number \| string ` | Yes | The radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` a ` | ` string ` | No | A line of the corner (c\<n\>) |  |
| ` b ` | ` string ` | No | The other line |  |
| ` points ` | ` array ` of (` string `) | No | Corners: points where two ordinary lines end |  |


### Structure: ` points `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.fillet",
    "points": [
      "p2"
    ],
    "radius": 5,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rounds corners between lines. Its reference: model_reference {\"command\": \"sketch3d.fillet\"}.",
  "examples": [
    {
      "cmd": "sketch3d.fillet",
      "points": [
        "p2"
      ],
      "radius": 5,
      "sketch": "F1"
    }
  ],
  "properties": {
    "a": {
      "description": "A line of the corner (c<n>)",
      "type": "string"
    },
    "b": {
      "description": "The other line",
      "type": "string"
    },
    "cmd": {
      "const": "sketch3d.fillet"
    },
    "points": {
      "description": "Corners: points where two ordinary lines end",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "radius": {
      "description": "The radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "radius"
  ],
  "title": "sketch3d.fillet",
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

3D sketches: `spatial_sketch` and `sketch3d` > Fillet of 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

### 3D sketches: `spatial_sketch` and `sketch3d` > Fillet of 3D sketches

`sketch3d.fillet` rounds the corner between two lines of a 3D sketch that
share an end with a tangent arc of a radius, the bend of a tube route:

| Command | Fields | Result |
|---|---|---|
| `sketch3d.fillet` | `sketch`; `a`, `b` (two lines that share an end: their corner) and/or `points` (corners: points where exactly two ordinary lines end; construction lines are rounded by naming them); `radius` (value: a number, a parameter's name or an expression) | one undo step `Fillet in 3DSketch1` for all the corners; `made` the arcs, `fillets` [{`corner`, `lines` [first, second], `arc`, `center`, `tangent_points` [on the first line, on the second], `corner_lines` (the two construction lines to the corner), `full_lines` (construction lines that took the lines' segment relations)}], `dimension` (the radius dimension), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

The application's Fillet in a 3D sketch (app/COMMANDS.md "3D sketch
Fillet") sends one `sketch3d.fillet` with `points` or `a` and `b` per
corner picked.
