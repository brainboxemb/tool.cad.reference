{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.mirror",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.mirror.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.mirror.json)

3D sketch commands \> Mirrors and patterns in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.mirror.json)

## Native command JSON Schema

Mirrored copies of points and curves across a plane, bound to their originals. Its reference: model\_reference \{"command": "sketch3d.mirror"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.mirror" ` | Yes |  |  |
| ` entities ` | ` array ` of (` string `) | Yes | p\<n\>, c\<n\>: points and lines, arcs, circles and splines |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` plane ` | ` object ` | No | The mirror plane; the sketch's YZ plane when left out: \{"frame": "x"\|"y"\|"z"\} (the sketch's own axis, or for a mirror the plane square to it) or \{"reference": …\} (a plane or axis of the component as features take it: "yz", "z", "F5", \{"body", "edge"\}, \{"body", "face"\}, another sketch's \{"sketch", "curve"\}) |  |


### Structure: ` entities `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.mirror",
    "entities": [
      "c1"
    ],
    "plane": {
      "frame": "x"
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
  "description": "Mirrored copies of points and curves across a plane, bound to their originals. Its reference: model_reference {\"command\": \"sketch3d.mirror\"}.",
  "examples": [
    {
      "cmd": "sketch3d.mirror",
      "entities": [
        "c1"
      ],
      "plane": {
        "frame": "x"
      },
      "sketch": "F1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "sketch3d.mirror"
    },
    "entities": {
      "description": "p<n>, c<n>: points and lines, arcs, circles and splines",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "plane": {
      "description": "The mirror plane; the sketch's YZ plane when left out: {\"frame\": \"x\"|\"y\"|\"z\"} (the sketch's own axis, or for a mirror the plane square to it) or {\"reference\": …} (a plane or axis of the component as features take it: \"yz\", \"z\", \"F5\", {\"body\", \"edge\"}, {\"body\", \"face\"}, another sketch's {\"sketch\", \"curve\"})",
      "type": "object"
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
    "entities"
  ],
  "title": "sketch3d.mirror",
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
| `sketch3d.mirror` | `sketch`; `entities` (points and lines, arcs, circles and splines, `p<n>`, `c<n>`: a curve's points go with it); `plane` (below; the sketch's YZ plane, `{"frame": "x"}`, when left out) | one undo step `Mirror in 3DSketch1`; `pattern` (its id `k<n>`), and the edit's `entities`, `points`, `curves`, `constraints`, `dimensions`, `parameters` and `status` |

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
