{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_ellipse",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_ellipse.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_ellipse.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_ellipse.json)

## Native command JSON Schema

A plane-bound ellipse. Its reference: model\_reference \{"command": "sketch3d.add\_ellipse"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its center: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` cmd ` | ` "sketch3d.add_ellipse" ` | Yes |  |  |
| ` major ` | ` string ` \| ` array ` of (` number \| string `) | Yes | The end of its major axis: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` minor_radius ` | ` number ` | Yes | Where the solve starts the minor radius, mm |  |
| ` plane ` | ` string ` \| ` object ` | Yes | The plane the shape lies on, through its first point given: a frame plane (xy, yz or zx), or a rotated plane \{"x": \[x, y, z\], "normal": \[x, y, z\]\} |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` construction ` | ` boolean ` | No | A construction ellipse | default: ` false ` |
| ` major_value ` | ` number \| string ` | No | A driving major radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` minor_value ` | ` number \| string ` | No | A driving minor radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` major `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` plane `

- ` oneOf 1 ` — ` string `: enum: ` ["xy", "yz", "zx"] `
- ` oneOf 2 ` — ` object `
    - ` normal ` — ` array<not specified> ` (required in this object)
    - ` x ` — ` array<not specified> ` (required in this object)

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      0,
      0,
      0
    ],
    "cmd": "sketch3d.add_ellipse",
    "major": [
      20,
      0,
      0
    ],
    "minor_radius": 10,
    "plane": "xy",
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A plane-bound ellipse. Its reference: model_reference {\"command\": \"sketch3d.add_ellipse\"}.",
  "examples": [
    {
      "center": [
        0,
        0,
        0
      ],
      "cmd": "sketch3d.add_ellipse",
      "major": [
        20,
        0,
        0
      ],
      "minor_radius": 10,
      "plane": "xy",
      "sketch": "F1"
    }
  ],
  "properties": {
    "center": {
      "description": "Its center: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    },
    "cmd": {
      "const": "sketch3d.add_ellipse"
    },
    "construction": {
      "default": false,
      "description": "A construction ellipse",
      "type": "boolean"
    },
    "major": {
      "description": "The end of its major axis: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
      "oneOf": [
        {
          "pattern": "^p[0-9]+$",
          "type": "string"
        },
        {
          "items": {
            "type": [
              "number",
              "string"
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ]
    },
    "major_value": {
      "description": "A driving major radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "minor_radius": {
      "description": "Where the solve starts the minor radius, mm",
      "type": "number"
    },
    "minor_value": {
      "description": "A driving minor radius: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "plane": {
      "description": "The plane the shape lies on, through its first point given: a frame plane (xy, yz or zx), or a rotated plane {\"x\": [x, y, z], \"normal\": [x, y, z]}",
      "oneOf": [
        {
          "enum": [
            "xy",
            "yz",
            "zx"
          ],
          "type": "string"
        },
        {
          "properties": {
            "normal": {
              "type": "array"
            },
            "x": {
              "type": "array"
            }
          },
          "required": [
            "x",
            "normal"
          ],
          "type": "object"
        }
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
    "center",
    "major",
    "minor_radius",
    "plane"
  ],
  "title": "sketch3d.add_ellipse",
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

3D sketch commands > Drawing in a 3D sketch

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_ellipse` | `center`, `major` (point inputs: the end of the major axis, a new one put in the plane through the centre), `minor_radius` (mm, where the solve starts), `plane`, `major_value`, `minor_value` (driving major and minor radius dimensions), `construction` | `made` the ellipse; `Add Ellipse` |

#### 3D sketch commands > Drawing in a 3D sketch > Coordinates written as expressions

A 3D sketch's drawing commands take coordinates written as expressions as
the planar ones do ([core.md](core.md), "Point coordinates as
expressions"): a new point's `[x, y, z]`
coordinate is a number (millimetres in the sketch's frame) or a text, an
expression of the document's parameters read as a dimension's value is
(`["w", 0, "h / 2"]`). The fields: `sketch3d.add_point`'s `at`, and the
point inputs of `sketch3d.add_line`, `sketch3d.add_arc` (`start`, `end`, a
centre arc's `center`), `sketch3d.add_circle`, `sketch3d.add_spline`,
`sketch3d.add_ellipse`, `sketch3d.add_rectangle` and
`sketch3d.add_polygon`.
