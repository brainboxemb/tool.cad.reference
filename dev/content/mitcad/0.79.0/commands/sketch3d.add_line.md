{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch3d.add_line",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/sketch3d.add_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/sketch3d.add_line.json)

3D sketches: \`spatial\_sketch\` and \`sketch3d\`

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/sketch3d.add_line.json)

## Native command JSON Schema

A line. Result: made, start, end. Its reference: model\_reference \{"command": "sketch3d.add\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.add_line" ` | Yes |  |  |
| ` end ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its end: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` start ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its start: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` axis ` | ` string ` | No | Kept along this frame axis | enum: ` ["x", "y", "z"] ` |
| ` construction ` | ` boolean ` | No | A construction line | default: ` false ` |
| ` end_source ` | ` string \| object ` | No | Attaches the end: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` frame ` | ` object ` | No | A rotated placement plane \{"x", "normal"\}: axis and offsets along its axes |  |
| ` length ` | ` number \| string ` | No | A driving true length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` offsets ` | ` array ` of (` number \| string \| null `) | No | Driving signed offsets from start to end along X, Y and Z; null leaves one free | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sense ` | ` string ` | No | Along the axis from start to end | default: ` "positive" `; enum: ` ["positive", "negative"] ` |
| ` start_source ` | ` string \| object ` | No | Attaches the start: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |


### Structure: ` end `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` offsets `

- ` Array item ` — ` number \| string \| null `

### Structure: ` start `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "axis": "x",
    "cmd": "sketch3d.add_line",
    "end": [
      40,
      0,
      0
    ],
    "length": "w",
    "sketch": "F1",
    "start": [
      0,
      0,
      0
    ],
    "start_source": "origin"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A line. Result: made, start, end. Its reference: model_reference {\"command\": \"sketch3d.add_line\"}.",
  "examples": [
    {
      "axis": "x",
      "cmd": "sketch3d.add_line",
      "end": [
        40,
        0,
        0
      ],
      "length": "w",
      "sketch": "F1",
      "start": [
        0,
        0,
        0
      ],
      "start_source": "origin"
    }
  ],
  "properties": {
    "axis": {
      "description": "Kept along this frame axis",
      "enum": [
        "x",
        "y",
        "z"
      ],
      "type": "string"
    },
    "cmd": {
      "const": "sketch3d.add_line"
    },
    "construction": {
      "default": false,
      "description": "A construction line",
      "type": "boolean"
    },
    "end": {
      "description": "Its end: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "end_source": {
      "description": "Attaches the end: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    },
    "frame": {
      "description": "A rotated placement plane {\"x\", \"normal\"}: axis and offsets along its axes",
      "type": "object"
    },
    "length": {
      "description": "A driving true length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "offsets": {
      "description": "Driving signed offsets from start to end along X, Y and Z; null leaves one free",
      "items": {
        "type": [
          "number",
          "string",
          "null"
        ]
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "sense": {
      "default": "positive",
      "description": "Along the axis from start to end",
      "enum": [
        "positive",
        "negative"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "start": {
      "description": "Its start: an existing point \"p<n>\", or [x, y, z] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
    "start_source": {
      "description": "Attaches the start: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    }
  },
  "required": [
    "cmd",
    "sketch",
    "start",
    "end"
  ],
  "title": "sketch3d.add_line",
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

3D sketches: `spatial_sketch` and `sketch3d`

| Command | Fields | Result |
|---|---|---|
| `sketch3d.add_line` | `start`, `end` (point inputs: a new point's coordinates may be expressions, see [Point coordinates as expressions in 3D sketches](#point-coordinates-as-expressions-in-3d-sketches-mitcad1912)), `construction`, `axis` (`x`, `y` or `z`: the line stays along that frame axis) and `sense` (`positive`, the default, or `negative`: from start to end), `length` (a driving true length), `offsets` ([dx, dy, dz]: driving signed offsets from start to end, `null` leaves one free), `start_source`, `end_source` (attachments, as `add_point`'s `source`) | `made` the line, `start`, `end`; a new end starts where the axis and length or the offsets put it |

### 3D sketches: `spatial_sketch` and `sketch3d` > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `attach`
relation of `sketch3d.add_constraint` take every source: a curve source
puts the point on the curve. `sketch3d.detach` removes a point's
attachment or its relations with reference curves, and a record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted). The `sketch3d` query lists the records
in `references`: [{`id` (`k3` or `c7`), `kind` (`point`, `curve`, or
`face` for an On Face relation, mitcad#1549),
`source`, `body`, `occurrence` (the link's source path), `mode` (`include`
or `project`), `users` (the attached point, or the relations with the
reference curve), `status` (`ok`, `failed` with its `message`, or `unknown`
when the last evaluation stopped before it)}].

### 3D sketches: `spatial_sketch` and `sketch3d` > Points on faces of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, and an `on_face`
relation of `sketch3d.add_constraint` (`{"type": "on_face", "point":
"p3", "source": {...}}`) put a point on a face. `sketch3d.detach` removes
a point's On Face relations with its other links. The `sketch3d` query
lists each On Face relation in `constraints` and in `references` with
`kind` `face`, its `body`, `occurrence`, `users` (the point) and `status`.

### 3D sketches: `spatial_sketch` and `sketch3d` > Shapes and lines on a rotated plane of 3D sketches

- `sketch3d.add_line` takes `frame`: its `axis` (with `sense`, Keep Axis
  and Axis and Length) and `offsets` are then along the frame's x, y and
  normal, stored as an `align_along` relation and `offset_along`
  dimensions.

## Point coordinates as expressions in 3D sketches

A 3D sketch's drawing commands take coordinates written as expressions as
the planar ones do ([Point coordinates as
expressions](#point-coordinates-as-expressions-mitcad1897)): a new point's
`[x, y, z]` coordinate is a number (millimetres in the sketch's frame) or a
text, an expression of the document's parameters read as a dimension's
value is (`["w", 0, "h / 2"]`). The fields: `sketch3d.add_point`'s `at`,
and the point inputs of `sketch3d.add_line`, `sketch3d.add_arc` (`start`,
`end`, a centre arc's `center`), `sketch3d.add_circle`,
`sketch3d.add_spline`, `sketch3d.add_ellipse`, `sketch3d.add_rectangle`
and `sketch3d.add_polygon`.
