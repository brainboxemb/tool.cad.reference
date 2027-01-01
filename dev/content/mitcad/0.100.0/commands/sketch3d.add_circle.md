{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch3d.add_circle",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch3d.add_circle.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch3d.add_circle.json)

3D sketch commands \> Drawing in a 3D sketch

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch3d.add_circle.json)

## Native command JSON Schema

A circle with a driving radius dimension. Its reference: model\_reference \{"command": "sketch3d.add\_circle"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its center: an existing point "p\<n\>", or \[x, y, z\] in the sketch's frame for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` cmd ` | ` "sketch3d.add_circle" ` | Yes |  |  |
| ` radius ` | ` number \| string ` | Yes | Its radius (with diameter: its diameter): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters ("40 mm", "w / 2", "90 deg") |  |
| ` sketch ` | ` string ` | Yes | The 3D sketch (its uid) | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` construction ` | ` boolean ` | No | A construction circle | default: ` false ` |
| ` diameter ` | ` boolean ` | No | The dimension and radius a diameter | default: ` false ` |
| ` dimension ` | ` boolean ` | No | A driving radius dimension; false: radius is a number that only starts the solve | default: ` true ` |
| ` normal ` | ` array ` of (` number `) | No | Its normal: \[x, y, z\] in the sketch's frame (numbers only) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` normal_axis ` | ` string ` | No | Its normal kept along this frame axis | enum: ` ["x", "y", "z"] ` |
| ` normal_sense ` | ` string ` | No | The normal's sense | default: ` "positive" `; enum: ` ["positive", "negative"] ` |
| ` plane ` | ` string ` \| ` object ` | No | The plane the shape lies on, through its first point given: a frame plane (xy, yz or zx), or a rotated plane \{"x": \[x, y, z\], "normal": \[x, y, z\]\} |  |
| ` through ` | ` array ` of (` string `) | No | Existing points held on it (p\<n\>) |  |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number \| string `

### Structure: ` normal `

- ` Array item ` — ` number `

### Structure: ` plane `

- ` oneOf 1 ` — ` string `: enum: ` ["xy", "yz", "zx"] `
- ` oneOf 2 ` — ` object `
    - ` normal ` — ` array<not specified> ` (required in this object)
    - ` x ` — ` array<not specified> ` (required in this object)

### Structure: ` through `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "center": [
      0,
      0,
      "h"
    ],
    "cmd": "sketch3d.add_circle",
    "normal_axis": "z",
    "radius": 5,
    "sketch": "F1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A circle with a driving radius dimension. Its reference: model_reference {\"command\": \"sketch3d.add_circle\"}.",
  "examples": [
    {
      "center": [
        0,
        0,
        "h"
      ],
      "cmd": "sketch3d.add_circle",
      "normal_axis": "z",
      "radius": 5,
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
      "const": "sketch3d.add_circle"
    },
    "construction": {
      "default": false,
      "description": "A construction circle",
      "type": "boolean"
    },
    "diameter": {
      "default": false,
      "description": "The dimension and radius a diameter",
      "type": "boolean"
    },
    "dimension": {
      "default": true,
      "description": "A driving radius dimension; false: radius is a number that only starts the solve",
      "type": "boolean"
    },
    "normal": {
      "description": "Its normal: [x, y, z] in the sketch's frame (numbers only)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "normal_axis": {
      "description": "Its normal kept along this frame axis",
      "enum": [
        "x",
        "y",
        "z"
      ],
      "type": "string"
    },
    "normal_sense": {
      "default": "positive",
      "description": "The normal's sense",
      "enum": [
        "positive",
        "negative"
      ],
      "type": "string"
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
    "radius": {
      "description": "Its radius (with diameter: its diameter): a number in mm (a length) or radians (an angle), or text read as an expression with units and parameters (\"40 mm\", \"w / 2\", \"90 deg\")",
      "type": [
        "number",
        "string"
      ]
    },
    "sketch": {
      "description": "The 3D sketch (its uid)",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "through": {
      "description": "Existing points held on it (p<n>)",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "sketch",
    "center",
    "radius"
  ],
  "title": "sketch3d.add_circle",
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
| `sketch3d.add_circle` | `center` (point input), `radius` (value), `normal` [x, y, z] or `normal_axis` (with `normal_sense`: kept along that axis), or `plane` (`xy`, `yz` or `zx`: bound to the plane square to that axis; or a rotated plane's frame: its normal held along the frame's normal), `through` (existing points held on it), `dimension` (default true: a driving radius dimension; false: the radius is a plain number and only starts the solve), `diameter` (the dimension and `radius` a diameter), `construction` | `made` the circle; `Add Circle` |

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

#### 3D sketch commands > Drawing in a 3D sketch > Shapes on a frame plane

The SKETCH tab's circle, ellipse, rectangle, polygon and text tools draw
in a 3D sketch on a frame plane, `plane` `xy`, `yz` or `zx` (the plane
square to Z, X or Y), through the first point given; new points of the
shape are put in that plane. Each command is one undo step with all it
makes, or refused with nothing changed; `sketch3d.add_circle` with `plane`
(and `through`) is the circles' command. What they store, as the planar
tools make them, in the shape's plane:

- A rectangle or a polygon is lines through points with the planar
  relations as **in-plane** relations of its plane (`in_plane` with
  `normal`: `x`, `y` or `z`, the axis square to the plane; a converted
  sketch's are `z` and leave it out): a 2-point or centre rectangle's
  sides `horizontal` (along the plane's first axis: X of XY, Y of YZ, Z of
  ZX) and `vertical` (along its second: Y, Z, X), a 3-point one's
  `perpendicular`, a centre rectangle's construction diagonal with the
  centre at its `midpoint`; an inscribed polygon's corners `coincident`
  with its construction circle (bound to the plane) and its sides
  `equal`, a circumscribed one's sides `tangent` to the inner circle and
  its corners on the outer one. One `plane_bound` relation (`points`,
  `normal`) keeps the shape's points in one plane square to that axis:
  their coordinates along it stay equal, wherever the plane is. So a
  shape has the planar shape's freedoms and one more, its plane's place;
  nothing is redundant.

- A circle on a plane is bound to it (`plane` {`axis`, `sense`}). An
  ellipse (or an elliptical arc) is plane-bound with `normal` (`z` when
  left out): its major point and an arc's ends stay in the plane through
  its centre, and its **minor radius is solved**: `minor_radius` is where
  the last solve left it, a `point_on` relation holds a point on the
  ellipse, and the dimensions `major_radius` and `minor_radius`
  (`{"type": "minor_radius", "curve": "c5"}`) drive it. The `sketch3d`
  query's `geometry` of an ellipse is `major`, `minor` and `normal`.

- A text is the planar text in its plane at `z` along its `normal`, its
  `at` and frame in that plane's coordinates; a framed text's frame is a
  construction rectangle of the plane whose corner, x corner and y corner
  it follows. The query lists each text with `id`, `plane` (`XY`, `YZ`,
  `ZX`) and its `outline` (polylines of local points, laid out with the
  kernel's fonts), or `outline_error`. `sketch3d.remove` deletes a text by
  its id (`t5`); its frame stays.

#### 3D sketch commands > Drawing in a 3D sketch > Shapes and lines on a rotated plane

- `sketch3d.add_circle`, `add_ellipse`, `add_rectangle`, `add_polygon`
  and `add_text` take the frame as their `plane` in place of `xy`, `yz`
  or `zx`. The shapes are what the frame planes' are (above) with the
  frame's x and y as the plane's first and second axis: a rectangle's
  sides `horizontal` along x and `vertical` along y, its points kept in one
  plane square to the normal. A circle's normal is free, held along the
  frame's normal by a `normal_along` relation; an ellipse stores
  `frame` beside `normal`; a text stores `frame`, its `at`, angle and
  frame in the frame's x and y and `z` along its normal (the query's
  `plane` says `rotated`).
