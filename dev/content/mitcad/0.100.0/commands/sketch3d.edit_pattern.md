{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.edit_pattern",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.edit_pattern.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.edit_pattern.json)

3D sketch commands \> Mirrors and patterns in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.edit_pattern.json)

## Native command JSON Schema

Changes a Mirror's plane, or a pattern's directions or axes, counts and values; what is left out stays. Its reference: model\_reference \{"command": "sketch3d.edit\_pattern"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.edit_pattern" ` | Yes |  |  |
| ` pattern ` | ` string ` | Yes | The Mirror or pattern (k\<n\>) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` axes ` | ` array ` of (` object `) | No | One or two axes | minItems: ` 1 `; maxItems: ` 2 ` |
| ` directions ` | ` array ` of (` object `) | No | One to three directions | minItems: ` 1 `; maxItems: ` 3 ` |
| ` plane ` | ` object ` | No | A Mirror's new plane: \{"frame": "x"\|"y"\|"z"\} (the sketch's own axis, or for a mirror the plane square to it) or \{"reference": …\} (a plane or axis of the component as features take it: "yz", "z", "F5", \{"body", "edge"\}, \{"body", "face"\}, another sketch's \{"sketch", "curve"\}) |  |


### Structure: ` axes `

- ` Array item ` — ` object `
    - ` angle ` — ` number \| string `: The total angle ("360 deg": a full turn when left out on a new axis; in an edit: kept): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` axis ` — ` object `: The axis; the sketch's Z axis for the first when left out: \{"frame": "x"\|"y"\|"z"\} (the sketch's own axis, or for a mirror the plane square to it) or \{"reference": …\} (a plane or axis of the component as features take it: "yz", "z", "F5", \{"body", "edge"\}, \{"body", "face"\}, another sketch's \{"sketch", "curve"\})
    - ` count ` — ` number ` (required in this object): Instances about it, the originals' included
    - ` symmetric ` — ` boolean `: The originals in the middle of an odd count; default: ` false `

### Structure: ` directions `

- ` Array item ` — ` object `
    - ` along ` — ` object `: The direction; the sketch's X, Y, Z axis for the first, second, third when left out: \{"frame": "x"\|"y"\|"z"\} (the sketch's own axis, or for a mirror the plane square to it) or \{"reference": …\} (a plane or axis of the component as features take it: "yz", "z", "F5", \{"body", "edge"\}, \{"body", "face"\}, another sketch's \{"sketch", "curve"\})
    - ` count ` — ` number ` (required in this object): Instances along it, the originals' included
    - ` distance ` — ` number \| string `: The spacing, or with extent the first to last distance; negative against the direction (left out in an edit: kept): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg")
    - ` extent ` — ` boolean `: The distance is from the first instance to the last; default: ` false `
    - ` symmetric ` — ` boolean `: The originals in the middle of an odd count; default: ` false `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch3d.edit_pattern",
    "directions": [
      {
        "count": 4
      }
    ],
    "pattern": "k3",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes a Mirror's plane, or a pattern's directions or axes, counts and values; what is left out stays. Its reference: model_reference {\"command\": \"sketch3d.edit_pattern\"}.",
  "examples": [
    {
      "cmd": "sketch3d.edit_pattern",
      "directions": [
        {
          "count": 4
        }
      ],
      "pattern": "k3",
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
      "const": "sketch3d.edit_pattern"
    },
    "directions": {
      "description": "One to three directions",
      "items": {
        "additionalProperties": false,
        "properties": {
          "along": {
            "description": "The direction; the sketch's X, Y, Z axis for the first, second, third when left out: {\"frame\": \"x\"|\"y\"|\"z\"} (the sketch's own axis, or for a mirror the plane square to it) or {\"reference\": …} (a plane or axis of the component as features take it: \"yz\", \"z\", \"F5\", {\"body\", \"edge\"}, {\"body\", \"face\"}, another sketch's {\"sketch\", \"curve\"})",
            "type": "object"
          },
          "count": {
            "description": "Instances along it, the originals' included",
            "type": "number"
          },
          "distance": {
            "description": "The spacing, or with extent the first to last distance; negative against the direction (left out in an edit: kept): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
            "type": [
              "number",
              "string"
            ]
          },
          "extent": {
            "default": false,
            "description": "The distance is from the first instance to the last",
            "type": "boolean"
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
      "maxItems": 3,
      "minItems": 1,
      "type": "array"
    },
    "pattern": {
      "description": "The Mirror or pattern (k<n>)",
      "type": "string"
    },
    "plane": {
      "description": "A Mirror's new plane: {\"frame\": \"x\"|\"y\"|\"z\"} (the sketch's own axis, or for a mirror the plane square to it) or {\"reference\": …} (a plane or axis of the component as features take it: \"yz\", \"z\", \"F5\", {\"body\", \"edge\"}, {\"body\", \"face\"}, another sketch's {\"sketch\", \"curve\"})",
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
    "pattern"
  ],
  "title": "sketch3d.edit_pattern",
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
| `sketch3d.edit_pattern` | `sketch`; `pattern` (`k<n>`); a Mirror's `plane`, or a rectangular pattern's `directions`, or a circular pattern's `axes`, as they are to be (a `distance` or `angle` left out keeps its parameter; nothing given changes nothing) | one undo step `Edit Pattern in 3DSketch1`: instances that stay keep their copies and ids (a deleted copy stays out, below), new ones get theirs, those gone take theirs with them |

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

- **Deleting.** Deleting an original deletes its copies; `sketch3d.remove`
  of the pattern's `k<n>` removes the pattern and leaves its copies,
  unbound. A copy deleted stays out of its instance: `copies[].deleted`
  lists the originals whose copy there was deleted, and
  `sketch3d.edit_pattern` does not make it again while the instance stays.
  An instance whose copies were all deleted is kept with `deleted` alone,
  and stays out after an edit too. An instance that the edit takes away
  goes with its list; one that it makes anew is whole.
