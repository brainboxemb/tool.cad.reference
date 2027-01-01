{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.trim",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.trim.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.trim.json)

3D sketch commands \> Editing 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.trim.json)

## Native command JSON Schema

Removes a piece of a curve up to where the sketch's other curves cross it in space or points lie on it on either side; a curve nothing cuts is deleted. The first piece left keeps the curve's id, so features that use it keep working. Give curve and at, or pieces. Result: trimmed \[\{pieces, ends\}\] per pick. Its reference: model\_reference \{"command": "sketch3d.trim"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.trim" ` | Yes |  |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` at ` | ` array ` of (` number `) | No | A place on or near the piece to remove: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` curve ` | ` string ` | No | c\<n\>: a line, arc, circle, ellipse or spline of the sketch |  |
| ` pieces ` | ` array ` of (` object `) | No | Several pieces in one undo step, one after another |  |
| ` preview ` | ` boolean ` | No | Only the pieces that would go, as paths of points; nothing changes | default: ` false ` |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` pieces `

- ` Array item ` — ` object `
    - ` at ` — ` array ` of (` number `) (required in this object): A place on or near the piece to remove: \[x, y, z\] in the sketch's frame (numbers only); minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` curve ` — ` string ` (required in this object): c\<n\>

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      10,
      0,
      5
    ],
    "cmd": "sketch3d.trim",
    "curve": "c3",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Removes a piece of a curve up to where the sketch's other curves cross it in space or points lie on it on either side; a curve nothing cuts is deleted. The first piece left keeps the curve's id, so features that use it keep working. Give curve and at, or pieces. Result: trimmed [{pieces, ends}] per pick. Its reference: model_reference {\"command\": \"sketch3d.trim\"}.",
  "examples": [
    {
      "at": [
        10,
        0,
        5
      ],
      "cmd": "sketch3d.trim",
      "curve": "c3",
      "sketch": "F1"
    }
  ],
  "properties": {
    "at": {
      "description": "A place on or near the piece to remove: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "sketch3d.trim"
    },
    "curve": {
      "description": "c<n>: a line, arc, circle, ellipse or spline of the sketch",
      "type": "string"
    },
    "pieces": {
      "description": "Several pieces in one undo step, one after another",
      "items": {
        "additionalProperties": false,
        "properties": {
          "at": {
            "description": "A place on or near the piece to remove: [x, y, z] in the sketch's frame (numbers only)",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "curve": {
            "description": "c<n>",
            "type": "string"
          }
        },
        "required": [
          "curve",
          "at"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "preview": {
      "default": false,
      "description": "Only the pieces that would go, as paths of points; nothing changes",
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
    "sketch"
  ],
  "title": "sketch3d.trim",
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
| `sketch3d.trim` | `sketch`; `curve` and `at` ([x, y, z], a place on or near the piece), or `pieces` [{`curve`, `at`}]; `preview` | removes each piece up to the nearest cuts on either side, one undo step `Trim in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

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
