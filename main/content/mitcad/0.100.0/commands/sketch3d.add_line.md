{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_line",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_line.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_line.json)

## Native command JSON Schema

A line. Result: made, start, end; with an extension through, the points at start and end. Its reference: model\_reference \{"command": "sketch3d.add\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch3d.add_line" ` | Yes |  |  |
| ` end ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its end: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` start ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its start: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` axis ` | ` string ` | No | Kept along this frame axis | enum: ` ["x", "y", "z"] ` |
| ` construction ` | ` boolean ` | No | A construction line | default: ` false ` |
| ` end_extension ` | ` number \| string ` | No | How far the line runs on past end: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` end_source ` | ` string \| object ` | No | Attaches the end: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` frame ` | ` object ` | No | A rotated placement plane \{"x", "normal"\}: axis and offsets along its axes |  |
| ` length ` | ` number \| string ` | No | A driving true length: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` offsets ` | ` array ` of (` number \| string \| null `) | No | Driving signed offsets from start to end along X, Y and Z; null leaves one free | minItems: ` 3 `; maxItems: ` 3 ` |
| ` sense ` | ` string ` | No | Along the axis from start to end | default: ` "positive" `; enum: ` ["positive", "negative"] ` |
| ` start_extension ` | ` number \| string ` | No | How far the line runs on past start, which then lies on it; zero or more: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` start_source ` | ` string \| object ` | No | Attaches the start: "origin", or an object that names its kind by its keys (\{"body", "vertex"\}, \{"body", "edge", "at"\}, \{"body", "face"\}, \{"sketch", "point"\}, \{"sketch", "curve", "at"\}, \{"feature"\}), with "occurrence" (and "context") for another component's geometry |  |
| ` unlink_if_moved ` | ` boolean ` | No | While the sketch is edited: a source that a later feature (a joint) moves relative to the sketch's component is left out and the point stays where it is given, instead of refused; notes say so | default: ` false ` |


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
  "description": "A line. Result: made, start, end; with an extension through, the points at start and end. Its reference: model_reference {\"command\": \"sketch3d.add_line\"}.",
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
    "end_extension": {
      "description": "How far the line runs on past end: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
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
    "start_extension": {
      "description": "How far the line runs on past start, which then lies on it; zero or more: a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "start_source": {
      "description": "Attaches the start: \"origin\", or an object that names its kind by its keys ({\"body\", \"vertex\"}, {\"body\", \"edge\", \"at\"}, {\"body\", \"face\"}, {\"sketch\", \"point\"}, {\"sketch\", \"curve\", \"at\"}, {\"feature\"}), with \"occurrence\" (and \"context\") for another component's geometry",
      "type": [
        "string",
        "object"
      ]
    },
    "unlink_if_moved": {
      "default": false,
      "description": "While the sketch is edited: a source that a later feature (a joint) moves relative to the sketch's component is left out and the point stays where it is given, instead of refused; notes say so",
      "type": "boolean"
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
| `sketch3d.add_line` | `start`, `end` (point inputs), `construction`, `axis` (`x`, `y` or `z`: the line stays along that frame axis) and `sense` (`positive`, the default, or `negative`: from start to end), `length` (a driving true length), `offsets` ([dx, dy, dz]: driving signed offsets from start to end, `null` leaves one free), `frame` (a rotated plane's frame: `axis` and `offsets` along its x, y and normal, [Shapes and lines on a rotated plane](#shapes-and-lines-on-a-rotated-plane)), `start_source`, `end_source` (as `add_point`'s `source`), `start_extension`, `end_extension` (values, zero or more: [Lines past their points](#lines-past-their-points)) | `made` the line, `start`, `end`, with an extension `through`; a new end starts where the axis and length or the offsets put it; `Add Line` |

## Geometry a later feature moves

While a sketch edit holds the placements (`set_marker` with
`hold_placements`, [Where a sketch edit shows the
components](sketch-geometry.md#where-a-sketch-edit-shows-the-components)),
a feature after the sketch, a joint or a Move, may move another component
relative to the sketch's. A linked projection of its geometry would have it
where it is before that feature, away from where it is shown. So, for the
two components' geometry only when such a feature moves one against the
other (by more than the model's tolerance):

- `sketch3d.add_point`, `sketch3d.add_line`, `sketch3d.add_arc` and
  `sketch3d.attach` refuse such a source; with `unlink_if_moved` true the
  source is left out, the point stays where the command gives it, and
  `notes` say so (`sketch3d.attach` then changes nothing).
  `sketch3d.include` and `sketch3d.replace_reference` refuse it.

#### 3D sketch commands > Drawing in a 3D sketch > Lines past their points

`sketch3d.add_line` with `start_extension` or `end_extension`
makes one line that runs on past `start` and past `end`, along the
direction from one to the other. From `[0, 0, 0]` to `[50, 0, 0]` with 3 and
7 it is 60 mm long, from `[-3, 0, 0]` to `[57, 0, 0]`.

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

#### 3D sketch commands > Drawing in a 3D sketch > Shapes and lines on a rotated plane

- `sketch3d.add_line` takes `frame`: its `axis` (with `sense`, Keep Axis
  and Axis and Length) and `offsets` are then along the frame's x, y and
  normal, stored as an `align_along` relation and `offset_along`
  dimensions.

### 3D sketch commands > Linked references of 3D sketches

`sketch3d.add_point`'s `source`, `sketch3d.add_line`'s and
`sketch3d.add_arc`'s `start_source` and `end_source`, an `attach` relation
of `sketch3d.add_constraint` and an `on_face` relation (`{"type":
"on_face", "point": "p3", "source": {...}}`) take every source: a curve
source puts the point on the curve, a face on the face. A record nothing
uses any more goes with its last user (also when its last relation is
removed or its last point deleted).
