{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch.add_line",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/sketch.add_line.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/sketch.add_line.json)

Sketch commands \> Texts in exported files

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/sketch.add_line.json)

## Native command JSON Schema

A line. Result: made (the line), inputs (the point at each point input). Its reference: model\_reference \{"command": "sketch.add\_line"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "sketch.add_line" ` | Yes |  |  |
| ` end ` | ` string ` \| ` array ` of (` number \| string `) | Yes | Its end: an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` center ` | ` string ` \| ` array ` of (` number \| string `) | No | Its middle (midpoint): an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |
| ` centerline ` | ` boolean ` | No | A center line | default: ` false ` |
| ` construction ` | ` boolean ` | No | A construction line | default: ` false ` |
| ` drawing_sketch ` | ` object ` | No | In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing\_sketch, not both |  |
| ` mode ` | ` string ` | No | two\_point (the default: start, end) or midpoint (center, end: through center to end and as far on the other side) | enum: ` ["two_point", "midpoint"] ` |
| ` sketch ` | ` string ` | No | The sketch (a planar sketch's uid); give either sketch or drawing\_sketch, not both | pattern: ` "^F(0\|[1-9][0-9]*)$" ` |
| ` start ` | ` string ` \| ` array ` of (` number \| string `) | No | Its start (two\_point): an existing point "p\<n\>", or \[x, y\] for a new point; a coordinate is a number (mm) or a text, an expression of parameters ("w", "w/2", "h + 3"), kept as a dimension from the sketch's origin so that the point follows the parameters (model\_reference \{"section": "Point coordinates as expressions"\}) |  |


### Structure: ` center `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` drawing_sketch `

- ` drawing ` — ` string ` (required in this object): The drawing by uid or name
- ` sketch ` — ` integer ` (required in this object): The sketch's number in the view (the add\_drawing\_sketch result's sketch); minimum: ` 1 `
- ` view ` — ` integer ` (required in this object): The view's number on the drawing; minimum: ` 1 `

### Structure: ` end `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Structure: ` start `

- ` oneOf 1 ` — ` string `: pattern: ` "^p[0-9]+$" `
- ` oneOf 2 ` — ` array ` of (` number \| string `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number \| string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "sketch.add_line",
    "end": [
      "w",
      0
    ],
    "sketch": "F1",
    "start": [
      0,
      0
    ]
  },
  {
    "cmd": "sketch.add_line",
    "construction": true,
    "end": [
      10,
      20
    ],
    "sketch": "F1",
    "start": "p3"
  },
  {
    "cmd": "sketch.add_line",
    "drawing_sketch": {
      "drawing": "Drawing1",
      "sketch": 1,
      "view": 1
    },
    "end": [
      15,
      6
    ],
    "start": [
      5,
      5
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "A line. Result: made (the line), inputs (the point at each point input). Its reference: model_reference {\"command\": \"sketch.add_line\"}.",
  "examples": [
    {
      "cmd": "sketch.add_line",
      "end": [
        "w",
        0
      ],
      "sketch": "F1",
      "start": [
        0,
        0
      ]
    },
    {
      "cmd": "sketch.add_line",
      "construction": true,
      "end": [
        10,
        20
      ],
      "sketch": "F1",
      "start": "p3"
    },
    {
      "cmd": "sketch.add_line",
      "drawing_sketch": {
        "drawing": "Drawing1",
        "sketch": 1,
        "view": 1
      },
      "end": [
        15,
        6
      ],
      "start": [
        5,
        5
      ]
    }
  ],
  "oneOf": [
    {
      "required": [
        "sketch"
      ]
    },
    {
      "required": [
        "drawing_sketch"
      ]
    }
  ],
  "properties": {
    "center": {
      "description": "Its middle (midpoint): an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "centerline": {
      "default": false,
      "description": "A center line",
      "type": "boolean"
    },
    "cmd": {
      "const": "sketch.add_line"
    },
    "construction": {
      "default": false,
      "description": "A construction line",
      "type": "boolean"
    },
    "drawing_sketch": {
      "additionalProperties": false,
      "description": "In place of sketch: a sketch under a drawing view, which the command edits as it edits a design sketch, in the sketch's own coordinates (true size, mm), changing nothing of the design; give either sketch or drawing_sketch, not both",
      "properties": {
        "drawing": {
          "description": "The drawing by uid or name",
          "type": "string"
        },
        "sketch": {
          "description": "The sketch's number in the view (the add_drawing_sketch result's sketch)",
          "minimum": 1,
          "type": "integer"
        },
        "view": {
          "description": "The view's number on the drawing",
          "minimum": 1,
          "type": "integer"
        }
      },
      "required": [
        "drawing",
        "view",
        "sketch"
      ],
      "type": "object"
    },
    "end": {
      "description": "Its end: an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    },
    "mode": {
      "description": "two_point (the default: start, end) or midpoint (center, end: through center to end and as far on the other side)",
      "enum": [
        "two_point",
        "midpoint"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "The sketch (a planar sketch's uid); give either sketch or drawing_sketch, not both",
      "pattern": "^F(0|[1-9][0-9]*)$",
      "type": "string"
    },
    "start": {
      "description": "Its start (two_point): an existing point \"p<n>\", or [x, y] for a new point; a coordinate is a number (mm) or a text, an expression of parameters (\"w\", \"w/2\", \"h + 3\"), kept as a dimension from the sketch's origin so that the point follows the parameters (model_reference {\"section\": \"Point coordinates as expressions\"})",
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
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ]
    }
  },
  "required": [
    "cmd",
    "end"
  ],
  "title": "sketch.add_line",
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

Sketch commands > Texts in exported files

| Command | Fields | Notes |
|---|---|---|
| `sketch.add_line` | `start`, `end` (point inputs), `construction`, `centerline`; `mode` (optional): `two_point` (the default: `start`, `end`) or `midpoint` (`center`, `end`: the line runs through `center` to `end` and as far on the other side) | `midpoint` makes a point at `center` (or takes the existing point given) and holds it at the line's middle with a `midpoint` constraint, see [Midpoint lines and normal arcs](#midpoint-lines-and-normal-arcs); `made`: the line |

## References within a command array

A plate w × h (60 × 40) with its bottom left corner at the origin, a top
side that sags 10 mm inwards (a clockwise arc of radius 50), fully
constrained, extruded by t, in one array; changing w or h afterwards
moves the corners they drive ([Point coordinates as
expressions](#point-coordinates-as-expressions)):

```json
[{"cmd": "add_parameter", "name": "w", "value": 60},
 {"cmd": "add_parameter", "name": "h", "value": 40},
 {"cmd": "add_parameter", "name": "t", "value": 5},
 {"cmd": "sketch.create", "as": "sk"},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l1",
  "start": ["0", "0"], "end": ["w", 0]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l2",
  "start": {"ref": "l1.end"}, "end": ["w", "h"]},
 {"cmd": "sketch.arc", "sketch": {"ref": "sk.uid"}, "as": "a1", "mode": "three_point",
  "start": {"ref": "l2.end"}, "through": [30, 30], "end": [0, "h"]},
 {"cmd": "sketch.add_line", "sketch": {"ref": "sk.uid"}, "as": "l3",
  "start": {"ref": "a1.end"}, "end": {"ref": "l1.start"}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "horizontal", "line": {"ref": "l1.made.0"}}},
 {"cmd": "sketch.add_constraint", "sketch": {"ref": "sk.uid"},
  "constraint": {"type": "vertical", "line": {"ref": "l3.made.0"}}},
 {"cmd": "sketch.add_dimension", "sketch": {"ref": "sk.uid"},
  "dimension": {"type": "radius", "curve": {"ref": "a1.made.0"}}},
 {"cmd": "add_feature", "as": "body",
  "def": {"type": "extrude", "profiles": [{"sketch": {"ref": "sk.uid"}, "point": [30, 10]}],
          "extent": {"type": "distance", "distance": "t"}, "operation": "new_body"}}]
```

The arc's `end` is written before `l3` exists, so `l3` starts at
`{"ref": "a1.end"}`, the point at (0, h), although the arc is stored from
there to (w, h); `l3` closes the outline on `{"ref": "l1.start"}`. The
dimension's result has `"status": {"dof": 0, …}`.

## Point coordinates as expressions

A coordinate of a new point of a drawing command is a number or a text:
`sketch.add_point`'s `at`, and the point inputs of `sketch.add_line`,
`sketch.rectangle`, `sketch.circle`, `sketch.arc`, `sketch.polygon`,
`sketch.slot`, `sketch.ellipse` and `sketch.spline`.

```json
{"cmd": "sketch.add_line", "sketch": "F1", "start": [0, 0], "end": ["w", 5]}
```

in an empty sketch gives `"made": ["c1"]`, `"inputs": {"start": "p2",
"end": "p3"}` and `"coordinates": [{"point": "p3", "axis": "x",
"dimension": "k1", "expression": "w", "parameter": "w"}]` (the origin
point made for the dimension is `p4`); after `set_parameter w` 80 the end
is at (80, 5).

#### Feature definitions > sketch > Offsets of a sketch

    This applies to the line and arc pieces of a mixed chain too. A
    `coincident` at a sharp corner where an offset runs on straight past
    an elliptical arc's end to cross ("… is a sharp corner of offset …
    where its curves run on straight past the end of an elliptical arc to
    cross …") is refused in words, as are an inner control
    point of a result spline, a computed
    point on a curve of the sketch, and every other constraint and
    dimension on them but a `tangent` of a circle or an arc of the sketch
    to a result curve, not to a round corner (see [Circles tangent to
    derived offsets](#circles-tangent-to-derived-offsets)), and
    a `perpendicular` of a line of the sketch with one of their curves
    ([Perpendicular to a spline](#perpendicular-to-a-spline)):
    "… is computed from an offset of a spline or an ellipse: it takes only
    a Coincident of a point of the sketch (on its curve or at its end), a
    Tangent of a circle or an arc to its curve and a Perpendicular of a
    line of the sketch; constrain its source for the rest". A drawing tool
    given one of their points (`sketch.add_line`'s `start`, a rectangle's
    corner, and every other point input) makes a new point there held to
    it by such a `coincident`, instead of sharing the computed point.
    Every solve starts a held point where its hold puts it with the
    sources as they are (unless it is fixed or a fixed curve's), so that a
    new `coincident` moves the point onto the offset and leaves the source
    where it is (a source pulled toward a point far from its offset could
    change the offset's shape until it did not fit, such as an
    ellipse stretched until its offset folded over). A drag of the held
    point moves it along the offset; a drag of the offset's own curves
    moves the source. Tests:
    `core/model-tests/sketch-offset/src/sketch_offset_points_2278_tests.rs`,
    `core/sketch/src/offset_hold_2278_tests.rs`,
    `core/solver/tests/planar/offset_points.rs`.

### Sketch commands > Midpoint lines and normal arcs

**Midpoint line.** `sketch.add_line` with `"mode": "midpoint"` takes the
line's middle `center` and one end `end` (point inputs); the other end is
as far on the other side of `center`. The middle is a sketch point (a new
one, or the existing point given as `center`) held at the line's middle
by a `midpoint` constraint, so the line stays symmetric about it when an
end is dragged or dimensioned:

```json
{"cmd": "sketch.add_line", "sketch": "F1", "mode": "midpoint", "center": [0, 0], "end": [10, 5]}
```

**Normal arc.** `sketch.arc` with `"mode": "normal"` leaves the end point
`from` of a line or a circular arc square to it (where `tangent` leaves
along it), toward the side of the curve that `end` is on. Its centre lies
on the line (a `coincident` of the centre point on the line, the
infinite line), or, from an arc, on that arc's tangent at `from` (a
construction line from the arc's centre to `from`, and a `tangent` of the
new arc to it). The end may not lie straight across from `from` (the arc
would be a line); from a spline or an ellipse the mode is refused.

### Drawing sketches > The design sketch's commands on a drawing sketch

```json
{"cmd": "sketch.add_line", "drawing_sketch": {"drawing": "Drawing1", "view": 1, "sketch": 1},
 "start": [5, 5], "end": [15, 6]}
{"cmd": "sketch.add_dimension", "drawing_sketch": {"drawing": "Drawing1", "view": 1, "sketch": 1},
 "dimension": {"type": "length", "line": "c3"}, "value": "10 mm"}
{"query": "drawing_sketch", "drawing": "Drawing1", "view": 1, "sketch": 1, "form": "sketch"}
```
