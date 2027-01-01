{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.circular_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.circular_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.circular_pattern.json)

3D sketch commands \> Mirrors and patterns in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.circular_pattern.json)

## Native command JSON Schema

Copies of points and curves about an axis and a second one, bound to their originals. Its reference: model\_reference \{"command": "sketch3d.circular\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` axes ` | ` array ` of (` object `) | Yes | One or two axes | minItems: ` 1 `; maxItems: ` 2 ` |
| ` cmd ` | ` "sketch3d.circular_pattern" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | p\<n\>, c\<n\>: points and lines, arcs, circles and splines |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |


### Structure: ` axes `

- ` Array item ` — ` object `
    - ` angle ` — ` number \| string `: The total angle ("360 deg": a full turn when left out on a new axis; in an edit: kept): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` axis ` — ` object `: The axis; the sketch's Z axis for the first when left out: \{"frame": "x"\|"y"\|"z"\} (the sketch's own axis, or for a mirror the plane square to it) or \{"reference": …\} (a plane or axis of the component as features take it: "yz", "z", "F5", \{"body", "edge"\}, \{"body", "face"\}, another sketch's \{"sketch", "curve"\})
    - ` count ` — ` number ` (required in this object): Instances about it, the originals' included
    - ` symmetric ` — ` boolean `: The originals in the middle of an odd count; default: ` false `

### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "axes": [
      {
        "angle": "360 deg",
        "axis": {
          "frame": "z"
        },
        "count": 4
      }
    ],
    "cmd": "sketch3d.circular_pattern",
    "entities": [
      "c1"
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
  "description": "Copies of points and curves about an axis and a second one, bound to their originals. Its reference: model_reference {\"command\": \"sketch3d.circular_pattern\"}.",
  "examples": [
    {
      "axes": [
        {
          "angle": "360 deg",
          "axis": {
            "frame": "z"
          },
          "count": 4
        }
      ],
      "cmd": "sketch3d.circular_pattern",
      "entities": [
        "c1"
      ],
      "sketch": "F1"
    }
  ],
  "properties": {
    "axes": {
      "description": "One or two axes",
      "items": {
        "additionalProperties": false,
        "properties": {
          "angle": {
            "description": "The total angle (\"360 deg\": a full turn when left out on a new axis; in an edit: kept): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "axis": {
            "description": "The axis; the sketch's Z axis for the first when left out: {\"frame\": \"x\"|\"y\"|\"z\"} (the sketch's own axis, or for a mirror the plane square to it) or {\"reference\": …} (a plane or axis of the component as features take it: \"yz\", \"z\", \"F5\", {\"body\", \"edge\"}, {\"body\", \"face\"}, another sketch's {\"sketch\", \"curve\"})",
            "type": "object"
          },
          "count": {
            "description": "Instances about it, the originals' included",
            "type": "number"
          },
          "symmetric": {
            "default": false,
            "description": "The originals in the middle of an odd count",
            "type": "boolean"
          }
        },
        "required": [
          "count"
        ],
        "type": "object"
      },
      "maxItems": 2,
      "minItems": 1,
      "type": "array"
    },
    "cmd": {
      "const": "sketch3d.circular_pattern"
    },
    "entities": {
      "description": "p<n>, c<n>: points and lines, arcs, circles and splines",
      "items": {
        "type": "string"
      },
      "type": "array"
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
    "entities",
    "axes"
  ],
  "title": "sketch3d.circular_pattern",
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

3D sketch commands > Mirrors and patterns in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.circular_pattern` | `sketch`; `entities`; `axes`: one or two of {`axis` (below; the sketch's Z axis for the first when left out; the second is needed), `count`, `angle` (value: the total angle; a full turn spreads the instances evenly, a smaller one puts the last at the angle; a full turn when left out), `symmetric`} | as `sketch3d.mirror`'s, `Circular Pattern in 3DSketch1` |

### 3D sketch commands > Mirrors and patterns in a 3D sketch

```
{"cmd": "sketch3d.mirror", "sketch": "F1", "entities": ["c1", "c2", "p7"],
 "plane": {"frame": "x"}}
{"cmd": "sketch3d.rectangular_pattern", "sketch": "F1", "entities": ["c1"],
 "directions": [{"along": {"reference": "z"}, "count": 3, "distance": "10 mm"},
                {"along": {"frame": "x"}, "count": 2, "distance": "40 mm", "extent": true}]}
{"cmd": "sketch3d.circular_pattern", "sketch": "F1", "entities": ["c3"],
 "axes": [{"axis": {"reference": {"body": "F2.b0", "edge": "E{…}"}}, "count": 6, "angle": "360 deg"},
          {"axis": {"frame": "x"}, "count": 3, "angle": "90 deg", "symmetric": true}]}
→ {"pattern": "k9", "entities": [...], "points": [...], "curves": [...],
   "constraints": ["k9"], "parameters": [...], "status": {...}}
{"cmd": "sketch3d.edit_pattern", "sketch": "F1", "pattern": "k9",
 "directions": [{"along": {"reference": "z"}, "count": 5},
                {"along": {"frame": "x"}, "count": 2, "distance": "-25 mm"}]}
```
