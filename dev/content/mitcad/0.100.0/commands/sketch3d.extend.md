{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.extend",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.extend.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.extend.json)

3D sketch commands \> Editing 3D sketches

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.extend.json)

## Native command JSON Schema

Extends an open curve at its end nearest to at: a line along its line, an arc along its circle, a spline straight along its end's tangent; to the next curve of the sketch, or to a plane or face, which then holds the new end. Result: extended, end, reached. Its reference: model\_reference \{"command": "sketch3d.extend"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | A place nearest to the end to extend: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` cmd ` | ` "sketch3d.extend" ` | Yes |  |  |
| ` curve ` | ` string ` | Yes | c\<n\>: a line, an arc or an open spline of the sketch |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` preview ` | ` boolean ` | No | Only what would be added, as a path of points; nothing changes | default: ` false ` |
| ` to ` | ` object ` | No | \{"construction": "F3"\} (a construction plane), \{"face": \{"body": "F2.b0", "face": "F2:top"\}\} (with occurrence for another component's), \{"sketch": "F4"\} (another sketch's plane) or \{"frame": "x"\|"y"\|"z"\} (the sketch's plane square to the axis); the next curve of the sketch when left out |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      0,
      0,
      20
    ],
    "cmd": "sketch3d.extend",
    "curve": "c1",
    "sketch": "F1",
    "to": {
      "construction": "F2"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Extends an open curve at its end nearest to at: a line along its line, an arc along its circle, a spline straight along its end's tangent; to the next curve of the sketch, or to a plane or face, which then holds the new end. Result: extended, end, reached. Its reference: model_reference {\"command\": \"sketch3d.extend\"}.",
  "examples": [
    {
      "at": [
        0,
        0,
        20
      ],
      "cmd": "sketch3d.extend",
      "curve": "c1",
      "sketch": "F1",
      "to": {
        "construction": "F2"
      }
    }
  ],
  "properties": {
    "at": {
      "description": "A place nearest to the end to extend: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "sketch3d.extend"
    },
    "curve": {
      "description": "c<n>: a line, an arc or an open spline of the sketch",
      "type": "string"
    },
    "preview": {
      "default": false,
      "description": "Only what would be added, as a path of points; nothing changes",
      "type": "boolean"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "to": {
      "description": "{\"construction\": \"F3\"} (a construction plane), {\"face\": {\"body\": \"F2.b0\", \"face\": \"F2:top\"}} (with occurrence for another component's), {\"sketch\": \"F4\"} (another sketch's plane) or {\"frame\": \"x\"|\"y\"|\"z\"} (the sketch's plane square to the axis); the next curve of the sketch when left out",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "curve",
    "at"
  ],
  "title": "sketch3d.extend",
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
| `sketch3d.extend` | `sketch`, `curve`, `at` (nearest to the end); `to` (`{"construction": "F3"}`, `{"face": {"body", "face"}}`, `{"sketch": "F4"}` or `{"frame": "z"}`; the next curve when left out); `preview` | `Extend in 3DSketch1`: [Editing curves in a 3D sketch](#editing-curves-in-a-3d-sketch) |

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
