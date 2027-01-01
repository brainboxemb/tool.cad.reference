{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.move",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.move.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.move.json)

Moving and copying 3D sketch geometry

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.move.json)

## Native command JSON Schema

Moves, turns or copies points and curves once, rigidly; the relations are kept. Give by, from and to, or rotate. Result: made (the copies), held (what stopped the move short). Its reference: model\_reference \{"command": "sketch3d.move"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.move" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | p\<n\>, c\<n\>: points and lines, arcs, circles and splines; a curve's points go with it |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` by ` | ` array ` of (` number `) | No | The offset in mm; a move is read once and cannot follow parameters: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` copy ` | ` boolean ` | No | Copies instead of moving, with the relations among the copied entities | default: ` false ` |
| ` from ` | ` string ` \| ` array ` of (` number `) | No | Point to Point: from: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame (numbers: it is read once and cannot follow parameters) |  |
| ` rotate ` | ` object ` | No | A right-handed turn about an axis, read before the move |  |
| ` to ` | ` string ` \| ` array ` of (` number `) | No | Point to Point: to: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame (numbers: it is read once and cannot follow parameters) |  |


### Structure: ` by `

- ` Array item ` — ` number `

### Structure: ` entities `

- ` Array item ` — ` string `

### Structure: ` from `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Structure: ` rotate `

- ` angle ` — ` number ` (required in this object): Radians
- ` axis ` — ` object `: The axis, also a straight line of this sketch that is not among the entities; the sketch's Z axis when left out: \{"frame": "x"\|"y"\|"z"\} (the sketch's own axis, or for a mirror the plane square to it) or \{"reference": …\} (a plane or axis of the component as features take it: "yz", "z", "F5", \{"body", "edge"\}, \{"body", "face"\}, another sketch's \{"sketch", "curve"\})

### Structure: ` to `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "by": [
      0,
      0,
      10
    ],
    "cmd": "sketch3d.move",
    "entities": [
      "c1",
      "c2"
    ],
    "sketch": "F1"
  },
  {
    "cmd": "sketch3d.move",
    "copy": true,
    "entities": [
      "c1"
    ],
    "rotate": {
      "angle": 1.5,
      "axis": {
        "reference": {
          "curve": "c2",
          "sketch": "F1"
        }
      }
    },
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Moves, turns or copies points and curves once, rigidly; the relations are kept. Give by, from and to, or rotate. Result: made (the copies), held (what stopped the move short). Its reference: model_reference {\"command\": \"sketch3d.move\"}.",
  "examples": [
    {
      "by": [
        0,
        0,
        10
      ],
      "cmd": "sketch3d.move",
      "entities": [
        "c1",
        "c2"
      ],
      "sketch": "F1"
    },
    {
      "cmd": "sketch3d.move",
      "copy": true,
      "entities": [
        "c1"
      ],
      "rotate": {
        "angle": 1.5,
        "axis": {
          "reference": {
            "curve": "c2",
            "sketch": "F1"
          }
        }
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "by": {
      "description": "The offset in mm; a move is read once and cannot follow parameters: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "cmd": {
      "const": "sketch3d.move"
    },
    "copy": {
      "default": false,
      "description": "Copies instead of moving, with the relations among the copied entities",
      "type": "boolean"
    },
    "entities": {
      "description": "p<n>, c<n>: points and lines, arcs, circles and splines; a curve's points go with it",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "from": {
      "description": "Point to Point: from: an existing point \"p<n>\", or [x, y, z] in the sketch's frame (numbers: it is read once and cannot follow parameters)",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    },
    "rotate": {
      "additionalProperties": false,
      "description": "A right-handed turn about an axis, read before the move",
      "properties": {
        "angle": {
          "description": "Radians",
          "type": "number"
        },
        "axis": {
          "description": "The axis, also a straight line of this sketch that is not among the entities; the sketch's Z axis when left out: {\"frame\": \"x\"|\"y\"|\"z\"} (the sketch's own axis, or for a mirror the plane square to it) or {\"reference\": …} (a plane or axis of the component as features take it: \"yz\", \"z\", \"F5\", {\"body\", \"edge\"}, {\"body\", \"face\"}, another sketch's {\"sketch\", \"curve\"})",
          "type": "object"
        }
      },
      "required": [
        "angle"
      ],
      "type": "object"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "to": {
      "description": "Point to Point: to: an existing point \"p<n>\", or [x, y, z] in the sketch's frame (numbers: it is read once and cannot follow parameters)",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "entities"
  ],
  "title": "sketch3d.move",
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

Moving and copying 3D sketch geometry

| Command | Fields | Result |
|---|---|---|
| `sketch3d.move` | `sketch`; `entities` (points and lines, arcs, circles and splines, `p<n>`, `c<n>`: a curve's points go with it); one of `by` ([dx, dy, dz] in the sketch's frame, mm), `from` and `to` (Point to Point: each `"p3"` or [x, y, z]) or `rotate` {`axis` (below; the sketch's Z axis when left out), `angle` (radians, right-handed about the axis)}; `copy` (default false) | one undo step `Move in 3DSketch1`, with `copy` `Copy in 3DSketch1`; the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status`; `made` (with `copy`: the copy of each entity, in order); `held` and a warning when a relation kept geometry from where the move takes it (below) |

## Moving and copying 3D sketch geometry

`sketch3d.move` moves or copies points and curves of a 3D sketch once,
rigidly: by an offset, from one point to another, or turned about an axis.

```
{"cmd": "sketch3d.move", "sketch": "F1", "entities": ["c1", "c2", "p7"], "by": [0, 0, 10]}
{"cmd": "sketch3d.move", "sketch": "F1", "entities": ["c1"], "from": "p3", "to": [10, 0, 5]}
{"cmd": "sketch3d.move", "sketch": "F1", "entities": ["c1", "c2"],
 "rotate": {"axis": {"reference": {"sketch": "F1", "curve": "c9"}}, "angle": 1.5707963}}
{"cmd": "sketch3d.move", "sketch": "F1", "entities": ["c1", "c2"], "by": [0, 0, 10], "copy": true}
→ {"made": ["c21", "c22"], "entities": [...], "points": [...], "curves": [...],
   "constraints": [...], "status": {...}}
```
