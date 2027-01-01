{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.break",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.break.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.break.json)

3D sketch commands \> Editing 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.break.json)

## Native command JSON Schema

Splits a curve into pieces that all stay: at the crossings and points on either side of at, or at one place. The first piece keeps the curve's id; paths and curve lists of later features that name it take the others. Result: pieces, ends. Its reference: model\_reference \{"command": "sketch3d.break"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` not specified ` | Yes | A place \[x, y, z\] in mm on the curve, or a point that lies on it (p\<n\>), where it is then split |  |
| ` cmd ` | ` "sketch3d.break" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | c\<n\>: a line, arc, circle, ellipse or spline of the sketch |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` mode ` | ` string ` | No | With a place: at the crossings on either side of it, or at the curve's point there | default: ` "crossings" `; enum: ` ["crossings", "point"] ` |
| ` preview ` | ` boolean ` | No | Only the places it would be split at; nothing changes | default: ` false ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      5,
      0,
      0
    ],
    "cmd": "sketch3d.break",
    "curve": "c1",
    "mode": "point",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Splits a curve into pieces that all stay: at the crossings and points on either side of at, or at one place. The first piece keeps the curve's id; paths and curve lists of later features that name it take the others. Result: pieces, ends. Its reference: model_reference {\"command\": \"sketch3d.break\"}.",
  "examples": [
    {
      "at": [
        5,
        0,
        0
      ],
      "cmd": "sketch3d.break",
      "curve": "c1",
      "mode": "point",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "A place [x, y, z] in mm on the curve, or a point that lies on it (p<n>), where it is then split"
    },
    "cmd": {
      "const": "sketch3d.break"
    },
    "curve": {
      "description": "c<n>: a line, arc, circle, ellipse or spline of the sketch",
      "type": "string"
    },
    "mode": {
      "default": "crossings",
      "description": "With a place: at the crossings on either side of it, or at the curve's point there",
      "enum": [
        "crossings",
        "point"
      ],
      "type": "string"
    },
    "preview": {
      "default": false,
      "description": "Only the places it would be split at; nothing changes",
      "type": "boolean"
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
    "curve",
    "at"
  ],
  "title": "sketch3d.break",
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
| `sketch3d.break` | `sketch`, `curve`, `at` ([x, y, z] or a point `p3`); `mode` (`crossings`, the default, or `point`); `preview` | splits it and keeps every piece, `Break in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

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
