{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.offset",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.offset.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.offset.json)

3D sketch commands \> Editing 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.offset.json)

## Native command JSON Schema

Copies a chain that lies in one plane aside in that plane, as plain curves; a chain in no one plane is refused. Result: made, normal (the plane's). Its reference: model\_reference \{"command": "sketch3d.offset"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.offset" ` | Yes |  |  |
| ` curves ` | ` array ` of (` string `) | Yes | c\<n\>: curves joined end to end, or one closed curve |  |
| ` distance ` | ` number \| string ` | Yes | Above zero to the right of the chain seen against the plane's normal, out of a circle or an ellipse, or to the side of toward; read once: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` corners ` | ` string ` | No | The outer corners | default: ` "sharp" `; enum: ` ["sharp", "round"] ` |
| ` preview ` | ` boolean ` | No | Only the curves it would make, as paths of points; nothing changes | default: ` false ` |
| ` toward ` | ` array ` of (` number `) | No | A place on the side the copy goes to with a distance above zero, whichever way the chain runs: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` toward `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.offset",
    "curves": [
      "c1",
      "c2"
    ],
    "distance": 5,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Copies a chain that lies in one plane aside in that plane, as plain curves; a chain in no one plane is refused. Result: made, normal (the plane's). Its reference: model_reference {\"command\": \"sketch3d.offset\"}.",
  "examples": [
    {
      "cmd": "sketch3d.offset",
      "curves": [
        "c1",
        "c2"
      ],
      "distance": 5,
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.offset"
    },
    "corners": {
      "default": "sharp",
      "description": "The outer corners",
      "enum": [
        "sharp",
        "round"
      ],
      "type": "string"
    },
    "curves": {
      "description": "c<n>: curves joined end to end, or one closed curve",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "distance": {
      "description": "Above zero to the right of the chain seen against the plane's normal, out of a circle or an ellipse, or to the side of toward; read once: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "preview": {
      "default": false,
      "description": "Only the curves it would make, as paths of points; nothing changes",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "toward": {
      "description": "A place on the side the copy goes to with a distance above zero, whichever way the chain runs: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curves",
    "distance"
  ],
  "title": "sketch3d.offset",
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

3D sketch commands > Editing 3D sketches

| Command | Fields | Result |
|---|---|---|
| `sketch3d.offset` | `sketch`, `curves`, `distance` (value); `toward` ([x, y, z]), `corners` (`sharp`, the default, or `round`); `preview` | a copy of a chain in its plane, `Offset in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

## Editing curves in a 3D sketch

`sketch3d.trim`, `sketch3d.extend`, `sketch3d.break` and `sketch3d.offset`
edit the lines, arcs, circles, ellipses, elliptical arcs and splines of a 3D
sketch as `sketch.trim`, `sketch.extend`, `sketch.break` and `sketch.offset`
edit a planar one's. Each is one undo step. A refusal says why in words and
changes nothing. Coordinates are the sketch's own, in millimetres.

```
{"cmd": "sketch3d.trim", "sketch": "F2", "curve": "c8", "at": [50, 0, 40]}
→ {"trimmed": [{"pieces": ["c8"], "ends": ["p26"]}], "entities": [...], "status": {...}, ...}
{"cmd": "sketch3d.trim", "sketch": "F2", "pieces": [
   {"curve": "c8", "at": [50, 0, 40]}, {"curve": "c3", "at": [5, 0, 0]}]}
{"cmd": "sketch3d.extend", "sketch": "F2", "curve": "c14", "at": [0, 50, 20], "to": {"construction": "F1"}}
→ {"extended": "c14", "end": "p13", ...}
{"cmd": "sketch3d.break", "sketch": "F2", "curve": "c14", "at": [0, 50, 10], "mode": "point"}
→ {"pieces": ["c14", "c31"], "ends": ["p30"], ...}
{"cmd": "sketch3d.offset", "sketch": "F2", "curves": ["c20", "c22"], "distance": 5, "toward": [115, -8, 0]}
→ {"made": ["c35", "c37"], "normal": [0, 0, 1], ...}
{"cmd": "sketch3d.trim", "sketch": "F2", "curve": "c8", "at": [50, 0, 40], "preview": true}
→ {"paths": [[[30, 0, 40], [60, 0, 40]]]}
```
